"""Brute-force check of the Enumeration Lemma (Paper 4, Sec. 4): lattice_bounds.scan_interval returns exactly
the set {d in [q_k, q_{k+1}) : 0 < delta_d < alpha, d/(3 mu^2 ln2 delta_d) >= N0}, for several N0 and all intervals with q_k small.
delta_d is computed independently with exact integer arithmetic: delta_d = {d log_3 2} via d*log 2/log 3 at 90 digits.
Also checks D = q_{k-1} e_k - q_k e_{k-1} = +-1 on every convergent used. ASCII only."""
import sys
sys.path.insert(0, r'c:\research\collatz-research')
from mpmath import mp, mpf, log, floor, nint
import lattice_bounds as L
mp.dps = 90
mu = log(3) / log(2)
alpha = 1 / mu
cs = 3 * mu ** 2 * L.LN2 / 2
cf, conv = L.convergents(40)
bad = 0
total = 0
for k in range(1, len(conv) - 1):
    qk, pk = conv[k]; qm, pm = conv[k - 1]; q1 = conv[k + 1][0]
    if qk > 20000:
        break
    # unimodularity
    assert abs(qm * pk - qk * pm) == 1
    if q1 == qk:
        continue
    for e in (3, 5, 8, 12, 16):
        N0 = mpf(2) ** e
        got = sorted(h[1] for h in L.scan_interval(conv[k], conv[k - 1], q1, N0, cs))
        want = []
        for d in range(qk, q1):
            x = d * alpha
            dl = x - floor(x)
            if 0 < dl < alpha and d / (2 * dl * cs) >= N0:
                want.append(d)
        total += 1
        if got != want:
            bad += 1
            print("MISMATCH k=%d N0=2^%d got %d want %d" % (k, e, len(got), len(want)))
print("intervals x N0 tested: %d, mismatches: %d" % (total, bad))
