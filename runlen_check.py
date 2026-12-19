import math, random
from collections import Counter

alpha = math.log(2)/math.log(3)

def mech_bits(D):
    out = []; prev = 0
    for j in range(1, D+1):
        c = math.ceil(j*alpha); out.append(c - prev); prev = c
    return out

def synth_tightrope(D, kmax_allowed, q, rng):
    d = mech_bits(D); k = 0; w = []; ks = []
    for j in range(D):
        dj = d[j]; cands = []
        for v in (0,1):
            if 0 <= k + v - dj <= kmax_allowed: cands.append(v)
        if not cands: return None
        v = cands[0] if len(cands)==1 else (cands[0] if rng.random()<q else cands[1])
        k += v - dj; w.append(v); ks.append(k)
    return ''.join(map(str,w)), ks

def parity_word_k(n, cap=2000):
    x = n; w = []; ks = []
    for _ in range(cap):
        odd = x%2==1
        x = (3*x+1)//2 if odd else x//2
        w.append(1 if odd else 0)
        j = len(w)
        ks.append(sum(w) - math.ceil(j*alpha))
        if ks[-1] < 0: return ''.join(map(str,w[:-1])), ks[:-1]
        if x == 1: break
    return ''.join(map(str,w)), ks

def runlen_hist(word):
    c = Counter(); cur = word[0]; n = 1
    for ch in word[1:]:
        if ch == cur: n += 1
        else: c[(cur,n)] += 1; cur = ch; n = 1
    c[(cur,n)] += 1
    return c

def khist(ks, B=15):
    c = Counter(min(k,B) for k in ks)
    tot = sum(c.values())
    return [c.get(i,0)/tot for i in range(B+1)]

# orbit words tau in [100,150) as "generic orbit" sample, and tau>=400 top
recs = []
for line in open('scan_tau_1e11.txt'):
    p = [s.strip() for s in line.split(':')]
    if len(p)==3:
        try: recs.append((int(p[0]), int(p[1])))
        except: pass

# need many mid-tau orbits: scan n<=2e7 for tau in [100,160)
random.seed(7)
mid_words = []; top_words = []
tries = 0
while len(mid_words) < 120 and tries < 3000000:
    tries += 1
    n = random.randint(2, 20_000_000)
    w, ks = parity_word_k(n)
    L = len(w)
    if 100 <= L < 160:
        mid_words.append((w, ks))
for t,n in recs:
    if t >= 400:
        w, ks = parity_word_k(n)
        if len(w) >= 380: top_words.append((w, ks))
print("mid orbit words:", len(mid_words), " top:", len(top_words))

# synthetic tightrope at D=130 (match mid) and D=400 (match top)
rng = random.Random(4242)
synth130 = []; synth400 = []
while len(synth130) < 150:
    r = synth_tightrope(130, 15, 0.63, rng)
    if r: synth130.append(r)
while len(synth400) < 150:
    r = synth_tightrope(400, 15, 0.63, rng)
    if r: synth400.append(r)

def avg_runlen(words):
    # mean run length overall + P(run>=5), P(run>=8)
    tot_runs = 0; tot_len = 0; ge5 = 0; ge8 = 0
    for w,_ in words:
        cur = w[0]; n = 1
        for ch in w[1:]:
            if ch == cur: n += 1
            else:
                tot_runs += 1; tot_len += n
                if n >= 5: ge5 += 1
                if n >= 8: ge8 += 1
                cur = ch; n = 1
        tot_runs += 1; tot_len += n
        if n >= 5: ge5 += 1
        if n >= 8: ge8 += 1
    return tot_len/tot_runs, ge5/tot_runs, ge8/tot_runs

def avg_kh(words):
    B = 15
    acc = [0.0]*(B+1); cnt = 0
    for _, ks in words:
        h = khist(ks, B); cnt += 1
        for i in range(B+1): acc[i] += h[i]
    return [a/cnt for a in acc]

for name, words in [("orbit mid (tau~130)", mid_words), ("synth tightrope D=130", [(w,ks) for w,ks in synth130]),
                    ("orbit top (tau~400+)", top_words), ("synth tightrope D=400", [(w,ks) for w,ks in synth400])]:
    mr, g5, g8 = avg_runlen(words)
    kh = avg_kh(words)
    print(f"{name:28s} meanrun={mr:.2f} P(run>=5)={g5:.3f} P(run>=8)={g8:.3f}  k-hist[0:6]={['%.2f'%x for x in kh[:6]]}")
