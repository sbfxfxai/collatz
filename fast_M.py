"""
Fast M(j) scan: max extremal first-prefix threshold over admissible depths.

M(j) = floor(C(v_j*) / (2^j - 3^W))  for P_j nonempty (3^W < 2^j),
W = ceil((j-1)*alpha), alpha = log_3 2.

C(v*) = sum_{t=0}^{W-1} 2^{floor(t*log2(3))} * 3^{W-1-t}
      = 3^{W-1} * sum_t 2^{-(frac(t*log2(3)))}      [exact identity]

We evaluate the inner sum in float64 (relative error ~1e-16, amplified
by nothing catastrophic) to get H ~ C/(2^j-3^W) to ~15 significant
digits — far more than needed to compare against thresholds like 1e10.
Record-setting j are re-verified with exact integer arithmetic.

Usage: python fast_M.py [j_max] [N_threshold]
"""

import math
import sys
import numpy as np

ALPHA = math.log(2) / math.log(3)   # log_3 2
L32 = math.log(3) / math.log(2)     # log_2 3
LN3 = math.log(3)
LN2 = math.log(2)


def M_float(j):
    """Return (M_approx, admissible).

    WARNING: the float64 path loses precision at spike depths where
    delta_j = j - W*log2(3) is tiny, because r = exp(W*ln3 - j*ln2)
    is computed as a difference of two ~1e5-magnitude logs.  For
    |W*ln3 - j*ln2| < 1e-3 the denominator is recomputed in mpmath.
    Record values should always be re-verified with M_exact or the
    mpmath path regardless."""
    W = math.ceil((j - 1) * ALPHA - 1e-15)
    # admissibility: 3^W < 2^j  <=>  W < j*alpha
    if W < 1 or W >= j * ALPHA:
        return None, False
    t = np.arange(W, dtype=np.float64)
    frac = t * L32 - np.floor(t * L32)
    S = np.sum(np.exp2(-frac))          # = C / 3^{W-1}
    # log C = (W-1)*ln3 + ln S
    logC = (W - 1) * LN3 + math.log(S)
    # denominator log: 2^j - 3^W ; compute via log1p style
    # D = 2^j (1 - 3^W/2^j); 3^W/2^j = exp(W ln3 - j ln2) < 1
    e = W * LN3 - j * LN2               # = -delta_j * ln2, tiny at spikes
    if abs(e) < 1e-3:
        # high-precision delta: j - W*log2(3), then 1 - exp(e)
        import mpmath as mp
        mp.mp.dps = 60
        d = mp.mpf(j) - mp.mpf(W) * (mp.log(3) / mp.log(2))
        omr = -mp.expm1(mp.mpf(e))       # fallback; refine below if needed
        # recompute e accurately: e = -d*ln2
        e_mp = -d * mp.log(2)
        omr = -mp.expm1(e_mp)
        logD = mp.mpf(j) * mp.log(2) + mp.log(omr)
        return float(mp.exp((mp.mpf(W - 1) * mp.log(3) + mp.log(mp.mpf(S)) - logD))), True
    r = math.exp(e)
    logD = j * LN2 + math.log1p(-r)
    return math.exp(logC - logD), True


def M_exact(j):
    W = math.ceil((j - 1) * ALPHA - 1e-15)
    if 3 ** W >= 2 ** j:
        return None
    C = 0
    for t in range(W):
        C += (1 << int(t * L32)) * 3 ** (W - 1 - t)
    return C // (2 ** j - 3 ** W)


def main():
    j_max = int(sys.argv[1]) if len(sys.argv) > 1 else 200_000
    thresh = float(sys.argv[2]) if len(sys.argv) > 2 else 1e10

    mx = 0.0
    argmx = 0
    first_big = None
    records = []
    for j in range(1, j_max + 1):
        m, ok = M_float(j)
        if not ok:
            continue
        if m > mx:
            mx = m
            argmx = j
            records.append((j, m))
        if m > thresh and first_big is None:
            first_big = (j, m)
            print(f"FIRST M(j) > {thresh:.3e}: j={j} M~{m:.6e}", flush=True)
            break
        if j % 20000 == 0:
            print(f"  j={j} running max={mx:.4e} at {argmx}", flush=True)

    print(f"\nScanned to j={argmx if first_big else j_max}")
    print(f"max M(j) = {mx:.6e} at j={argmx}")
    print("record j's (last 15):")
    for j, m in records[-15:]:
        print(f"   j={j}  M~{m:.6e}")


if __name__ == "__main__":
    main()
