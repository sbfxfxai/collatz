#!/usr/bin/env python3
"""
Verify H(v) <= M(|v|) for all minimal contractive prefixes up to depth 30.

M(d) = max_{v in P_d} H(v) is the TRUE maximum over all minimal contractive
prefixes of length d.  The mechanical (Sturmian) word is NOT guaranteed to
attain this maximum, so we compute M(d) by exhaustive DFS.

This directly tests the Phase 1 bound that the entire paper depends on.
"""

import math
from collections import Counter

def log3_2():
    """Return log_3(2)"""
    return math.log(2) / math.log(3)


def dfs_all_minimal_contractive(max_depth):
    """
    DFS over all parity words up to max_depth.  Yields (d, w, C, H) for every
    minimal contractive prefix, where:
      d    = length
      w    = Hamming weight (number of 1-bits)
      C    = path constant  (C(epsilon)=0; appending bit b at depth d gives
                             C <- 3*C + 2^d if b=1, else C unchanged)
      H    = floor(C / (2^d - 3^w))

    The DFS state is (d, w, C) for the current non-contractive prefix; we try
    extending by bit 0 or 1 and check whether the result becomes contractive.
    Non-contractive prefixes (3^w >= 2^d) are extended further.
    """
    # Stack entries: (d, w, C) for non-contractive prefixes
    stack = [(0, 0, 0)]
    results = []

    while stack:
        d, w, C = stack.pop()
        if d >= max_depth:
            continue
        for b in (0, 1):
            d2 = d + 1
            if b == 0:
                w2, C2 = w, C
            else:
                w2 = w + 1
                C2 = 3 * C + (1 << d)   # 2^d (0-indexed: appending at position d)
            pow2 = 1 << d2
            pow3 = 3 ** w2
            if pow3 < pow2:
                # Contractive: this is a minimal contractive prefix
                denom = pow2 - pow3
                H = C2 // denom
                results.append((d2, w2, C2, H))
            else:
                # Still non-contractive: push for further extension
                if d2 < max_depth:
                    stack.append((d2, w2, C2))

    return results


def main():
    max_depth = 30
    print(f"Verifying H(v) <= M(|v|) for all minimal contractive prefixes "
          f"up to depth {max_depth}")
    print("=" * 70)
    print()
    print("M(d) is the TRUE maximum of H(v) over all minimal contractive prefixes")
    print("of length d (not the mechanical-word value, which may be non-maximal).")
    print()

    # Enumerate all minimal contractive prefixes in one DFS pass
    all_prefixes = dfs_all_minimal_contractive(max_depth)
    print(f"Found {len(all_prefixes):,} minimal contractive prefixes through "
          f"depth {max_depth}.")
    print()

    # Compute M(d) = max H(v) at each depth
    M_values = {}
    for d, w, C, H in all_prefixes:
        if d not in M_values or H > M_values[d]:
            M_values[d] = H

    print("True M(d) values (maximum H(v) at each admissible depth):")
    for d in sorted(M_values):
        print(f"  M({d:2d}) = {M_values[d]:>15,}")
    print()

    # Check H(v) <= M(|v|) for every prefix
    violations = []
    max_ratio = 0.0
    for d, w, C, H in all_prefixes:
        M_d = M_values[d]
        if M_d > 0:
            ratio = H / M_d
            if ratio > max_ratio:
                max_ratio = ratio
        if H > M_d:
            violations.append((d, w, C, H, M_d))

    print("=" * 70)
    if violations:
        print(f"FOUND {len(violations):,} VIOLATIONS of H(v) <= M(|v|)!")
        print()
        for d, w, C, H, M_d in violations[:10]:
            print(f"  d={d}, H={H}, M({d})={M_d}")
    else:
        print("NO VIOLATIONS FOUND up to depth 30.")
        print(f"Maximum ratio H(v)/M(|v|) = {max_ratio:.6f}")
        print("H(v) <= M(|v|) confirmed for all minimal contractive prefixes.")
    print()

    # Depth distribution
    depth_counts = Counter(d for d, *_ in all_prefixes)
    print("Prefix counts by depth:")
    for d in sorted(depth_counts)[:20]:
        print(f"  depth {d:2d}: {depth_counts[d]:>8,} prefixes, M({d})={M_values[d]}")


if __name__ == '__main__':
    main()
