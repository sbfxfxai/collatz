"""
min-m(v) analysis: the "delay record" curve for Conjecture B.

For each depth d, over all minimal contractive prefixes v (m(v) >= 2):
  - min_m[d]  = smallest m(v)          (= smallest n>=2 with tau(n)=d)
  - argmin    = prefix attaining it, with its H
  - max_ratio = max H(v)/m(v)

Also computes, for the extremal mechanical word v_d* (reverse of the
slope-log_3(2) mechanical word — matches the depth-8 witness 11011010):
m(v_d*) and H(v_d*) for d up to MAXD2, to compare H-spike vs m growth.

Usage: python conjecture_B_minm.py [dfs_depth] [mech_depth]
"""

import math
import sys
import time
from collections import defaultdict

ALPHA = math.log(2) / math.log(3)


def analyze_prefix(p):
    """Given a parity prefix string, return (w, C, m, contractive, H).
    m = least positive residue mod 2^d carrying prefix p (via same
    residue propagation as the DFS)."""
    w = C = r = 0
    j = 0
    for ch in p:
        b = int(ch)
        base = ((pow(3, w) * r + C) % (1 << (j + 1))) >> j if j > 0 else 0
        # for j=0 (first bit): parity of n itself = bit; residue mod 2:
        # n mod 2 = b  ->  t = b (r=0)
        if j == 0:
            t = b
        else:
            t = b ^ base
        r = r + t * (1 << j)
        w += b
        C = (3 ** b) * C + b * (1 << j)
        j += 1
    d = j
    m = r if r > 0 else 2 ** d
    if 3 ** w < 2 ** d:
        D = 2 ** d - 3 ** w
        return w, C, m, True, C // D
    return w, C, m, False, None


def mech_word(d):
    """Extremal prefix candidate: reverse of slope-alpha mechanical word."""
    bits = []
    for i in range(d):
        bits.append(str(int(math.floor((i + 1) * ALPHA)) -
                        int(math.floor(i * ALPHA))))
    return "".join(reversed(bits))


def main():
    MAXD = int(sys.argv[1]) if len(sys.argv) > 1 else 26
    MAXD2 = int(sys.argv[2]) if len(sys.argv) > 2 else 120

    # ---------- Part 1: DFS for min m(v) per depth ----------
    stack = [(0, 0, 0, 0, "")]
    minrec = {}   # d -> (m, H, prefix)
    maxratio = {} # d -> (ratio, prefix, H, m)
    t0 = time.time()
    while stack:
        w, C, r, j, p = stack.pop()
        if j >= MAXD:
            continue
        base = ((pow(3, w) * r + C) % (1 << (j + 1))) >> j
        for b in (0, 1):
            t = b ^ base
            r2 = r + t * (1 << j)
            w2 = w + b
            C2 = (3 ** b) * C + b * (1 << j)
            d2 = j + 1
            p2 = p + str(b)
            if 3 ** w2 < 2 ** d2:
                D = 2 ** d2 - 3 ** w2
                H = C2 // D
                m = r2 if r2 > 0 else 2 ** d2
                if m >= 2:
                    if d2 not in minrec or m < minrec[d2][0]:
                        minrec[d2] = (m, H, p2)
                    ratio = H / m
                    if d2 not in maxratio or ratio > maxratio[d2][0]:
                        maxratio[d2] = (ratio, p2, H, m)
            else:
                stack.append((w2, C2, r2, d2, p2))

    print("=== min m(v) per depth (DFS to", MAXD, ") ===")
    print("  d  |   min_m  |  H(at min) |  max H/m |  log(min_m)/d")
    for d in sorted(minrec):
        m, H, p = minrec[d]
        mr = maxratio[d]
        print(f"{d:4d} | {m:8d} | {H:9d} | {mr[0]:.4f} | "
              f"{math.log(m)/d:.4f}   [{p}]")

    # ---------- Part 2: extremal mechanical words ----------
    print("\n=== extremal mechanical word v_d* (mech depth", MAXD2, ") ===")
    print("  d  |   m(v*)   |   H(v*)   |  contractive? | log m / d")
    for d in range(2, MAXD2 + 1):
        p = mech_word(d)
        w, C, m, ok, H = analyze_prefix(p)
        if d <= 40 or d % 10 == 0:
            print(f"{d:4d} | {m:10d} | {str(H):>9} | {str(ok):>5} | "
                  f"{math.log(m)/d:.4f}")

    print(f"({time.time()-t0:.0f}s)")


if __name__ == "__main__":
    main()
