"""
Exceptional Frontier Analysis (Phase 2 research).

The depth-K first-prefix certificate tree covers all residue classes whose
parity prefix contains a contractive prefix (3^w < 2^d) at depth <= K.
The remaining classes form the "exceptional frontier": parity strings of
length K that never contracted.

This script enumerates the frontier, studies its structure, and tests the
key Phase-2 hypothesis:

    Do integers in exceptional classes with n <= H_K actually descend
    under the accelerated Collatz map T, possibly via a LATER contractive
    prefix (second-family certificates)?

Usage: python frontier_analysis.py [K]
"""

import json
import sys
from collections import Counter


def accelerated_T(n):
    """One step of the accelerated Collatz map."""
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def parity_prefix_of(n, length):
    """First `length` parity bits of n under T (0=even, 1=odd)."""
    bits = []
    x = n
    for _ in range(length):
        if x % 2 == 0:
            bits.append('0')
            x //= 2
        else:
            bits.append('1')
            x = (3 * x + 1) // 2
    return ''.join(bits)


def enumerate_frontier(K):
    """All length-K parity strings with no contractive proper prefix.

    Mirrors the verifier's tree walk: a node contracts when
    3^w < 2^d; contracted nodes become certificate leaves and are not
    expanded. Frontier = strings surviving to depth K.
    """
    frontier = []
    stack = [("", 0, 0)]
    while stack:
        pref, w, d = stack.pop()
        for bit in (0, 1):
            w2, d2 = w + bit, d + 1
            p2 = pref + str(bit)
            if 3 ** w2 < 2 ** d2:
                continue  # contractive -> covered by a certificate
            if d2 == K:
                frontier.append(p2)
            else:
                stack.append((p2, w2, d2))
    return frontier


def frontier_stats(frontier):
    weights = Counter(p.count('1') for p in frontier)
    depths = len(frontier[0]) if frontier else 0
    return {
        "count": len(frontier),
        "depth": depths,
        "weight_min": min(weights),
        "weight_max": max(weights),
        "weight_hist": dict(sorted(weights.items())),
    }


def test_descent(n, max_iter=100000):
    """Return (reached_1, steps) for n under accelerated T."""
    x = n
    for i in range(max_iter):
        if x == 1:
            return True, i
        x = accelerated_T(x)
    return False, max_iter


def main():
    K = int(sys.argv[1]) if len(sys.argv) > 1 else 18
    print(f"Enumerating exceptional frontier at depth K={K}...")
    frontier = enumerate_frontier(K)
    stats = frontier_stats(frontier)
    print(f"Frontier size: {stats['count']} classes")
    print(f"Weight range: {stats['weight_min']}..{stats['weight_max']} (of {K} bits)")
    print(f"Weight histogram: {stats['weight_hist']}")

    # Sample structure: most common prefixes / patterns
    head = Counter(p[:8] for p in frontier)
    print("\nMost common length-8 heads:")
    for h, c in head.most_common(10):
        print(f"  {h}: {c}")

    # KEY TEST: pick representative frontier classes, take their smallest
    # positive integers, and check whether trajectories actually descend
    # (reaching 1) — and record at which iteration parity contraction
    # (if ever) occurs along the way.
    print("\nDescent spot-checks on smallest members of sample classes...")
    sample = frontier[:: max(1, len(frontier) // 20)][:20]
    results = []
    for p in sample:
        # smallest positive n with parity prefix p: solve via CRT-ish
        # brute force over residue mod 2^K is fine for K<=20 samples
        mod = 2 ** K
        n0 = None
        for cand in range(1, mod + 1):
            if parity_prefix_of(cand, K) == p:
                n0 = cand
                break
        if n0 is None:
            continue
        ok, steps = test_descent(n0)
        results.append((p, n0, ok, steps))
        print(f"  class {p}: n0={n0}, reaches 1={ok}, steps={steps}")

    out = {
        "K": K,
        "frontier_size": stats["count"],
        "weight_histogram": stats["weight_hist"],
        "sample_descent": [
            {"prefix": p, "n0": n, "reaches_1": ok, "steps": s}
            for p, n, ok, s in results
        ],
    }
    fname = f"frontier_k{K}.json"
    with open(fname, "w") as f:
        json.dump(out, f, indent=2)
    print(f"\nSaved summary to {fname}")
    # Also dump full frontier for reuse
    with open(f"frontier_k{K}_prefixes.txt", "w") as f:
        f.write("\n".join(sorted(frontier)))
    print(f"Saved {len(frontier)} prefixes to frontier_k{K}_prefixes.txt")


if __name__ == "__main__":
    main()
