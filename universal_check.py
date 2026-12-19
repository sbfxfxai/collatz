import random

random.seed(1)

# arbitrary a_r sequence: mix of 1,2,3 (a_r >= 1 always; occasional 3+ like real orbits)
S = 60
a = [0] + [random.choice([1,1,2,2,2,3,4]) for _ in range(S)]
A = [0]*(S+2)
for s in range(1, S+1):
    A[s] = A[s-1] + a[s]

# K_s exact
K = [0]*(S+2)
for s in range(1, S+1):
    K[s] = 3*K[s-1] + 2**A[s-1]

# R_s = (2^{-A_s} K_s) mod 3^s ; y1cand_s = (2^{A_s} R_s - K_s)/3^s
Rs, ys = [], []
for s in range(1, S+1):
    mod = 3**s
    R = (pow(pow(2, A[s], mod), -1, mod) * (K[s] % mod)) % mod
    Rs.append(R)
    num = (2**A[s])*R - K[s]
    assert num % mod == 0
    ys.append(num // mod)

# check 1: congruence 2^{a_s} R_s == 3 R_{s-1} + 1 + c_s 3^s, c_s integer
# check 2: y1cand_s - y1cand_{s-1} == 2^{A_{s-1}} c_s
print(" s |  a_s | congr_ok | c_s | y1diff / 2^{A_{s-1}} == c_s ?")
allok = True
for s in range(2, S+1):
    mod = 3**s
    lhs = pow(2, a[s], mod) * Rs[s-1] % mod
    rhs = (3*Rs[s-2] + 1) % mod
    ok = (lhs == rhs)
    if not ok: allok = False
    num = pow(2, a[s]) * Rs[s-1] - (3*Rs[s-2] + 1)
    assert num % mod == 0
    c = num // mod
    yd = ys[s-1] - ys[s-2]
    link = (yd == (2**A[s-1]) * c)
    if not link: allok = False
    if s <= 15 or c != 0 or not (ok and link):
        print(f"{s:2d} | {a[s]:3d} | {ok} | {c:3d} | link={link}  y1={ys[s-1]}")
print("ALL OK" if allok else "FAILURES FOUND")

# c_s range check: does c_s stay in {0..2^{a_s}-1} or can it be larger/negative?
cs = []
for s in range(2, S+1):
    mod = 3**s
    num = pow(2, a[s]) * Rs[s-1] - (3*Rs[s-2] + 1)
    cs.append(num // mod)
print("c_s min/max:", min(cs), max(cs), " a_s range:", min(a[2:]), max(a[2:]))
