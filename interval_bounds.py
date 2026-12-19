"""
Rigorous interval bounds for M(j) across convergent intervals with semiconvergent splitting.

The bound: M(j) < j / (2 * delta_j * ln2)  where delta_j = {j * log_3(2)}.

For j in the interval (j_{n-1}, j_n) between consecutive convergent denominators,
the best-approximation property gives delta_j >= delta_{j_{n-1}} (previous convergent's delta).
However, this coarse bound is wasteful for long intervals because it uses j at the right endpoint
while delta stays at the left one.

Tighter approach: split the interval at semiconvergents (intermediate fractions j = j_{n-1} + k*j_{n-2}).
On each sub-interval, the best-approximation property holds with the correct delta for that sub-interval,
and the j value is the sub-interval's right endpoint (much smaller than the full interval's endpoint).

We evaluate both the coarse bound and the tightened semiconvergent-split bound for each interval.
"""
import sys, math
sys.set_int_max_str_digits(10000)

from mpmath import mp, log, floor as mpfloor, frac
mp.dps = 60

log23_mp = log(2, 3)   # log_3(2) ~ 0.6309
log32_mp = log(3, 2)   # log_2(3) ~ 1.5849
LN2 = float(log(2))

def delta_frac(j):
    """Fractional part of j * log_3(2)."""
    return float(j * log23_mp - mpfloor(j * log23_mp))

def delta_bits(j, W):
    """Bit-gap: |W * log_2(3) - j|. Equivalent to delta_frac(j) * log_2(3)."""
    return float(W * log32_mp - j)   # positive when j is admissible (W/j < log_3(2))

def ub_M(j, delta):
    """Upper bound: M(j) < j / (2 * delta * ln2)."""
    if delta < 1e-30: return float('inf')
    return j / (2 * delta * LN2)

def gen_convergents_with_coeffs(n):
    """Generate convergents (p_n, q_n) and also return the CF coefficients a_n."""
    x = log23_mp
    p0, p1 = 1, int(mpfloor(x))
    q0, q1 = 0, 1
    convs = [(p1, q1)]
    coeffs = [int(mpfloor(x))]
    xr = x - mpfloor(x)
    for _ in range(n-1):
        if xr < mp.mpf('1e-55'): break
        xr = 1/xr
        a = int(mpfloor(xr))
        coeffs.append(a)
        p0, p1 = p1, a*p1 + p0
        q0, q1 = q1, a*q1 + q0
        convs.append((int(p1), int(q1)))
        xr = xr - mpfloor(xr)
    return convs, coeffs

def gen_semiconvergents(q_nm2, q_nm1, a_n):
    """Generate semiconvergents between q_{n-1} and q_n.
    Semiconvergents are: q = k*q_{n-1} + q_{n-2} for k = 1, 2, ..., a_n - 1.
    Returns sorted list of dividers including q_{n-1} (k=0) and the semiconvergents.
    Does NOT include q_n itself (that's the convergent).
    """
    sc = [q_nm1]  # q_{n-1} itself (k=0)
    for k in range(1, a_n):
        sc.append(k * q_nm1 + q_nm2)
    return sc

convs, coeffs = gen_convergents_with_coeffs(80)

# ── 1. Resolve the delta discrepancy at j* = 114,208,327,604 ─────────────────
print("=== Delta at j* = 114,208,327,604 ===")
j_star = 114208327604
W_star = 72057431991
d_frac = delta_frac(j_star)
d_bits = delta_bits(j_star, W_star)
print(f"  delta_frac = {{j*·log_3(2)}} = {d_frac:.10e}")
print(f"  delta_bits = W·log_2(3) - j = {d_bits:.10e}")
print(f"  ratio delta_bits/delta_frac = {d_bits/d_frac:.8f} (should be ~ log_2(3) = {float(log32_mp):.8f})")
print(f"  UB using delta_frac: M(j*) < {ub_M(j_star, d_frac):.4e}")
print(f"  UB using delta_bits: M(j*) < {ub_M(j_star, d_bits):.4e}")
print(f"  2^71 = {2**71:.4e}")
print()

# ── 2. Interval bounds: coarse (convergent-level) vs tightened (semiconvergent-split) ──
print("=== Coarse interval bounds (convergent-level) ===")
print("For j in (j_{n-1}, j_n), M(j) < (j_n - 1) / (2 * delta_{j_{n-1}} * ln2)")
print()
print(f"{'interval':>35}  {'delta_prev':>12}  {'bound on max M in interval':>28}  {'vs 2^71':>10}")

