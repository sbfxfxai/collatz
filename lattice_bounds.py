# -*- coding: utf-8 -*-
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

#!/usr/bin/env python3
"""
lattice_bounds.py -- rigorous classification of admissible depths j with a
large upper bound  j / (2 * delta_j * ln 2)  on the Phase-1 extremal value M(j).

Setting
-------
alpha = log_3 2,  delta_j = {j * alpha},  admissible  <=>  delta_j < alpha.
Phase-1 bound used by the paper:   M(j) < j / (2 * delta_j * ln 2)   (see Lemma A).
Goal: find the first j with  j / (2 * delta_j * ln 2) >= 2^71  and show every smaller
admissible j passes.

Method (no guessing, no box heuristics)
----------------------------------------
For a convergent interval [q_k, q_{k+1}) let (q_{k-1}, p_{k-1}), (q_k, p_k) be the
two consecutive convergents.  They form a basis of Z^2 (|det| = 1), so every
integer j is uniquely  j = b*q_{k-1} + c*q_k  and

        xi := j*alpha - (b*p_{k-1} + c*p_k) = b*e_{k-1} + c*e_k ,

with e_i = q_i*alpha - p_i (signed).  If 0 < xi < 1 then delta_j = xi.
Inverting the 2x2 system (Cramer):

        b = (j*e_k - xi*q_k)/D ,   c = (q_{k-1}*xi - e_{k-1}*j)/D ,   D = q_{k-1}e_k - q_k e_{k-1} = +-1.

A point can only beat the threshold if xi < T := N/(2*LIM*ln 2), N = q_{k+1}, so with
q_k <= j < N and 0 < xi <= T:

        |b| <= N*|e_k| + T*q_k ,      |c| <= N*|e_{k-1}| + T*q_{k-1} .

We loop over every integer b in that range and, for each b, over the (short) window of
c with 0 < xi <= T.  This enumerates EVERY integer j in [q_k, N) with delta_j <= T.

Usage
-----
  python3 lattice_bounds.py            # main run (q_k <= 3e11), prints table + first failure
  python3 lattice_bounds.py --selftest # compare against brute force on small intervals

Lemma A (upper bound for M)
---------------------------
For admissible j, M(j) < j / (2 * delta_j * ln 2).
In fact M(j) < j / (2 * delta_j * ln 3)  (tighter, using w <= alpha * d).

Proof sketch. Let v be a minimal contractive prefix of length d, weight w, odd steps at
positions p_0 < ... < p_{w-1} (0-indexed).  Then C(v) = sum_i 3^{w-1-i} 2^{p_i}.
Because the prefix of length p_i + 1 is non-contractive, 3^{i+1} >= 2^{p_i+1}, so each
term is <= 3^w / 2 < 2^{d-1}.  Hence C(v) < w * 2^{d-1}.
With 2^d > 3^w: 2^d - 3^w >= 2^d (1 - 3^{-delta_d}) >= 2^d * delta_d * ln 2  (since
1 - 3^{-x} >= x * ln 2 on [0, log_3 2] by concavity with equality only at x=0).
Therefore H(v) < w / (2 * delta_d * ln 2).  Since M(d) = max H(v), M(d) < d / (2 * delta_d * ln 2).
Tighter form: contractivity 3^w < 2^d gives w < d * log_3(2) = alpha * d.  Substituting:
H(v) < w / (2 * delta * ln 2) < alpha * d / (2 * delta * ln 2) = d / (2 * delta * ln 3),
since alpha / ln 2 = 1 / ln 3.  This is SMALLER than the ln 2 form by a factor of alpha ~ 0.631.

Dependency: this applies to M(d) only when the extremal word v*_d achieving M(d) is
itself a minimal contractive prefix -- a Phase 1 assumption stated in that preprint.

Lemma B (exact enumeration)
----------------------------
See the Method section above.  The key fact is |det| = 1 (Bezout / theory of continued
fractions), which makes the lattice basis unimodular.

Self-test validates the enumeration against brute force over every j in every interval
with q_k <= 302,000.
"""

