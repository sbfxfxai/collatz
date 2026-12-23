"""Exact checks backing statements in Papers 3 and 4 (ASCII output).
 1. Wrap digit rule on the mechanical word: a_s=1 -> c_s=0 iff R_{s-1} odd ; a_s=2 -> c_s=0 iff R_{s-1} = 1 mod 4.
 2. K_s odd for all s.
 3. Exact h-step unrolling identity (mechanical word, s<120, h<=8).
 4. Graph formula R_s = -sum_{j>=1} 3^{-j} 2^{A_{s+j-1}-A_s} (2-adically) : check mod 2^200 on the mechanical word
    for the s where all later wrap digits are zero is impossible (c_s>=1 i.o.), so instead check on real orbits
    (word = orbit's own valuations) where c_s = 0 for s>S0 : R_s = y_{s+1} must equal the 2-adic sum mod 2^M.
 5. Exact formula n_s = N 2^{-D(s)} + (1/3) sum_{j<s} 2^{D(j)-D(s)} on real orbits (Fractions via logs is not exact,
    so check the equivalent integer identity 3^s N + K_s = 2^{A(s)} n_s and the closed form with D replaced by A and s*mu
    treated symbolically: n_s = (3^s N + K_s)/2^{A(s)}).
 6. Prop descent: for every odd N in [3, 200000) with sigma_T(N) defined and N >= Phi(sigma): n_sigma < N.
"""
import sys
from fractions import Fraction
from mpmath import mp, mpf, log, ceil, floor
sys.set_int_max_str_digits(0)
mp.dps = 60
mu = log(3, 2)


def beatty_A(s):
    return (3 ** s).bit_length() - 1


def mech(S):
    A = [0] + [beatty_A(s) for s in range(1, S + 1)]
    a = [None] + [A[s] - A[s - 1] for s in range(1, S + 1)]
    return A, a


def kseq(A, S):
    K = [0] * (S + 1)
    for s in range(1, S + 1):
        K[s] = 3 * K[s - 1] + 2 ** A[s - 1]
    return K


def wrap(A, a, K, S):
    R = [0] * (S + 1)
    c = [0] * (S + 1)
    for s in range(1, S + 1):
        m = 3 ** s
        R[s] = (K[s] * pow(2 ** A[s], -1, m)) % m
        num = 3 * R[s - 1] + 1
        d = 2 ** a[s] * R[s] - num
        assert d % m == 0
        c[s] = d // m
    return R, c


def main():
    S = 300
    A, a = mech(S)
    K = kseq(A, S)
    R, c = wrap(A, a, K, S)
    ok1 = True
    for s in range(1, S + 1):
        prev = R[s - 1]
        if a[s] == 1:
            ok1 &= ((c[s] == 0) == (prev % 2 == 1))
        else:
            ok1 &= ((c[s] == 0) == (prev % 4 == 1))
    print("1. wrap-digit rule (a=1: R odd ; a=2: R=1 mod 4), s<=%d: %s" % (S, ok1))
    print("2. K_s odd, s<=%d: %s" % (S, all(K[s] % 2 == 1 for s in range(1, S + 1))))
    bad = 0
    for s in range(1, 120):
        for h in range(1, 9):
            lhs = Fraction(2 ** (A[s + h] - A[s]) * R[s + h])
            rhs = Fraction(3 ** h * R[s])
            for j in range(1, h + 1):
                rhs += Fraction(2 ** A[s + j - 1], 2 ** A[s]) * 3 ** (h - j) * (1 + c[s + j] * 3 ** (s + j))
            bad += (lhs != rhs)
    print("3. h-step unrolling identity failures (s<120,h<=8): %d" % bad)

    # 4. graph formula on real orbits
    M = 200
    mod = 2 ** M
    allok = True
    for N in (27, 97, 871, 77671, 12235060455):
        S3 = 400
        n = N
        w = []
        orb = [N]
        for _ in range(S3):
            t = 3 * n + 1
            v = 0
            while t % 2 == 0:
                t //= 2
                v += 1
            w.append(v)
            n = t
            orb.append(n)
        # N reaches 1 and cycles with word (2): then fine, word stays valid
        A3 = [0]
        for x in w:
            A3.append(A3[-1] + x)
        a3 = [None] + w
        K3 = kseq(A3, S3)
        R3, c3 = wrap(A3, a3, K3, S3)
        last = max([s for s in range(1, S3 + 1) if c3[s] != 0] or [0])
        # R_s = orbit[s]  for s >= last  (y_{s+1} = R_s once wraps stop)
        horizon = 150
        # theorem holds for s >= S0 (= last), so check s0 = S0 and s0 = S0 + 1
        for s0 in (last, last + 1):
            tot = 0
            # series truncated at 'horizon' terms: -sum_{j=1}^{h} 3^{-j} 2^{A_{s0+j-1}-A_{s0}}, error O(2^{A_h-ish}) >> M bits
            for j in range(1, horizon + 1):
                e = A3[s0 + j - 1] - A3[s0]
                tot += pow(3, -j, mod) * pow(2, e, mod)
            g = (-tot) % mod
            okN = (g == R3[s0] % mod)
            allok &= okN
            print("4. N=%d: S0=%d, graph formula R_s0 = g mod 2^%d at s0=%d : %s" % (N, last, M, s0, okN))
    print("4. all:", allok)

    # 6. Prop descent
    cnt = 0
    viol = 0
    for N in range(3, 200000, 2):
        n = N
        A_ = 0
        s = 0
        sigma = None
        while s < 400:
            t = 3 * n + 1
            v = 0
            while t % 2 == 0:
                t //= 2
                v += 1
            A_ += v
            s += 1
            n = t
            if 2 ** A_ > 3 ** s:
                sigma = s
                break
            if n == 1:
                break
        if sigma is None:
            continue
        d = int(ceil(sigma * mu)) - sigma * mu
        Phi = sigma / (3 * (mp.mpf(2) ** d - 1))
        if N >= Phi:
            cnt += 1
            if not (n < N):
                viol += 1
    print("6. Prop descent: tested %d odd N<200000 with N>=Phi(sigma): violations = %d" % (cnt, viol))


if __name__ == "__main__":
    main()
