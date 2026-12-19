import math
from collections import Counter

log2_3 = math.log2(3)

def run(Afun, S=300, label=""):
    Kmod = 0
    prevR = None
    cs = []
    minA = min(Afun(s) for s in range(1, S+1))
    if minA < 1:
        print(f"{label}: A_s < 1 early, skip")
        return
    for s in range(1, S+1):
        mod = 3**s
        a_s = Afun(s) - Afun(s-1)
        if a_s < 1:
            print(f"{label}: a_{s}={a_s} <1 at s={s}, invalid word")
            return
        Aprev = Afun(s-1) if s > 1 else 0
        Kmod = (3*Kmod + pow(2, Aprev)) % mod
        As = Afun(s)
        R = (pow(pow(2, As, mod), -1, mod) * Kmod) % mod
        if s >= 2:
            num = pow(2, a_s) * R - (3*prevR + 1)
            assert num % mod == 0, f"{label} s={s} congruence fail"
            cs.append(num // mod)
        prevR = R
    cnt = Counter(cs)
    longest = cur = 0
    for c in cs:
        cur = cur+1 if c == 0 else 0
        longest = max(longest, cur)
    print(f"{label}: zeros={cnt.get(0,0)}/{len(cs)} longest0={longest} counts={dict(sorted(cnt.items()))}")

run(lambda s: math.floor(s*log2_3 + 1e-12), label="floor(s*l23)")
run(lambda s: math.floor(s*log2_3 + 0.5 + 1e-12), label="floor(s*l23+0.5)")
run(lambda s: math.ceil(s*log2_3 - 1e-12), label="ceil(s*l23)")
run(lambda s: math.floor(s*log2_3) + (1 if s % 7 == 0 else 0), label="floor+bump@7")
run(lambda s: math.floor(s*log2_3) - (1 if s % 5 == 3 else 0), label="floor-dip@5 (if valid)")
