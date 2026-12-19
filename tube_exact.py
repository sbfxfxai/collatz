import math
from math import ceil

alpha = math.log(2)/math.log(3)

def mech_delta(j):
    return ceil(j*alpha) - ceil((j-1)*alpha)

def altitude_profile(d, B):
    """Uniform measure over length-d words with k_j in [0,B] for all j.
    Returns time-averaged P(k_j = k). dp[k] = # prefixes at excess k."""
    # k ranges 0..B (survival needs >=0; cap B)
    dp = {0: 1}
    prof = [0]*(B+1); tot_words = 0
    # accumulate per-step counts for altitude profile
    step_counts = []
    for j in range(1, d+1):
        dj = mech_delta(j)
        nd = {}
        for k, cnt in dp.items():
            for v in (0,1):
                k2 = k + v - dj
                if 0 <= k2 <= B:
                    nd[k2] = nd.get(k2,0) + cnt
        dp = nd
        if not dp: break
        step_counts.append(dict(dp))
    # time-averaged altitude distribution over all (word, position) pairs
    tot = sum(sum(sc.values()) for sc in step_counts)
    prof = [0.0]*(B+1)
    for sc in step_counts:
        s = sum(sc.values())
        for k,c in sc.items(): prof[k] += c/s * (1/len(step_counts))
    # also final-step distribution
    return prof, dp, tot

for B in (5, 10, 15, 25):
    prof, dp, tot = altitude_profile(500, B)
    print(f"B={B:2d}: total confined words ~ {tot:.3e}")
    print("   altitude dist:", " ".join(f"{k}:{prof[k]:.3f}" for k in range(B+1) if prof[k]>0.005))
    print(f"   P(k=0)={prof[0]:.3f}  argmax k={max(range(B+1), key=lambda k: prof[k])}")

# unbounded survival words (k>=0 only): altitude profile
print("\n--- unbounded survival (k>=0), d=500 ---")
dp={0:1}; step_counts=[]
for j in range(1,501):
    dj=mech_delta(j); nd={}
    for k,cnt in dp.items():
        for v in (0,1):
            k2=k+v-dj
            if k2>=0: nd[k2]=nd.get(k2,0)+cnt
    dp=nd; step_counts.append(dict(dp))
B=max(max(sc) for sc in step_counts)
prof=[0.0]*(B+1)
for sc in step_counts:
    s=sum(sc.values())
    for k,c in sc.items(): prof[k]+=c/s/len(step_counts)
print("   dist:", " ".join(f"{k}:{prof[k]:.3f}" for k in range(B+1) if prof[k]>0.005))
print(f"   P(k=0)={prof[0]:.3f} argmax={max(range(B+1),key=lambda k:prof[k])} maxk_seen={B}")
