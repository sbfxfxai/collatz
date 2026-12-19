import math
from collections import Counter

log2_3 = math.log2(3)
def Afun(s): return math.floor(s*log2_3 + 1e-12)

S = 10000
R = 2; p3 = 3
a_prev = None
joint = Counter()
seq = []  # (s, a_s, c_s, R_s)
for s in range(2, S+1):
    p3 *= 3
    a_s = Afun(s) - Afun(s-1)
    if a_s == 1:
        c = (R + 1) & 1
        R = (3*R + 1 + c*p3) >> 1
    else:
        c = ((-1)**(s+1) * (3*R + 1)) & 3
        R = (3*R + 1 + c*p3) >> 2
    joint[(a_s, c == 0)] += 1
    seq.append((s, a_s, c, R))

print("P(c=0 | a=1):", joint[(1,True)]/(joint[(1,True)]+joint[(1,False)]))
print("P(c=0 | a=2):", joint[(2,True)]/(joint[(2,True)]+joint[(2,False)]))

# examine the longest zero-run: does R stay bounded or grow linearly?
# find longest run
best = cur_start = None
cur = 0
for i,(s,a,c,R) in enumerate(seq):
    if c == 0:
        if cur == 0: cur_start = i
        cur += 1
        if best is None or cur > best[0]: best = (cur, cur_start)
    else: cur = 0
L, st = best
print(f"\nlongest zero-run: {L} steps starting s={seq[st][0]}")
for s,a,c,R in seq[st-1:st+L+3]:
    print(f"  s={s} a={a} c={c} R={R}  R/3^s={R/3**s:.3e}  log10R={math.log10(R):.1f}")
