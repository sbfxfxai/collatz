import math
from collections import Counter

alpha = math.log(2)/math.log(3)

def parity_survives(r, m):
    """Does residue r mod 2^m have non-contractive prefixes for j=1..m?
    Simulate integer orbit of r for m steps (parity prefix correct)."""
    x = r; w = 0
    for j in range(1, m+1):
        if x % 2 == 1:
            x = (3*x+1)//2; w += 1
        else:
            x //= 2
        if w - math.ceil(j*alpha) < 0:
            return False
    return True

def build_E(m):
    M = 1 << m
    return [r for r in range(M) if parity_survives(r, m)]

# ---- load record holders (min_n per tau) ----
recs = []
for line in open('scan_tau_1e11.txt'):
    p = [s.strip() for s in line.split(':')]
    if len(p) == 3:
        try: recs.append((int(p[0]), int(p[1])))
        except: pass
recs.sort()
records = [n for t,n in recs if t >= 200]   # ~176 delay records
print("record holders tau>=200:", len(records))

# sanity: all odd? all n==3 mod4?
print("all odd:", all(n%2==1 for n in records))
print("all n==3 mod4:", all(n%4==3 for n in records))
print("n mod8 dist:", Counter(n%8 for n in records))

# ---- v_2(n+1) distribution vs geometric ----
def v2(x):
    c=0
    while x%2==0: x//=2; c+=1
    return c
lv = Counter(v2(n+1) for n in records)
print("\nv_2(n+1) distribution (record holders):")
tot=len(records)
for L in sorted(lv):
    # geometric null conditioned L>=2: P(L)=2^{-(L-1)}
    null = 2.0**(-(L-1))
    print(f"  L={L:2d}: count {lv[L]:3d} ({lv[L]/tot:.3f})   geom-null {null:.3f}")

# ---- E_m occupancy ----
for m in (10, 12, 14, 16, 18):
    E = build_E(m)
    frac = len(E)/(1<<m)
    # map record residues into E; rank statistic
    Eset = set(E); Esorted = sorted(E)
    rank_of = {r:i for i,r in enumerate(Esorted)}
    hits = []
    missing = 0
    for n in records:
        r = n % (1<<m)
        if r in Eset: hits.append(rank_of[r])
        else: missing += 1
    print(f"\nm={m}: |E_m|={len(E)} ({frac:.4f} of residues); records inside E_m: {len(hits)}/{len(records)} (missing={missing})")
    if hits:
        # uniformity: decile counts of rank/|E|
        dec = Counter(min(9, int(10*h/len(Esorted))) for h in hits)
        print("   rank deciles:", [dec.get(i,0) for i in range(10)], " expected ~", len(hits)//10)
        # distance to nearest -1 tail: min over records of (2^m-1 - r)? and v2(n+1) already covered
        # clustering near top of E ordering: mean normalized rank
        print(f"   mean normalized rank: {sum(h/len(Esorted) for h in hits)/len(hits):.3f} (0.5=uniform)")
