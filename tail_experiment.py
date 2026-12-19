"""
Phase 2 tail experiment: empirical descent-delay distribution vs. the
exact exceptional-set survival probability |E_D| / 2^D.

For N uniform random integers n in [2^100, 2^101) we record

    tau(n)       = first j with 3^{w_j} < 2^j   (coefficient stopping time)
    t_descent(n) = first j with T^j(n) < n       (integer descent time)

Exact regime (D <= 100): P(tau > D) = |E_D|/2^D exactly, since n mod 2^D
is uniform and {tau > D} depends only on the first D parity bits.
For D > 100 the experiment probes the genuine dynamical tail.

Outputs tail_k100.csv with columns:
    D, E_D_exact, prob_exact, emp_tau_gt_D, emp_tdesc_gt_D, counts...

Usage: python tail_experiment.py [N_samples] [K_bits] [MAXJ]
"""

import csv
import math
import random
import sys
import time
from collections import defaultdict

ALPHA = math.log(2) / math.log(3)  # log_3 2 ~ 0.6309297536


def exceptional_counts(max_d):
    """Exact |E_D| for D = 0..max_d via DP over (depth, weight).

    State (d, w) is allowed iff every prefix j <= d has w_j >= ceil(j*alpha),
    i.e. iff w >= ceil(d*alpha) at each step (w is nondecreasing, and the
    binding constraint at depth d is on w_d itself — but a prefix could
    violate earlier; the DP only propagates allowed states, so this is
    exact).
    """
    # f[w] = number of allowed length-d prefixes ending with weight w
    f = {0: 1}
    counts = {0: 1}
    for d in range(1, max_d + 1):
        need = math.ceil(d * ALPHA - 1e-12)
        g = defaultdict(int)
        for w, c in f.items():
            # append bit 0 -> weight stays w; allowed iff w >= need
            if w >= need:
                g[w] += c
            # append bit 1 -> weight w+1; allowed iff w+1 >= need
            if w + 1 >= need:
                g[w + 1] += c
        f = dict(g)
        counts[d] = sum(f.values())
    return counts


def measure_orbit(n, maxj, pow3):
    """Return (tau, t_descent); -1 if not found within maxj steps."""
    x = n
    w = 0
    tau = -1
    tdesc = -1
    n0 = n
    for j in range(1, maxj + 1):
        if x & 1:
            w += 1
            x = (3 * x + 1) >> 1
        else:
            x >>= 1
        if tau < 0 and pow3[w] < (1 << j):
            tau = j
        if tdesc < 0 and x < n0:
            tdesc = j
        if tau >= 0 and tdesc >= 0:
            break
    return tau, tdesc


def main():
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 10_000_000
    K = int(sys.argv[2]) if len(sys.argv) > 2 else 100
    MAXJ = int(sys.argv[3]) if len(sys.argv) > 3 else 5000
    MAXD_OUT = 400

    print(f"Computing |E_D| exactly for D <= {MAXD_OUT}...")
    ecounts = exceptional_counts(MAXD_OUT)
    print("  done. |E_100|/2^100 =",
          ecounts[100] / 2.0**100)

    pow3 = [3 ** i for i in range(MAXJ + 2)]

    lo = 1 << K
    rng = random.Random(20261217)
    getrandbits = rng.getrandbits

    tau_hist = defaultdict(int)
    td_hist = defaultdict(int)
    n_tau_cens = 0
    n_td_cens = 0

    print(f"Sampling N={N} integers uniform in [2^{K}, 2^{K+1}) ...")
    t0 = time.time()
    report = max(1, N // 20)
    for i in range(N):
        n = lo | getrandbits(K)
        tau, td = measure_orbit(n, MAXJ, pow3)
        if tau < 0:
            n_tau_cens += 1
            tau_hist[MAXJ + 1] += 1
        else:
            tau_hist[tau] += 1
        if td < 0:
            n_td_cens += 1
            td_hist[MAXJ + 1] += 1
        else:
            td_hist[td] += 1
        if (i + 1) % report == 0:
            print(f"  {i+1}/{N}  ({time.time()-t0:.0f}s)")

    # empirical complementary CDFs
    def surv(hist, D):
        # count of samples with value > D  (censored count as > D)
        return sum(c for v, c in hist.items() if v > D)

    rows = []
    cum_tau = 0
    cum_td = 0
    # build suffix counts efficiently
    maxkey = MAXJ + 1
    tau_suf = [0] * (maxkey + 2)
    td_suf = [0] * (maxkey + 2)
    for v, c in tau_hist.items():
        tau_suf[v] += c
    for v, c in td_hist.items():
        td_suf[v] += c
    for v in range(maxkey, -1, -1):
        tau_suf[v] += tau_suf[v + 1] if v + 1 <= maxkey else 0
        td_suf[v] += td_suf[v + 1] if v + 1 <= maxkey else 0
    # tau_suf[D] now = # samples with tau >= D; want > D => tau_suf[D+1]

    for D in range(1, MAXD_OUT + 1):
        e = ecounts.get(D)
        p_exact = (e / 2.0 ** D) if e is not None else None
        emp_tau = tau_suf[D + 1] / N if D + 1 <= maxkey else 0.0
        emp_td = td_suf[D + 1] / N if D + 1 <= maxkey else 0.0
        rows.append({
            "D": D,
            "E_D": e if e is not None else "",
            "prob_exact": p_exact if p_exact is not None else "",
            "emp_P_tau_gt_D": emp_tau,
            "emp_P_tdesc_gt_D": emp_td,
            "emp_count_tau": tau_suf[D + 1] if D + 1 <= maxkey else 0,
            "emp_count_tdesc": td_suf[D + 1] if D + 1 <= maxkey else 0,
        })

    with open("tail_k100.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    print(f"\nDone in {time.time()-t0:.0f}s. Censored: "
          f"tau>{MAXJ}: {n_tau_cens}, tdesc>{MAXJ}: {n_td_cens}")
    print("Wrote tail_k100.csv")

    # quick console summary at selected D
    print("\n D | |E_D|/2^D (exact) | emp P(tau>D) | emp P(tdesc>D)")
    for D in (10, 20, 30, 50, 80, 100, 120, 150, 200, 250, 300, 400):
        r = rows[D - 1]
        print(f"{D:3d} | {r['prob_exact'] if r['prob_exact']!='' else float('nan'):.3e}"
              f" | {r['emp_P_tau_gt_D']:.3e} | {r['emp_P_tdesc_gt_D']:.3e}")


if __name__ == "__main__":
    main()
