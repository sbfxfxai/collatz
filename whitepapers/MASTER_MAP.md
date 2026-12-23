# Collatz project - master map (Papers 1-4)

Author: Ohene Saibon, Saibon LLC / Pamo Capital Partners.
Status labels: **Proved**, **Proved-given-citation**, **Computational** (exact, finite range), **Empirical**, **Corrected**, **Closed** (route tested and fails), **Superseded**, **Open**.

**The Collatz conjecture is not proved by anything in this project.** The project proves several rigorous
partial results, closes many routes, and isolates two statements (Target 1, Target 2) that nothing here proves.

---------------------------------------------------------------------

## 1. How the project narrowed

| Stage | What was done | Outcome |
|---|---|---|
| Phase 1 (Paper 1) | Exact affine form T^(k)(n) = (3^w n + C(v))/2^k; thresholds N0(v); finite-depth descent theorem; extremal words | Exact certificates; H_K -> infinity (so no finite-depth certificate is uniform) |
| Phase 2 (Paper 2) | Descent <-> coefficient-contraction; weight rigidity; Conjecture B (H(v) < m(v)); verified region | Conjecture B proved for m(v) <= 2.8e19 or depth <= 10,439,860,590; no cycle with k <= 114,208,327,603 |
| Phase 3 (Paper 3) | 3-adic wrap digits, valuation equivalence, skew-product, conductor lifting | Exact reductions; ground-state problem reduced to equidistribution (later closed, see Paper 4) |
| Bounded-discrepancy (Paper 4) | Window-counting pigeonhole; entropy gap ln3 - phi(mu) = 0.05497947 | **Beatty/ground state closed unconditionally**; |D(s)| <= c log2 s + B excluded for c < c* = 0.0105889557 |
| Frontier (Paper 4) | Descent criterion, ~20 closed routes (cycle-size bound is a reproof of a weaker known bound) | Two surviving targets, both open |

