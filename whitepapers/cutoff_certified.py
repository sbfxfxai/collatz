"""Interval-certified computation of the cycle cutoff d*(N0) of Paper 4 (Prop. cutoff, Lem. enum).

d*(N0) = min{ d >= 1 : 0 < delta_d < alpha,  B(d) = d/(2 c0 delta_d) >= N0 },   alpha = log_3 2, c0 = 3 mu^2 ln2 / 2.

All real quantities are mpmath.iv intervals (outward rounding, 160 digits).  Convergents are computed with exact integers
once every partial quotient is certified (floor of the enclosing interval is unambiguous) and unimodularity
|q_{k-1}p_k - q_k p_{k-1}| = 1 is checked in exact integers.  Every decision (reject / accept a lattice point) is taken only
when the enclosure is unambiguous; any ambiguity aborts the run.  For non-integer exponents e the threshold N0 = 2^e is an
interval [lo, hi]: points are rejected using lo (so the search is a superset) and the minimal survivor must be accepted using hi.
Because d*(N0) is non-decreasing in N0, equal values at the two ends of a row certify the whole row.
ASCII only.
"""
import sys
from mpmath import iv, mp, mpf
iv.dps = 160
mp.dps = 160

LN2 = iv.log(iv.mpf(2)); LN3 = iv.log(iv.mpf(3))
ALPHA = LN2 / LN3; MU = LN3 / LN2
C0 = 3 * MU * MU * LN2 / 2

def fl(x):
    a, b = int(mp.floor(x.a)), int(mp.floor(x.b))
    assert a == b, "ambiguous floor"
    return a

def convergents(n):
    x = ALPHA
    q2, q1, p2, p1 = 1, 0, 0, 1
    out = []
    for _ in range(n):
        t = fl(x)
        q2, q1 = q1, t * q1 + q2
        p2, p1 = p1, t * p1 + p2
        out.append((q1, p1))
        x = 1 / (x - t)
    return out

CONV = convergents(45)
for k in range(1, len(CONV)):
    (qm, pm), (qk, pk) = CONV[k - 1], CONV[k]
    assert abs(qm * pk - qk * pm) == 1

def err(q, p):
    return q * ALPHA - p

def scan_interval(k, lim_lo):
    qk, pk = CONV[k]; qm, pm = CONV[k - 1]; N = CONV[k + 1][0]
    ek, em = err(qk, pk), err(qm, pm)
    T = iv.mpf(N) / (2 * lim_lo * C0)
    if T.b > ALPHA.b:
        T = ALPHA
    bmax = int(mp.ceil((N * abs(ek) + T * qk).b)) + 2
    cand = []
    for b in range(-bmax, bmax + 1):
        lo = (0 - b * em) / ek
        hi = (T - b * em) / ek
        cmin = int(mp.floor(min(lo.a, hi.a))) - 2
        cmax = int(mp.floor(max(lo.b, hi.b))) + 2
        for c in range(cmin, cmax + 1):
            j = b * qm + c * qk
            if j < qk or j >= N:
                continue
            xi = b * em + c * ek
            if j == 1:
                continue                      # delta_1 = alpha exactly: not admissible (needs delta < alpha); only d=1 has delta_d = alpha
            if xi.b <= 0 or xi.a >= ALPHA.b:
                continue                      # certainly not in (0, alpha)
            assert xi.a > 0 and xi.b < ALPHA.a, "ambiguous admissibility"
            bound = iv.mpf(j) / (2 * xi * C0)
            if bound.b < lim_lo.a:
                continue                      # certainly below threshold
            cand.append((j, xi, bound))
    return cand

def first_depth(lim_lo, lim_hi, qcap=10 ** 14):
    for k in range(1, len(CONV) - 1):
        if CONV[k][0] >= qcap:
            raise RuntimeError("search cap reached")
        if CONV[k + 1][0] == CONV[k][0]:
            continue
        cand = scan_interval(k, lim_lo)
        if cand:
            j, xi, bound = min(cand, key=lambda t: t[0])
            assert bound.a >= lim_hi.b, "minimal survivor not certified (ambiguous)"
            return j, xi, bound, k

def pow2(e):
    if e == int(e):
        return iv.mpf(2) ** int(e)
    return iv.exp(iv.mpf(str(e)) * LN2)

def cutoff(e):
    lim = pow2(e)
    return first_depth(lim, lim)

def selftest():
    """Compare scan_interval (interval code) with brute force on every d in every interval with q_k <= 20000."""
    tot = 0
    for k in range(1, len(CONV) - 1):
        if CONV[k][0] > 20000:
            break
        if CONV[k + 1][0] == CONV[k][0]:
            continue
        for e in (3, 5, 8, 12, 16):
            lim = pow2(e)
            cand = set(c[0] for c in scan_interval(k, lim))
            true = set()
            for d in range(CONV[k][0], CONV[k + 1][0]):
                if d == 1:
                    continue
                x = d * ALPHA
                dl = x - fl(x)
                if dl.b < ALPHA.a and dl.a > 0 and (iv.mpf(d) / (2 * dl * C0)).a >= lim.b:
                    true.add(d)
            assert true <= cand, ("missed", k, e, sorted(true - cand)[:5])
            assert not cand - true or all((iv.mpf(d) / (2 * (d * ALPHA - fl(d * ALPHA)) * C0)).b >= lim.a for d in cand - true)
            tot += 1
    print("selftest: %d interval-threshold pairs, no true point missed" % tot)

def main():
    rows = [
        ("2^68", 68, "2^71.5", 71.5),
        ("2^71.9", 71.9, "2^75", 75),
        ("2^75.5", 75.5, "2^78", 78),
        ("2^80", 80, "2^80", 80),
    ]
    print("Row | d*(lo end) | d*(hi end) | odd steps floor(d* alpha) | B(d*)/N0(hi end) | equal ends")
    allok = True
    for l1, e1, l2, e2 in rows:
        d1, xi1, b1, k1 = cutoff(e1)
        d2, xi2, b2, k2 = cutoff(e2)
        m = fl(d2 * ALPHA)
        ok = (d1 == d2)
        allok &= ok
        ratio = b2 / pow2(e2)
        print("%s..%s | %d | %d | %d | [%s, %s] | %s" % (l1, l2, d1, d2, m, mp.nstr(ratio.a, 8), mp.nstr(ratio.b, 8), ok), flush=True)
        print("     delta_{d*} in [%s, %s], alpha=%s, convergent index k=%d, q_k=%d, q_{k+1}=%d" %
              (mp.nstr(xi2.a, 10), mp.nstr(xi2.b, 10), mp.nstr(ALPHA.a, 10), k2, CONV[k2][0], CONV[k2 + 1][0]), flush=True)
    print("ALL ROWS CERTIFIED (ends agree):", allok)
    d = 114208327604
    print("k + m lower bound (row 1): %d + %d = %d" % (d, fl(d * ALPHA), d + fl(d * ALPHA)))

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == '--selftest':
        selftest()
    else:
        main()
