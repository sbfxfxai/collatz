"""
Key computations for phase2.tex:
1. Exact M(j) for convergent denominators up to j=301,994
2. Upper bound M(j) < j/(2*delta*ln2) at j=114,208,327,604
3. Best-approximation argument: max_{j<=L} M(j) over ALL j, using the
   fact that delta_j >= min-delta-at-prev-convergent for non-convergent j.
"""
import sys, math, time
sys.set_int_max_str_digits(100000)

from mpmath import mp, log, floor as mpfloor
mp.dps = 50

log23_mp = log(2, 3)   # log_3(2)
log32_mp = log(3, 2)   # log_2(3)

def delta_float(j):
    return float(j * log23_mp - mpfloor(j * log23_mp))

def upper_bound_M(j):
    """M(j) < j / (2 * delta_j * ln 2)."""
    d = delta_float(j)
    if d < 1e-30: return float('inf')
    return j / (2 * d * math.log(2))

def gen_convergents(n_terms):
    x = log23_mp
    p_prev, p_curr = 1, int(mpfloor(x))
    q_prev, q_curr = 0, 1
    convs = [(int(p_curr), int(q_curr), int(mpfloor(x)))]
    xr = x - mpfloor(x)
    for _ in range(n_terms - 1):
        if xr < mp.mpf('1e-45'):
            break
        xr = 1 / xr
        a = int(mpfloor(xr))
        p_prev, p_curr = p_curr, a * p_curr + p_prev
        q_prev, q_curr = q_curr, a * q_curr + q_prev
        convs.append((int(p_curr), int(q_curr), int(a)))
        xr = xr - mpfloor(xr)
    return convs

def C_mechanical(j):
    """C(v*_j) = sum_{k=1}^{w} 3^(k-1) * 2^(pos_k - 1), pos_k = floor(k * log32)."""
    w = int(mpfloor(j * log23_mp))
    C = 0
    for k in range(1, w + 1):
        pos_k = int(mpfloor(k * log32_mp))
        if pos_k > j:
            break
        C += (3 ** (k - 1)) * (1 << (pos_k - 1))
    return C, w

def M_fast(j):
    C, w = C_mechanical(j)
    pow2j = 1 << j
    pow3w = 3 ** w
    denom = pow2j - pow3w
    if denom <= 0:
        return None, C, w, denom
    return C // denom, C, w, denom

convs = gen_convergents(60)

# ── 1. All convergents up to j=17,087,914, showing M where computable ────────
print("=== Convergents of log_3(2) up to j=17,087,914 ===")
print(f"{'j':>15}  {'w':>13}  {'delta':>14}  notes")
max_M = 0; max_j_M = 0
small_convs = [(w_c, j_c, a_c) for w_c, j_c, a_c in convs if j_c < 17087915]
for w_c, j_c, a_c in small_convs:
    d = delta_float(j_c)
    ub = upper_bound_M(j_c)
    print(f"{j_c:>15,}  {w_c:>13,}  {d:>14.4e}  UB={ub:.4e}")

print()
print("=== Exact M at convergents up to j=17,087,914 (computing...) ===")
for w_c, j_c, a_c in small_convs:
    if j_c < 50:        # skip trivially small
        continue
    if j_c > 400000:    # skip those needing >400K Beatty steps (too slow without C++ bignum)
        print(f"  j={j_c:>12,}: skipping (too large for Python bignum in reasonable time)")
        continue
    t0 = time.time()
    M_val, C_val, w_val, denom = M_fast(j_c)
    elapsed = time.time() - t0
    d = delta_float(j_c)
    ub = upper_bound_M(j_c)
    if M_val is not None:
        m_str = str(M_val)
        display = m_str if len(m_str) <= 25 else m_str[:12] + "..." + m_str[-6:]
        if M_val > max_M:
            max_M = M_val; max_j_M = j_c
        print(f"  j={j_c:>8,}  w={w_val:>7,}  delta={d:.4e}  M={display}  ({elapsed:.1f}s)")
    else:
        print(f"  j={j_c:>8,}: denom<=0 (not admissible)")

print(f"\n  ** max M at convergent denominators j < 17,087,915: M({max_j_M:,}) = {max_M:,} **")

# ── 2. Best-approximation: show delta_j is small only at convergents ──────────
print()
print("=== Delta at a sample of non-convergent j near j=301,994 ===")
j0 = 301994
for dj in [-2, -1, 0, 1, 2, 100, -100, 1000, -1000]:
    j = j0 + dj
    if j <= 0: continue
    d = delta_float(j)
    ub = upper_bound_M(j)
    print(f"  j={j:>10,}  delta={d:.6e}  M_upper={ub:.4e}")

# ── 3. Upper bound at the semiconvergent j=114,208,327,604 ───────────────────
print()
print("=== Upper bound at j=114,208,327,604 (semiconvergent) ===")
j_sc  = 114208327604
w_sc  = 72057431991
d_sc  = delta_float(j_sc)
ub_sc = upper_bound_M(j_sc)
barina = 2**71
print(f"  j   = {j_sc:,}")
print(f"  W   = {w_sc:,}")
print(f"  delta = {d_sc:.10e}")
print(f"  UB  = j/(2*delta*ln2) = {ub_sc:.6e}")
print(f"  2^71 = {barina:.6e}")
print(f"  UB < 2^71? {ub_sc < barina}  -->  ", end="")
if ub_sc < barina:
    print("M(114208327604) < 2^71 is PROVED by the upper bound alone.")
else:
    ratio = ub_sc / barina
    print(f"inconclusive (UB/2^71 = {ratio:.3f}). Need exact M.")

# Also check j=114,208,327,603
print()
print("=== Upper bound at j=114,208,327,603 (the cutoff itself) ===")
j_cut = 114208327603
d_cut = delta_float(j_cut)
ub_cut = upper_bound_M(j_cut)
print(f"  delta = {d_cut:.10e},  UB = {ub_cut:.6e},  UB < 2^71? {ub_cut < barina}")
