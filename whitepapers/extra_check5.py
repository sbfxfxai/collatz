import sys
sys.set_int_max_str_digits(0)
sys.path.insert(0,'.')
from paper34_checks import kseq,wrap
# Lemma: if c_s=0 for all s>S0 then y*:=y1^(S0) satisfies 2^{A_s} | 3^s y*+K_s for every s>=1.
# Test on real orbits (c_s=0 eventually) for s=1..S: divisibility holds, including s<S0.
for N in (27,871,77671,12235060455,989345275647):
    S=250; n=N; w=[]
    for _ in range(S):
        t=3*n+1; v=0
        while t%2==0: t//=2; v+=1
        w.append(v); n=t
    A=[0]
    for x in w: A.append(A[-1]+x)
    a=[None]+w; K=kseq(A,S); R,c=wrap(A,a,K,S)
    S0=max(s for s in range(1,S+1) if c[s]!=0)
    y=(2**A[S0]*R[S0]-K[S0])//3**S0
    ok=all((3**s*y+K[s])%2**A[s]==0 for s in range(1,S+1))
    print(N,S0,y==N,ok)
