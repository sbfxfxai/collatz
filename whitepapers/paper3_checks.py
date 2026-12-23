"""Checks backing statements in Paper 3 (exact integer arithmetic; ASCII output).
 1. Truncation fact: y^(s) = (2^{A_s} R_s - K_s)/3^s equals the least non-negative residue of -K_s 3^{-s} mod 2^{A_s}
    (= truncation of the 2-adic ground state), lies in [0, 2^{A_s}) and is non-decreasing in s. Mechanical word and random words.
 2. Converse on real orbits: wraps stop at S0, y1^(S0) == N, N reproduces the valuation word, 2^{A_s} | 3^s y* + K_s for all s.
 3. Finite words: realisation of a word with a zero tail coincides with 'R_s odd on the tail'.
 4. Wrap-digit rule: c_s = 0 iff 2^{a_s} | 3R_{s-1}+1 and 0 <= c_s < 2^{a_s} (random words); mechanical rule for a_s in {1,2}.
 5. Empirical statistics of c_s on the mechanical word, s <= 10000.
 6. Notation table: tau(n) = ceil(sigma_T(n) mu) = bit_length(3^sigma); K_s = C(v_{A_s}) with Paper 1's recurrence.
"""
import sys
import random
from math import log2, cos, sin, pi
sys.set_int_max_str_digits(0)
sys.path.insert(0, '.')
from paper34_checks import mech, kseq, wrap

mu = log2(3)


def word_of(N, S):
    n = N
    w = []
    for _ in range(S):
        t = 3 * n + 1
        v = 0
        while t % 2 == 0:
            t //= 2
            v += 1
        w.append(v)
        n = t
    A = [0]
    for x in w:
        A.append(A[-1] + x)
    return A, [None] + w


def check1():
    S = 400
    A, a = mech(S)
    K = kseq(A, S)
    R, c = wrap(A, a, K, S)
    ok = mono = True
    prev = 0
    for s in range(1, S + 1):
        y = (2 ** A[s] * R[s] - K[s]) // 3 ** s
        x = (-K[s] * pow(3 ** s, -1, 2 ** A[s])) % 2 ** A[s]
        ok &= (y == x and 0 <= y < 2 ** A[s])
        mono &= (y >= prev)
        prev = y
    random.seed(5)
    rok = True
    for _ in range(300):
        S2 = random.randint(5, 60)
        aa = [None] + [random.choice([1, 1, 2, 3, 4]) for _ in range(S2)]
        AA = [0]
        for v in aa[1:]:
            AA.append(AA[-1] + v)
        KK = kseq(AA, S2)
        RR, cc = wrap(AA, aa, KK, S2)
        for s in range(1, S2 + 1):
            y = (2 ** AA[s] * RR[s] - KK[s]) // 3 ** s
            rok &= (y == (-KK[s] * pow(3 ** s, -1, 2 ** AA[s])) % 2 ** AA[s])
    print("1. truncation fact: mechanical s<=%d equal/in-range: %s, non-decreasing: %s ; 300 random words: %s" % (S, ok, mono, rok))


def check2():
    for N in (27, 97, 871, 77671, 12235060455, 989345275647):
        S = 300
        A, a = word_of(N, S)
        K = kseq(A, S)
        R, c = wrap(A, a, K, S)
        S0 = max([s for s in range(1, S + 1) if c[s] != 0] or [0])
        y = (2 ** A[S0] * R[S0] - K[S0]) // 3 ** S0
        m = y
        reproduced = True
        for r in range(S):
            t = 3 * m + 1
            v = 0
            while t % 2 == 0:
                t //= 2
                v += 1
            reproduced &= (v == a[r + 1])
            m = t
        div = all((3 ** s * y + K[s]) % 2 ** A[s] == 0 for s in range(1, S + 1))
        print("2. N=%d S0=%d y*==N:%s word reproduced (%d steps):%s 2^A_s | 3^s y*+K_s all s:%s" % (N, S0, y == N, S, reproduced, div))


def check3():
    random.seed(1)
    cat = {"R odd on tail, realises": 0, "R odd on tail, FAILS": 0, "R even somewhere, realises": 0, "R even somewhere, fails": 0}
    for _ in range(20000):
        S = random.randint(6, 40)
        a = [None] + [random.choice([1, 1, 2, 2, 3, 4]) for _ in range(S)]
        A = [0]
        for x in a[1:]:
            A.append(A[-1] + x)
        K = kseq(A, S)
        R, c = wrap(A, a, K, S)
        t = 0
        while t < S and c[S - t] == 0:
            t += 1
        if t < 3:
            continue
        S0 = S - t
        y = (2 ** A[S] * R[S] - K[S]) // 3 ** S
        m = y
        ok = (y >= 1)
        if ok:
            for r in range(1, S + 1):
                tt = 3 * m + 1
                v = 0
                while tt % 2 == 0:
                    tt //= 2
                    v += 1
                if v != a[r]:
                    ok = False
                    break
                m = tt
        odd = all(R[s] % 2 == 1 for s in range(S0 + 1, S + 1))
        key = ("R odd on tail, " if odd else "R even somewhere, ") + ("realises" if ok else ("FAILS" if odd else "fails"))
        cat[key] += 1
    print("3. finite words with a zero tail >= 3:", cat, " total", sum(cat.values()))


