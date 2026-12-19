import math, time
import numpy as np

log2_3 = math.log2(3)
N = 100_000
MASK64 = (1 << 64) - 1

def Afun(s):
    return math.floor(s*log2_3 + 1e-12)

lo = np.zeros(N + 1, dtype=np.uint64)
hi = np.zeros(N + 1, dtype=np.uint64)

R = 2          # R_1 = 2
p3 = 3         # will become 3^s
lo[1] = 2 % (1 << 64); hi[1] = 0
t0 = time.time()
for s in range(2, N + 1):
    p3 *= 3
    a_s = Afun(s) - Afun(s - 1)
    if a_s == 1:
        c = (R + 1) & 1
        R = (3 * R + 1 + c * p3) >> 1
    else:
        c = ((-1) ** (s + 1) * (3 * R + 1)) & 3
        R = (3 * R + 1 + c * p3) >> 2
    lo[s] = R & MASK64
    hi[s] = (R >> 64) & MASK64
    if s % 20000 == 0:
        assert R < p3, f"R_{s} >= 3^{s}"
        print(f"  s={s}  {time.time()-t0:.0f}s", flush=True)

np.savez_compressed("rsnap.npz", lo=lo, hi=hi)
print(f"done {time.time()-t0:.0f}s; saved rsnap.npz")

# ---------- Part 1: fixed-k Fourier spectrum, k = 1..20 ----------
print("\n== fixed-k max |S(h)| over odd h (nontrivial chars) ==")
print(" k | 2^(k-1) modes | max|S| | sqrt(ln modes/N) | max/sqrt-N-bench")
s_arr = np.arange(1, N + 1)
for k in range(1, 21):
    m = 1 << k
    vals = (lo[1:N+1] & np.uint64(m - 1)).astype(np.int64)
    hist = np.bincount(vals, minlength=m).astype(np.float64) / N
    F = np.fft.fft(hist) * N          # S(h) = sum_s e^{2pi i h R_s / 2^k} / N -> fft gives sum count*e^{-2pi i hj/m}
    S = np.abs(F) / N
    odd = np.arange(1, m, 2)
    mx = S[odd].max()
    bench = math.sqrt(math.log(m // 2) / N)   # expected max scale for Gaussian modes
    print(f"{k:2d} | {m//2:9d} | {mx:.5f} | {bench:.5f} | {mx/math.sqrt(1/N):.2f} sqrtN-units")

# ---------- Part 2: dynamic k(s) = floor(c log2 s), diagonal character sum ----------
print("\n== dynamic k(s) = floor(c*log2 s) ==")
def phase_sum(c):
    # sum_s exp(2 pi i R_s / 2^{k(s)}), k(s) <= 50 so v < 2^50 exact in float64
    total = 0j
    cnt = 0
    for s in range(16, N + 1):
        k = int(c * math.log2(s))
        if k < 1: continue
        if k <= 64:
            v = int(lo[s]) & ((1 << k) - 1)
        else:
            v = (((int(hi[s]) & ((1 << (k - 64)) - 1)) << 64) | int(lo[s])) & ((1 << k) - 1)
        total += complex(math.cos(2 * math.pi * v / (1 << k)),
                         math.sin(2 * math.pi * v / (1 << k)))
        cnt += 1
    return abs(total) / cnt, cnt

for c in (0.5, 1.0, 2.0, 3.0):
    d, cnt = phase_sum(c)
    print(f" c={c}: |D_diag| = {d:.5f}  (N={cnt}, 1/sqrt(N)={1/math.sqrt(cnt):.5f})")
