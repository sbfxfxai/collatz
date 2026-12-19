"""Independent audit: Phase-1 vs Phase-2 extremal weight, and M(j) records.

Does not import fast_M.py. Weights are defined by integer comparisons of
powers of 2 and 3. Small-depth maxima are obtained by exhaustive search of
the minimal-contractive prefix tree.
"""
from __future__ import annotations

import math
import time
from decimal import Decimal, getcontext

getcontext().prec = 50


def walk_weights(J: int):
    """w2(j) = max{k : 3^k < 2^j} = floor(j log_3 2).
    w1(j) = min{k : 3^k >= 2^{j-1}} = ceil((j-1) log_3 2).
    Admissible iff 3^{w1(j)} < 2^j.
    """
    adm_mismatch = []
    empty_equal = []
    n_adm = 0
    w = 0
    p3 = 1  # 3^w
    pow2 = 1  # becomes 2^j at the start of each iteration
    samples = {}
    for j in range(1, J + 1):
        pow2 <<= 1
        while p3 * 3 < pow2:
            p3 *= 3
            w += 1
        w2 = w
        half = pow2 >> 1
        w_prev = w if p3 < half else w - 1
        w1 = w_prev + 1
        if w1 == w2:
            adm = True
        elif w1 == w2 + 1:
            adm = p3 * 3 < pow2
        else:
            adm = False
        if adm:
            n_adm += 1
            if w1 != w2:
                adm_mismatch.append((j, w1, w2))
        else:
            if w1 == w2:
                empty_equal.append((j, w1, w2))
        if j <= 8 or j in (27, 46, 65, 100):
            samples[j] = (w1, w2, adm)
    return n_adm, adm_mismatch, empty_equal, samples


def formula_word_and_C(j: int, alpha: float):
    """Phase-1 mechanical word and both C formulas. alpha = log_3 2."""
    W = math.ceil((j - 1) * alpha - 1e-12)
    bits = []
    for i in range(1, j):
        bits.append(math.ceil(i * alpha - 1e-12) - math.ceil((i - 1) * alpha - 1e-12))
    bits.append(0)
    if sum(bits) != W:
        raise RuntimeError(f"weight mismatch at j={j}: sum={sum(bits)} W={W}")
    C_rec = 0
    for i, b in enumerate(bits):
        C_rec = (3 ** b) * C_rec + b * (1 << i)
    L32 = math.log(3) / math.log(2)
    C_sum = 0
    for t in range(W):
        C_sum += (1 << int(math.floor(t * L32 + 1e-12))) * 3 ** (W - 1 - t)
    D = (1 << j) - 3 ** W
    if D <= 0:
        return bits, W, C_rec, C_sum, None
    return bits, W, C_rec, C_sum, C_rec // D


def brute_prefix_tree(jmax: int):
    """Exhaustive max of floor(C/(2^d-3^w)) over minimal contractive prefixes."""
    best = {}
    nodes = 0

    def rec(nlen, w, C, bits):
        nonlocal nodes
        nodes += 1
        if nlen >= jmax:
            return
        for bit in (0, 1):
            nw = w + bit
            nC = (3 ** bit) * C + bit * (1 << nlen)
            nd = nlen + 1
            if 3 ** nw < (1 << nd):
                H = nC // ((1 << nd) - 3 ** nw)
                prev = best.get(nd)
                if prev is None or H > prev[0] or (H == prev[0] and nC > prev[1]):
                    best[nd] = (H, nC, nw, bits + (bit,))
            elif nd < jmax:
                rec(nd, nw, nC, bits + (bit,))

    rec(0, 0, 0, ())
    return best, nodes


