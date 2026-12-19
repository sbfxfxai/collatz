import math, time, pickle, os

B = 1 << 15
MOD = 1 << B
T = int(B / math.log2(3)) + 2
inv3 = pow(3, -1, MOD)
log2_3 = math.log2(3)
cache = "xstar_bits_%d.pkl" % B

if os.path.exists(cache):
    bits = pickle.load(open(cache, "rb"))
else:
    x = 0; inv3t = 1
    for t in range(1, T+1):
        inv3t = (inv3t * inv3) % MOD
        p = math.floor((t-1)*log2_3)
        if p >= B: break
        x = (x - ((1 << p) * inv3t)) % MOD
    bits = [(x >> i) & 1 for i in range(B)]
    pickle.dump(bits, open(cache, "wb"))
print("bits ready:", len(bits))

# 2-kernel: distinct decimated subsequences (b_{2^k m + r})_{m>=0}, k=1..10
print("\n k | 2^k | kernel size so far | distinct this level")
seen = set()
total = 0
for k in range(0, 11):
    step = 1 << k
    L = B // step
    lvl = set()
    for r in range(step):
        # subsequence bits[r], bits[r+step], ...  -> int key
        v = 0
        for m in range(L):
            v = (v << 1) | bits[r + m*step]
        lvl.add(v)
    new = lvl - seen
    seen |= lvl
    total = len(seen)
    print(f"{k:2d} | {step:4d} | {total:16d} | {len(lvl):8d} (+{len(new)})")
