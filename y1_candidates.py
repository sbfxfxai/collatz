import math

log2_3 = math.log2(3)

def A_s(s):
    return math.floor(s*log2_3 + 1e-12)

# For each s: R_s = (2^{-A_s} K_s) mod 3^s ; candidate y1 = (2^{A_s} R_s - K_s)/3^s
# If a positive integer y1 realizes A_s = floor(s log2 3) for all s,
# then y1^{(s)} must be a positive integer, constant in s (for s past bound).
print(" s :   y1_candidate(s) = (2^A_s R_s - K_s)/3^s")
for s in range(1, 41):
    As = A_s(s)
    mod = 3**s
    K = 0
    for r in range(1, s+1):
        Aprev = A_s(r-1) if r > 1 else 0
        K = (K + pow(3, s-r, mod) * pow(2, Aprev, mod)) % mod
    inv = pow(pow(2, As, mod), -1, mod)
    R = (inv * K) % mod
    # full-precision K needed for numerator; recompute exactly
    Kfull = 0
    for r in range(1, s+1):
        Aprev = A_s(r-1) if r > 1 else 0
        Kfull += (3**(s-r)) * (2**Aprev)
    num = (2**As) * R - Kfull
    # num should be divisible by 3^s; also try R + t*3^s alternatives? y_{s+1}=R_s assumed
    if num % mod == 0:
        y1 = num // mod
        print(f"{s:2d} : {y1}   ({'INT' if y1>0 else 'nonpos'})")
    else:
        print(f"{s:2d} : NOT DIVISIBLE  num%3^s={num%mod}")
