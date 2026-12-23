"""Upload the Collatz papers to Zenodo as DRAFT depositions (optionally publish).

Setup
  1. Create a personal access token with scopes deposit:write and deposit:actions
     on https://sandbox.zenodo.org (test) and https://zenodo.org (real).
  2. PowerShell:  $env:ZENODO_TOKEN = "<token>"

Usage (run from the publish/ folder)
  python zenodo_upload.py --dry-run                 # show the plan, touch nothing
  python zenodo_upload.py                           # sandbox, drafts only
  python zenodo_upload.py --production              # real Zenodo, drafts only
  python zenodo_upload.py --production --publish    # publish (DOIs are permanent)

  --only paper3 paper4   restrict to some record ids
Records with a "hold" reason in zenodo_metadata.json are uploaded as drafts but
never published by this script. Results go to zenodo_records.<host>.json; ids
already stored there are skipped, so re-running does not create duplicates.
"""
import argparse
import json
import os
import sys
from pathlib import Path

import requests

HERE = Path(__file__).resolve().parent
META = HERE / "zenodo_metadata.json"
HOSTS = {"sandbox": "https://sandbox.zenodo.org", "production": "https://zenodo.org"}
NOT_METADATA = {"id", "file", "hold", "extra_related"}


def build_metadata(defaults, rec):
    md = {k: v for k, v in defaults.items()}
    md.update({k: v for k, v in rec.items() if k not in NOT_METADATA})
    md["related_identifiers"] = list(defaults.get("related_identifiers", [])) + list(
        rec.get("extra_related", [])
    )
    return md


def check(resp, what):
    if not resp.ok:
        sys.exit(f"{what} failed: HTTP {resp.status_code}\n{resp.text}")
    return resp


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--production", action="store_true", help="use zenodo.org instead of the sandbox")
    ap.add_argument("--publish", action="store_true", help="publish non-held records (irreversible)")
    ap.add_argument("--dry-run", action="store_true", help="print the plan and exit")
    ap.add_argument("--only", nargs="*", help="record ids to process")
    args = ap.parse_args()

    host = "production" if args.production else "sandbox"
    base = HOSTS[host]
    spec = json.loads(META.read_text(encoding="utf-8"))
    records = [r for r in spec["records"] if not args.only or r["id"] in args.only]
    if not records:
        sys.exit("No records selected.")

    out_path = HERE / f"zenodo_records.{host}.json"
    done = json.loads(out_path.read_text()) if out_path.exists() else {}

    for r in records:
        f = (HERE / r["file"]).resolve()
        if not f.is_file():
            sys.exit(f"Missing file for {r['id']}: {f}")
        flag = f"  HOLD: {r['hold']}" if r.get("hold") else ""
        state = "already uploaded" if r["id"] in done else "to upload"
        print(f"[{host}] {r['id']:8} {f.name} ({f.stat().st_size:,} bytes) {state}{flag}")
    if args.dry_run:
        return

    token = os.environ.get("ZENODO_TOKEN")
    if not token:
        sys.exit("Set the ZENODO_TOKEN environment variable first.")
    s = requests.Session()
    s.params = {"access_token": token}

    for r in records:
        if r["id"] in done:
            continue
        md = build_metadata(spec["defaults"], r)
        dep = check(s.post(f"{base}/api/deposit/depositions", json={}), "create deposition").json()
        dep_id, bucket = dep["id"], dep["links"]["bucket"]
        f = (HERE / r["file"]).resolve()
        with open(f, "rb") as fh:
            check(s.put(f"{bucket}/{f.name}", data=fh), f"upload {f.name}")
        dep = check(
            s.put(f"{base}/api/deposit/depositions/{dep_id}", json={"metadata": md}),
            f"metadata for {r['id']}",
        ).json()
        doi = dep["metadata"].get("prereserve_doi", {}).get("doi")
        published = False
        if args.publish and not r.get("hold"):
            check(s.post(f"{base}/api/deposit/depositions/{dep_id}/actions/publish"), f"publish {r['id']}")
            published = True
        done[r["id"]] = {
            "deposition_id": dep_id,
            "doi": doi,
            "published": published,
            "edit_url": dep["links"].get("html"),
        }
        out_path.write_text(json.dumps(done, indent=2), encoding="utf-8")
        print(f"{r['id']}: deposition {dep_id}, DOI {doi}, {'PUBLISHED' if published else 'draft'}")


if __name__ == "__main__":
    main()
