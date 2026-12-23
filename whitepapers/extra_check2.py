import sys
sys.set_int_max_str_digits(0)
sys.path.insert(0,'.')
from paper34_checks import mech,kseq,wrap
# Converse chain on REAL orbits: if c_s=0 for s>S0, y1*=y1^(S0) realises the word. Verify integrality and exact valuations
for N in (27,97,871,77671,12235060455,989345275647):
    S3=300; n=N; w=[]
    for _ in range(S3):
        t=3*n+1; v=0
        while t%2==0: t//=2; v+=1
        w.append(v); n=t
    A3=[0]
    for x in w: A3.append(A3[-1]+x)
    a3=[None]+w; K3=kseq(A3,S3); R3,c3=wrap(A3,a3,K3,S3)
    S0=max([s for s in range(1,S3+1) if c3[s]!=0] or [0])
    ystar=(2**A3[S0]*R3[S0]-K3[S0])//3**S0 if S0>0 else 0
    # re-run orbit of ystar and compare valuations with w
    m=ystar; ok=True
    for r in range(S3):
        t=3*m+1; v=0
        while t%2==0: t//=2; v+=1
        ok &= (v==w[r]); m=t
    print("N=%d S0=%d y1*=%d  y1*==N:%s  valuation word reproduced for %d steps: %s"%(N,S0,ystar,ystar==N,S3,ok))
# Mechanical word: c_s = 0 for s>S0 never happens in s<=2000? report last nonzero wrap
S=2000
A,a=mech(S); K=kseq(A,S)
R=0; last=0
for s in range(1,S+1):
    if a[s]==1: cs=(R+1)%2
    else: cs=((-1)**(s+1)*(3*R+1))%4
    R=(3*R+1+cs*3**s)//2**a[s]
    if cs: last=s
print("mechanical word: last s<=%d with c_s>=1 is s=%d"%(S,last))
