"""
Generate Table 1 for the Corollary 2 proof:
All sub-intervals with bound > 1e12, up to the first failing interval.
Correct lemma used:
  - below-convergent left (delta_left < 0.5): d_basis = delta_left
  - above-convergent left (delta_left >= 0.5): d_basis = 1 - delta_left
"""
from mpmath import mp, log, floor as mpfloor
mp.dps = 60
import sys
sys.set_int_max_str_digits(10000)

log23 = log(2, 3)
LN2 = float(log(2))

def delta(j):
    return float(j * log23 - mpfloor(j * log23))

def ub_M(j, d):
    if d < 1e-30: return float('inf')
    return j / (2 * d * LN2)

barina = 2**71

x = log23
p = [1, int(mpfloor(x))]; q = [0, 1]; cf = [int(mpfloor(x))]
xr = x - mpfloor(x)
for _ in range(80):
    if xr < mp.mpf('1e-55'): break
    xr = 1/xr
    a = int(mpfloor(xr))
    cf.append(a); p.append(a*p[-1]+p[-2]); q.append(a*q[-1]+q[-2])
    xr = xr - mpfloor(xr)
    if q[-1] > 2e11: break

seen = set()
cutoff = None
rows = []

for i in range(2, len(q)):
    if i >= len(cf): break
    q_nm2 = q[i-2]; q_nm1 = q[i-1]; q_n = q[i]; a_n = cf[i]
    if q_nm1 > 1.1e11: break
    dividers = [q_nm1] + [k*q_nm1 + q_nm2 for k in range(1, a_n)] + [q_n]
    for idx in range(len(dividers)-1):
        left = dividers[idx]; right = dividers[idx+1]
        if (left, right) in seen: continue
        seen.add((left, right))
        d_l = delta(left)
        if d_l < 0.5:
            d_basis = d_l; kind = 'below'
        else:
            d_basis = 1.0 - d_l; kind = 'above'
        b = ub_M(right - 1, d_basis)
        ok = b < barina
        if not ok and cutoff is None:
            cutoff = left - 1
        rows.append((left, right, kind, d_basis, a_n, b, ok))

print("Table 1: Convergent/semiconvergent sub-intervals (bound > 1e12 shown)")
print("%-22s  %-22s  %-5s  %-14s  %-14s  %s" % (
    "left", "right", "kind", "delta_basis", "M_bound", "pass"))
print("-" * 97)
for left, right, kind, d_basis, a_n, b, ok in rows:
    if b > 1e12:
        print("%-22d  %-22d  %-5s  %-14.4e  %-14.4e  %s" % (
            left, right, kind, d_basis, b, "OK" if ok else "FAIL"))

print()
print("Provable cutoff: k <= %d" % (cutoff if cutoff else -1))
print()
# Sanity check
j = 10439860591
d = delta(j)
print("Sanity check: M(%d)" % j)
print("  delta(j) = %.6e" % d)
print("  ub_M(j, delta(j)) = %.4e  [point bound on M(j) itself]" % ub_M(j, d))
print("  Sub-interval bound on (j, 20249582285) = %.4e  [bound for interior j' in that interval]" % ub_M(20249582285-1, d))
print("  These are different quantities. M(j) ~ 10^20 is consistent with both.")
