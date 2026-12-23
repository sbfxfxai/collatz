import sys
sys.set_int_max_str_digits(0)
sys.path.insert(0,'.')
from paper34_checks import mech,kseq,wrap
S=400
A,a=mech(S); K=kseq(A,S); R,c=wrap(A,a,K,S)
ok=True; mono=True; prev=0
for s in range(1,S+1):
    y=(2**A[s]*R[s]-K[s])//3**s
    x=(-K[s]*pow(3**s,-1,2**A[s]))%2**A[s]      # least residue of the 2-adic ground state mod 2^{A_s}
    ok&=(y==x); ok&=(0<=y<2**A[s]); mono&=(y>=prev); prev=y
print("mechanical word: y^(s) == least residue x*_s mod 2^A_s for all s<=%d: %s ; in [0,2^A_s): %s ; nondecreasing: %s"%(S,ok,ok,mono))
# a few other random words
import random
random.seed(5); allok=True
for _ in range(300):
    S2=random.randint(5,60)
    aa=[None]+[random.choice([1,1,2,3,4]) for _ in range(S2)]
    AA=[0]
    for v in aa[1:]: AA.append(AA[-1]+v)
    KK=kseq(AA,S2); RR,cc=wrap(AA,aa,KK,S2)
    for s in range(1,S2+1):
        y=(2**AA[s]*RR[s]-KK[s])//3**s
        x=(-KK[s]*pow(3**s,-1,2**AA[s]))%2**AA[s]
        allok&=(y==x)
print("random words: all equal:",allok)
