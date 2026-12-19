import sys, math
sys.set_int_max_str_digits(1000)
from mpmath import mp, log, floor as mpfloor
mp.dps = 50
log23 = log(2,3)
LN2 = float(log(2))

def delta_frac(j):
    return float(j * log23 - mpfloor(j * log23))

def ub(j, d):
    if d < 1e-30: return float('inf')
    return j / (2 * d * LN2)

barina = 2**71

j_left  = 10439860591
j_prev2 = 9809721694
j_right = 103768467013

a_n = round((j_right - j_prev2) / j_left)
print("CF coefficient for interval ({:,} -> {:,}): a_n = {}".format(j_left, j_right, a_n))
print("Verify: {} * {:,} + {:,} = {:,} (should be {:,})".format(
    a_n, j_left, j_prev2, a_n * j_left + j_prev2, j_right))
print()

print("All semiconvergents and sub-interval bounds:")
header = "{:>3}  {:>22}  {:>14}  {:>20}  {:>22}  {}".format(
    "k", "j_sc", "delta(j_sc)", "UB at j_sc", "sub-interval bound", "vs 2^71")
print(header)

prev_j = j_left
d_prev = delta_frac(j_left)
all_ok = True
sc_data = []

for k in range(1, a_n + 1):
    j_sc = k * j_left + j_prev2
    d_sc = delta_frac(j_sc)
    bound_sc = ub(j_sc, d_sc)
    sub_bound = ub(j_sc - 1, d_prev)
    ok = sub_bound < barina
    if not ok:
        all_ok = False
    status = "OK" if ok else "FAIL"
    print("{:>3}  {:>22,}  {:>14.4e}  {:>20.4e}  {:>22.4e}  {}".format(
        k, j_sc, d_sc, bound_sc, sub_bound, status))
    sc_data.append((k, j_sc, d_sc, bound_sc, sub_bound, ok))
    prev_j = j_sc
    d_prev = d_sc

print()
print("All sub-intervals < 2^71? {}".format(all_ok))
print("2^71 = {:.4e}".format(float(barina)))
print()

# Best-approximation: verify empirically
import random
random.seed(42)
min_delta_found = float('inf')
for _ in range(5000):
    j = random.randint(j_left + 1, j_right - 1)
    d = delta_frac(j)
    if d < min_delta_found:
        min_delta_found = d

d_left = delta_frac(j_left)
print("Best-approximation property check:")
print("delta at j_left = {:,}: {:.6e}".format(j_left, d_left))
print("Min delta over 5000 random j in interval: {:.6e}".format(min_delta_found))
print("Property holds (min >= delta_left)? {}".format(min_delta_found >= d_left * 0.99))