barina = 2**71
prev_j, prev_w = convs[0]
max_bound_coarse = 0.0

for i, (w_c, j_c) in enumerate(convs[1:], start=1):
    if j_c > 2 * j_star:
        break
    # Interval is (prev_j, j_c)
    d_prev = delta_frac(prev_j)
    # Upper bound on M(j) for ALL j in (prev_j, j_c-1]: use j = j_c - 1 (worst case)
    bound = ub_M(j_c - 1, d_prev)
    flag = ""
    if bound > barina:
        flag = f" > 2^71 (factor {bound/barina:.1f}x)"
    elif bound < barina:
        flag = f" < 2^71 OK"
    if max_bound_coarse < bound:
        max_bound_coarse = bound
    print(f"  ({prev_j:>18,}, {j_c:>18,})  {d_prev:>12.4e}  {bound:>28.4e}  {flag}")
    prev_j, prev_w = j_c, w_c

print()
print(f"Maximum coarse interval bound: {max_bound_coarse:.4e}")
print(f"2^71 = {barina:.4e}")
print()

# ── 3. Tightened bounds with semiconvergent splitting ──
# For each convergent interval (q_{n-1}, q_n) with CF coeff a_n, split at the a_n-1
# semiconvergents q_sc_k = k*q_{n-1} + q_{n-2} for k=1..a_n-1.
# On each sub-interval (q_sc_{k-1}, q_sc_k), the best-approximation property gives
# delta_j >= delta at q_sc_{k-1} (the left endpoint), so:
#   M(j) < (q_sc_k - 1) / (2 * delta(q_sc_{k-1}) * ln2)   for all j in the sub-interval.
# This is valid because q_sc_{k-1} is the best approximation to the left of that sub-interval.
print("=== Tightened bounds with semiconvergent splitting ===")
print("For interval (q_{n-1}, q_n) with CF coeff a_n: split at a_n-1 semiconvergents.")
print("Sub-interval (q_sc_{k-1}, q_sc_k): M(j) < (q_sc_k-1)/(2*delta(q_sc_{k-1})*ln2)")
print()
print(f"{'sub-interval':>45}  {'delta_left':>12}  {'bound':>18}  {'vs 2^71':>12}")

max_bound_tight = 0.0
failed_intervals = []

for i in range(2, len(convs)):
    p_nm2, q_nm2 = convs[i-2]
    p_nm1, q_nm1 = convs[i-1]
    p_n,   q_n   = convs[i]
    a_n = coeffs[i] if i < len(coeffs) else 1

    if q_nm1 > 2 * j_star:
        break

    # Build the list of dividers: q_{n-1}, sc_1, sc_2, ..., sc_{a_n-1}, q_n
    # sc_k = k * q_{n-1} + q_{n-2}
    dividers = [q_nm1] + [k * q_nm1 + q_nm2 for k in range(1, a_n)] + [q_n]

    for idx in range(len(dividers) - 1):
        left  = dividers[idx]
        right = dividers[idx + 1]
        if right <= left + 1:
            continue
        if left > 2 * j_star:
            break

        d_left = delta_frac(left)
        bound  = ub_M(right - 1, d_left)

        if bound > max_bound_tight:
            max_bound_tight = bound

        status = "< 2^71 OK" if bound < barina else f"> 2^71 FAIL (x{bound/barina:.1f})"
        if bound > 1e17 or bound > barina:
            print(f"  ({left:>20,}, {right:>20,})  {d_left:>12.4e}  {bound:>18.4e}  {status}")

        if bound > barina:
            failed_intervals.append((left, right, d_left, bound))

print()
if failed_intervals:
    print(f"SEMICONVERGENT SPLITTING FAILED: {len(failed_intervals)} sub-intervals exceed 2^71")
    for left, right, d, b in failed_intervals[:10]:
        print(f"  ({left:,}, {right:,}): delta={d:.4e}, bound={b:.4e}")
else:
    print(f"SEMICONVERGENT SPLITTING SUCCEEDS: all sub-intervals have bounds < 2^71")
    print(f"Maximum tightened bound: {max_bound_tight:.4e}")
    print(f"CONCLUSION: M(j) < 2^71 for ALL j in [1, {j_star-1:,}].")
    print(f"j* = {j_star:,} is not a valid cycle length (3^W > 2^j, not contractive),")
    print(f"so Corollary 3 cutoff k <= {j_star-1:,} is rigorously proved.")