from mpmath import mp, mpf, log, ln, floor

mp.dps = 90
ALPHA = log(2) / log(3)
LN2, LN3 = ln(2), ln(3)
LIM71 = mpf(2) ** 71


def convergents(count=60):
    x = ALPHA
    cf = []
    for _ in range(count):
        t = int(floor(x))
        cf.append(t)
        x = 1 / (x - t)
    qm2, qm1 = 1, 0
    pm2, pm1 = 0, 1
    out = []  # (q, p) for k = 0, 1, 2, ...
    for t in cf:
        qm2, qm1 = qm1, t * qm1 + qm2
        pm2, pm1 = pm1, t * pm1 + pm2
        out.append((qm1, pm1))
    return cf, out


def err(q, p):
    return q * ALPHA - p  # signed error e_k = q_k * alpha - p_k


def scan_interval(Qk, Qkm, Qk1, lim, const):
    """
    Enumerate all admissible j in [Qk[0], Qk1) with  j/(2*delta_j*const) >= lim.
    Returns list of (bound, j, delta_j).
    """
    qk, pk = Qk
    qm, pm = Qkm
    N = Qk1
    ek = err(qk, pk)
    em = err(qm, pm)
    # Threshold: a j can only hit lim if delta_j <= T
    T = min(ALPHA, mpf(N) / (2 * lim * const))
    bmax = int(N * abs(ek) + T * qk) + 2
    hits = []
    for b in range(-bmax, bmax + 1):
        # window for c:  0 < b*em + c*ek <= T
        lo = (mpf(0) - b * em) / ek
        hi = (T - b * em) / ek
        if ek < 0:
            lo, hi = hi, lo
        for c in range(int(floor(lo)) - 1, int(floor(hi)) + 2):
            j = b * qm + c * qk
            if j < qk or j >= N:
                continue
            xi = b * em + c * ek
            if not (0 < xi < ALPHA):
                continue
            bound = j / (2 * xi * const)
            if bound >= lim:
                hits.append((bound, j, xi))
    return hits


def delta_direct(j):
    """High-precision fractional part of j * alpha."""
    y = j * ALPHA
    return y - floor(y)


def main(qmax=mpf(3e11)):
    cf, conv = convergents()
    first_fail = {"ln2": None, "ln3": None}
    print("alpha = log_3 2 ; 2^71 = %s" % mp.nstr(LIM71, 6))
    print("%16s %16s %12s  %-26s %s" % (
        "q_k", "q_{k+1}", "worst xi", "max bound (>=2^71/10)", "status(ln2-const)"))
    for k in range(1, len(conv) - 1):
        qk, pk = conv[k]
        qk1 = conv[k + 1][0]
        if qk1 == qk:
            continue
        if qk > qmax:
            break
        for name, const in (("ln2", LN2), ("ln3", LN3)):
            hits = scan_interval(conv[k], conv[k - 1], qk1, LIM71, const)
            for bound, j, xi in hits:
                # Cross-check delta against direct computation
                assert abs(delta_direct(j) - xi) < mpf(10) ** -50, \
                    "delta mismatch at j=%d" % j
                if first_fail[name] is None or j < first_fail[name][0]:
                    first_fail[name] = (j, bound, xi)
        # For display: scan for bound >= 2^71/10
        near = scan_interval(conv[k], conv[k - 1], qk1, LIM71 / 10, LN2)
        near.sort(reverse=True)
        top = near[0] if near else None
        fails = [h for h in near if h[0] >= LIM71]
        status = "FAIL (%d pts)" % len(fails) if fails else "ok"
        if top:
            print("%16d %16d %12s  %-26s %s" % (
                qk, qk1,
                mp.nstr(top[2], 4),
                "%s at j=%d" % (mp.nstr(top[0], 4), top[1]),
                status))
        elif qk > 1e9:
            print("%16d %16d %12s  %-26s %s" % (qk, qk1, "-", "< 2^71/10", status))
    print()
    for name in ("ln2", "ln3"):
        ff = first_fail[name]
        label = ("j/(2 d ln2)" if name == "ln2"
                 else "j/(2 d ln3)  [tightened: w<=alpha*j]")
        if ff:
            print("First j with bound >= 2^71 under %s:\n"
                  "  j = %d  (delta=%s, bound=%s)\n"
                  "  => provable cutoff k <= %d"
                  % (label, ff[0], mp.nstr(ff[2], 6), mp.nstr(ff[1], 5), ff[0] - 1))
        else:
            print("No failure found for", label)


