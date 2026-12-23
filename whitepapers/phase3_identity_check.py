"""Exact spot-check of the Phase 3 wrap-digit identities and the Reduction-4 bound.
ASCII output only. Exact integer arithmetic.

Checks (mechanical word A(s) = floor(s*log2 3)):
  1. K_s = 3 K_{s-1} + 2^{A_{s-1}}, R_s = 2^{-A_s} K_s mod 3^s, and
     2^{a_s} R_s = 3 R_{s-1} + 1 + c_s 3^s with c_s >= 0 integer.
  2. y1^(s) = (2^{A_s} R_s - K_s)/3^s is an integer and
     y1^(s) - y1^(s-1) = 2^{A_{s-1}} c_s.
  3. K_s / 2^{A_s} >= s/6   (Reduction 4)  and  K_s/2^{A_s} < 2s/3.
  4. Theorem wrap on real orbits: for odd N, with the real valuation word, the
     candidates y1^(s) are non-decreasing and bounded by N; c_s = 0 eventually
     (checked up to the first s where the orbit leaves the mechanical word is
     NOT used; we use the orbit's own word, for which 'realises' holds exactly).
  5. Density (3 - log2 3)/4 = 0.35424 of c_s = 0 predicted by equidistribution
     vs measured on the mechanical word (s <= 3000).
"""
import sys
from fractions import Fraction
from math import log2
sys.set_int_max_str_digits(0)


def beatty_A(s):
    # floor(s*log2 3) exactly: largest A with 2^A <= 3^s
    return (3 ** s).bit_length() - 1


def mech_word(S):
    A = [0] + [beatty_A(s) for s in range(1, S + 1)]
    a = [None] + [A[s] - A[s - 1] for s in range(1, S + 1)]
    return A, a


def kseq(A, S):
    K = [0] * (S + 1)
    for s in range(1, S + 1):
        K[s] = 3 * K[s - 1] + 2 ** A[s - 1]
    return K


def wrap_data(A, a, K, S):
    R = [0] * (S + 1)
    c = [None] * (S + 1)
    y1 = [None] * (S + 1)
    for s in range(1, S + 1):
        m = 3 ** s
        R[s] = (K[s] * pow(2 ** A[s], -1, m)) % m
        num = 3 * R[s - 1] + 1 if s > 1 else 1  # R_0 = 0 -> 3*0+1
        if s == 1:
            num = 1
        lhs = 2 ** a[s] * R[s]
        diff = lhs - num
        assert diff % m == 0, ("not divisible", s)
        c[s] = diff // m
        yy = 2 ** A[s] * R[s] - K[s]
        assert yy % m == 0
        y1[s] = yy // m
    return R, c, y1


def main():
    S = 600
    A, a = mech_word(S)
    K = kseq(A, S)
    R, c, y1 = wrap_data(A, a, K, S)

    # 1 and 2
    ok_c = all(c[s] >= 0 for s in range(1, S + 1))
    ok_inc = all(y1[s] - y1[s - 1] == 2 ** A[s - 1] * c[s] for s in range(2, S + 1))
    print("check 1/2: c_s >= 0 for all s <= %d: %s" % (S, ok_c))
    print("check 2: y1^(s)-y1^(s-1) = 2^A_{s-1} c_s for s in 2..%d: %s" % (S, ok_inc))
    print("  c_s values in", sorted(set(c[1:])))

    # 3
    lo = min(Fraction(K[s], 2 ** A[s]) / s for s in range(1, S + 1))
    hi = max(Fraction(K[s], 2 ** A[s]) / s for s in range(1, S + 1))
    print("check 3: min K_s/(2^A s) = %.5f (>= 1/6 = 0.16667), max = %.5f (< 2/3)" % (float(lo), float(hi)))
    assert lo >= Fraction(1, 6) and hi < Fraction(2, 3)

    # 5 density of c_s = 0
    S2 = 3000
    A2, a2 = mech_word(S2)
    # use the division-only recurrence, valid for the mechanical word
    Rr = 0
    zeros = 0
    for s in range(1, S2 + 1):
        if a2[s] == 1:
            cs = (Rr + 1) % 2
        else:
            cs = (((-1) ** (s + 1)) * (3 * Rr + 1)) % 4
        Rn = (3 * Rr + 1 + cs * 3 ** s)
        assert Rn % (2 ** a2[s]) == 0
        Rr = Rn // 2 ** a2[s]
        zeros += (cs == 0)
    print("check 5: density of c_s=0 over s<=%d: %.4f ; equidistribution prediction (3-log2 3)/4 = %.4f"
          % (S2, zeros / S2, (3 - log2(3)) / 4))

    # 4 real orbits: wrap digits eventually zero, y1^(s) <= N
    def orbit_word(N, S):
        w = []
        n = N
        for _ in range(S):
            v = 0
            t = 3 * n + 1
            while t % 2 == 0:
                t //= 2
                v += 1
            w.append(v)
            n = t
            if n == 1:
                # keep going with the 1-cycle word, fine
                pass
        return w

    for N in (27, 97, 871, 77671, 12235060455):
        S3 = 120
        w = orbit_word(N, S3)
        A3 = [0]
        for x in w:
            A3.append(A3[-1] + x)
        a3 = [None] + w
        K3 = kseq(A3, S3)
        R3, c3, y3 = wrap_data(A3, a3, K3, S3)
        nondec = all(y3[s] >= y3[s - 1] for s in range(2, S3 + 1))
        bounded = all(y3[s] <= N for s in range(1, S3 + 1))
        # the real orbit's own word: N realises it, so y1^(s) <= N and non-decreasing
        last_nonzero = max([s for s in range(1, S3 + 1) if c3[s] != 0] or [0])
        print("check 4: N=%d  y1^(s) non-decreasing=%s  <=N=%s  last nonzero c_s at s=%d (of %d)" %
              (N, nondec, bounded, last_nonzero, S3))
        assert nondec and bounded


if __name__ == "__main__":
    main()
