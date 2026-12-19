import math
from math import ceil

alpha = math.log(2)/math.log(3)

def mech_delta(j):
    return ceil(j*alpha) - ceil((j-1)*alpha)

def profiles_ending_at(d, B, target_end):
    """Altitude profile over length-d survivors ENDING at k=target_end.
    Weight each (word,position) by whether the FULL word ends at target."""
    dp = {0:1}
    # forward pass storing snapshots is heavy; instead do forward DP then
    # backward DP for ending constraint. Simpler: enumerate paths ending at target
    # via forward DP keeping full count, then recompute altitude profile restricted
    # to paths that end at target: need forward counts f[j][k] and backward counts b[j][k].
    K = B
    f = [{0:1}]
    for j in range(1,d+1):
        dj=mech_delta(j); nd={}
        for k,c in f[-1].items():
            for v in (0,1):
                k2=k+v-dj
                if 0<=k2<=K: nd[k2]=nd.get(k2,0)+c
        f.append(nd)
    # backward: b[j][k] = # completions from state k at step j to end at target at step d
    b = [dict() for _ in range(d+1)]
    b[d] = {target_end:1}
    for j in range(d,0,-1):
        dj=mech_delta(j)
        for k in range(K+1):
            tot=0
            for v in (0,1):
                k2=k+v-dj
                if 0<=k2<=K and k2 in b[j]:
                    tot += b[j][k2]
            if tot: b[j-1][k]=tot
    # altitude profile: sum over j,k of f[j-1][k]*b[j][k_next]... approximate by
    # weighting each step's states by #paths-through = f[j][k]*b[j][k]
    prof=[0.0]*(K+1); tot=0
    for j in range(1,d+1):
        dj=mech_delta(j)
        for k,cnt in f[j].items():
            ways = cnt * b[j].get(k,0)
            if ways:
                prof[k]+=ways; tot+=ways
    if tot==0: return None
    return [p/tot for p in prof]

for B in (15,):
    for target in (0, 3, 5):
        prof = profiles_ending_at(400, B, target)
        if prof is None:
            print(f"B={B} end={target}: no paths"); continue
        print(f"B={B} end@k={target}: P(k)=", " ".join(f"{k}:{prof[k]:.3f}" for k in range(B+1) if prof[k]>0.005))
        print(f"   P(k=0)={prof[0]:.3f} argmax={max(range(B+1),key=lambda k:prof[k])}")