def exact_M(j: int):
    """Exact M(j) from the closed form, W by integer binary search."""
    # max k with 3^k < 2^j
    lo, hi = 0, j
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if 3 ** mid < 1 << j:
            lo = mid
        else:
            hi = mid - 1
    W = lo
    if 3 ** W >= 1 << (j - 1) and not (3 ** (W) < 1 << j and 3 ** W >= 1 << (j - 1)):
        pass
    # admissible iff 3^W >= 2^{j-1}
    if 3 ** W < 1 << (j - 1):
        return None  # this W is contractive at depth j-1; P_j empty if no larger admissible weight
    # The minimal weight is W only when W >= (j-1) log3 2, i.e. 3^W >= 2^{j-1}.
    L32 = Decimal(3).ln() / Decimal(2).ln()
    C = 0
    for t in range(W):
        e = int((Decimal(t) * L32).to_integral_value(rounding="ROUND_FLOOR"))
        C += (1 << e) * 3 ** (W - 1 - t)
    D = (1 << j) - 3 ** W
    return W, C, D, C // D


def mp_M(j: int, dps: int = 40):
    """High-precision M(j), with a certificate that floor is stable."""
    import mpmath as mp

    mp.mp.dps = dps
    L = mp.log(3) / mp.log(2)  # log2(3)
    alpha = mp.log(2) / mp.log(3)
    W2 = int(mp.floor(mp.mpf(j) * alpha))
    W1 = int(mp.ceil(mp.mpf(j - 1) * alpha))
    # exact-adjust W2 against powers via logs (interval-safe at this dps)
    # 3^W < 2^j <=> W log 3 < j log 2
    def pow_cmp(W, j):
        # return -1 if 3^W < 2^j, 0 equal (impossible), +1 if greater
        return int(mp.sign(W * mp.log(3) - j * mp.log(2)))

    while pow_cmp(W2, j) >= 0:
        W2 -= 1
    while pow_cmp(W2 + 1, j) < 0:
        W2 += 1
    adm = pow_cmp(W1, j) < 0
    if not adm:
        return {"j": j, "adm": False, "W1": W1, "W2": W2}
    if W1 != W2:
        return {"j": j, "adm": True, "W1": W1, "W2": W2, "mismatch": True}

    W = W2
    mindist = mp.mpf(1)
    S = mp.mpf(0)
    for t in range(W):
        x = mp.mpf(t) * L
        frac = x - mp.floor(x)
        dist = min(frac, 1 - frac)
        if dist < mindist:
            mindist = dist
        S += mp.power(2, -frac)
    # R = 3^{W-1} * S / (2^j - 3^W) = S * 2^{-delta} / (3 (1 - 2^{-delta}))
    delta = mp.mpf(j) - mp.mpf(W) * L
    if delta <= 0:
        raise RuntimeError(f"nonpositive delta at j={j}")
    R = S * mp.power(2, -delta) / (3 * (1 - mp.power(2, -delta)))
    # error budget: each of W terms has abs error < 10^{2-dps}; S error < W*10^{2-dps}
    # relative error of R is about that over S (S > 1)
    abs_err = (W * mp.mpf(10) ** (4 - dps)) * (R / S)
    lo = R - abs_err
    hi = R + abs_err
    M_lo = int(mp.floor(lo))
    M_hi = int(mp.floor(hi))
    return {
        "j": j,
        "adm": True,
        "W": W,
        "delta": delta,
        "S": S,
        "R": R,
        "mindist": mindist,
        "M_lo": M_lo,
        "M_hi": M_hi,
        "certified": M_lo == M_hi,
        "M": M_lo if M_lo == M_hi else None,
        "bound": W * mp.power(2, -delta) / (3 * (1 - mp.power(2, -delta))),
    }


def screen(J: int, thresh: float):
    """All admissible j<=J whose analytic upper bound can exceed thresh/10,
    using a float64 prefilter and a Decimal certificate.
    """
    L = Decimal(3).ln() / Decimal(2).ln()  # log2(3)
    Lfloat = float(L)
    qmax = int(J * float(Decimal(2).ln() / Decimal(3).ln())) + 3
    rough = []
    for q in range(1, qmax + 1):
        x = q * Lfloat
        frac = x - math.floor(x)
        delta = 1.0 - frac
        if 0 < delta < 2e-5:
            rough.append(q)
    certified = []
    for q in rough:
        x = Decimal(q) * L
        frac = x - x.to_integral_value(rounding="ROUND_FLOOR")
        delta = 1 - frac
        if not (Decimal(0) < delta < Decimal("5e-5")):
            continue
        j = int((x).to_integral_value(rounding="ROUND_FLOOR")) + 1
        if j > J or j < 1:
            continue
        # bound B = q * 2^{-delta} / (3 (1 - 2^{-delta}))
        two_d = Decimal(2) ** (-delta)
        B = Decimal(q) * two_d / (3 * (1 - two_d))
        if B > Decimal(thresh) / 10:
            certified.append((j, q, delta, B))
    certified.sort()
    return len(rough), certified


