"""Check Prop. cyclecrit (Paper 4): for every word w with D=2^k-3^m>0 (k<=k_max), D | K_m(w)  <=>  the rational n_0=K/D
gives a genuine Syracuse cycle with valuations w (all n_j odd integers, v_2(3n_j+1)=a_j, n_m=n_0). ASCII only."""
import itertools, sys
def comps(k, m):
    # compositions of k into m positive parts
    if m == 1:
        yield (k,); return
    for a in range(1, k - m + 2):
        for rest in comps(k - a, m - 1):
            yield (a,) + rest
tot = div = bad = 0
KMAX = 20
for m in range(1, 13):
    for k in range(m + 1, KMAX + 1):
        D = 2 ** k - 3 ** m
        if D <= 0: continue
        for w in comps(k, m):
            A = [0]
            for a in w: A.append(A[-1] + a)
            K = sum(3 ** (m - 1 - j) * 2 ** A[j] for j in range(m))
            tot += 1
            ok_div = (K % D == 0)
            # direct: does some odd positive n0 have valuations w and return? n0 must equal K/D if so.
            real = False
            if ok_div:
                n = K // D
                n0 = n; real = True
                for j in range(m):
                    t = 3 * n + 1
                    if n % 2 == 0 or (t & -t).bit_length() - 1 != w[j]:
                        real = False; break
                    n = t >> w[j]
                if real and n != n0: real = False
                div += 1
                if not real: bad += 1
print("words with D>0 (k<=%d, m<=12): %d ; D | K: %d ; D | K but not a genuine cycle: %d" % (KMAX, tot, div, bad))
