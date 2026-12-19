"""
Conjecture B tightness analysis: per-depth max of H(v)/m(v) over minimal
contractive prefixes v, excluding the trivial n=1 class.

Same DFS as conjecture_B.py but records, for each depth d:
  - count of contractive leaves
  - max H/m ratio and the argmax prefix
  - top-5 closest approaches to ratio 1

Usage: python conjecture_B_tight.py [max_depth]
"""

import sys
import time
from collections import defaultdict


def main():
    MAXD = int(sys.argv[1]) if len(sys.argv) > 1 else 30

    stack = [(0, 0, 0, 0, "")]
    per_depth = defaultdict(lambda: {"count": 0, "max_ratio": 0.0,
                                      "argmax": None, "top": []})
    violations = []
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
                rec = per_depth[d2]
                rec["count"] += 1
                if m >= 2:
                    ratio = H / m
                    rec["top"].append((ratio, p2, H, m))
                    rec["top"].sort(reverse=True)
                    del rec["top"][5:]
                    if ratio > rec["max_ratio"]:
                        rec["max_ratio"] = ratio
                        rec["argmax"] = (p2, H, m)
                    if H >= m:
                        violations.append((p2, H, m, d2))
            else:
                stack.append((w2, C2, r2, d2, p2))

    print(f"depth | leaves | max H/m (m>=2) | argmax prefix,H,m")
    for d in sorted(per_depth):
        rec = per_depth[d]
        am = rec["argmax"]
        print(f"{d:5d} | {rec['count']:8d} | {rec['max_ratio']:.4f} | "
              f"{am}")
    print(f"\nViolations (H >= m, m>=2): {len(violations)}")
    for v in violations[:20]:
        print("   ", v)
    print(f"\nGlobal closest approaches (top 10 across all depths):")
    alltop = []
    for d, rec in per_depth.items():
        alltop.extend(rec["top"])
    alltop.sort(reverse=True)
    for ratio, p, H, m in alltop[:10]:
        print(f"   ratio={ratio:.4f}  prefix={p}  H={H}  m={m}  d={len(p)}")
    print(f"({time.time()-t0:.0f}s)")


if __name__ == "__main__":
    main()