def main():
    t0 = time.time()
    print("=== weight identity through j=20000 (integer powers) ===")
    n_adm, mis, empty_eq, samples = walk_weights(20_000)
    print(f"admissible depths: {n_adm}")
    print(f"admissible mismatches: {len(mis)}")
    print(f"empty depths where the two W's still agree: {len(empty_eq)}")
    for j, rec in samples.items():
        print(f"  j={j}: W_ceil={rec[0]} W_floor={rec[1]} admissible={rec[2]}")

    alpha = math.log(2) / math.log(3)
    print("\n=== mechanical word vs recurrence vs sum, j=2 and j=8 ===")
    for j in (2, 8):
        bits, W, Cr, Cs, M = formula_word_and_C(j, alpha)
        print(f"j={j} word={''.join(map(str, bits))} W={W} C_rec={Cr} C_sum={Cs} M={M}")

    print("\n=== exhaustive prefix tree vs closed form, d<=22 ===")
    t1 = time.time()
    best, nodes = brute_prefix_tree(22)
    print(f"nodes visited: {nodes} in {time.time()-t1:.2f}s")
    bad = []
    for j, (H, C, w, bits) in sorted(best.items()):
        fb, W, Cr, Cs, M = formula_word_and_C(j, alpha)
        ok = (M == H and W == w and Cr == Cs == C and tuple(fb) == bits)
        if j in (2, 4, 5, 8, 16) or not ok:
            print(
                f"  j={j} brute H={H} w={w} word={''.join(map(str, bits))} | "
                f"formula M={M} W={W} same_word={tuple(fb)==bits} Cmatch={Cr==Cs==C} {'OK' if ok else 'FAIL'}"
            )
        if not ok:
            bad.append(j)
    print(f"failures: {bad if bad else 'none'}")

    print("\n=== exact integer M at published record depths ===")
    published = {8: 24, 27: 108, 46: 281, 65: 867}
    for j, expect in published.items():
        W, C, D, M = exact_M(j)
        print(f"j={j} W={W} C={C} D={D} M={M} expect={expect} {'OK' if M==expect else 'FAIL'}")

    print("\n=== screen j<=17087914 for analytic bound > 1e11 ===")
    t3 = time.time()
    nrough, cands = screen(17_087_914, 1e12)
    print(f"float prefilter {nrough} weights; {len(cands)} with bound>1e11 in {time.time()-t3:.1f}s")
    for j, q, delta, B in cands:
        print(f"  j={j} W={q} delta={float(delta):.6e} bound={float(B):.6e}")

    print("\n=== certify every screened j, plus the claimed next spike ===")
    certify = [j for j, q, delta, B in cands]
    for extra in (17_087_915,):
        if extra not in certify:
            certify.append(extra)
    for j in certify:
        t2 = time.time()
        # Exact integers while 3^W fits a comfortable Horner (W < 250_000).
        Wguess = int(j * math.log(2) / math.log(3))
        if Wguess < 250_000:
            W, C, D, M = exact_M(j)
            print(f"j={j} EXACT W={W} M={M} Cdigits={len(str(C))} ({time.time()-t2:.1f}s)")
        else:
            r = mp_M(j, dps=25)
            print(
                f"j={j} HP W={r.get('W')} M={r.get('M')} certified={r.get('certified')} "
                f"R={r.get('R')} bound={r.get('bound')} ({time.time()-t2:.1f}s)"
            )

    print(f"\ntotal {time.time()-t0:.1f}s")


if __name__ == "__main__":
    main()
