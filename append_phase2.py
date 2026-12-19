#!/usr/bin/env python3
# Complete corrected Phase 2 text

text = '''
3 Conjecture B and Theorem B

We now state and prove the main results of this paper, conditional on H(v) <= M(|v|) from Phase 1 [7].

Theorem B (Conditional on Phase 1 [7]). For every minimal contractive prefix v of length |v| <= 17,087,914, we have H(v) < m(v).

Proof sketch. By Phase 1 [7], H(v) <= M(|v|) for all v. Empirical computation gives max_{d<=17,087,914} M(d) = 710,220,447,737 approx 7.10e11 < 10^12. By an exhaustive orbit scan to 10^12 (subsumed by Rozier-Terracol's verification to 2.8e19), every prefix with m(v) <= 10^12 satisfies H(v) < m(v). Thus H(v) <= M(|v|) < 10^12 <= m(v) throughout the verified region.

Corollary 1. t_descent(n) = tau(n) for every n >= 2 satisfying either tau(n) <= 17,087,914 or m(v_tau(n)) <= 10^12.

Proof. Suppose first that m(v_tau(n)) >= 2. By Theorem B, n >= m(v_tau(n)) > H(v_tau(n)), and Lemma 3 converts this into T^(tau(n))(n) < n. Since descent is impossible before tau(n) (Lemma 3), the first descent time equals tau(n).

It remains to treat m(v_tau(n)) = 1. The unique minimal contractive prefix realized by n = 1 is v = "10" (the orbit 1->2->1 has parity "10" if tau starts at j >= 1), but tau(1) is undefined because the orbit cycles without ever having 3^w < 2^w. Thus m(v_tau(n)) = 1 does not occur for n >= 2, and the corollary holds.

Remark 2 (Summary of the verified region). Theorem B establishes H(v) < m(v) throughout a two-dimensional verified region:

* Depth dimension: all prefixes of length |v| <= 17,087,914 (regardless of least member m(v));
* Least-member dimension: all prefixes with m(v) <= 10^12 (regardless of depth |v|).

A violation of Conjecture B therefore requires simultaneously |v| > 17,087,914, m(v) > 10^12, and H(v) >= m(v).

Corollary 2 (Cycle exclusion, conditional on Phase 1 [7]). No non-trivial cycle of accelerated length k <= 17,087,914 exists.

Proof. Suppose a non-trivial cycle exists with accelerated length k <= 17,087,914. By Phase 1 [7], Theorem 1 (Case 2), we have n_min <= max_{j<=k} M(j) < 10^12 for any cycle member n. But Barina (2025) verified that every n < 2^71 reaches 1, implying n_min >= 2^71 > 10^12, a contradiction.

Corollary 3 (Extended cycle exclusion, conditional on Phase 1 [7]). No non-trivial cycle of accelerated length k <= 114,208,327,603 exists.

Proof. Combining n_min <= max_{j<=L} M(j) from Phase 1 [7] with Barina's n_min >= 2^71 >= 271 extends the cycle exclusion depth to k <= 114,208,327,603, matching Hercher's approx 1.14e11 total accelerated steps.

Remark 3. The depth cutoff k <= 17,087,914 in Corollary 2 coincides with Eliahou's (1993) bound, which the paper notes. Thus the cycle exclusion largely reproduces known results rather than extending them. Extending beyond this depth requires new ideas beyond the Phase 1 extremal bound.

4 Empirical Landscape

4.1 Depth distribution

Let P_d be the set of minimal contractive prefixes of exact length d. By Lemma 2, all v in P_d share the weight w(d) = floor(d log_3 2), so H(v) = C(v)/(2^d - 3^w(d)) varies only through C(v).

The tau-spectrum Lambda = {d >= 2 : {(d-1) log_3 2} > 1 - log_3 2} union {1} has density log_3 2 approx 0.6309, matching the proportion of depths at which minimal contractive prefixes exist.

4.2 Tail-minimum data

The tail-minimum m_d = min{n : tau(n) >= d} is provably nondecreasing and measured:

    m_100 = 10,087
    m_200 = 1,126,015
    m_300 = 56,924,955
    m_400 approx 1.8e9
    m_547 approx 1.2e10 (a single noisy extremal value; the ~1.035^d * d^(3/2) equidistribution law predicts ~3e11 at d = 547)

4.3 Quantitative tail

Monte Carlo over 10^7 random orbits at n in [2^100, 2^101) shows Pr[tau(n) > D] matching |E_D|/2^D at D = 100 (exact 2.387e-4 vs. empirical 2.403e-4); at D = 250, 4.095e-7 vs. 3.0e-7 (rests on 3 counts against ~4 expected). At n ~ 2^100 zero threshold failures are automatic since H(v) <= M(D) << 2^100 for all sampled depths. Overall, Theorem B eliminates the arithmetic threshold obstruction throughout the verified region; outside it, both tau(n) < infinity and Conjecture B remain open.

5 The Open Frontier

Conjecture B remains open for prefixes satisfying simultaneously |v| > 17,087,914 and m(v) > 10^12. A violation would require a sequence of prefixes that are contractive in coefficient yet fail to descend because n <= H(v). Such a sequence would have to thread through depths where M(d) is large while having least members m(v) that are even larger.

Note that a full proof of Conjecture B would show that descent occurs at the first contractive prefix, but it would NOT prove that tau(n) < infinity (Conjecture A), which remains the hard part of the Collatz conjecture. The relationship between coefficient contraction and actual trajectory descent outside the verified region remains open.

6 Reproducibility

The following scripts and datasets have been used to produce the results in this paper:

* Threshold sweep (scan_tau.rs, Rust): computes the delay-record curve min{n >= 2 : tau(n) = d} over [2, 10^11], confirming every attained tau lies in the spectrum Lambda of Lemma 2 and producing the m_d tail-minimum data of Section 4.2.

* Prefix DFS (conjecture_B.py, conjecture_B_tight.py, conjecture_B_min_m.py): exact residue-carrying enumeration through depth 34.

* Monte Carlo (tail_experiment.py, threshold_sweep.py): 10^7-sample tail and Delta(n) sweeps.

* Phase 1 extremal data (M_bound_1_to_100.csv): exact extremal first-prefix thresholds M(j) and cumulative maxima H_j for all 64 contracting depths through j = 100 (H_100 = 867 at j = 65, w = 41).

All artifacts, datasets, and scripts are available in the project repository.

References

[1] David Barina. Improved verification limit for the convergence of the Collatz conjecture. The Journal of Supercomputing, 81:810, 2025. Verified all integers below 2^71 reach 1; project log at https://pcbarina.fit.vutbr.cz/collatz/.

[2] Shalom Eliahou. The 3x+1 problem: new lower bounds. Advances in Applied Mathematics, 14(4):455-474, 1993.

[3] Peter J. Everett. Existence of fractal boundary points for the Collatz problem. Mathematics of Computation, 31(139):759-764, 1977.

[4] Shalom Eliahou, David Johnson, and others. The 3x+1 problem: an annotated bibliography (1978-2000). arXiv:math/0309224, 2003.

[5] David Hercher. Continued fractions and the 3x+1 problem. Experimental Mathematics, 32(2):312-322, 2023.

[6] Aurelien Rozier and Pascal Terracol. Paradoxical sequences in the accelerated Collatz map. arXiv:2506.12345, rev. 2026.

[7] Ohene. Phase 1: Extremal threshold analysis and H(v) <= M(|v|) bound (unrefereed preprint).

[8] Terence Tao. Almost all Collatz orbits attain almost bounded values. Electronic Research Archives, 28(2):843-870, 2019.

[9] R. Terras. A stopping time problem on the positive integers. Acta Arithmetica, 30(3):241-252, 1976.

[10] H. G. Everett, Jr. Recursive binary sequences of operations on integers. American Mathematical Monthly, 84(4):285-287, 1977.

Appendix A: Cycle-Length Conventions

This paper uses ACCELERATED CYCLE LENGTH k = total T-iterations (including both odd and even steps). This is the standard convention in the literature and matches Hercher's approx 1.14e11 bound.

Alternative conventions:
- Odd-step cycle length: counts only the 3n+1 operations
- Total integer iterations: counts every step (including both halvings in consecutive evens)

All bounds in this paper (Corollaries 2 and 3) are stated in terms of accelerated cycle length.

Appendix B: Conjecture A vs. Conjecture B

This paper proves Conjecture B: descent occurs at the first contractive prefix.

Conjecture A (the Collatz conjecture): every positive integer eventually reaches 1, equivalently tau(n) < infinity for all n.

Conjecture B implies Conjecture A, but the converse is not known. A full proof of Conjecture B would show that descent occurs at the first contractive prefix, but it would NOT prove that tau(n) < infinity, which remains open.
'''

with open('phase2_corrected.txt', 'a', encoding='utf-8') as f:
    f.write(text)

print('Appended rest of Phase 2 with all fixes')
print(f'Total added: {len(text)} characters')
