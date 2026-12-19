#!/usr/bin/env python3
"""
lattice_prop1_check.py
Verifies using Proposition 1's analytic bound  M(d) < d / (2 * delta_d * ln 3)
that for all admissible d <= D_MAX = 10,439,860,590 the bound is < 2.8e19,
and identifies the first failure above D_MAX.

This makes Theorem B Case 2, Corollary 2, and Corollary 3 fully rigorous
(given Proposition 1, Rozier-Terracol, and Barina).
"""

from mpmath import mp, mpf, log, ln, floor
mp.dps = 90

ALPHA = log(2) / log(3)
LN3   = ln(3)
LN2   = ln(2)

LIM_RZ  = mpf('2.8e19')           # Rozier-Terracol bound
LIM_BAR = mpf(2) ** 71            # Barina bound
D_MAX   = 10_439_860_590

def convergents(count=70):
    x = ALPHA
    cf = []
    for _ in range(count):
        t = int(floor(x))
        cf.append(t)
        x = 1 / (x - t)
    qm2, qm1 = 1, 0
    pm2, pm1 = 0, 1
    out = []
    for t in cf:
        qm2, qm1 = qm1, t * qm1 + qm2
        pm2, pm1 = pm1, t * pm1 + pm2
        out.append((qm1, pm1))
    return cf, out

def err(q, p):
    return q * ALPHA - p

def scan_interval(Qk, Qkm, Qk1, lim, const):
    """
    Enumerate all admissible j in [Qk[0], Qk1) with  j/(2*delta_j*const) >= lim.
    Returns list of (bound, j, delta_j).  Exact -- uses lattice basis from CF theory.
    """
    qk, pk = Qk
    qm, pm = Qkm
    N = mpf(Qk1)
    ek = err(qk, pk)
    em = err(qm, pm)
    T = min(ALPHA, N / (2 * lim * const))
    bmax = int(N * abs(ek) + T * qk) + 2
    hits = []
    for b in range(-bmax, bmax + 1):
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

def main():
    cf, conv = convergents()

    print("=" * 72)
    print("Proposition 1 certificate: M(d) < d/(2*delta_d*ln3) for all d in [1, D_MAX]")
    print(f"D_MAX = {D_MAX:,}")
    print(f"Threshold (Rozier-Terracol): {float(LIM_RZ):.3e}")
    print(f"Threshold (Barina):          {float(LIM_BAR):.6e}")
    print("=" * 72)

    # --- Part 1: certify all d <= D_MAX have bound < LIM_RZ ---
    print(f"\nPart 1: Verify bound < {float(LIM_RZ):.2e} for all admissible d <= {D_MAX:,}")
    first_fail_rz = None
    for k in range(1, len(conv) - 1):
        qk, pk = conv[k]
        qk1    = conv[k + 1][0]
        if qk1 == qk:
            continue
        # Only scan intervals that overlap [1, D_MAX+1)
        if qk > D_MAX + 1:
            break
        effective_end = min(qk1, D_MAX + 1)
        hits = scan_interval(conv[k], conv[k-1], effective_end, LIM_RZ, LN3)
        for bound, j, xi in hits:
            if first_fail_rz is None or j < first_fail_rz[0]:
                first_fail_rz = (j, bound, xi)

    if first_fail_rz is None:
        print(f"  CERTIFIED: no admissible d <= {D_MAX:,} has bound >= {float(LIM_RZ):.2e}")
        print(f"  => Theorem B Case 2 is rigorous (given Prop 1 + Rozier-Terracol)")
    else:
        j, bnd, xi = first_fail_rz
        print(f"  UNEXPECTED FAILURE at d={j:,}: bound={float(bnd):.4e}, delta={float(xi):.4e}")

    # --- Part 2: first failure above D_MAX for Corollary 2 ---
    print(f"\nPart 2: First d > {D_MAX:,} with bound >= {float(LIM_RZ):.2e}")
    first_above = None
    for k in range(1, len(conv) - 1):
        qk, pk = conv[k]
        qk1    = conv[k + 1][0]
        if qk1 == qk:
            continue
        if qk1 <= D_MAX:
            continue
        effective_start_interval = max(qk, D_MAX + 1)
        hits = scan_interval(conv[k], conv[k-1], qk1, LIM_RZ, LN3)
        for bound, j, xi in hits:
            if j > D_MAX:
                if first_above is None or j < first_above[0]:
                    first_above = (j, bound, xi)
        if first_above is not None:
            break

    if first_above:
        j, bnd, xi = first_above
        print(f"  First failure: d={j:,}, bound={float(bnd):.4e}, delta={float(xi):.4e}")
        print(f"  => confirms depth cutoff D_MAX = {j-1:,}")
    else:
        print("  No failure found in scanned range")

    # --- Part 3: Corollary 3 --- first d with bound >= 2^71
    print(f"\nPart 3: First d with bound >= 2^71 (Barina threshold)")
    first_bar = None
    for k in range(1, len(conv) - 1):
        qk, pk = conv[k]
        qk1    = conv[k + 1][0]
        if qk1 == qk:
            continue
        if qk > 3 * 10**11:
            break
        hits = scan_interval(conv[k], conv[k-1], qk1, LIM_BAR, LN3)
        for bound, j, xi in hits:
            if first_bar is None or j < first_bar[0]:
                first_bar = (j, bound, xi)

    if first_bar:
        j, bnd, xi = first_bar
        print(f"  First j with bound >= 2^71: j={j:,}")
        print(f"  delta={float(xi):.6e}, bound={float(bnd):.4e}")
        print(f"  => Corollary 3 cutoff: k <= {j-1:,}")
    else:
        print("  No failure found in scanned range")

    print("\nNote: bound formula is d/(2*delta_d*ln3), tighter form of Prop 1.")
    print("Enumeration is exact (unimodular lattice basis from CF theory).")

if __name__ == "__main__":
    main()
