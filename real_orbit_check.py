import math

# Real orbit test: take odd iterates of a Collatz orbit, extract a_r = v_2(3y+1),
# build R_s / c_s / y1cand_s machinery, check y1cand_s == y_1 while y_{s+1} < 3^s.

def syracuse_orbit(y1, nsteps):
    ys = [y1]
    aa = []
    y = y1
    for _ in range(nsteps):
        t = 3*y + 1
        a = 0
        while t % 2 == 0:
            t //= 2; a += 1
        aa.append(a)
        y = t  # odd
        ys.append(y)
    return ys, aa

# pick a number with a decent odd-orbit: n=7 -> 7,11,17,13,5,1 cycle... use larger
# n = 1000003? just use a random-ish odd number with long orbit
y1 = 1597*2+1  # odd
ys, aa = syracuse_orbit(y1, 40)

S = 40
A = [0]*(S+2)
for s in range(1, S+1):
    A[s] = A[s-1] + aa[s-1]

K = [0]*(S+2)
for s in range(1, S+1):
    K[s] = 3*K[s-1] + 2**A[s-1]

print(" s | y_{s+1}      | 3^s        | m_s=(y-R)/3^s | y1cand_s == y1? | c_s")
allmatch = True
for s in range(1, S):
    mod = 3**s
    R = (pow(pow(2, A[s], mod), -1, mod) * (K[s] % mod)) % mod
    ynext = ys[s]  # y_{s+1}
    # y_{s+1} ≡ R_s mod 3^s ?
    congr = (ynext - R) % mod == 0
    m = (ynext - R)//mod if congr else None
    y1c = ((2**A[s])*R - K[s])//mod if congr else None
    match = (y1c == y1)
    # c_s for s>=2
    c = None
    if s >= 2:
        mod2 = 3**s
        Rprev = (pow(pow(2, A[s-1], 3**(s-1)), -1, 3**(s-1)) * (K[s-1] % 3**(s-1))) % 3**(s-1)
        num = pow(2, aa[s-1]) * R - (3*Rprev + 1)
        c = num // mod2 if num % mod2 == 0 else 'X'
    flag = "" if (congr and match) else "  <-- MISMATCH"
    if flag: allmatch = False
    if s <= 12 or flag:
        print(f"{s:2d} | {ynext:<12} | {3**s:<11} | m={m} | y1cand==y1: {match} | c={c}{flag}")
print("\nALL s: congruence+y1cand==y1:", allmatch)
