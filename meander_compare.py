import math, random
from collections import Counter

alpha = math.log(2)/math.log(3)

def mech_bits(D):
    out=[]; prev=0
    for j in range(1,D+1):
        c=math.ceil(j*alpha); out.append(c-prev); prev=c
    return out

def orbit_word_k(n, cap=3000):
    """parity word + k sequence + skeleton deltas for survival prefix."""
    x=n; v=[]; ks=[]
    for _ in range(cap):
        odd = x%2==1
        x = (3*x+1)//2 if odd else x//2
        v.append(1 if odd else 0)
        j=len(v); ks.append(sum(v)-math.ceil(j*alpha))
        if ks[-1]<0: return v[:-1], ks[:-1]
        if x==1: break
    return v, ks

def synth_meander_death(D, K, rng):
    """k-walk in [0,K] for D-1 steps then fatal step to k=-1.
    Returns word bits v and dk sequence."""
    d = mech_bits(D); k=0; v=[]; dk=[]
    for j in range(D-1):
        dj=d[j]
        nxt=[kk for kk in (k-dj, k+1-dj) if 0<=kk<=K]
        if not nxt: return None
        k2 = rng.choice(nxt)
        v.append(dj+(k2-k)); dk.append(k2-k); k=k2
    # fatal step D: need k'=-1 => v-d = -1-k => v = d-1-k; valid only if in {0,1}
    dj=d[D-1]
    # v_D - dj = -1 - k  => v_D = dj - 1 - k
    vf = dj - 1 - k
    if vf not in (0,1): return None
    v.append(vf); dk.append(-1-k)
    return v, dk

# ---- load record holders ----
recs=[]
for line in open('scan_tau_1e11.txt'):
    p=[s.strip() for s in line.split(':')]
    if len(p)==3:
        try: recs.append((int(p[0]),int(p[1])))
        except: pass
recs.sort(reverse=True)
top = recs[:60]   # tau>=~460
print("using top", len(top), "record holders, tau range", top[-1][0], "-", top[0][0])

orb_v=[]; orb_dk=[]; orb_k=[]
for t,n in top:
    v,ks = orbit_word_k(n)
    if len(v)>=380:
        orb_v.append(v); orb_k.append(ks)
        d = mech_bits(len(v)+1)
        orb_dk.append([v[j]-(d[j]- (math.ceil((j+1)*alpha)-math.ceil(j*alpha)) if False else 0) for j in range(len(v))])
# recompute dk properly: dk_j = k_j - k_{j-1}, k_0=0
def ks_to_dk(ks):
    out=[]; prev=0
    for k in ks: out.append(k-prev); prev=k
    return out
orb_dk=[]
for v,ks in zip(orb_v, orb_k):
    orb_dk.append(ks_to_dk([0]+ks))

# ---- synthetic conditioned meanders ----
rng = random.Random(2024)
syn_v=[]; syn_dk=[]
tries=0
while len(syn_v)<400 and tries<200000:
    tries+=1
    r = synth_meander_death(400, 15, rng)
    if r: syn_v.append(r[0]); syn_dk.append(r[1])
print("synthetic death-conditioned meanders:", len(syn_v))

def motif_profile(words,k):
    c=Counter(); tot=0
    for w in words:
        s=''.join(map(str,w))
        for i in range(len(s)-k+1): c[s[i:i+k]]+=1; tot+=1
    return c,tot

# ---- 1. motif enrichment v-alphabet, k=8 ----
L=8
co,to = motif_profile(orb_v,L); cs,ts = motif_profile(syn_v,L)
keys=set(co)|set(cs)
rows=[]
for m in keys:
    po=co.get(m,0)/to; ps=cs.get(m,0)/ts
    rows.append((po/max(ps,1e-12), m, co.get(m,0), cs.get(m,0)))
