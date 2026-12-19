import math, random
from collections import Counter

alpha = math.log(2)/math.log(3)

def parity_word(n, cap=2000):
    x = n; w = []
    for _ in range(cap):
        if x % 2 == 1:
            x = (3*x+1)//2; w.append(1)
        else:
            x //= 2; w.append(0)
        # survival check: k_j = w_j - ceil(j a) >= 0
        j = len(w)
        if sum(w) - math.ceil(j*alpha) < 0:
            return w[:-1]  # survival prefix (exclude fatal step)
        if x == 1: break
    return w

def load_records():
    recs = []
    for line in open('scan_tau_1e11.txt'):
        p = [s.strip() for s in line.split(':')]
        if len(p) == 3:
            try: recs.append((int(p[0]), int(p[1])))
            except: pass
    return recs

# top record holders tau>=400
recs = [r for r in load_records() if r[0] >= 400]
print("record holders tau>=400:", len(recs))

words_top = []
for t, n in recs:
    w = parity_word(n)
    if len(w) >= 300:
        words_top.append(''.join(map(str, w)))
print("usable top words:", len(words_top))

# generic long survivors: random n <= 2e9, keep tau>=60
random.seed(12345)
words_gen = []
tries = 0
while len(words_gen) < 200 and tries < 400000:
    tries += 1
    n = random.randint(2, 2_000_000_000)
    w = parity_word(n)
    if len(w) >= 60:
        words_gen.append(''.join(map(str, w)))
print("generic tau>=60 words:", len(words_gen), "after", tries, "tries")

def motif_profile(words, k):
    c = Counter()
    tot = 0
    for w in words:
        for i in range(len(w)-k+1):
            c[w[i:i+k]] += 1; tot += 1
    return c, tot

for k in (8, 12):
    ct, tt = motif_profile(words_top, k)
    cg, tg = motif_profile(words_gen, k)
    print(f"\n=== k={k} ===")
    print("TOP record-holder motifs:")
    for m, cnt in ct.most_common(10):
        # expected under generic profile (scaled)
        exp = cg.get(m, 0) / tg * tt if tg else 0
        print(f"  {m}: {cnt:6d}  (generic-expected {exp:7.1f}, ratio {cnt/max(exp,1e-9):5.2f})")
    # chi-square-ish divergence: total variation on shared motifs
    keys = set(ct) | set(cg)
    tv = sum(abs(ct.get(x,0)/tt - cg.get(x,0)/tg) for x in keys)/2
    print(f"  total-variation distance top-vs-generic: {tv:.4f}")
    # zero-run stats: longest run of 0s and 1s
    def runs(w):
        z=o=0; mz=mo=0; cz=co=0
        for ch in w:
            if ch=='0': cz+=1; co=0
            else: co+=1; cz=0
            mz=max(mz,cz); mo=max(mo,co)
        return mz,mo
    zt = [runs(w) for w in words_top]; zg = [runs(w) for w in words_gen]
    print(f"  max 0-run: top mean {sum(a for a,b in zt)/len(zt):.1f} max {max(a for a,b in zt)} | gen mean {sum(a for a,b in zg)/len(zg):.1f} max {max(a for a,b in zg)}")
    print(f"  max 1-run: top mean {sum(b for a,b in zt)/len(zt):.1f} max {max(b for a,b in zt)} | gen mean {sum(b for a,b in zg)/len(zg):.1f} max {max(b for a,b in zg)}")
