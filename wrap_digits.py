import math

log2_3 = math.log2(3)

def Afun(s, shift=0):
    return math.floor(s*log2_3 + 1e-12) - shift

for shift in [0, 1, 2, 3, 5, 8]:
    S = 300
    # incremental: K_s = 3 K_{s-1} + 2^{A_{s-1}}, track K mod 3^s
    Kmod = 0  # K_0 = 0
    Rs = []
    cs = []
    ok = True
    for s in range(1, S+1):
        mod = 3**s
        a_s = Afun(s, shift) - Afun(s-1, shift)
        # K_s mod 3^s = (3*(K_{s-1} mod 3^{s-1}) + 2^{A_{s-1}}) mod 3^s
        Aprev = Afun(s-1, shift) if s > 1 else 0
        Kmod = (3*Kmod + pow(2, Aprev)) % mod
        As = Afun(s, shift)
        inv = pow(pow(2, As, mod), -1, mod)
        R = (inv * Kmod) % mod
        Rs.append(R)
        if s >= 2:
            a_prev = Afun(s-1, shift) - Afun(s-2, shift)
            Rprev = Rs[-2]
            # verify congruence 2^{a_s} R_s == 3 R_{s-1} + 1 (mod 3^s)
            lhs = pow(2, a_s, mod) * R % mod
            rhs = (3*Rprev + 1) % mod
            if lhs != rhs:
                ok = False
                print(f"shift={shift} s={s}: CONGRUENCE FAIL")
                break
            num = pow(2, a_s) * R - (3*Rprev + 1)
            c = num // (3**s)
            assert num % (3**s) == 0
            cs.append(c)
    if ok:
        from collections import Counter
        cnt = Counter(cs)
        zeros = cnt.get(0, 0)
        # longest run of c_s = 0
        longest = cur = 0
        for c in cs:
            cur = cur+1 if c == 0 else 0
            longest = max(longest, cur)
        print(f"shift={shift}: s<=300  congruence OK | c_s counts {dict(sorted(cnt.items()))} | "
              f"zeros={zeros}/{len(cs)} | longest c=0 run={longest}")
