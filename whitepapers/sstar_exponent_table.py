"""Exponent of S*(2^k): first depth d*(2^k) from the exact lattice enumeration, S* = floor(d*/mu) - 1... reported as
s = floor(d*/mu) (the first s with Phi(s) > N0), exponent = log2(s)/k.  ASCII only.
Also: Rhin exponent bookkeeping  |d - k mu| > H^-7.616  ->  S* >~ N^(1/(7.616+1)) = N^0.116 vs N^(1/7.616) = N^0.131."""
import sys
sys.path.insert(0, r'c:\research\collatz-research')
from mpmath import mp, mpf, log, floor
import lattice_bounds as L
mp.dps = 150
mu = log(3) / log(2)
cs = 3 * mu ** 2 * L.LN2 / 2
cf, conv = L.convergents(130)

def first_depth(N0):
    for k in range(1, len(conv) - 1):
        qk = conv[k][0]; qk1 = conv[k + 1][0]
        if qk1 == qk:
            continue
        h = L.scan_interval(conv[k], conv[k - 1], qk1, N0, cs)
        if h:
            return min(x[1] for x in h)
    return None

ks = list(range(56, 129, 8)) + [71, 128]
ks = sorted(set(ks))
print("  k    d*(2^k)                    log2(s)/k   (s = floor(d*/mu))")
vals = []
for k in ks:
    d = first_depth(mpf(2) ** k)
    s = int(floor(d / mu))
    e = float(log(mpf(s), 2)) / k
    vals.append(e)
    print("%4d  %-26d %.4f" % (k, d, e), flush=True)
print("min %.4f  max %.4f  mean %.4f" % (min(vals), max(vals), sum(vals) / len(vals)))
print("Rhin 7.616: N^(1/8.616) = N^%.4f ; variant N^(1/7.616) = N^%.4f" % (1 / 8.616, 1 / 7.616))