Where it stops: Target 1 is the absence of a nontrivial cycle with k >= 114,208,327,604 (the "at least 92
circuits" fact is Hercher's, not Paper 4's). Target 2 is the quantitative descent bound sigma_T(N) <= S*(N) for
N >= 2^71; an N that fails it has sigma_T(N) > S*(N), finite or infinite, and in the infinite case D(s) <= 0
forever, D(s) -> -infinity faster than c log2 s, with sparse returns to every fixed band. Nothing here proves either target.

---------------------------------------------------------------------

## 2. Result ledger

### Paper 1 (Collatz.pdf; hal-05914367; WHITE_PAPER.md, CERTIFICATE_FORMULAS.md)
| Result | Status |
|---|---|
| Thm 1 exact affine formula, C_{j+1} = 3^{v_j} C_j + v_j 2^j | Proved |
| N0(v) = floor(C/(2^k - 3^w)) | Proved; integer-verified |
| Thm 2 C_max(k,w) = 2^{k-w}(3^w - 2^w), attained at 0^{k-w}1^w | Proved (adjacent-swap) |
| Thm 3 finite-depth structural descent (n > H_K, v_K(n) not in E_K => descent within K) | Proved |
| Thm 4 H_K monotone | Proved |
| Prop 1 + Cors: P_j nonempty iff 3^W < 2^j, unique mechanical maximiser, M(j) >= floor(W/(6 delta)), H_K -> infinity | Proved |
| Table 1: K=12,15,18 coverage 94.48%, 96.05%, 97.14%; |E_K| = 226, 1295, 7495; H_18 = 24; 1,752 leaves | Computational |
| H_100 = 867 at j=65, W=41 | Computational |
| Coverage 3,302 contractive classes at K=12 (= sum_{w<=7} C(12,w)) | Computational (hand-checked) |

### Paper 2 (phase2.pdf; PHASE2.md, ADVANCEMENTS.md)
| Result | Status |
|---|---|
| Terminal-zero, weight rigidity w(d) = floor(d alpha), admissible iff {(d-1)alpha} > 1 - alpha | Proved |
| Descent <-> contractive equivalence | Proved |
| Prop 1: M(d) < d/(2 delta_d ln 3) | Proved |
| Thm 1: Conjecture B for m(v) <= 2.8e19 (Rozier-Terracol Cor 5.4) or |v| <= 10,439,860,590 | Proved-given-citation (+ 90-digit lattice enumeration) |
| Cor 2: no cycle with k <= 114,208,327,603 (via Barina 2^71) | Proved-given-citation (weaker than Hercher). **Version-dependent:** only in the Jan-2027 text (`paper2_text.txt`, `phase2.tex`). The version reviewed by the author (cf. `phase2_fixed.tex`, Dec 2026) proves only k <= 17,087,914 and calls the extension "claimed, not independently verified". Papers 3-4 do not cite Paper 2 for this; Paper 4 Prop. cutoff derives k >= 114,208,327,604 itself |
| 22,475,498 prefixes to depth 34, only trivial violation v=10; orbit scan to 1e12, max tau = 550 at 898,696,369,947 | Computational |
| Delay-record race D(d) ~ 1.035^d d^{3/2}; m_d -> infinity <=> tau(n) < infinity | Empirical / equivalence Proved |
| Criterion min m(v) > M(d) | **False** at d = 54, 59 (do not use) |

### Paper 3 (wrap digits; revision of collatz-research/phase3.tex)
| Result | Status |
|---|---|
| Valuation equivalence: survival <=> A_s <= floor(s log2 3) | Proved |
| K_s, R_s recurrences; wrap digits c_s >= 0; y1^(s) - y1^(s-1) = 2^{A_{s-1}} c_s | Proved; re-verified s <= 600 (phase3_identity_check.py) |
| Realiser of (a_r) forces c_s = 0 eventually | Proved |
| **Converse (corrected)**: c_s = 0 eventually => a positive integer realises (a_r). The old "R_s odd" hypothesis is automatic (3m_s+1 = 2^a m_{s+1} with a >= 1 forces m_s odd) | Proved; checked on 6 real orbits (extra_check2.py, extra_check5.py) |
| **c_s >= 1 infinitely often for the mechanical word** (Converse + Paper 4 Thm B) | **Proved unconditionally** |
| v2: divergence bound n_s >= s/6 (old Reduction 4) | **Removed** from Paper 3 (vacuous after Thm A/B); see changelog |
| **v2: truncation fact**: y^(s) = least residue of x*_s mod 2^{A_s}; truncations of the 2-adic ground state are monotone non-decreasing integers | Proved; verified mechanical word s<=400 and 300 random words (paper3_checks.py) |
| **v2: Level-2 equivalence**: "c_s >= 1 i.o. for every survival word" <=> tau(n) < inf for all n (Prop val + Thm equiv) | Proved, but a **pure reformulation**: no new leverage on Level 2 |
| **v2: Prop level3**: Level 2 and Conj B => Collatz (T^(tau)(n) < n, strong induction) | Proved given Paper 2 Lemma 3 |
| v2: notation table (alpha=log_3 2, T-steps in Papers 1-2 vs mu=log_2 3, Syracuse in 3-4); Thm ground cites Paper 4 Thms 3.1/3.2 | Editorial |
| v2: finite words: oddness of R_s can fail; realisation <=> R_s odd on tail (483 random words) | Proved/Computational; the earlier "oddness gap" claim for infinite words was WRONG (retracted) |
| Exact h-step unrolling; conductor lifting (no finite Z/2^K invariant) | Proved; unrolling verified s<120, h<=8 |
| Skew-product, unique ergodicity of the base | Proved |
| Exact 2-adic formula R_s = -sum_{j>=1} 3^{-j} 2^{A_{s+j-1}-A_s} once wraps stop | Proved; checked mod 2^200 on 5 real orbits |
| "Graph-support dichotomy" (omega-limit set in graph of g) of the old draft | Dropped: not proved (g discontinuous, graph not closed) |
| Equidistribution => density of {c_s = 0} is (3 - log2 3)/4 = 0.3538 | Proved conditional on Wrap Lemma (no longer needed for c_s >= 1 i.o.) |
| Wrap Lemma (equidistribution of (theta_s, R_s mod 2^k)) | Open / Empirical (density 0.3557 at s <= 3000, re-run; 0.360 at s <= 1e4 quoted from old draft) |
| Wrap-digit rule: a_s=1: c_s=0 iff R_{s-1} odd (old draft said even); a_s=2: c_s=0 iff R_{s-1} = 1 mod 4 | Corrected; checked s <= 300 |
| **Problem 1 (x* not in Z>0)** | **Proved unconditionally by Paper 4 Thm A + oddness (Thm B). The draft's "conditional" label is superseded.** |
| Problem 2 (c_s >= 1 i.o. for every survival word, i.e. tau finite for all n), Problem 3 (Conj. B beyond verified region) | Open |
| Parry-Veech/Bourgain-Gamburd route, counting + "rationality criterion", Mahler PF spectral gap | Closed (see section 4) |

### Paper 4 (bounded discrepancy, window lemma, frontier; source: paper_2adic.tex Sec. 2, 11-13, STATUS.md)
| Result | Status |
|---|---|
| Exact formula n_s = N 2^{-D} + (1/3) sum 2^{D(j)-D(s)}; Window lemma | Proved |
| **Thm A**: no odd N has |D(s)| <= W for all s | Proved |
| **Thm B**: no positive integer realises the Beatty word | Proved (oddness forced, then Thm A, W=1) |
| Prop descent: n_sigma < N if N >= sigma/(3(2^{d(sigma)} - 1)) | Proved |
| Prop cutoff: n_min >= N0 => k >= d*(N0); first row 114,208,327,604 (N0 = 2^68..2^71.884 = B(d*)) | Proved given Barina 2^71 + computed lattice enumeration; REPROOF of a weaker known bound (Hercher Cor. 29, conditional on verification to 3*2^69 which Barina covers: K > 1.375e11 odd elements; k > K log2 3 = 2.18e11 is our arithmetic; stronger), not a headline result |
| Prop KL: ln3 - phi(mu) = KL(Geom(1 - 1/mu) || Geom(1/2)) = 0.0549794728 | Proved |
| Thm slow: c* = 0.0105889557; Rem onesided: 2c* = 0.0211779 | Proved; constants Computational (40 digits, constants_check.py) |
| Thm return (a) density > 1/2 + delta, (b) gaps <= eta i, eta < 0.0526 | Proved |
| Prop ratail: eventually periodic parity word with 2^k < 3^m impossible | Proved |
| Prop cofactor; Prop recurrence (two visits of one window) | Proved; exact reformulations only |
| Cycle structure: product identity, tail-run congruence, K_max, cone anchoring | Proved |
| Target 1: (2^k - 3^m) does not divide K_m(w) for k >= 114,208,327,604 | Open |
| Target 2: sigma_T(N) <= S*(N) for all N >= 2^71 | Open |
| Exponent of S*: observed 0.50-0.52 (sstar_exponent_table.py). The 0.116 provable exponent was removed from Paper 4 (unchecked reading of 7.616; deferred in Paper 2) | Computational |

Beatty 2-adic framework (near-periodicity, balance equation, zero-block conditional theorem, Wall I/II) is kept in
`paper_2adic.tex`; status: near-periodicity **Computational** (verified through q_k = 31,867; not proved for any a_k),
zero-block conjecture **Open**, conditional main theorem now **Superseded** by Thm B.

---------------------------------------------------------------------

## 3. Do-not-use / superseded documents

| Document(s) | Problem |
|---|---|
| MATHEMATICAL_CORRECTIONS.md, SUMMARY_OF_CORRECTIONS.md, REVISION_COMPLETE.md, K_RESULTS_SUMMARY.md, CORRECTIONS.md (both folders) | Claim "only 9.2% of parity vectors achievable (377/4096)" and "2,608 contractive classes at k=12". Contradict the Terras bijection and the Paper 1 count 3,302 (= sum_{w<=7} C(12,w)); inconsistent scaling laws 2^{floor(k/3)+1}, 2^{k-7}, Theta(2^{k/3}) |
| THRESHOLD_ANALYSIS.md | "Super-exponential spikes" retracted in CORRECTIONS.md |
| Collatz_Proof_Report.pdf | "Complete proof" from empirical ratio c/k ~ 0.37; heuristic, invalid |
| PROOF_FINAL.md | mod-4 wrap machine; refuted (PROOF_ATTEMPT_LOG.md Attempt 1) |
| PROOF_NEAR_PERIODICITY.md | "COMPLETE PROOF"; PROOF_STATUS.md and paper_2adic Rem. nearperiod_gap say incomplete |
| BEATTY_UNCONDITIONAL_PROOF.md | Marked INVALID by its own audit; Thm B in Paper 4 is a different, correct proof |
| BAKER_STATUS.md | Open sketch only |
| ATTACK_A_RESULTS.md, ATTACKS_SUMMARY.md | Attack A (window chaining) invalid; Attack B dead |
| PAPER_DRAFT.md | Sec 4.2 scaling law wrong; Secs 5A/5B conditional/unverified; Thm B conditional with a 1e11 < m <= 7.1e11 gap, superseded by Paper 2 region |
| TRANSFER_OPERATOR_FINDINGS.md | Fixed-conductor spectral gap is degenerate = Collatz restated; circular |
| ADVANCEMENTS.md, PHASE2.md (early parts) | Older Phase 2 numbers (17,087,914 region, 1e12 scan); use Paper 2 |
| REDUCTIONS.md Problem-1 "conditional" language; |x*| > 2^1,048,555 certificate | Superseded by Thm B (moot) |
| Reduction "Linear-growth contradiction", "Convergent squeeze", Kolmogorov argument, c_s-bounded "kill shot", tail-sum | Invalid (REDUCTIONS.md, Falsified approaches) |

---------------------------------------------------------------------

## 4. Closed routes (do not retry)

Circuit-product tautology; congruences on K (v2 = v3 = 0 on 107,380 words); spectral structure mod 2^M
(S not well defined on residues); 2-adic input pinning; entropy squeeze / first moment (control N = 12,235,060,455, sigma_T = 345);
sign-noise amplification; Bernstein Phi (identity); rotation sums; D_s -> 0 (false); "small D forces large a" (false);
Sturmian mean of 2^D; cofactor S-unit form (Baker gives nothing); Ostrowski blocks; window recurrence at large height;
Korec/Terras short intervals; irrationality-measure bound on S*; larger verified range N0 (step function only);
Eneström-Kakeya root geometry of H_w; Baker/Yu/Subspace; Birkhoff a.e. -> all; Parry-Veech + Bourgain-Gamburd;
counting + rationality criterion; Mahler PF spectral gap; bit-locking; odd-k near-periodicity analogue.

---------------------------------------------------------------------

## 5. Reproducibility index

| Script | Verifies |
|---|---|
| whitepapers/phase3_identity_check.py | wrap identities (s<=600), K_s/2^A >= s/6, c_s=0 density, real-orbit monotonicity, K_s odd, h-step unrolling |
| whitepapers/paper3_checks.py | truncation fact, real-orbit converse, wrap-digit rule, finite words, valuation equivalence tau=ceil(sigma mu), descent criterion |
| whitepapers/cutoff_certified.py | Paper 4 Table 2 (d* table) in interval arithmetic (use --selftest for the brute-force comparison) |
| whitepapers/lattice_lemma_check.py, cycle_criterion_check.py, sstar_exponent_table.py | Paper 4 Lem. enum, Prop. cyclecrit, S* exponent |
| whitepapers/constants_check.py | mu, phi(mu), c*, 2c*, c_T, KL, 0.0526, 1.64179 (40-digit mpmath) |
| collatz-models/cutoff_vs_range.py, cutoff_table_final.py | d*(N0) table |
| collatz-models/sstar_exponent_audit.py | S* exponent |
| collatz-models/cofactor_system_test.py, cof_det.py | Prop cofactor |
| collatz-models/recurrence_lemma_audit.py | Prop recurrence |
| collatz-models/korec_short_interval.py, korec_short_sandwich.py | Korec closure |
| collatz-models/ostrowski_*.py, cycle_poly_roots.py, beatty_tail_check.py, ud_argmax30.py, jstar_phi_check.py, circuit_oscillation_bound.py | closed routes |
| collatz-research/lattice_prop1_check.py, verify_H_M_bound.py, conjecture_B.py, scan_tau.rs | Paper 2 |
| collatz-models/audit_mk_parity.py, mechanism_b_cross_scale.py, result19_extend_q31867.py, final_proof_zero_block.py, verify_result25.py, wall1_block_decomp.py, wall2_cycle_tests.py, wall2_cone_checks.py | 2-adic Beatty framework |

---------------------------------------------------------------------

## 6. Files in this folder

| File | Content |
|---|---|
| paper3_wrap_digits.tex/.pdf | Paper 3 v2 (10 pp): wrap digits, truncation fact, Level-2 equivalence, ground state (cites Paper 4 Thms A,B), skew-product, conductor lifting, failed routes, changelog |
| paper4_bounded_discrepancy.tex/.pdf | Paper 4 (11 pp, v2: enumeration lemma, cycle criterion): Thm A, Thm B, KL, slow growth, return times, descent, cycle-size consequence (weaker than known), cycle identities, frontier |
| MASTER_MAP.md | this file |
| phase3_identity_check.py, paper34_checks.py, constants_check.py, paper3_checks.py | verification scripts (paper3_checks.py runs all six Paper 3 check groups) |
| extra_check*.py | scratch checks cited in Paper 3 (extra_check2: real-orbit converse; extra_check4: finite-word realisation vs oddness; extra_check5: divisibility for all s) |
| paper2_text.txt, p1-*.png | extracted text / page images of Papers 2 and 1 |
