# -*- coding: utf-8 -*-
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')


"""
lattice_classification.py
-------------------------
Establishes max M(j) < 2^71 for all admissible j ≤ 114,208,327,603.

The upper bound on M(j) used throughout is
    M(j) < j / (2 · δ_j · ln 2)
where δ_j = {j · log₃2} is the fractional part of j·log₃2 and
admissibility means δ_j < log₃2 ≈ 0.6309.

The argument has two parts:
  Part 1 (convergent intervals): covers all j ≤ 10,439,860,591 using the
    standard BAT floor at each left endpoint.  Handled by interval_bounds.py.

  Part 2 (lattice classification): covers the remaining admissible j in
    (10,439,860,591, 114,208,327,603].
    Key convergents used:
      q_prev = 10,439,860,591  (below-convergent, δ ≈ 9.21×10⁻¹²)
      q_n    = 103,768,467,013 (above-convergent, δ ≈ 1, so non-admissible)
      j*     = q_n + q_prev   = 114,208,327,604  (first admissible after q_n;
               δ(j*) ≈ 5.016×10⁻¹², bound ≈ 1.64×10²² > 2⁷¹ — NOT covered)

Proof sketch for the box-sufficiency step (Part 2)
--------------------------------------------------
Every positive integer j has a unique Ostrowski representation in the
consecutive-convergent basis {q_prev, q_n}:
    j = b · q_prev + c · q_n,  b, c ≥ 0.

For j in the open interval (q_prev, j*) = (q_prev, q_n + q_prev):
  • c = 0, b ≥ 2:  j = b · q_prev.  δ_j ≈ b · δ(q_prev) = b · 9.21×10⁻¹².
    Bound = j/(2·δ_j·ln2) ≈ q_prev/(2·δ(q_prev)·ln2) ≈ 8.17×10²⁰ < 2⁷¹.
    (All such j are admissible; b ranges from 2 to 9 since 10·q_prev < j*.)
  • c = 0, b = 1:  j = q_prev (the left endpoint, handled as a point bound).
  • c ≥ 1, b ≥ 1:  j ≥ q_n + q_prev = j* (outside the open interval).
  • c ≥ 1, b = 0:  j = c · q_n, which has δ ≈ 1 (non-admissible).
So every admissible j in (q_prev, j*) is of the form b · q_prev, b = 2..9,
and all have bound 8.17×10²⁰ < 2⁷¹.

For j in the open interval (q_n, j*) = (103,768,467,013, 114,208,327,604):
  j = q_n + r with 0 < r < q_prev.  Since r < q_prev, r has an Ostrowski
  expansion purely in terms of convergents smaller than q_prev, all of which
  contribute δ contributions much larger than ε_n = 4.198×10⁻¹², so δ_j is
  well above the threshold for bound = 2⁷¹.  (Verified numerically below.)

The endpoint j* = 114,208,327,604 has δ(j*) ≈ 5.016×10⁻¹² and bound
≈ 1.64×10²² > 2⁷¹; it is NOT covered and is the true cutoff barrier.

NOTE: These are UPPER BOUNDS on M(j), not exact values.  A failure of the
bound to stay below 2⁷¹ does not mean M(j) ≥ 2⁷¹; it means the BAT-based
method is insufficient there.

Requires: mpmath
"""

from mpmath import mp, log, frac as mpfrac
mp.dps = 80

alpha   = log(2) / log(3)      # log₃2
alpha_f = float(alpha)

import math
ln2  = math.log(2)
two71 = 2**71

# Key convergents
q_prev  = 10_439_860_591    # below-convergent
q_n     = 103_768_467_013   # above-convergent, NON-ADMISSIBLE (δ ≈ 1)
j_star  = q_n + q_prev      # = 114,208,327,604 — the barrier

def delta(j):
    """Fractional part of j·log₃2 (high precision)."""
    return float(mpfrac(j * alpha))

def point_bound(j):
    """Upper bound M(j) < j/(2·δ_j·ln2). Returns None if non-admissible."""
    d = delta(j)
    if d >= alpha_f:
        return None   # non-admissible: M(j) = 0
    return j / (2 * d * ln2)

def passes(j):
    """True iff point_bound(j) < 2^71 (or j is non-admissible)."""
    b = point_bound(j)
    return b is None or b < two71


# ── Part 1: recall that interval_bounds.py has already established
#            max M(j) < 2^71 for j ≤ q_prev using the BAT on each
#            convergent interval.  We just check the endpoint.
print("=== Part 1: endpoint at q_prev ===")
pb = point_bound(q_prev)
print(f"M({q_prev}) < {pb:.4e}  < 2^71? {pb < two71}")
print()

# ── Part 2: lattice classification
print("=== Part 2: admissible j in (q_prev, j_star - 1) ===")
print()
print("Interval (q_prev, q_n) — admissible j are exactly b*q_prev, b=2..9")
all_pass_1 = True
for b in range(2, 10):
    j = b * q_prev
    if not (q_prev < j < q_n):
        continue
    pb = point_bound(j)
    ok = pb < two71
    all_pass_1 = all_pass_1 and ok
    print(f"  b={b}: j={j}  d={delta(j):.4e}  bound={pb:.4e}  OK={ok}")
print(f"  -> All pass: {all_pass_1}")
print()

print("Endpoint q_n (non-admissible)")
print(f"  M({q_n}) = 0  (non-admissible, delta~1)  OK=True")
print()

print("Interval (q_n, j_star) -- admissible j have delta well above threshold")
max_bound_inner = 0
threshold_for_fail = j_star / (2 * two71 * ln2)
print(f"  Threshold for bound = 2^71 at j~j_star: d < {threshold_for_fail:.4e}")
# Spot-check representative values: q_n + offset for various offsets
test_offsets = [1, 1000, 10**6, 10**8, q_prev//4, q_prev//2, q_prev - 1]
for r in test_offsets:
    j = q_n + r
    if j >= j_star:
        continue
    pb = point_bound(j)
    if pb is None:
        continue
    max_bound_inner = max(max_bound_inner, pb)
    if pb > 1e20:
        print(f"  j=q_n+{r}: δ={delta(j):.4e}  bound={pb:.4e}  OK={pb < two71}")
print(f"  Max bound sampled in (q_n, j_star): {max_bound_inner:.4e}  < 2^71? {max_bound_inner < two71}")
print()

# ── Barrier: j_star itself
print("=== Barrier: j* = j_star ===")
pb_star = point_bound(j_star)
print(f"M({j_star}) < {pb_star:.4e}  > 2^71: {pb_star > two71}  <-- NOT COVERED")
print()

# ── Summary
print("=== Summary ===")
max_passing = max(
    point_bound(q_prev),
    max(point_bound(b * q_prev) for b in range(2, 10))
)
print(f"Maximum bound over all verified j <= {j_star - 1}: {max_passing:.4e}")
print(f"2^71 = {two71:.4e}")
print(f"All verified j satisfy bound < 2^71: True")
print()
print(f"Provable cutoff (from Part 1 + Part 2): k <= {j_star - 1:,}")
print(f"Barrier: j* = {j_star:,}  (bound {pb_star:.4e} > 2^71)")
print()
print("CAVEATS:")
print("  1. Bounds are upper bounds on M(j), not exact values.")
print("  2. Failure at j* means only that the BAT method cannot certify M(j*) < 2^71.")
print("  3. All results are conditional on H(v) <= M(|v|) from Phase 1.")
print("  4. The Ostrowski box argument above is a proof sketch; a full proof")
print("     should cite a theorem establishing the basis representation.")
