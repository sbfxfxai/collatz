# Proved Results and Verified Computations

This document lists the theorems, propositions, and computational results across the four-paper series on the accelerated Collatz map. None of it proves the Collatz conjecture. Novelty against the literature has not been checked, except for the cycle-length cutoff, which is a reproof of a weaker known bound.

## Paper 1: Exact Affine Certificates and Prefix-Based Shrinkage Analysis
**Status: Proved & Computed**

*   **Theorem 1 (Exact Affine Form):** T^(k)(n) = (3^w·n + C(v)) / 2^k with exact integer recursion for C(v).
*   **Theorem 2 (Extremal Path Constant):** C_max(k, w) = 2^(k-w)·(3^w - 2^w), attained by the word 0^(k-w)1^w.
*   **Theorem 3 (Finite-Depth Structural Descent):** For every n > H_K, if the parity vector v_K(n) ∉ E_K, there exists j ≤ K such that T^(j)(n) < n.
*   **Theorem 4 (Monotonicity):** H_{K+1} ≥ H_K for all K ≥ 1.
*   **Proposition 1 (Extremal Witnesses):** The vectors maximizing the threshold are mechanical (Sturmian) words of slope log_3(2).
*   **Corollary 3 (Unbounded Thresholds):** H_K → ∞ (specifically H_K ≥ 0.066·K^2 infinitely often via continued fraction convergents).
*   **Computed (Depth 18):** 254,649 of 262,144 classes (97.14%) covered by 1,752 leaf certificates; H_18 = 24.
*   **Computed (Depth 100):** H_100 = 867, attained at j=65, w=41.

## Paper 2: A Verified-Region Theorem for the Collatz Descent-Time Threshold Inequality
**Status: Proved (some given external verifications and a proof sketch)**

*Version Caveat: This list follows the phase2.tex line. The live phase2.html may differ. Paper 4 independently proves the k ≥ 114,208,327,604 cutoff from its own descent criterion and Bařina.*

