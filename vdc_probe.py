import numpy as np, math

d = np.load("rsnap.npz")
lo, hi = d["lo"], d["hi"]
N = len(lo) - 1
s_idx = np.arange(1, N + 1)

def Rmod(k):
    """R_s mod 2^k as float array (exact for k <= 53)."""
    if k <= 64:
        return (lo[1:N+1] & np.uint64((1 << k) - 1)).astype(np.float64)
    v = (((hi[1:N+1].astype(object) & ((1 << (k-64)) - 1)) << np.uint64(64)) |
         lo[1:N+1]).astype(object)
    return np.array([float(int(x) & ((1 << k) - 1)) for x in v])

def char_sum(vals, k):
    m = float(1 << k)
    ph = 2 * np.pi * (vals / m)
    return abs(np.exp(1j * ph).sum()) / len(vals)

def fdiff(R, k, h, d):
    """d-th forward difference with step h, mod 2^k."""
    m = 1 << k
    acc = np.zeros(len(R) - d * h, dtype=np.float64)
    for j in range(d + 1):
        coef = ((-1) ** (d - j)) * math.comb(d, j)
        acc += coef * R[j*h : j*h + len(acc)]
    acc %= m
    return acc

print(f"N={N}")
print(" k |  d |  mean_h |S_d|/N  |  max_h |S_d|/N  |  base |S|/N  | 1/sqrt(N)")
print("-" * 80)
for k in [4, 8, 12, 16, 20, 24, 28, 32, 40]:
    R = Rmod(k)
    base = char_sum(R, k)
    for dd in [1, 2, 3]:
        hs = [1, 2, 4, 8]
        mags = []
        for h in hs:
            D = fdiff(R, k, h, dd)
            mags.append(char_sum(D, k))
        mags = np.array(mags)
        print(f"{k:2d} | {dd} | {mags.mean():.5f} | {mags.max():.5f} | {base:.5f} | {1/math.sqrt(N):.5f}")
    print()
