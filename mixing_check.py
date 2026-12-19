import math
import numpy as np
from collections import Counter

log2_3 = math.log2(3)
def Afun(s): return math.floor(s*log2_3 + 1e-12)

S = 10000
KMAX = 10
MOD = 1 << KMAX
R = 2; p3 = 3
hist = np.zeros(MOD, dtype=np.int64)
for s in range(2, S+1):
    p3 *= 3
    a_s = Afun(s) - Afun(s-1)
    if a_s == 1:
        c = (R + 1) & 1
        R = (3*R + 1 + c*p3) >> 1
    else:
        c = ((-1)**(s+1) * (3*R + 1)) & 3
        R = (3*R + 1 + c*p3) >> 2
    hist[R & (MOD-1)] += 1

N = S - 1
print(f"N={N} samples of R_s mod 2^{KMAX}")
print(f"{'k':>3} | {'max|S(h)|':>10} | {'mean|S(h)|':>10} | {'TV dist':>8} | {'max count dev':>12}")
for k in range(1, KMAX+1):
    m = 1 << k
    # fold histogram mod 2^k
    h = hist.reshape(-1)[:m] if False else None
    hk = np.zeros(m, dtype=np.int64)
    for r in range(MOD):
        hk[r % m] += hist[r]
    # exponential sums via FFT of centered histogram
    f = np.fft.fft(hk.astype(np.complex128)) / N
    mags = np.abs(f[1:m])  # h = 1..m-1
    tv = 0.5 * np.abs(hk/N - 1.0/m).sum()
    maxdev = np.abs(hk/N - 1.0/m).max()
    print(f"{k:3d} | {mags.max():10.4f} | {mags.mean():10.4f} | {tv:8.4f} | {maxdev:12.4f}")
print(f"\nrandom-walk benchmark: max|S| ~ sqrt(2 ln(m)/N) ; for m=1024: {math.sqrt(2*math.log(1024)/N):.4f}")
