import math, random

alpha = math.log(2)/math.log(3)          # log_3 2
log2_3 = math.log2(3)                   # ~1.58496

def syracuse_a(y):
    """a = v_2(3y+1); returns (a, next_odd)."""
    t = 3*y + 1
    a = 0
    while t % 2 == 0:
        t //= 2; a += 1
    return a, t

def orbit_check(n, steps=2000):
    """Simulate accelerated orbit; record parity word survival and
    Syracuse a_r / A_s partial sums. Verify:
      survival (k_j>=0)  <=>  A_s <= s*log2_3  for all s."""
    # accelerated orbit
    x = n; v = []
    for _ in range(steps):
        odd = x % 2 == 1
        x = (3*x+1)//2 if odd else x//2
        v.append(1 if odd else 0)
        if x == 1: break
    # parity survival prefix
    w = 0; tau = None
    for j,bit in enumerate(v, start=1):
        w += bit
        if w - math.ceil(j*alpha) < 0:
            tau = j; break
    # syracuse sequence from odd part: collect odd iterates
    # y_1 = odd part reached; simplest: run syracuse from first odd value
    # find first odd value in orbit
    x = n
    while x % 2 == 0: x //= 2
    # now x odd = y_1 candidate; but parity word indexing: use odd iterates of T-orbit
    # collect odd values encountered
    odds = []
    x = n
    for _ in range(steps*3):
        if x % 2 == 1: odds.append(x)
        x = (3*x+1)//2 if x%2==1 else x//2
        if x == 1 or len(odds) > 400: break
    # a_r between consecutive odd iterates of the T-orbit:
    # T-orbit odd values y_s; between y_s and y_{s+1}: one odd step + evens
    # a_s = v_2(3*y_s+1)
    A = 0; viol = []
    s = 0
    for i in range(len(odds)-1):
        a, _ = syracuse_a(odds[i])
        A += a; s += 1
        if A > s*log2_3 + 1e-9:
            viol.append((s, A, s*log2_3))
            break
    return tau, viol[:1], odds[:5]

# test on delay records + random n
recs=[]
for line in open('scan_tau_1e11.txt'):
    p=[s.strip() for s in line.split(':')]
    if len(p)==3:
        try:recs.append((int(p[0]),int(p[1])))
        except:pass
records=[n for t,n in recs if t>=300][:10]
print("record holders: tau vs first A_s violation step")
for t,n in [(t,n) for t,n in recs if t>=300][:10]:
    tau, viol, _ = orbit_check(n)
    print(f"  n={n} tau={t} computed_tau={tau} first_A_violation={viol}")

# random small n
print("\nrandom n<=1000: check survival-prefix consistency")
bad=0
for n in range(3,1000,2):
    tau, viol, _ = orbit_check(n, steps=400)
    # tau should equal first j with k_j<0; A_s violation should occur ~ same time
    # (different time coordinates; just check violation exists iff orbit dies)
    if tau is not None and not viol:
        bad+=1
print("orbits with tau but no A-violation found in window:", bad)
