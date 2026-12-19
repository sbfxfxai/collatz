"""
Find where M(j) = max_{v in P_j} H(v) crosses a threshold, by evaluating
only at continued-fraction convergents and semiconvergents of log2(3)
(the record-setting depths).

M(j) ~ C(v_j*) / (2^j - 3^W),  W = ceil((j-1)*log_3 2)
Evaluated in float64 (~1e-9 relative accuracy) -- ample for thresholds ~1e11.
"""
import math
import sys
import numpy as np
from decimal import Decimal, getcontext

getcontext().prec = 80
X = Decimal(3).ln() / Decimal(2).ln()   # log2(3) to 80 digits -- float64 CF breaks ~q=1e7

ALPHA = math.log(2) / math.log(3)
L32 = math.log(3) / math.log(2)
LN3 = math.log(3)
LN2 = math.log(2)


LN2_D = Decimal(2).ln()
LN3_D = Decimal(3).ln()


def cf_convergents(q_limit):
    """Continued fraction convergents/semiconvergents p/q of log2(3)
    (80-digit Decimal), while q < q_limit."""
    convs = []
    a = []
    y = X
    for _ in range(2000):
        ai = int(y)
        a.append(ai)
        frac = y - ai
        if frac == 0:
            break
        y = 1 / frac
    p_nm2, p_nm1 = 0, 1
    q_nm2, q_nm1 = 1, 0
    for i, ai in enumerate(a):
        for k in range(1, ai + 1):
            p = k * p_nm1 + p_nm2
            q = k * q_nm1 + q_nm2
            convs.append((p, q, i, k == ai))
            if q > q_limit:
                return convs
        p_nm2, p_nm1 = p_nm1, p
        q_nm2, q_nm1 = q_nm1, q
    return convs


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


def is_upper(p, q):
    # p/q > log2(3)  <=>  p*ln2 > q*ln3  (exact Decimal comparison)
    return Decimal(p) * LN2_D > Decimal(q) * LN3_D


def main():
    thresh = float(sys.argv[1]) if len(sys.argv) > 1 else 1e11
    j_cap = int(sys.argv[2]) if len(sys.argv) > 2 else 5_000_000

    convs = cf_convergents(j_cap * 2)
    print(f"{len(convs)} convergents/semiconvergents generated")

    results = []
    for p, q, idx, is_conv in convs:
        if p > j_cap:
            break
        r = M_float(p)
        if r is None:
            continue
        m, W = r
        results.append((p, q, m, is_upper(p, q), is_conv))
        tag = "UPPER" if is_upper(p, q) else "lower"
        ctag = "conv" if is_conv else "semi"
        print(f"j={p:>9,} w={q:>9,} {tag:>5} {ctag:>4}  M~{m:.6e}", flush=True)
        if m > thresh:
            print(f"\n*** FIRST convergent-region M(j) > {thresh:.3e}: j={p}, M~{m:.6e} ***")
            break

    # also report running max over evaluated points
    if results:
        best = max(results, key=lambda r: r[2])
        print(f"\nmax evaluated: j={best[0]:,} M~{best[2]:.6e}")


if __name__ == "__main__":
    main()