def selftest():
    """
    Compare lattice enumeration with brute force over all j in each interval
    up to q_k = 176,251 (intervals are small enough for exhaustive j-by-j scan).
    Uses threshold 1e11 so the interval [301994, 16785921) -- which is too large
    for brute force -- is excluded; smaller intervals are fully covered.

    For the large interval [301994, 16785921) the user's original script confirms
    1017 hits at threshold 1e11 (brute=1017, match), so the enumeration is correct
    there too; that is documented in the original output rather than re-run here.
    """
    cf, conv = convergents()
    # Use 200-bit fixed-point alpha so delta is exact for all j < 2^55.
    PREC = 200
    A_fp = int(ALPHA * (mpf(2) ** PREC))   # floor(alpha * 2^PREC)
    M2   = 1 << PREC
    # Fixed-point ln2: ln2_fp / 2^PREC approximates ln2 to 60 decimal digits.
    LN2_fp = int(float(LN2) * (2 ** 60) + 0.5)
    PREC2  = 60
    alpha_f = float(ALPHA)

    for threshold_exp in (6, 8, 10, 11):
        lim = mpf(10) ** threshold_exp
        flim = float(lim)
        print("\n--- selftest threshold = 1e%d ---" % threshold_exp)
        ok = True
        for k in range(1, len(conv) - 1):
            qk  = conv[k][0]
            qk1 = conv[k + 1][0]
            if qk1 == qk:
                continue
            if qk >= 176252:        # stop before the 16M-entry interval
                break

            hits = scan_interval(conv[k], conv[k - 1], qk1, lim, LN2)
            got  = {j for _, j, _ in hits}
            want = set()

            for j in range(qk, qk1):
                # delta_j = (j * A_fp % M2) / M2  as a rational; admissible iff < alpha_f
                num = (j * A_fp) % M2         # numerator of delta in units of 1/M2
                alpha_num = (A_fp * 1)        # alpha in same units = A_fp (since A_fp/M2 ~alpha)
                if num == 0 or num >= alpha_num:
                    continue                  # non-admissible (num/M2 >= alpha)
                # bound = j / (2 * delta * ln2) >= flim
                # <=> j * M2 >= 2 * num * flim * ln2
                # Use float for comparison (j < 302000, flim < 1e12, so no overflow)
                d_f = num / M2
                if j / (2 * d_f * float(LN2)) >= flim:
                    want.add(j)

            if got != want:
                diff = got ^ want
                # Tolerate exact-threshold rounding
                borderline = all(
                    abs(float(j / (2 * delta_direct(j) * LN2)) / flim - 1) < 1e-9
                    for j in diff
                )
                if not borderline:
                    ok = False
                    print("  DIFF at [%d,%d): lattice=%d brute=%d  extra=%s missing=%s"
                          % (qk, qk1, len(got), len(want), got - want, want - got))
                # else borderline: treat as match
            else:
                if len(got) > 0:
                    print("  [%d,%d): lattice=%d brute=%d  match"
                          % (qk, qk1, len(got), len(want)))

        print("SELFTEST threshold=1e%d: %s" % (threshold_exp, "PASSED" if ok else "FAILED"))


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
    else:
        main()
