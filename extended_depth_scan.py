"""
Find approximate first depth j with M(j) > 2.8e19, via CF of log2(3).

M(j) ~ C(v_j*)/(2^j - 3^W),  spikes only at j with tiny delta_j = j - W*log2(3).
Tiny delta_j requires j/W ~ log2(3) extremely well -> convergents/semiconvergents.

For each candidate j (numerator of CF fraction), W = round(j/log2(3)).
M estimate in log space:  log C ~ (W-1)ln3 + ln(S), S ~ W/(2 ln2) (equidistribution),
log D ~ j ln2 + ln(1 - 2^{-delta}).
"""
import mpmath as mp

mp.mp.dps = 120
L32 = mp.log(3) / mp.log(2)          # log2(3)
ALPHA = 1 / L32                       # log_3 2
LN3 = mp.log(3)
LN2 = mp.log(2)
THRESH = mp.mpf('2.8e19')

# continued fraction of log2(3)
x = L32
cf = []
for _ in range(80):
    a = int(mp.floor(x))
    cf.append(a)
    if abs(x - a) < mp.mpf('1e-100'):
        break
    x = 1 / (x - a)
print("CF partial quotients:", cf)

# convergents p_n/q_n of log2(3): p_n/q_n ~ log2 3  =>  j=p_n, W=q_n
p_nm2, p_nm1 = mp.mpf(0), mp.mpf(1)
q_nm2, q_nm1 = mp.mpf(1), mp.mpf(0)
convs = []
for a in cf:
    p = a * p_nm1 + p_nm2
    q = a * q_nm1 + q_nm2
    convs.append((int(p), int(q)))
    p_nm2, p_nm1 = p_nm1, p
    q_nm2, q_nm1 = q_nm1, q

def logM_est(j):
    """log10 of estimated M(j); returns None if inadmissible."""
    W = int(mp.floor(j * ALPHA))
    if W < 1:
        return None, None
    # admissibility: 3^W < 2^j  <=>  W < j*alpha <=> delta>0
    delta = mp.mpf(j) - mp.mpf(W) * L32
    if delta <= 0:
        return None, delta
    # S ~ W * E[2^{-U}] = W/(2 ln 2)
    logS = mp.log(W) - mp.log(2 * LN2)
    logC = (W - 1) * LN3 + logS
    r = mp.e ** (W * LN3 - j * LN2)      # 3^W/2^j < 1
    logD = j * LN2 + mp.log(1 - r)
    return (logC - logD) / mp.log(10), delta

print("\nConvergents (j=p_n numerator, W=q_n):")
results = []
for j, q in convs:
    if j > 10**13:
        continue
    lm, delta = logM_est(j)
    if lm is None:
        continue
    M = mp.mpf(10) ** lm
    flag = " <<< CROSSES 2.8e19" if M > THRESH else ""
    results.append((j, q, M, delta))
    print(f"j={j:>12,}  W={q:>12,}  delta={mp.nstr(delta,4)}  M~10^{mp.nstr(lm,4)}{flag}")

# semiconvergents between consecutive convergents
print("\nSemiconvergent numerators (intermediate fractions):")
for n in range(1, len(convs)):
    a_next = cf[n] if n < len(cf) else 1
    p_prev, q_prev = convs[n-1]
    p_cur, q_cur = convs[n]
    # intermediate: (k*p_cur + p_prev)/(k*q_cur + q_prev), k=1..a_next-1
    for k in range(1, min(a_next, 200)):
        j = k * p_cur + p_prev
        if j > 10**13:
            break
        lm, delta = logM_est(j)
        if lm is None:
            continue
        M = mp.mpf(10) ** lm
        if M > THRESH / 100:   # only print near/above threshold
            print(f"j={j:>12,}  k={k}  delta={mp.nstr(delta,4)}  M~10^{mp.nstr(lm,4)}")

# find first crossing among all evaluated candidates
cross = [r for r in results if r[2] > THRESH]
if cross:
    print(f"\nFirst convergent crossing: j={cross[0][0]:,}  M~{mp.nstr(cross[0][2],4)}")
else:
    print("\nNo convergent crossing found below j=1e13")
