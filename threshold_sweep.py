"""
Threshold-regime sweep: measure the arithmetic obstruction.

For n uniform in [2^K, 2^{K+1)) we record tau(n) (first contractive prefix
depth) and t_descent(n) (first j with T^j(n) < n), then

    Delta(n) = t_descent(n) - tau(n)   >= 0   (Lemma: never negative)

and the conditional delay probability P(Delta > 0 | tau = D).

At large K (e.g. 100) n >> H(v) always, so Delta = 0 identically.
At small K, deep contractive prefixes can have H(v) > n, producing
"paradoxical delays": the orbit contracts coefficient-wise but does not
descend until a later prefix.

Outputs threshold_k{K}.json + console summary.

Usage: python threshold_sweep.py [K] [N_samples] [MAXJ]
"""

import json
import random
import sys
import time
from collections import defaultdict


def measure_orbit(n, maxj, pow3):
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
    K = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    N = int(sys.argv[2]) if len(sys.argv) > 2 else 10_000_000
    MAXJ = int(sys.argv[3]) if len(sys.argv) > 3 else 20000

    pow3 = [3 ** i for i in range(MAXJ + 2)]
    lo = 1 << K
    rng = random.Random(20261217 + K)
    getrandbits = rng.getrandbits

    # per-tau stats: [count, delayed_count, sum_delta, max_delta]
    tau_stats = defaultdict(lambda: [0, 0, 0, 0])
    delta_hist = defaultdict(int)
    violations = 0
    n_tau_cens = n_td_cens = 0

    print(f"K={K}: N={N} samples in [2^{K}, 2^{K+1}), MAXJ={MAXJ}")
    t0 = time.time()
    report = max(1, N // 20)
    for i in range(N):
        n = lo | getrandbits(K)
        tau, td = measure_orbit(n, MAXJ, pow3)
        if tau < 0 or td < 0:
            if tau < 0:
                n_tau_cens += 1
            if td < 0:
                n_td_cens += 1
            continue
        if td < tau:
            violations += 1
        delta = td - tau
        s = tau_stats[tau]
        s[0] += 1
        if delta > 0:
            s[1] += 1
        s[2] += delta
        if delta > s[3]:
            s[3] = delta
        if delta <= 50:
            delta_hist[delta] += 1
        else:
            delta_hist["51+"] += 1
        if (i + 1) % report == 0:
            print(f"  {i+1}/{N}  ({time.time()-t0:.0f}s)")

    total = sum(s[0] for s in tau_stats.values())
    delayed = sum(s[1] for s in tau_stats.values())
    print(f"\n=== K={K} RESULTS ({total} complete orbits, "
          f"{time.time()-t0:.0f}s) ===")
    print(f"Lemma violations (t_descent < tau): {violations}")
    print(f"Censored: tau>{MAXJ}: {n_tau_cens}, "
          f"tdesc>{MAXJ}: {n_td_cens}")
    print(f"Overall P(Delta>0) = {delayed}/{total} "
          f"= {delayed/total:.4e}")
    print(f"Mean Delta = {sum(s[2] for s in tau_stats.values())/total:.4f}")
    print(f"Max Delta = {max(s[3] for s in tau_stats.values())}")

    print("\n D=tau | count | P(D>0|tau=D) | mean_Delta | max_Delta")
    for d in sorted(tau_stats):
        c, dl, sm, mx = tau_stats[d]
        if c >= max(1, total // 10000) or d <= 30:
            print(f"{d:4d} | {c:8d} | {dl/c:.4e} | {sm/c:9.3f} | {mx}")

    out = {
        "K": K, "N": N,
        "total": total,
        "violations": violations,
        "P_delta_pos": delayed / total,
        "mean_delta": sum(s[2] for s in tau_stats.values()) / total,
        "max_delta": max(s[3] for s in tau_stats.values()),
        "tau_stats": {str(d): v for d, v in sorted(tau_stats.items())},
        "delta_hist": {str(k): v for k, v in sorted(delta_hist.items())},
    }
    fn = f"threshold_k{K}.json"
    with open(fn, "w") as f:
        json.dump(out, f)
    print(f"\nSaved {fn}")


if __name__ == "__main__":
    main()
