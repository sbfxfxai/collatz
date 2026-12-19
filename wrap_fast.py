import math, time
from collections import Counter

log2_3 = math.log2(3)

def Afun(s):
    return math.floor(s*log2_3 + 1e-12)

# verify recurrence matches K_s definition for small s, then run fast
S = 10000
R = 2  # R_1 = 2^{-1} * 1 mod 3 = 2
p3 = 3  # 3^s
cs = []
t0 = time.time()
zeros = 0
longest = cur = 0
longest_at = 0
# sanity: also track first zero-run positions
for s in range(2, S+1):
    p3 *= 3  # now p3 = 3^s
    a_s = Afun(s) - Afun(s-1)
    if a_s == 1:
        c = (R + 1) & 1
        R = (3*R + 1 + c*p3) >> 1
    else:
        c = ((-1)**(s+1) * (3*R + 1)) & 3
        R = (3*R + 1 + c*p3) >> 2
    cs.append(c)
    if c == 0:
        zeros += 1
        cur += 1
        if cur > longest:
            longest, longest_at = cur, s
    else:
        cur = 0
    if R == 0:
        print("R_s hit 0 at", s); break

cnt = Counter(cs)
print(f"s<={S}  time={time.time()-t0:.1f}s")
print(f"zeros={zeros}/{len(cs)} ({zeros/len(cs):.3f})  max zero-run={longest} ending at s={longest_at}")
print(f"c_s counts: {dict(sorted(cnt.items()))}")
# distribution of zero-run lengths
runs = []
cur = 0
for c in cs:
    if c == 0: cur += 1
    elif cur: runs.append(cur); cur = 0
if cur: runs.append(cur)
print("zero-run length histogram:", dict(sorted(Counter(runs).items())))