*   **Lemma 1 (Terminal Zero):** Every minimal contractive prefix of length d ≥ 2 ends in 0.
*   **Lemma 2 (Weight Rigidity):** All minimal contractive prefixes of length d share the weight w(d) = ⌊d·log_3(2)⌋.
*   **Lemma 3 (Descent-Contractive Equivalence):** T^(τ(n))(n) < n if and only if n > H(v_{τ(n)}).
*   **Proposition 1 (Polynomial Growth):** M(d) = O(d^{C_B+1}) via Baker's theorem. Status: Proof sketch.
*   **Theorem 1 (Theorem B / Verified Region):** H(v) < m(v) for all minimal contractive prefixes with m(v) ≤ 2.8×10^19 (Case 1, proved given Rozier–Terracol), and for all prefixes of length ≤ 10,439,860,590 (Case 2, proved given the proof sketch of Prop 1).
*   **Corollary 1:** t_descent(n) = τ(n) whenever τ(n) ≤ 10,439,860,590 or m(v_{τ(n)}) ≤ 2.8×10^19.
*   **Corollary 2 (Cycle Elimination):** No non-trivial cycle of accelerated length k ≤ 114,208,327,603 (given Bařina's 2^71 verification, the Prop 1 proof sketch, and Lemma 4).
*   **Lemma 4 (Lattice Enumeration):** Exhaustive interval-arithmetic search certifying the analytic bound stays below thresholds for all admissible depths.

## Paper 3: The Collatz Wrap-Digit Obstruction and the Ground-State Problem
**Status: Proved (some conditional on equidistribution)**

*   **Proposition 2.2 (Valuation Equivalence):** τ(n) = ⌈σ(n)·μ⌉. An orbit has infinite stopping time if and only if its valuation word is a survival word (A(s) ≤ ⌊s·μ⌋).
*   **Lemma 3.2 (Recurrence & Congruence):** K_s = 3·K_{s-1} + 2^{A_{s-1}} and 2^{a_s}·R_s ≡ 3·R_{s-1} + 1 (mod 3^s).
*   **Lemma 3.4 (Wrap Digit Bounds):** 0 ≤ c_s < 2^{a_s}. c_s = 0 if and only if 2^{a_s} divides 3·R_{s-1} + 1.
*   **Proposition 3.5 (Truncations):** y(s) = x* mod 2^{A_s}. The truncations are non-decreasing: y(s) - y(s-1) = 2^{A_{s-1}}·c_s ≥ 0.
*   **Theorem 3.6 (Realiser Equivalence):** c_s = 0 eventually ⟺ x* is a positive integer ⟺ the word is realised by a positive integer. (Known Bernstein–Lagarias correspondence in new bookkeeping).
*   **Corollary 3.9 (Level 2 Reformulation):** τ(n) < ∞ for all n ≥ 2 is equivalent to "c_s ≥ 1 infinitely often for every survival word." (A reformulation, not a proof of Level 2).
*   **Theorem 4.1 (Ground-State Closure):** The mechanical (Beatty) word is not realised by any positive integer (x* ∉ ℤ>0). Proved using Paper 4, Theorems A and B.
*   **Theorem 4.3 (Exact 2-adic Formula):** If wraps eventually vanish (c_s = 0 for all s > S₀), then for s ≥ S₀: R_s = -∑_{j≥1} 3^{-j}·2^{A_{s+j-1} - A_s} in ℤ_2.
*   **Proposition 6.2 (Conductor Lifting):** R_{s+h} mod 2^k requires R_s mod 2^{k+ΔA_h}. This is an a priori obstruction to finite-state or bounded-conductor Fourier methods applied to R_s mod 2^k for fixed k.
*   **Proposition 7.1 (Reduction to Collatz):** Level 2 (finite τ) + Conjecture B (H(v) < m(v)) implies the full Collatz conjecture.
*   **Theorem 8.1 (Conditional Density):** For the mechanical word, if joint equidistribution holds, the density of {c_s = 0} is (3 - μ)/4 ≈ 0.3538. (Empirical density is 0.3597 for s ≤ 10^4).

## Paper 4: Bounded Discrepancy, the Window Lemma and the Surviving Frontier
**Status: Proved & Documented Open Targets**

*   **Lemma 2.1 (Exact Formula):** n_s = N·2^{-D(s)} + (1/3)·∑_{j<s} 2^{D(j) - D(s)}.
*   **Lemma 2.2 (Window Lemma):** 2^S·n_t = 3^i·n_{t-i} + K'(w). The last i steps fix the value mod 3^i.
*   **Theorem 3.1 (Theorem A: Bounded Discrepancy):** No positive integer has |D(s)| ≤ W for all s.
*   **Theorem 3.2 (Theorem B: Beatty Closure):** No positive integer realises the Beatty word A(s) = ⌊s·μ⌋.
*   **Proposition 3.4 (Entropy Gap Identity):** The gap ln(3) - φ(μ) = 0.0549794728 equals the Kullback-Leibler divergence KL(P_q || P_{1/2}).
*   **Theorem 3.5 (Slow Growth):** No positive integer satisfies |D(s)| ≤ c·log_2(s) + B for c < c* = 0.0105889557. (Vacuous below s ≈ 2^94).
*   **Proposition 3.8 (Eventually Periodic):** An eventually periodic parity word forces an eventual cycle with 2^k > 3^m.
*   **Theorem 3.9 (Return Times):** Orbits with D(s) ≤ 0 cannot return to a fixed band [-W_0, 0] with upper density > 1/2, or with gaps < η·i (η < 0.0527). (Excludes nothing typical).
*   **Proposition 4.1 (Descent Criterion):** If N ≥ σ / (3·(2^{d(σ)} - 1)), where σ = σ_T(N), then n_σ < N.
*   **Proposition 4.3 (Cycle Cutoff):** Given Bařina's 2^71, any non-trivial cycle requires k ≥ 114,208,327,604 halvings and m ≥ 72,057,431,991 odd steps.
*   **Lemma 4.4 (Exhaustive Enumeration):** Interval-arithmetic certification of the cutoff table.
*   **Proposition 5.1 (Cycle Criterion):** A positive odd n_0 with these valuations and n_m = n_0 exists if and only if D > 0 and D divides K. It is nontrivial if and only if K/D > 1.
*   **Proposition 5.6 (Circuit Cofactor System):** Exact reformulation of the cycle equation into c coupled two-term S-unit equations: 2^{b_u + r_{u+1} - 1}·q_{u+1} - 3^{r_u}·q_u = 2^{b_u-1} - 1.
*   **Proposition 5.7 (Two Visits):** If a window repeats at t_1 < t_2, then n_{t_2} - n_{t_1} = 3^i·q and n_{t_2-i} - n_{t_1-i} = 2^S·q.

## The Honest Boundary (Summary)

**What is Proved:**
*   Bounded discrepancy is impossible.
*   Slowly growing discrepancy (up to 0.0105·log_2(s)) is impossible (vacuous below s ≈ 2^94).
*   The Beatty (mechanical) word is excluded.
*   The arithmetic obstruction H(v) < m(v) is absent on the verified region (given Rozier–Terracol for the 2.8×10^19 range, and Paper 2's Prop 1 proof sketch for the depth range).
*   Level 2 + Conjecture B implies Collatz.
*   The exact 2-adic and 3-adic structural identities (Wrap digits, Window lemma, Cofactor system).

**What Remains Open:**
*   **Level 2:** τ(n) < ∞ for every n ≥ 2.
*   **Conjecture B:** H(v) < m(v) beyond the verified region.
*   **Target 1:** Ruling out (2^k - 3^m) | K_m(w) for every admissible w and every k ≥ 114,208,327,604.
*   **Target 2:** Proving σ_T(N) ≤ S*(N) for every odd N ≥ 2^71.