rows.sort(reverse=True)
print(f"\n=== v-motifs L={L}: enriched in ORBITS ===")
for r,m,a,b in rows[:10]: print(f"  {m}: orbit {a:4d} synth {b:5d} ratio {r:6.2f}")
missing = [(m,cs.get(m,0)) for m in cs if co.get(m,0)==0]
missing.sort(key=lambda x:-x[1])
print("MISSING in orbits (present in synth, count desc):")
for m,c in missing[:15]: print(f"  {m}: synth {c}")
rows.sort()
print("=== most DEPLETED in orbits ===")
for r,m,a,b in rows[:10]: print(f"  {m}: orbit {a:4d} synth {b:5d} ratio {r:6.2f}")

# ---- 2. dk-step alphabet stats ----
def dk_stats(dks):
    c=Counter(); tot=0
    for dk in dks:
        for x in dk: c[x]+=1; tot+=1
    return {k:c.get(k,0)/tot for k in (-1,0,1)}
print("\n=== dk distribution (P(-1),P(0),P(+1)) ===")
print("orbit :", {k:round(v,3) for k,v in dk_stats(orb_dk).items()})
print("synth :", {k:round(v,3) for k,v in dk_stats(syn_dk).items()})

# transition matrix P(dk_{j+1}|dk_j)
def dk_trans(dks):
    M=Counter(); 
    for dk in dks:
        for a,b in zip(dk,dk[1:]): M[(a,b)]+=1
    return M
Mo=dk_trans(orb_dk); Ms=dk_trans(syn_dk)
so=sum(Mo.values()); ss=sum(Ms.values())
print("\n=== dk transition P(next|cur) orbit vs synth ===")
for a in (-1,0,1):
    row_o=[Mo.get((a,b),0)/max(1,sum(Mo.get((a,x),0) for x in (-1,0,1))) for b in (-1,0,1)]
    row_s=[Ms.get((a,b),0)/max(1,sum(Ms.get((a,x),0) for x in (-1,0,1))) for b in (-1,0,1)]
    print(f"  dk={a:+d}: orbit {[round(x,3) for x in row_o]}  synth {[round(x,3) for x in row_s]}")

# autocorrelation of dk at lags 1..6
def dk_acf(dks, maxlag=6):
    import statistics
    allx=[x for dk in dks for x in dk]
    mean=sum(allx)/len(allx)
    var=sum((x-mean)**2 for x in allx)/len(allx)
    out=[]
    for lag in range(1,maxlag+1):
        num=den=0
        for dk in dks:
            for a,b in zip(dk,dk[lag:]):
                num+=(a-mean)*(b-mean); den+=1
        out.append(num/den/var if var>0 else 0)
    return out
print("\ndk autocorr orbit :", [round(x,3) for x in dk_acf(orb_dk)])
print("dk autocorr synth :", [round(x,3) for x in dk_acf(syn_dk)])

# ---- 3. k=0 visit stats / excursion heights ----
def kstats(ks_list):
    p0=[]; exc=[]; kmaxs=[]
    for ks in ks_list:
        kk=[0]+list(ks)
        p0.append(sum(1 for k in kk if k==0)/len(kk))
        kmaxs.append(max(kk))
        # excursion: max k between consecutive zeros
        cur=0; best=0
        for k in kk:
            if k==0:
                best=max(best,cur); cur=0
            else: cur=k
        exc.append(best)
    n=len(ks_list)
    return sum(p0)/n, sum(exc)/n, sum(kmaxs)/n
po,eo,mo = kstats(orb_k)
# synth ks: rebuild from dk cumulative
sk=[ [sum(d[:i+1]) for i in range(len(d))] for d in syn_dk]
ps,es,ms = kstats(sk)
print(f"\n=== k stats: P(k=0) orbit {po:.3f} synth {ps:.3f} | mean excursion orbit {eo:.2f} synth {es:.2f} | mean kmax orbit {mo:.2f} synth {ms:.2f}")