print()

# ── 3. Semiconvergent interval between j=103,768,467,013 and j=217,976,794,617 ──
print("=== Detailed analysis of the interval containing j* ===")
j_prev  = 103768467013
j_prev2 = 10439860591
j_next  = 217976794617
j_star  = 114208327604   # the semiconvergent

# CF coeff a = (j_next - j_prev2) / j_prev -- for coeff=2:
# j_next = 2*j_prev + j_prev2  => one semiconvergent at j_prev + j_prev2 = j_star
d_at_jprev = delta_frac(j_prev)
d_at_jprev2 = delta_frac(j_prev2)
d_at_jstar  = delta_frac(j_star)
d_at_jnext  = delta_frac(j_next)

print(f"  j_prev2 = {j_prev2:,}:  delta = {d_at_jprev2:.6e}")
print(f"  j_prev  = {j_prev:,}:  delta = {d_at_jprev:.6e}")
print(f"  j*      = {j_star:,} (semiconvergent):  delta = {d_at_jstar:.6e}")
print(f"  j_next  = {j_next:,}:  delta = {d_at_jnext:.6e}")
print()

# Best-approximation: for j in (j_prev, j_next) but j != j*, delta_j >= delta_{j_prev}
# For j in (j_prev, j_star), best-approx says delta_j >= delta_{j_prev}
# For j in (j_star, j_next), best-approx says delta_j >= delta_{j_star}
print("Interval (j_prev, j_star) = ({:,}, {:,}):".format(j_prev, j_star))
bound_A = ub_M(j_star - 1, d_at_jprev)
print(f"  Bound: M(j) < (j*-1)/(2*delta_prev*ln2) = {bound_A:.4e} for all j in this interval")
print(f"  vs 2^71 = {barina:.4e}: bound {'< 2^71 OK' if bound_A < barina else '> 2^71 (inconclusive)'}")
print()

print("At j* = {:,} (the semiconvergent itself):".format(j_star))
ub_jstar = ub_M(j_star, d_at_jstar)
print(f"  delta = {d_at_jstar:.6e}")
print(f"  Bound: M(j*) < {ub_jstar:.4e}")
print(f"  vs 2^71: {'< 2^71 OK' if ub_jstar < barina else '> 2^71, ratio = %.2f' % (ub_jstar/barina)}")
print()

print("Interval (j_star, j_next) = ({:,}, {:,}):".format(j_star, j_next))
bound_B = ub_M(j_next - 1, d_at_jstar)
print(f"  Bound: M(j) < (j_next-1)/(2*delta_jstar*ln2) = {bound_B:.4e} for all j in this interval")
print(f"  vs 2^71: {'< 2^71 OK' if bound_B < barina else '> 2^71 (this interval is not needed)'}")
print()

# ── 4. Summary: what cutoff L is rigorously provable? ─────────────────────────
# Use semiconvergent splitting for every convergent interval.
# Find the first sub-interval whose tight bound exceeds 2^71;
# the provable cutoff is (left endpoint of that sub-interval) - 1.
print("=== Summary of provable cutoff (semiconvergent-aware) ===")
print()

provable_cutoff = None

for i in range(2, len(convs)):
    p_nm2, q_nm2 = convs[i-2]
    p_nm1, q_nm1 = convs[i-1]
    p_n,   q_n   = convs[i]
    a_n = coeffs[i] if i < len(coeffs) else 1

    # Build sub-interval dividers
    dividers = [q_nm1] + [k * q_nm1 + q_nm2 for k in range(1, a_n)] + [q_n]

    for idx in range(len(dividers) - 1):
        left  = dividers[idx]
        right = dividers[idx + 1]
        if right <= left + 1:
            continue
        d_left = delta_frac(left)
        b = ub_M(right - 1, d_left)
        if b >= barina:
            provable_cutoff = left - 1
            print(f"  First failing sub-interval: ({left:,}, {right:,})")
            print(f"  delta at left={d_left:.4e}, bound={b:.4e} >= 2^71")
            break

    if provable_cutoff is not None:
        break

if provable_cutoff is None:
    print("  All sub-intervals up to the search limit have bounds < 2^71.")
else:
    print(f"  CONCLUSION: M(j) < 2^71 for ALL j in [1, {provable_cutoff:,}]")
    print(f"  => Provable cycle-exclusion cutoff: k <= {provable_cutoff:,}")
    print(f"  Extending requires exact M({provable_cutoff+1:,}) evaluation.")
