"""
Descent-Delay Analysis for Exceptional-Frontier Integers (Phase 2).

Hypothesis under test (from the research direction):

    Frontier integers are not "uncertified forever" — their orbits should
    eventually encounter a contractive parity prefix at some later position.
    The quantity of interest is the DELAY: how many accelerated T-steps
    elapse before the orbit's parity sequence first contains a prefix with
    3^w < 2^d (coefficient contraction).

    Additionally we record when T^j(n) < n first holds (integer descent),
    which is the Rozier-Terracol "paradoxical sequence" boundary.

For each frontier class at depth K we take its smallest positive member n0
and measure:

    t_contract  = first orbit position where a contractive prefix begins
    t_descent   = first j with T^j(n0) < n0
    t_one       = steps to reach 1 (sanity check)

Usage: python descent_delay.py [K] [sample_size]
"""

import json
import sys
from collections import Counter


def parity_bits_of(n, length):
    bits = []
    x = n
    for _ in range(length):
        if x % 2 == 0:
            bits.append(0)
            x //= 2
        else:
            bits.append(1)
            x = (3 * x + 1) // 2
    return bits


def first_contract_prefix(bits, max_d=40):
    """Scan parity bit sequence; return (offset, depth) of first contractive
    minimal prefix, or None."""
    w = 0
    for d in range(1, min(len(bits), max_d) + 1):
        w += bits[d - 1]
        if 3 ** w < 2 ** d:
            # minimality: check no earlier proper prefix contracted —
            # guaranteed here since we return at FIRST d satisfying it
            return d
    return None


def analyze_member(n0, max_steps=20000, max_lookahead=60):
    """Walk the orbit of n0; at each position compute parity bits and look
    for first contractive prefix. Also detect first strict descent."""
    x = n0
    n_start = n0
    t_contract = None
    t_descent = None
    t_one = None
    parity_buf = []

    for t in range(max_steps):
        if x == 1:
            t_one = t
            break
        # descent check
        if t_descent is None and t > 0 and x < n_start:
            t_descent = t
        # contraction check at this orbit position: need up to max_lookahead bits
        if t_contract is None:
            # generate lookahead bits from current x
            bits = parity_bits_of(x, max_lookahead)
            d = first_contract_prefix(bits)
            if d is not None:
                t_contract = t + d  # position where contraction completes? use start+d
        # step
        if x % 2 == 0:
            x //= 2
        else:
            x = (3 * x + 1) // 2
    return {"n0": n0, "t_contract": t_contract, "t_descent": t_descent,
            "t_one": t_one}


def smallest_member(prefix, K):
    mod = 2 ** K
    for cand in range(1, mod + 1):
        # quick parity check
        bits = []
        x = cand
        ok = True
        for ch in prefix:
            if x % 2 != int(ch):
                ok = False
                break
            x = x // 2 if x % 2 == 0 else (3 * x + 1) // 2
        if ok:
            return cand
    return None


def main():
    K = int(sys.argv[1]) if len(sys.argv) > 1 else 18
    sample = int(sys.argv[2]) if len(sys.argv) > 2 else 200

    prefixes = [l.strip() for l in open(f"frontier_k{K}_prefixes.txt") if l.strip()]
    step = max(1, len(prefixes) // sample)
    chosen = prefixes[::step][:sample]
    print(f"K={K}: analyzing {len(chosen)} frontier classes "
          f"(of {len(prefixes)})")

    rows = []
    for i, p in enumerate(chosen):
        n0 = smallest_member(p, K)
        if n0 is None:
            continue
        r = analyze_member(n0)
        r["prefix"] = p
        rows.append(r)
        if (i + 1) % 20 == 0:
            print(f"  {i+1}/{len(chosen)} done")

    # summarize delays
    tc = [r["t_contract"] for r in rows if r["t_contract"] is not None]
    td = [r["t_descent"] for r in rows if r["t_descent"] is not None]
    tones = [r["t_one"] for r in rows if r["t_one"] is not None]
    print(f"\nReached 1: {len(tones)}/{len(rows)}")
    if tc:
        print(f"Contractive prefix found: {len(tc)}/{len(rows)}")
        print(f"  t_contract: min={min(tc)} median={sorted(tc)[len(tc)//2]} max={max(tc)}")
    if td:
        print(f"Integer descent T^j(n)<n: {len(td)}/{len(rows)}")
        print(f"  t_descent:  min={min(td)} median={sorted(td)[len(td)//2]} max={max(td)}")
    print(f"  t_one:      min={min(tones)} median={sorted(tones)[len(tones)//2]} max={max(tones)}")

    with open(f"descent_delay_k{K}.json", "w") as f:
        json.dump(rows, f, indent=2)
    print(f"Saved {len(rows)} rows to descent_delay_k{K}.json")


if __name__ == "__main__":
    main()
