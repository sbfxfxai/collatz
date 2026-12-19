"""
Full exceptional-frontier delay sweep (Phase 2).

For every frontier class at depth K, take its smallest positive member n0
and measure along its accelerated-T orbit:

    t_contract_start : first orbit position t where a contractive parity
                       window begins (3^w < 2^d for the window's prefix)
    contract_depth   : d — length of that minimal contractive prefix
    contract_end     : t + d — total orbit depth at which contraction
                       is certified
    t_descent        : first j with T^j(n0) < n0
    t_one            : steps to reach 1

The key Phase-2 quantity is contract_end (equivalently, for windows
starting at t=0, just d): how deep must we look before the orbit's own
parity sequence yields a shrinkage certificate.

Usage: python frontier_sweep.py [K] [max_steps]
"""

import json
import sys
import time
from collections import Counter


def orbit_parity(n0, max_steps):
    """Orbit values vals[0..T] and parity bits bits[0..T-1]
    (bits[t] = parity of vals[t])."""
    vals = [n0]
    bits = []
    x = n0
    for _ in range(max_steps):
        if x == 1:
            break
        if x % 2 == 0:
            bits.append(0)
            x //= 2
        else:
            bits.append(1)
            x = (3 * x + 1) // 2
        vals.append(x)
    return vals, bits


def first_contract_from(bits, t, max_d=256):
    """Minimal d such that bits[t..t+d-1] has weight w with 3^w < 2^d.
    Returns d or None."""
    w = 0
    lim = min(len(bits), t + max_d)
    for idx in range(t, lim):
        w += bits[idx]
        d = idx - t + 1
        if 3 ** w < 2 ** d:
            return d
    return None


def analyze(n0, max_steps=4000, max_d=256):
    vals, bits = orbit_parity(n0, max_steps)
    n_start = n0

    t_contract = None
    contract_depth = None
    t_descent = None
    t_one = None

    for t in range(len(vals)):
        if vals[t] == 1:
            t_one = t
            break
        if t_descent is None and t > 0 and vals[t] < n_start:
            t_descent = t
        if t_contract is None and t < len(bits):
            d = first_contract_from(bits, t, max_d)
            if d is not None:
                t_contract = t
                contract_depth = d
    return {
        "n0": n0,
        "t_contract": t_contract,
        "contract_depth": contract_depth,
        "contract_end": (t_contract + contract_depth
                         if t_contract is not None else None),
        "t_descent": t_descent,
        "t_one": t_one,
    }


def main():
    K = int(sys.argv[1]) if len(sys.argv) > 1 else 18
    max_steps = int(sys.argv[2]) if len(sys.argv) > 2 else 4000

    prefixes = [l.strip() for l in open(f"frontier_k{K}_prefixes.txt")
                if l.strip()]
    print(f"K={K}: sweeping {len(prefixes)} frontier classes "
          f"(max_steps={max_steps})")

    # Build smallest-member map in one pass over residues mod 2^K.
    mod = 2 ** K
    n0_of = {}
    frontier_set = set(prefixes)
    for cand in range(1, mod + 1):
        x = cand
        bits = []
        for _ in range(K):
            b = x & 1
            bits.append(str(b))
            x = x // 2 if b == 0 else (3 * x + 1) // 2
        p = "".join(bits)
        if p in frontier_set and p not in n0_of:
            n0_of[p] = cand
    print(f"  resolved {len(n0_of)}/{len(prefixes)} smallest members")

    rows = []
    t0 = time.time()
    for i, p in enumerate(prefixes):
        n0 = n0_of.get(p)
        if n0 is None:
            continue
        r = analyze(n0, max_steps=max_steps)
        r["prefix"] = p
        rows.append(r)
        if (i + 1) % 1000 == 0:
            print(f"  {i+1}/{len(prefixes)}  ({time.time()-t0:.0f}s)")

    def pct(vals, q):
        s = sorted(vals)
        return s[min(len(s) - 1, int(len(s) * q))]

    tc = [r["t_contract"] for r in rows if r["t_contract"] is not None]
    cd = [r["contract_depth"] for r in rows if r["contract_depth"] is not None]
    ce = [r["contract_end"] for r in rows if r["contract_end"] is not None]
    td = [r["t_descent"] for r in rows if r["t_descent"] is not None]
    tones = [r["t_one"] for r in rows if r["t_one"] is not None]

    print(f"\n=== RESULTS (K={K}, {len(rows)} classes) ===")
    print(f"Reached 1: {len(tones)}/{len(rows)}")
    print(f"Contractive window found: {len(tc)}/{len(rows)}")
    if tc:
        starts = Counter(tc)
        print(f"  window start t_contract: min={min(tc)} p50={pct(tc,.5)} "
              f"max={max(tc)}; start=0 count={starts.get(0,0)}")
    if cd:
        print(f"  contract_depth d: min={min(cd)} p50={pct(cd,.5)} "
              f"p95={pct(cd,.95)} max={max(cd)}")
    if ce:
        print(f"  contract_end (t+d): min={min(ce)} p50={pct(ce,.5)} "
              f"p95={pct(ce,.95)} max={max(ce)}")
    if td:
        print(f"  t_descent:  min={min(td)} p50={pct(td,.5)} "
              f"p95={pct(td,.95)} max={max(td)}")
    if tones:
        print(f"  t_one:      min={min(tones)} p50={pct(tones,.5)} "
              f"p95={pct(tones,.95)} max={max(tones)}")

    # gap between contract_end and t_descent
    pairs = [(r["contract_end"], r["t_descent"]) for r in rows
             if r["contract_end"] is not None and r["t_descent"] is not None]
    gaps = Counter(b - a for a, b in pairs)
    if gaps:
        print(f"\nt_descent - contract_end: min={min(gaps)} "
              f"p50={pct(list(gaps.elements()),.5)} max={max(gaps)}")
        print("gap histogram (top):", dict(sorted(gaps.items())[:15]))

    with open(f"sweep_k{K}.json", "w") as f:
        json.dump(rows, f)
    print(f"Saved {len(rows)} rows to sweep_k{K}.json")


if __name__ == "__main__":
    main()
