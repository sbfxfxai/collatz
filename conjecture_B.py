"""
Test Conjecture B: for every minimal contractive prefix v,
H(v) < m(v),  where m(v) = least positive integer with parity prefix v.

If true, then EVERY n with first-contract prefix v satisfies n >= m(v) > H(v),
so t_descent(n) = tau(n) for ALL n >= 2 — the arithmetic obstruction
vanishes identically.

Method: DFS over the prefix tree carrying, for each node at depth j,
  - w, C      : affine parameters of the prefix
  - r         : the unique residue mod 2^j of integers with this prefix
At each node we try both child bits. The child residue is
  r' = r + t*2^j,  t = b XOR base,
  base = ((3^w * r + C) mod 2^(j+1)) >> j   (parity of T^j on the class)
Non-contractive nodes are expanded; contractive children are leaves and
are tested: H = C' // (2^(j+1) - 3^w')  vs  m = r' (or 2^(j+1) if r'==0).

Usage: python conjecture_B.py [max_depth]
"""

import sys
import time


def main():
    MAXD = int(sys.argv[1]) if len(sys.argv) > 1 else 26

    # node: (w, C, r, depth, prefix_str)
    # root: empty prefix, residue 0 mod 1, w=C=0
    stack = [(0, 0, 0, 0, "")]
    n_contract = 0
    violations = []
    max_ratio = 0.0
    argmax = None
    t0 = time.time()

    while stack:
        w, C, r, j, p = stack.pop()
        if j >= MAXD:
            continue
        # parent affine params for computing child parity base
        # T^j(n) = (3^w n + C)/2^j ; bit_{j+1} = parity of that
        # base = ((3^w * r + C) mod 2^(j+1)) >> j
        base = ((pow(3, w) * r + C) % (1 << (j + 1))) >> j
        for b in (0, 1):
            t = b ^ base
            r2 = r + t * (1 << j)
            w2 = w + b
            C2 = (3 ** b) * C + b * (1 << j)
            d2 = j + 1
            p2 = p + str(b)
            if 3 ** w2 < 2 ** d2:
                # contractive leaf (minimal: parent non-contractive)
                D = 2 ** d2 - 3 ** w2
                H = C2 // D
                m = r2 if r2 > 0 else 2 ** d2
                n_contract += 1
                if H >= m:
                    violations.append((p2, H, m, d2, w2))
                ratio = H / m
                if ratio > max_ratio:
                    max_ratio = ratio
                    argmax = (p2, H, m, d2)
            else:
                stack.append((w2, C2, r2, d2, p2))

    print(f"Max depth {MAXD}: {n_contract} minimal contractive prefixes tested")
    print(f"Violations (H >= m): {len(violations)}")
    for v in violations[:20]:
        print("   ", v)
    print(f"Max H/m ratio: {max_ratio:.4f} at {argmax}")
    print(f"({time.time()-t0:.0f}s)")


if __name__ == "__main__":
    main()
