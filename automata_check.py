import math, time

# x* = -sum_{t>=1} 2^{p_t} / 3^t  (2-adic),  p_t = floor((t-1)*log2 3)
# B bits of precision => modulus 2^B ; term t has valuation p_t, need p_t >= B
B = 1 << 16                     # 65,536 bits
MOD = 1 << B
T = int(B / math.log2(3)) + 2
inv3 = pow(3, -1, MOD)
log2_3 = math.log2(3)

x = 0
inv3t = 1
p3max = 0
t0 = time.time()
for t in range(1, T+1):
    inv3t = (inv3t * inv3) % MOD
    p = math.floor((t-1)*log2_3)
    if p >= B: break
    x = (x - ((1 << p) * inv3t)) % MOD
    p3max = p
print(f"x* mod 2^{B} in {time.time()-t0:.1f}s, T={t}, last p={p3max}")

# bit list b[i] = bit i of x
bits = [(x >> i) & 1 for i in range(B)]

# subword complexity p(n), n = 1..25, rolling MSB-first window
print("\n n |  p_N(n)  | 2^n  | N-n+1 | note")
for n in range(1, 26):
    mask = (1 << n) - 1
    seen = set()
    w = 0
    for i in range(n):
        w = (w << 1) | bits[i]
    seen.add(w)
    for i in range(n, B):
        w = ((w << 1) & mask) | bits[i]
        seen.add(w)
    p = len(seen)
    note = "not-Sturmian" if p > n + 1 else ""
    print(f"{n:2d} | {p:8d} | {2**n:5d} | {B-n+1:6d} | {note}")
    if p == B - n + 1 and n > 15:
        break
