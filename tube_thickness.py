import math
from math import ceil

alpha = math.log(2)/math.log(3)

def mech_delta(j):
    # delta_j = ceil(j a) - ceil((j-1) a), j>=1
    return ceil(j*alpha) - ceil((j-1)*alpha)

def tube_count(d, k_lo, k_hi):
    """# words of length d with k_j in [k_lo,k_hi] for all j=1..d.
    k_0 = 0 must be in range (it is, for k_lo<=0<=k_hi; else 0 anyway start)."""
    # dp[k] = # prefixes ending at excess k
    # k ranges within [k_lo-1, k_hi+1] safety
    lo, hi = k_lo-2, k_hi+2
    dp = {0: 1}
    for j in range(1, d+1):
        dj = mech_delta(j)
        nd = {}
        for k, cnt in dp.items():
            for v in (0,1):
                dk = v - dj
                k2 = k + dk
                if k_lo <= k2 <= k_hi:
                    nd[k2] = nd.get(k2,0) + cnt
        dp = nd
        if not dp: return 0
    return sum(dp.values())

print("tube counts: words length d with k_j in [k, k+2] for all j")
print("(normalized by total survival words where relevant)\n")
for d in (100, 300, 500):
    print(f"--- d = {d} ---")
    # total survival words (k_j >= 0) for reference
    tot = tube_count(d, 0, d)  # effectively unbounded above
    print(f"  total survival words k>=0: {tot:.3e}")
    for k in range(0, 13):
        c = tube_count(d, k, k+2)
        print(f"  tube [{k:2d},{k+2:2d}]: {c:12d}  ({c/tot:.3e} of survivors)")
    print()
