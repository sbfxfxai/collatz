import math, random
from collections import Counter

alpha = math.log(2)/math.log(3)

def mech_bits(D):
    out = []; prev = 0
    for j in range(1, D+1):
        c = math.ceil(j*alpha); out.append(c - prev); prev = c
    return out

def synth_walk(D, K=15, rng=None, mode='uniform'):
    """Sample k-walk on [0,K] then derive word v_j = delta_j + (k_j - k_{j-1}).
    At state (k, delta): allowed next k' in {k-delta, k+1-delta} ∩ [0,K]."""
    d = mech_bits(D); k = 0; w = []; ks = [0]
    for j in range(D):
        dj = d[j]
        nxt = [kk for kk in (k - dj, k + 1 - dj) if 0 <= kk <= K]
        if not nxt: return None
        if mode == 'uniform':
            k2 = rng.choice(nxt)
        else:  # mid-seeking: prefer moves toward K/2
            k2 = min(nxt, key=lambda kk: abs(kk - K/2)) if rng.random() < 0.7 else rng.choice(nxt)
        w.append(dj + (k2 - k))
        k = k2; ks.append(k)
    return ''.join(map(str, w)), ks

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

def motif_profile(words, k):
    c = Counter(); tot = 0
    for w in words:
        for i in range(len(w)-k+1):
            c[w[i:i+k]] += 1; tot += 1
    return c, tot

def avg_runlen(words):
    tot_runs=0; tot_len=0; ge5=0; ge8=0
    for w in words:
        cur=w[0]; n=1
        for ch in w[1:]:
            if ch==cur: n+=1
            else:
                tot_runs+=1; tot_len+=n
                if n>=5: ge5+=1
                if n>=8: ge8+=1
                cur=ch; n=1
        tot_runs+=1; tot_len+=n
        if n>=5: ge5+=1
        if n>=8: ge8+=1
    return tot_len/tot_runs, ge5/tot_runs, ge8/tot_runs

def khist(ks, B=15):
    c = Counter(min(k,B) for k in ks); tot = sum(c.values())
    return [c.get(i,0)/tot for i in range(B+1)]

# orbit words
recs = []
for line in open('scan_tau_1e11.txt'):
    p=[s.strip() for s in line.split(':')]
    if len(p)==3:
        try: recs.append((int(p[0]),int(p[1])))
        except: pass
orbit = []
for t,n in recs:
    if t>=400:
        w,ks = parity_word_k(n)
        if len(w)>=380: orbit.append(w)
print("orbit top words:", len(orbit))

rng = random.Random(31337)
for mode in ('uniform','mid'):
    synth = []
    tries=0
    while len(synth)<200 and tries<80000:
        tries+=1
        r = synth_walk(400, 15, rng, mode)
        if r: synth.append(r[0])
    mr,g5,g8 = avg_runlen(synth)
    # k-hist needs ks; resample storing ks
    synthk = []
    tries=0
    while len(synthk)<100 and tries<80000:
        tries+=1
        r = synth_walk(400,15,rng,mode)
        if r: synthk.append(r[1])
    kh = [sum(khist(ks)[i] for ks in synthk)/len(synthk) for i in range(6)]
    for k in (8,12):
        co,to = motif_profile(orbit,k); cs,ts = motif_profile(synth,k)
        keys=set(co)|set(cs)
        tv = sum(abs(co.get(x,0)/to - cs.get(x,0)/ts) for x in keys)/2
        print(f"mode={mode} k={k}: TV={tv:.4f}  synth meanrun={mr:.2f} P>=5={g5:.3f} P>=8={g8:.3f} khist0-5={['%.2f'%x for x in kh]}")
