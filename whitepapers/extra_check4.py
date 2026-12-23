import sys, random
sys.set_int_max_str_digits(0)
sys.path.insert(0,'.')
from paper34_checks import kseq,wrap
random.seed(1)
cat={"R odd all tail, realises":0,"R odd all tail, FAILS":0,"R even somewhere, realises":0,"R even somewhere, fails":0}
for trial in range(20000):
    S=random.randint(6,40)
    a=[None]+[random.choice([1,1,2,2,3,4]) for _ in range(S)]
    A=[0]
    for x in a[1:]: A.append(A[-1]+x)
    K=kseq(A,S); R,c=wrap(A,a,K,S)
    t=0
    while t<S and c[S-t]==0: t+=1
    if t<3: continue
    S0=S-t
    y=(2**A[S]*R[S]-K[S])//3**S
    m=y; ok=(y>=1)
    if ok:
        for r in range(1,S+1):
            tt=3*m+1; v=0
            while tt%2==0: tt//=2; v+=1
            if v!=a[r]: ok=False;break
            m=tt
    odd=all(R[s]%2==1 for s in range(S0+1,S+1))
    key=("R odd all tail, " if odd else "R even somewhere, ")+("realises" if ok else ("FAILS" if odd else "fails"))
    cat[key]+=1
print(cat)
