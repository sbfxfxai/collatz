import math, random
from collections import Counter

alpha = math.log(2)/math.log(3)

def mech_bits(D):
    out=[]; prev=0
    for j in range(1,D+1):
        c=math.ceil(j*alpha); out.append(c-prev); prev=c
    return out

def orbit_word_k(n, cap=3000):
    x=n; v=[]; ks=[]
    for _ in range(cap):
        odd=x%2==1
        x=(3*x+1)//2 if odd else x//2
        v.append(1 if odd else 0)
        j=len(v); ks.append(sum(v)-math.ceil(j*alpha))
        if ks[-1]<0: return v[:-1],ks[:-1]
        if x==1: break
    return v,ks

def synth_meander(D,K,rng):
    d=mech_bits(D); k=0; v=[]; ks=[0]
    for j in range(D-1):
        dj=d[j]
        nxt=[kk for kk in (k-dj,k+1-dj) if 0<=kk<=K]
        if not nxt: return None
        k2=rng.choice(nxt); v.append(dj+(k2-k)); k=k2; ks.append(k)
    return v,ks

# load top record holders
recs=[]
for line in open('scan_tau_1e11.txt'):
    p=[s.strip() for s in line.split(':')]
    if len(p)==3:
        try: recs.append((int(p[0]),int(p[1])))
        except: pass
recs.sort(reverse=True)
orbit=[]
for t,n in recs[:60]:
    v,ks=orbit_word_k(n)
    if len(v)>=380: orbit.append((v,ks))
print("orbit words:",len(orbit))

rng=random.Random(777)
synth=[]
tries=0
while len(synth)<300 and tries<200000:
    tries+=1
    r=synth_meander(400,15,rng)
    if r: synth.append(r)
print("synth words:",len(synth))

# ---- 1. k-profile along orbit: decile means ----
def kprofile(words):
    D=min(len(ks) for _,ks in words)
    dec=[[] for _ in range(10)]
    for _,ks in words:
        for i in range(D):
            dec[min(9,int(10*i/D))].append(ks[i])
    return [sum(x)/len(x) for x in dec]
po=kprofile(orbit); ps=kprofile(synth)
print("\nk-profile by decile (orbit vs synth):")
for i in range(10): print(f"  decile {i}: orbit {po[i]:5.2f}  synth {ps[i]:5.2f}")

# P(k=0) by half
def pzero_half(words):
    h1=[];h2=[]
    for _,ks in words:
        kk=[0]+list(ks); m=len(kk)//2
        h1.append(sum(1 for k in kk[:m] if k==0)/m)
        h2.append(sum(1 for k in kk[m:] if k==0)/(len(kk)-m))
    return sum(h1)/len(h1), sum(h2)/len(h2)
o1,o2=pzero_half(orbit); s1,s2=pzero_half(synth)
print(f"P(k=0) first half: orbit {o1:.3f} synth {s1:.3f} | second half: orbit {o2:.3f} synth {s2:.3f}")

# ---- 2. run stats by half: max 0-run and 1-run ----
def maxruns(v):
    mz=mo=cz=co=0
    for ch in v:
        if ch==0: cz+=1;co=0
        else: co+=1;cz=0
        mz=max(mz,cz);mo=max(mo,co)
    return mz,mo
def half_runs(words):
    r1=[];r2=[]
    for v,_ in words:
        m=len(v)//2
        r1.append(maxruns(v[:m])); r2.append(maxruns(v[m:]))
    return r1,r2
o1r,o2r=half_runs(orbit); s1r,s2r=half_runs(synth)
for nm,rr in [("orbit1",o1r),("orbit2",o2r),("synth1",s1r),("synth2",s2r)]:
    mz=sum(a for a,b in rr)/len(rr); mo=sum(b for a,b in rr)/len(rr)
    print(f"{nm}: mean max0run={mz:.1f} mean max1run={mo:.1f}")

# ---- 3. excursion lengths between k=0 visits ----
def excursions(ks):
    kk=[0]+list(ks); exc=[]; cur=0
    for k in kk:
        if k==0:
            if cur>0 or exc: exc.append(cur)
            cur=0
        else: cur+=1
    return [e for e in exc if e>0]
oe=[e for _,ks in orbit for e in excursions(ks)]
se=[e for _,ks in synth for e in excursions(ks)]
print(f"\nexcursions: orbit n={len(oe)} mean={sum(oe)/len(oe):.1f} median={sorted(oe)[len(oe)//2]} max={max(oe)}")
print(f"            synth n={len(se)} mean={sum(se)/len(se):.1f} median={sorted(se)[len(se)//2]} max={max(se)}")
oc=Counter(oe); sc=Counter(se)
print("orbit excursion-length dist (len:count) first 15:", sorted(oc.items())[:15])
print("synth excursion-length dist first 15:", sorted(sc.items())[:15])

# ---- 4. return-time / k=0 hitting: distribution of k values visited (histogram) ----
def khist(words,B=15):
    c=Counter()
    for _,ks in words:
        for k in [0]+list(ks): c[min(k,B)]+=1
    t=sum(c.values())
    return [c.get(i,0)/t for i in range(B+1)]
ko=khist(orbit); ks_=khist(synth)
print("\nk-hist orbit :", [round(x,3) for x in ko])
print("k-hist synth :", [round(x,3) for x in ks_])
