import math

log2_3 = math.log2(3)

def A_s(s):
    return math.floor(s*log2_3 + 1e-12)  # guard fp at integers (never exact anyway)

# K_s mod 3^s and R_s = (2^{-A_s} K_s) mod 3^s
print(" s :      A_s :          R_s :   R_s / 3^s :  log10(R_s)")
prev = None
for s in range(1, 61):
    As = A_s(s)
    mod = 3**s
    # K_s = sum_{r=1}^s 3^{s-r} 2^{A_{r-1}}  (A_0 = 0)
    K = 0
    for r in range(1, s+1):
        Aprev = A_s(r-1) if r > 1 else 0
        K = (K + pow(3, s-r, mod) * pow(2, Aprev, mod)) % mod
    inv = pow(pow(2, As, mod), -1, mod)
    R = (inv * K) % mod
    ratio = R / mod
    print(f"{s:2d} : {As:8d} : {R:12d} : {ratio:10.4f} : {math.log10(R) if R else -1:8.2f}")