def check4():
    random.seed(11)
    bad = tot = 0
    for _ in range(2000):
        S = random.randint(2, 40)
        a = [None] + [random.choice([1, 2, 3, 4, 5]) for _ in range(S)]
        A = [0]
        for v in a[1:]:
            A.append(A[-1] + v)
        K = kseq(A, S)
        R, c = wrap(A, a, K, S)
        for s in range(1, S + 1):
            tot += 1
            bad += ((c[s] == 0) != ((3 * R[s - 1] + 1) % 2 ** a[s] == 0))
            bad += (not (0 <= c[s] < 2 ** a[s]))
    print("4. random words: c_s=0 iff 2^a | 3R_{s-1}+1, and 0<=c_s<2^a: %d checks, %d failures" % (tot, bad))
    S = 300
    A, a = mech(S)
    K = kseq(A, S)
    R, c = wrap(A, a, K, S)
    ok = True
    for s in range(1, S + 1):
        ok &= ((c[s] == 0) == (R[s - 1] % 2 == 1)) if a[s] == 1 else ((c[s] == 0) == (R[s - 1] % 4 == 1))
    print("   mechanical word, rule (a=1: R odd; a=2: R = 1 mod 4), s<=%d: %s" % (S, ok))


def check5():
    Nn = 10000
    R = 0
    z = n1 = z1 = n2 = z2 = run = maxrun = 0
    wr = wi = 0.0
    prevA = 0
    for s in range(1, Nn + 1):
        A = (3 ** s).bit_length() - 1
        a = A - prevA
        prevA = A
        c = (R + 1) % 2 if a == 1 else ((-1) ** (s + 1) * (3 * R + 1)) % 4
        R = (3 * R + 1 + c * 3 ** s) // 2 ** a
        if a == 1:
            n1 += 1
            z1 += (c == 0)
        else:
            n2 += 1
            z2 += (c == 0)
        if c == 0:
            z += 1
            run += 1
            maxrun = max(maxrun, run)
        else:
            run = 0
        u = ((R << 53) // 3 ** s) / 2 ** 53
        wr += cos(2 * pi * u)
        wi += sin(2 * pi * u)
    print("5. s<=%d: density(c=0)=%.4f (pred %.4f); P(c=0|a=1)=%.3f; P(c=0|a=2)=%.3f; max zero-run=%d; |mean e(R_s/3^s)|=%.4f (1/sqrt N = %.4f)" % (
        Nn, z / Nn, (3 - mu) / 4, z1 / n1, z2 / n2, maxrun, (wr * wr + wi * wi) ** .5 / Nn, Nn ** -.5))


def check6():
    bad = cnt = 0
    for N in range(3, 100001, 2):
        x = N
        w = j = 0
        tau = None
        while j < 2000:
            j += 1
            if x % 2:
                x = (3 * x + 1) // 2
                w += 1
            else:
                x //= 2
            if 3 ** w < 2 ** j:
                tau = j
                break
        n = N
        A_ = s = 0
        sigma = None
        while s < 2000:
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
        if tau is None or sigma is None:
            continue
        cnt += 1
        bad += (tau != (3 ** sigma).bit_length())
    print("6a. tau(n) == bit_length(3^sigma_T(n)) = ceil(sigma_T mu), odd 3<=N<=1e5: tested %d, mismatches %d" % (cnt, bad))
    ok = True
    for N in (27, 97, 871, 77671, 12235060455):
        S = 60
        A, a = word_of(N, S)
        K = kseq(A, S)
        # Paper 1 recurrence along the T-orbit: C_{j+1} = C_j (even step) or 3 C_j + 2^j (odd step)
        C = [0]
        x = N
        total = A[S]
        for j in range(total):
            if x % 2:
                C.append(3 * C[j] + 2 ** j)
                x = (3 * x + 1) // 2
            else:
                C.append(C[j])
                x //= 2
        for s in range(1, S + 1):
            ok &= (C[A[s]] == K[s])
    print("6b. K_s == C(v_{A_s}) (Paper 1 recurrence along the T-orbit), 5 orbits, s<=60: %s" % ok)


if __name__ == "__main__":
    check1()
    check2()
    check3()
    check4()
    check5()
    check6()
