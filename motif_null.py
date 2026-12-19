import math, random
from collections import Counter

alpha = math.log(2)/math.log(3)

def mech_bits(D):
    out = []
    prev = 0
    for j in range(1, D+1):
        c = math.ceil(j*alpha)
        out.append(c - prev)
        prev = c
    return out  # delta_j for step j (1-indexed), j=1..D

def synth_survivor(D, q=0.63, rng=None):
    """Generate a word surviving D steps: k>=0 throughout.
    delta_j = mech bit; v_j free except forced when delta=1,k=0."""
    d = mech_bits(D)
    k = 0; w = []
    for j in range(D):
        dj = d[j]
        if dj == 1 and k == 0:
            v = 1  # forced: v=0 would give k=-1
        else:
            v = 1 if rng.random() < q else 0
        # apply: dk = v - dj  (v=1,d=0 -> +1 ; v=0,d=1 -> -1 ; else 0)
        k += v - dj
        if k < 0:
            return None
        w.append(v)
    return ''.join(map(str, w)), k  # return word and final k

def synth_tightrope(D, kmax_allowed, q=0.63, rng=None):
    """Survival word conditioned on staying in strip [0, kmax_allowed]."""
    d = mech_bits(D)
    k = 0; w = []
    for j in range(D):
        dj = d[j]
        # allowed v values: those keeping 0 <= k+dk <= kmax
        cands = []
        for v in (0, 1):
            dk = v - dj
            if 0 <= k + dk <= kmax_allowed:
                cands.append(v)
        if not cands:
            return None
        # prefer v that doesn't push k to ceiling; weight by q
        if len(cands) == 1:
            v = cands[0]
        else:
            v = cands[0] if rng.random() < q else cands[1]
        k += v - dj
        w.append(v)
    return ''.join(map(str, w))

def parity_word(n, cap=2000):
    x = n; w = []
    for _ in range(cap):
        odd = x % 2 == 1
        x = (3*x+1)//2 if odd else x//2
        w.append(1 if odd else 0)
        if sum(w) - math.ceil(len(w)*alpha) < 0:
            return w[:-1]
        if x == 1: break
    return w

# load record holders tau>=400
recs = []
for line in open('scan_tau_1e11.txt'):
    p = [s.strip() for s in line.split(':')]
    if len(p) == 3:
        try: recs.append((int(p[0]), int(p[1])))
        except: pass
words_orbit = []
for t, n in recs:
    if t >= 400:
        w = parity_word(n)
        if len(w) >= 380:
            words_orbit.append(''.join(map(str, w)))
print("orbit words (tau>=400, len>=380):", len(words_orbit))

rng = random.Random(999)
D = 400
words_synth = []
tries = 0
# tightrope null: k confined to [0,15], matching observed orbit k_max
while len(words_synth) < 300 and tries < 60000:
    tries += 1
    w = synth_tightrope(D, kmax_allowed=15, q=0.60, rng=rng)
    if w: words_synth.append(w)
print("synthetic tightrope survivors:", len(words_synth), "in", tries, "tries")

def motif_profile(words, k):
    c = Counter(); tot = 0
    for w in words:
        for i in range(len(w)-k+1):
            c[w[i:i+k]] += 1; tot += 1
    return c, tot

for k in (8, 12):
    co, to = motif_profile(words_orbit, k)
    cs, ts = motif_profile(words_synth, k)
    keys = set(co) | set(cs)
    tv = sum(abs(co.get(x,0)/to - cs.get(x,0)/ts) for x in keys)/2
    print(f"\n=== k={k}: orbit-vs-synthetic total variation = {tv:.4f} ===")
    # most over/under-represented motifs in orbit words
    rows = []
    for m in keys:
        po = co.get(m,0)/to; ps = cs.get(m,0)/ts
        if ps > 0:
            rows.append((po/ps, m, co.get(m,0), cs.get(m,0)))
    rows.sort(reverse=True)
    print("most ENRICHED in orbit words:")
    for r, m, a, b in rows[:8]:
        print(f"  {m}: orbit {a:5d} synth {b:5d} ratio {r:5.2f}")
    rows.sort()
    print("most DEPLETED in orbit words:")
    for r, m, a, b in rows[:8]:
        print(f"  {m}: orbit {a:5d} synth {b:5d} ratio {r:5.2f}")
