"""
Size-dependence test for frontier contract depth (Phase 2, step 2).

Question: is the contract depth d (position where the orbit's parity
sequence first yields 3^w < 2^d) constant within a residue class mod 2^K,
or does it grow with n?

For a sample of frontier classes we test members n0 + m*2^K at several
magnitudes (~10^6, 10^9, 10^12) and record contract_depth / contract_end
/ t_descent.

Usage: python size_dependence.py [K] [n_classes] [m_values...]
"""

import json
import sys
import time
from frontier_sweep import analyze


def main():
    K = int(sys.argv[1]) if len(sys.argv) > 1 else 18
    n_classes = int(sys.argv[2]) if len(sys.argv) > 2 else 100
    # target magnitudes; m = round(target / 2^K)
    targets = [10**6, 10**9, 10**12]
    mod = 2 ** K

    sweep = json.load(open(f"sweep_k{K}.json"))
    n0_of = {r["prefix"]: r["n0"] for r in sweep}
    prefixes = [r["prefix"] for r in sweep]

    # deterministic spread sample
    step = max(1, len(prefixes) // n_classes)
    chosen = prefixes[::step][:n_classes]

    rows = []
    t0 = time.time()
    for i, p in enumerate(chosen):
        n0 = n0_of[p]
        for target in targets:
            m = max(1, round(target / mod))
            n = n0 + m * mod
            r = analyze(n, max_steps=20000)
            rows.append({
                "prefix": p, "n0": n0, "m": m, "n": n,
                "target": target,
                "contract_depth": r["contract_depth"],
                "contract_end": r["contract_end"],
                "t_descent": r["t_descent"],
                "t_one": r["t_one"],
            })
        if (i + 1) % 20 == 0:
            print(f"  {i+1}/{len(chosen)} classes "
                  f"({time.time()-t0:.0f}s)")

    # summarize per target
    for target in targets:
        sub = [r for r in rows if r["target"] == target]
        cd = [r["contract_depth"] for r in sub if r["contract_depth"]]
        ce = [r["contract_end"] for r in sub if r["contract_end"]]
        td = [r["t_descent"] for r in sub if r["t_descent"]]
        def stats(v):
            s = sorted(v)
            return (min(s), s[len(s)//2], s[int(len(s)*.95)], max(s))
        print(f"\ntarget ~1e{len(str(target))-1}: n_classes={len(sub)}")
        if cd: print(f"  contract_depth min/p50/p95/max = {stats(cd)}")
        if ce: print(f"  contract_end   min/p50/p95/max = {stats(ce)}")
        if td: print(f"  t_descent      min/p50/p95/max = {stats(td)}")

    # within-class variance: does contract_depth depend on m?
    by_class = {}
    for r in rows:
        by_class.setdefault(r["prefix"], []).append(r["contract_depth"])
    varying = sum(1 for v in by_class.values()
                  if len(set(x for x in v if x is not None)) > 1)
    print(f"\nClasses where contract_depth varies with m: "
          f"{varying}/{len(by_class)}")

    with open(f"size_dep_k{K}.json", "w") as f:
        json.dump(rows, f)
    print(f"Saved {len(rows)} rows to size_dep_k{K}.json")


if __name__ == "__main__":
    main()
