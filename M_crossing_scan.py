"""
Rigorous screen for the first j with M(j) > threshold, over a large range.

M(j) = C(v_j*) / (2^j - 3^W),  W = floor(j*alpha)  (alpha = log_3 2)

Bound: C(v*) = 3^{W-1} * S,  S = sum_t 2^{-frac(t log2 3)} < W
=>  M(j) < W * 3^{W-1} / (2^j * (1 - 2^{-delta_j}))
       =  W * 2^{-delta_j} / (3 * (1 - 2^{-delta_j}))
where delta_j = j - W*log2(3) > 0.

For delta_j not tiny this bound is << threshold, so only j with small
delta_j can cross. We compute delta_j for ALL j in [lo, hi) in float64
(error ~ j*1e-16 ~ 3e-9 at j=2e7, far below the 1e-4 screen cutoff),
apply the rigorous upper bound per candidate, and M_float-evaluate only
those whose bound exceeds threshold/2.
"""
import math
import sys
import numpy as np

ALPHA = math.log(2) / math.log(3)
L32 = math.log(3) / math.log(2)
LN3 = math.log(3)
LN2 = math.log(2)


def M_float(j):
    W = math.ceil((j - 1) * ALPHA - 1e-15)
    if W < 1 or W >= j * ALPHA:
        return None
    t = np.arange(W, dtype=np.float64)
    frac = t * L32 - np.floor(t * L32)
    S = float(np.sum(np.exp2(-frac)))
    logC = (W - 1) * LN3 + math.log(S)
    r = math.exp(W * LN3 - j * LN2)
    logD = j * LN2 + math.log1p(-r)
    return math.exp(logC - logD), W


def M_bound(j, delta):
    """Rigorous-ish upper bound on M(j) given delta_j (float)."""
    W = math.floor(j * ALPHA)
    # 1 - 2^{-delta} >= delta*ln2*(1 - delta*ln2/2); use conservative 0.69*delta
    return W * (2.0 ** (-delta)) / (3.0 * 0.69 * delta)


def main():
    thresh = float(sys.argv[1]) if len(sys.argv) > 1 else 1e12
    lo = int(sys.argv[2])
    hi = int(sys.argv[3])

    js = np.arange(lo, hi, dtype=np.float64)
    W = np.floor(js * ALPHA)
    delta = js - W * L32
    # admissibility: need W < j*alpha  <=>  delta > 0 (always true here)
    # screen: keep delta < 1e-3 (generous; bound kills the rest anyway)
    idx = np.nonzero(delta < 1e-3)[0]
    print(f"range [{lo},{hi}): {len(idx)} candidates with delta<1e-3", flush=True)

    flagged = []
    for i in idx:
        j = int(js[i])
        d = float(delta[i])
        b = M_bound(j, d)
        if b > thresh / 4:   # safety factor 4 under the analytic bound
            flagged.append((j, d, b))
    print(f"{len(flagged)} candidates pass the analytic bound (> thresh/4)", flush=True)

    first = None
    for j, d, b in flagged:
        r = M_float(j)
        if r is None:
            continue
        m, W = r
        status = ">THRESH" if m > thresh else "     "
        print(f"j={j:>12,} delta={d:.3e} bound={b:.3e} M~{m:.6e} {status}", flush=True)
        if m > thresh and first is None:
            first = (j, m)
            print(f"*** FIRST M(j) > {thresh:.3e}: j={j} M~{m:.6e} ***", flush=True)
            break
    if first is None:
        print("no crossing found in range", flush=True)


if __name__ == "__main__":
    main()
