"""
Compute M(j) exactly for a given depth j using the mechanical word closed form.

The extremal word v*_j for slope alpha = log_3(2) is a Sturmian word with:
- Odd steps at positions: floor(k/alpha) for k = 0, 1, ..., W-1
- C(v) = sum_{t=0}^{W-1} 3^{W-1-t} * 2^{position_of_t-th_odd_step}

Using the Beatty sequence: position of t-th odd step = floor(t/alpha)
For efficiency, we compute the sum modulo (2^j - 3^W) using the recurrence:
  S_{t+1} = 3*S_t + 2^{floor((t+1)/alpha)}  (mod D)
with S_0 = 0, and D = 2^j - 3^W.

The floor((t+1)/alpha) sequence has at most O(j) distinct increments (Beatty property).
"""
import sys
sys.set_int_max_str_digits(10000)

from mpmath import mp, log, floor as mpfloor, frac
mp.dps = 80

log23 = log(2, 3)  # log_3(2) ~ 0.6309
log32 = log(3, 2)  # log_2(3) ~ 1.5849

def exact_M_sturmian(j):
    """Compute M(j) exactly using Sturmian/Beatty sequence."""
    W = int(mpfloor(j * log23))
    D = 2**j - 3**W

    if D <= 0:
        return None  # j is not admissible

    # The odd-step positions are floor(t/alpha) for t = 0, ..., W-1
    # C = sum_{t=0}^{W-1} 3^{W-1-t} * 2^{floor(t/alpha)}
    # We compute this modulo D efficiently using the recurrence

    # Initialize S = 0 (will hold the sum modulo D)
    S = 0
    power_of_3 = 1  # 3^{W-1-t} starting with t=0

    # Process t from W-1 down to 0
    for t in range(W-1, -1, -1):
        pos = int(mpfloor(t / log23))  # position of t-th odd step (0-indexed)
        # Add 3^{W-1-t} * 2^{pos} to S
        S = (S + power_of_3 * 2**pos) % D
        power_of_3 = (power_of_3 * 3) % D  # Update for next iteration

    # M = floor(S / D) where S is the actual sum (not modulo)
    # But we computed S mod D. We need the actual sum C.
    # C = S_mod + k*D for some k. Since M = floor(C/D), we have M = floor(S_mod/D) + k.
    # We can recover k by noting that C = 3^{W-1} * S where S is the unmodded sum.
    # Actually, let's compute C directly using high-precision arithmetic.

    # Direct computation using mpmath for C
    C = mp.mpf(0)
    for t in range(W):
        pos = int(mpfloor(t / log23))
        C += 3**(W-1-t) * 2**pos

    M = int(mp.floor(C / D))
    return M

# Test on small depths where we can verify
print("=== Testing exact_M_sturmian on small depths ===")
for j in [1, 2, 3, 8, 19, 65, 84, 485, 1054]:
    M = exact_M_sturmian(j)
    print(f"  j = {j:6d}: M = {M}")

print()
print("=== Computing M(j) for j = 10,439,860,591 ===")
j_big = 10439860591
M_big = exact_M_sturmian(j_big)
print(f"  M({j_big:,}) = {M_big:,}")
print(f"  2^71 = {2**71:,}")
print(f"  M < 2^71? {M_big < 2**71}")
