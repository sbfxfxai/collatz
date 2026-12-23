import sys
sys.set_int_max_str_digits(0)
sys.path.insert(0,'.')
from paper34_checks import mech,kseq,wrap
# Test of the corrected converse on RANDOM valuation words with c_s=0 eventually forced by construction:
# take random odd N, its true word w (length S), then CHANGE the tail arbitrarily is not allowed (tail would break c_s=0).
# Instead test: for random words (a_r in 1..4) compute c_s; whenever c_s=0 for all s in (S0,S], check that y1^(S) is an odd positive integer
# whose orbit reproduces a_1..a_S exactly.
import random
random.seed(1)
tested=0; good=0; bad=0
for trial in range(4000):
    S=random.randint(6,40)
    a=[None]+[random.choice([1,1,2,2,3,4]) for _ in range(S)]
    A=[0]
    for x in a[1:]: A.append(A[-1]+x)
    K=kseq(A,S); R,c=wrap(A,a,K,S)
    # tail of zeros of length >= 3 at end
    t=0
    while t<S and c[S-t]==0: t+=1
    if t<3: continue
    S0=S-t
    y=(2**A[S]*R[S]-K[S])//3**S
    tested+=1
    m=y; ok=(y>=1 and y%2==1)
    if ok:
        for r in range(1,S+1):
            tt=3*m+1; v=0
            while tt%2==0: tt//=2; v+=1
            if v!=a[r]: ok=False;break
            m=tt
    if ok: good+=1
    else: bad+=1
print("random words with a zero tail (>=3): tested %d, y1 odd positive realising the whole prefix: %d, failures: %d"%(tested,good,bad))
