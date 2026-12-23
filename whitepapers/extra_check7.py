import sys, random
sys.set_int_max_str_digits(0)
sys.path.insert(0,'.')
from math import log2, cos, sin, pi
from paper34_checks import mech,kseq,wrap
mu=log2(3)
# 1. empirical stats s<=10000 (fast recurrence, exact ints)
Nn=10000
R=0; z=0; n1=z1=n2=z2=0; run=0; maxrun=0; wr=0.0; wi=0.0; prevA=0
for s in range(1,Nn+1):
    A=(3**s).bit_length()-1; a=A-prevA; prevA=A
    c=(R+1)%2 if a==1 else ((-1)**(s+1)*(3*R+1))%4
    R=(3*R+1+c*3**s)//2**a
    if a==1: n1+=1; z1+=(c==0)
    else: n2+=1; z2+=(c==0)
    if c==0: z+=1; run+=1; maxrun=max(maxrun,run)
    else: run=0
    u=((R<<53)//3**s)/2**53
    wr+=cos(2*pi*u); wi+=sin(2*pi*u)
print("s<=%d: density c=0: %.4f (pred %.4f); P(c=0|a=1)=%.3f P(c=0|a=2)=%.3f; max zero-run=%d; Weyl |mean e(R_s/3^s)|=%.4f ; 1/sqrt(N)=%.4f"%(Nn,z/Nn,(3-mu)/4,z1/n1,z2/n2,maxrun,(wr*wr+wi*wi)**.5/Nn,Nn**-.5))
# 2. tau(n) = ceil(sigma*mu) = bit_length(3^sigma)
bad=0;cnt=0
for N in range(3,100001,2):
    n=N; A=0; w=0; j=0; tau=None; sigma=None
    # T-step orbit
    x=N
    while True:
        j+=1
        if x%2: x=(3*x+1)//2; w+=1
        else: x//=2
        if 3**w < 2**j: tau=j; break
        if j>2000: break
    # sigma_T via Syracuse
    n=N;A=0;s=0
    while s<2000:
        t=3*n+1;v=0
        while t%2==0: t//=2;v+=1
        A+=v;s+=1;n=t
        if 2**A>3**s: sigma=s;break
    if tau is None or sigma is None: continue
    cnt+=1
    if tau!=(3**sigma).bit_length(): bad+=1
print("tau(n) == bit_length(3^sigma_T(n)) for odd 3<=N<=1e5: tested %d, mismatches %d"%(cnt,bad))
# 3. c_s=0 iff 2^{a_s} | 3R_{s-1}+1 for arbitrary words
random.seed(11); bad=0;tot=0
for _ in range(2000):
    S=random.randint(2,40)
    a=[None]+[random.choice([1,2,3,4,5]) for _ in range(S)]
    A=[0]
    for v in a[1:]: A.append(A[-1]+v)
    K=kseq(A,S); R_,c=wrap(A,a,K,S)
    for s in range(1,S+1):
        tot+=1
        bad+= ((c[s]==0)!=((3*R_[s-1]+1)%2**a[s]==0))
        bad+= (not (0<=c[s]<2**a[s]))
print("random words: c_s=0 iff 2^a | 3R+1, and 0<=c_s<2^a: %d checks, %d failures"%(tot,bad))
