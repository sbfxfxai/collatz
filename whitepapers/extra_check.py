import sys
sys.set_int_max_str_digits(0)
sys.path.insert(0,'.')
from paper34_checks import mech,kseq,wrap
# (a) automatic oddness: c_{s+1}=0 implies R_s odd (mechanical word) ; also c_1>=1 for all words with a_1 in 1..6
S=400
A,a=mech(S); K=kseq(A,S); R,c=wrap(A,a,K,S)
print("a) c_{s+1}=0 => R_s odd, s<=%d:"%S, all((c[s+1]!=0) or (R[s]%2==1) for s in range(1,S)))
print("   c_1 values for a_1=1..6:",[ (lambda a1:( (2**a1*(pow(2**a1,-1,3))-1)//3))(a1) for a1 in range(1,7)])
# (b) tail realisation: for real orbits, R_{S0} (S0=last nonzero wrap) is the orbit value and realises the tail
for N in (27,97,871,77671,12235060455):
    S3=200; n=N; w=[]; orb=[N]
    for _ in range(S3):
        t=3*n+1; v=0
        while t%2==0: t//=2; v+=1
        w.append(v); n=t; orb.append(n)
    A3=[0]
    for x in w: A3.append(A3[-1]+x)
    a3=[None]+w; K3=kseq(A3,S3); R3,c3=wrap(A3,a3,K3,S3)
    S0=max([s for s in range(1,S3+1) if c3[s]!=0] or [0])
    ok=all(R3[s]==orb[s] for s in range(S0,S3+1))
    y=(2**A3[S3]*R3[S3]-K3[S3])//3**S3
    print("b) N=%d S0=%d  R_s=orbit[s] for s>=S0: %s ; y1^(S)==N: %s"%(N,S0,ok,y==N))
