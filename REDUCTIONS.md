# Theorem-Shaped Reductions — Campaign Output

Status labels: **[PROVEN]** = rigorous, machine-verified or short proof;
**[EMPIRICAL]** = strong numerical evidence, no proof;
**[OPEN]** = precise conjecture, equivalent to (a fragment of) the Collatz conjecture.

Notation: `α = log_3 2`; accelerated Collatz step `T(n) = n/2` (even) or `(3n+1)/2` (odd);
`w_j` = # odd steps among first `j` accelerated steps; `k_j = w_j − ⌈jα⌉`;
survival `⟺ k_j ≥ 0 ∀j`; bounded excess `⟺ k_j ∈ [0,B]`.
Syracuse coordinates: `y_{r+1} = (3y_r+1)/2^{a_r}`, `a_r = v_2(3y_r+1) ≥ 1`,
`A_s = Σ_{r≤s} a_r`.

---

## Reduction 1 — Syracuse Valuation Equivalence [PROVEN, elementary equivalence / OPEN consequence]

**Statement.** For an orbit with odd iterates `y_1, y_2, …`:

```
survival (k_j ≥ 0 ∀j)   ⟺   A_s ≤ ⌊s·log_2 3⌋   for all s ≥ 1
bounded excess (k_j ∈ [0,B]) ⟺ ⌊s·log_2 3⌋ − B′ ≤ A_s ≤ ⌊s·log_2 3⌋
```

**Status.** The equivalence is exact (verified algebraically and numerically:
first `A_s`-violation coincides with the `τ`-death step for all 176 record
orbits). Bounded excess forces the valuation word `a_r` to be a bounded-defect
approximation of the mechanical/Sturmian word of slope `log_2 3` — increments
of `⌊s·log_2 3⌋` lie in `{1,2}`, so `a_r ∈ {1,2}` with rare compensated
excursions. This is a *reformulation*, not yet an exclusion.

**Scripts:** `syracuse_check.py`.

---

## Reduction 2 — No-Hair / Meander Scrambling [EMPIRICAL]

**Statement.** The parity word of a finite Collatz delay record is
statistically indistinguishable from a uniform random meander conditioned on
(i) surviving `d` steps and (ii) dying at `k=0`.

**Evidence (all exact or near-exact):**

- Exact DP enumeration (`tube_exact.py`, `tube_endzero.py`): uniform measure
  over length-`d` survival words peaks at `k=1`; conditioning on death at
  `k=0` reproduces the orbit `k`-histogram almost exactly (peak `k≈4–5`,
  `P(k=0)≈0.03` vs orbit `0.038`).
- Orbit `k`-walks (`kwalk_stats.rs`, `bounded_excess.rs`): `k_max ≤ 15`,
  all deaths via `k=0→−1`, `P(v_j=δ_j)≈0.537` ≈ chance — no skeleton tracking.
- Motif/run-length spectra (`motif_*.py`, `meander_compare.py`): orbit
  enrichment/depletion fully explained by `k`-process conditioning.
- Residues (`residue_analysis.py`): record holders uniform over `E_m`
  (`m=10…18`, mean normalized rank ≈0.51); `v_2(n+1)` mildly enriched at
  high fuel — explained by min-`n` selection.

**Consequence.** `F' ∩ Z_{>0} = ∅`, if true, leaves **no statistical trace**
in word statistics or residue classes — *consistent with* the obstruction
being purely arithmetic (statistical indistinguishability itself proves
nothing; it is what the standard stochastic model predicts).

---

## Reduction 3 — Parameter-Free Wrap-Digit Obstruction [PROVEN reduction / OPEN lemma]

**Setup.** For the ground state `A_s = ⌊s·log_2 3⌋` (i.e. `k_j ≡ 0`), define

```
K_s = Σ_{r=1}^{s} 3^{s-r} 2^{A_{r-1}}      (A_0 = 0)
R_s = (2^{−A_s} K_s) mod 3^s  ∈ [0, 3^s)
```

(`R_s` is parameter-free: depends only on the mechanical `A_r`.)

**Proven facts:**

1. If `y_1 ∈ Z_{>0}` realizes the ground state, then `y_{s+1} = O(s)` and
   `y_{s+1} ≡ R_s (mod 3^s)`; for `s` past an effective bound
   (`3^s > 2y_1 + Cs`), `y_{s+1} = R_s` exactly.
2. The `R_s` satisfy the exact congruence
   `2^{a_s} R_s ≡ 3R_{s-1} + 1 (mod 3^s)` for all `s` (verified to `s=300`,
   then via fast recurrence to `s=10,000`).
3. Writing `2^{a_s}R_s = 3R_{s-1} + 1 + c_s·3^s`, the wrap digit
   `c_s ∈ {0,1,2,3}` satisfies `c_s ≥ 0` always (proved: `c_s ≤ −1` would
   force `2^{a_s}R_s < 0`).
4. `c_s ≥ 1 ⟹ R_s ≥ 3^s/2^{a_s} ≥ 3^s/4` — incompatible with `y_{s+1} = O(s)`.
5. `y_1^{(s)} := (2^{A_s}R_s − K_s)/3^s` is a non-decreasing sequence of
   positive integers with `y_1^{(s)} − y_1^{(s-1)} = 2^{A_{s-1}} c_s`;
   `y_1` exists ⟺ `c_s = 0` for all `s > S_0`.

**Equivalent open lemma [OPEN].**

> The wrap digits `c_s` of `R_s = (2^{−A_s}K_s mod 3^s)` are **not eventually
> zero**. Equivalently: `c_s ≥ 1` infinitely often.

### Universal extension — all of `F'` [PROVEN reduction, verified on random `a_r` and real orbits]

The entire apparatus is **sequence-agnostic**: for ANY `a_r ≥ 1` (not just the
mechanical word), with `A_s = Σa_r`, `K_s = Σ3^{s-r}2^{A_{r-1}}`,
`R_s ≡ 2^{−A_s}K_s (mod 3^s)`, `y_1^{(s)} = (2^{A_s}R_s − K_s)/3^s`:

1. `2^{a_s}R_s ≡ 3R_{s-1}+1 (mod 3^s)` — the `R_{s-1}` ambiguity mod `3^{s-1}`
   is absorbed (multiplied by 3, modulus `3^s`). Verified for random `a_r`
   (`universal_check.py`, `s ≤ 60`, `a_r ∈ {1,2,3,4}`).
2. `2^{a_s}R_s = 3R_{s-1}+1+c_s3^s` with `c_s ≥ 0` always (proved:
   `c_s ≤ −1` forces `2^{a_s}R_s < 0`). Note `c_s ∈ {0,…,2^{a_s}−1}`-ish —
   the `{0,1,2,3}` bound holds only for `a_s ≤ 2`.
3. `y_1^{(s)} − y_1^{(s−1)} = 2^{A_{s−1}}c_s` — exact, universal.
4. If `y_1 ∈ Z_{>0}` realizes the sequence, then `y_{s+1} ≡ R_s (mod 3^s)`
   gives `y_{s+1} = R_s + m_s3^s` with `m_s ≥ 0`, hence
   `y_1 − y_1^{(s)} = 2^{A_s}m_s ≥ 0`: the candidates are **bounded above
   by `y_1` and non-decreasing**, so they stabilize ⟹ **`c_s = 0` eventually**.

**Universal Wrap Lemma [OPEN]:** every orbit in `F'` (bounded or unbounded
excess) has a valuation sequence whose wrap digits are eventually zero.
Excluding `F' ∩ Z_{>0}` ⟺ proving `c_s ≥ 1` i.o. for every survival
valuation sequence.

**Mechanism (verified on real orbit, `real_orbit_check.py`):** `c_s = 0`
exactly while `y_{s+1} < 3^s` (`m_s = 0`); wraps fire when the orbit value
crosses the modulus. Bounded-excess orbits (`y_s = O(s) << 3^s` forever) are
precisely the case where wraps *never* fire — which is why they are the
critical subclass, and why `c_s ≥ 1` i.o. for the mechanical sequence kills
the ground state but the general lemma must cover every survival word.

**Empirical status [EMPIRICAL, s ≤ 10,000]:**

- `c_s = 0` density 36.0%; `P(c_s=0|a_s=1)=0.511`, `P(c_s=0|a_s=2)=0.252`
  — matches the equidistribution prediction `2^{−a_s}` weighted by the
  mechanical frequencies (35.4%).
- **Max zero-run = 9**; zero-run histogram decays `~3^{−k}` (CRT prediction).
- `R_s mod 2^k` is equidistributed at the random level: for `k=10`,
  `max_h |S_N(h,k)| = 0.025` vs random benchmark `0.037`; max residue-class
  deviation 0.1%. (`mixing_check.py`.)
- `u_s = R_s / 3^s ∈ [0, 1)` is empirically uniform: Weyl sum
  `max_{1≤h≤10} |1/N Σ e^{2πi h u_s}| = 0.0153` (`s ≤ 10,000`); at `s ≤ 20,000`,
  mean `0.4960` and 10-bin histogram `[0.102, 0.1035, 0.1014, 0.0983, 0.099, 0.1027, 0.0991, 0.0988, 0.0972, 0.0979]`.
- Joint `(θ_s, R_s mod 2^k)` on `T^1 × (Z/2^k Z)` (`10` bins on `T^1`, `s ≤ 10,000`)
  equidistributes with `1/√expected` max relative deviation (`0.1020`, `0.1440`,
  `0.2480`, `0.3600` for `k=1,2,3,4`).
- Universal identity `y_1^{(s)} - y_1^{(s-1)} = 2^{A_{s-1}} c_s` verified on
  100 random sequences `a_r ∈ {1,2}` (`P(a_r=2) = log_2 3 - 1`, `s ≤ 40`).

**Autonomous Skew-Product Formulation (Ground State) [PROVEN equivalence for `x*`]:**

For the mechanical ground state (`a_s(θ_{s-1}) ∈ {1,2}` driven by `θ_s = {s log_2 3}`),
adjoining `ζ_s = 3^s ∈ Z_2^×` (`ζ_s = 3ζ_{s-1}`) makes the dynamics autonomous on
`T^1 × Z_2^× × Z_2`:

```
(θ_{s-1}, ζ_{s-1}, R_{s-1}) ↦ (θ_{s-1} + log_2 3 mod 1,  3ζ_{s-1},  (3R_{s-1} + 1 + c_s ζ_s) / 2^{a_s(θ_{s-1})})
```

The base `(θ_s, ζ_s)` on `T^1 × Z_2^×` is provably uniquely ergodic by spectral
disjointness (`log_2 3` is irrational, so `e^{2πim log_2 3}` shares no non-trivial
eigenvalues with `2^k`-th roots of unity). Unique ergodicity of the full skew-product
would prove `x* ∉ Z_{>0}` (Problem 1), though not all of `F'` (Problem 2).

**Graph-Support Dichotomy [PROVEN]:** Let `g(θ) = Φ^{-1}(a_1(θ), a_2(θ), …) ∈ Z_2`
be the unique 2-adic Syracuse preimage of the mechanical word starting at `θ`.
If `c_s = 0` for all `s > S_0`, then `R_s = g(θ_s)` for all `s ≥ S_0`, forcing
every weak-* limit measure of `(θ_s, ζ_s, R_s)` to be supported on the 1-dimensional
graph `{R = g(θ)}` (`μ_graph`).

**Graph-Offset Equidistribution [EMPIRICAL, s ≤ 10,000]:** `(R_s - g(θ_s)) mod 2^k`
is uniformly distributed across `Z/2^k Z` (max relative deviation `0.0082`, `0.0272`,
`0.0480`, `0.0816` for `k=1,2,3,4`), indicating the orbit avoids `μ_graph` and
converges to `Leb_{T^1} × Haar_{Z_2^×} × Haar_{Z_2}`. Problem 1 remains `[OPEN]`.

**Finite-Modulus Reduction (`mod 64`) [PROVEN reduction / OPEN target]:**
At `k=2, (m,l)=(1,1)`, the graph Fourier integral has modulus
`|∫_0^1 e^{2πi(θ + g(θ)/4)} dθ| = (2/π) sin(π log_2 3) ≈ 0.61406` (`0.61406^2 ≈ 0.37707`),
while `|S_N|/N = 0.0110` (`N=10,000`). The van der Corput differenced sums
`D_N^{(2)}(h) = (1/N) Σ e^{2πi(φ_{s+h} - φ_s)}` (`φ_s = θ_s + R_s/4`) vanish
identically when averaged over `Z/16Z` (`h=1`, all 8 pairs `(s mod 4, a)`) and
`Z/64Z` (`h=2`, all 64 triples `(s mod 16, a_1, a_2)`) `[PROVEN]`. By van der Corput's
inequality at `H=3` (`1/3 = 0.33333 < 0.37707`), joint equidistribution of
`(R_s mod 64, θ_s, ζ_s mod 64)` `[OPEN]` forces `D_N^{(2)}(1), D_N^{(2)}(2) → 0`,
rules out `μ_graph`, and proves `c_s ≥ 1` i.o. (`x* ∉ Z_{>0}`).

**Minimal 3-Step Wrap Window (`m = 3`) [EMPIRICAL, s ≤ 100,000]:**
Unrolling 3 steps gives `W_{s,3} = 3^{s-2} P_3(s) mod 2^{6+ΔA_3}` (`ΔA_3 ∈ {4,5}`,
max mod `2048`), where `P_3(s) ∈ [0, 351]` depends on `(c_{s-2}, c_{s-1}, c_s)` and
`(a_{s-2}, a_{s-1})`. The windowed Fourier sum `|1/N Σ e^{2πi W_{s,3}/2^{6+ΔA_3}}|`
is `0.03288 < 0.04374` (`m=1`: `0.35557`, `m=2`: `0.11391`).
- At fixed `s_0 mod 512`, averaging over `r ∈ Z/2^{6+ΔA_3}Z` does not cancel
  (`max |avg| = 0.99960`); cancellation is driven by `3^{s-2} mod 2048` sweeping
  `⟨3⟩` (order `512`, where `Σ_{t=0}^{511} e^{2πi·3^t u/2048} = 0` for `v_2(u) ≤ 7` and `9`).
- `P_3(s)` takes only `32` values `{9k : 0 ≤ k ≤ 31}`; all `31` non-zero values
  cancel to `≤ 0.00131` of `N`, leaving the residual mass (`0.03786 < 0.04374`)
  on `P_3(s) = 0` (`c_{s-2}=c_{s-1}=c_s=0`). At `m = 2` (`H = 5` budget `0.17707`),
  `P_2(s) ∈ {3k : 0 ≤ k ≤ 15}` has `P_2(s) = 0` mass `0.11353 < 0.17707` and
  all `15` non-zero values cancel to `≤ 0.00133`.
- **Exact `Z/32Z` `k_s = 0` Fractions [PROVEN]:** Over `R_{s-2} ∈ Z/32Z`,
  `k_s = c_{s-1} + 2^{a_{s-1}} c_s = 0` occurs for `4/32` of residues on `(1,2)`
  and `(2,1)` and `2/32` on `(2,2)` (for every `s mod 4`), giving a
  Haar-weighted density (average over `R_{s-2}` uniform in `Z/32Z`)
  `(5 - 2 log_2 3)/16 ≈ 0.11438 < 0.17707` (matching `0.11353` empirically).
  Proving `R_s mod 32` equidistributes on `(0,1,0)` remains `[OPEN]`.
- **Finite-Horizon Cutoff (`N ≤ S_0 + 1`) [PROVEN cutoff / EMPIRICAL, S_0 ≤ 100]:**
  Since `2^{ΔA_{S_0+1}} > 3^{S_0} > R_{S_0}` (`S_0 ≥ 2`), `R_{S_0} ≠ G_{S_0+1}(θ_{S_0})`
  forces `c_{S_0+N} ≥ 1` at some `N ≤ S_0 + 1`. Across `S_0 = 1…100`, the first
  non-zero wrap occurs at `N ≤ 5` (max `N = 5` at `S_0 = 31`), well inside `S_0 + 1`.
- **Unconditional Ground-State Certificates [PROVEN, certified computation]:**
  - *Lower bound:* Any integer realizing the ground state satisfies `|x*| > 2^{1,048,555} ≈ 10^{315,646}`
    (certified via `1,048,576`-bit binary splitting, `T = 661,587` terms, `41.71s`;
    top `1`-bit at `1,048,575`, longest `0`-run `20`).
  - *Critical-line horizon:* For every `2 ≤ n < 2^{1,048,555}`, the number of consecutive
    steps `m` following `k_j = 0` satisfies `m ≤ ⌊log_2 n⌋ + 21`.
- **Problem 3 (`R_d ⊂ Z/2^d Z`) [EMPIRICAL, d ≤ 18]:**
  `|R_5|=2 (m_min=11)`, `|R_{10}|=12 (m_min=287)`, `|R_{15}|=173 (m_min=127)`,
  `|R_{18}|=961 (m_min=511)` (`|R_d|/2^d` decays from `0.0625` to `0.00367`).
- **Cycle Minima & First-Prefix Bound [PROVEN, weak]:** Any non-trivial cycle
  of length `L` and minimum `n` satisfies `n ≤ H_L = max_{j≤L} M(j)`. Combined
  with a Rhin-type irrationality measure on `log_2 3`, this gives a polynomial
  upper bound `H_L = O(L^C)`; empirically `max_{j≤301,994} M(j)/j² = 7.787`
  and `M/W² = 19.563`, both attained at `j = 301,994` `[EMPIRICAL]` —
  rigorous but weak; does not improve on Eliahou or Hercher.

### Corollary — polynomial lower bound on cycle length [PROVEN, modulo Phase-1 extremal bound + Rhin (1987)]

Any non-trivial cycle with `K` odd steps and `L = ⌈K·log₂3⌉` total accelerated
steps has minimum element

```
n_min = C(v)/(2^L − 3^K) ≤ M(L) ≤ K / (2·δ_K·ln 2) ≤ C_eff · K^{5.125},
   δ_K = ⌈K·log₂3⌉ − K·log₂3 ≥ c_R·K^{−4.125}   (Rhin's measure μ(log₂3) ≤ 5.125)
```

Since Bařina (2025) verifies all `n < 2^71` reach `1`, any non-trivial cycle
has `n_min ≥ 2^71`, forcing

```
K ≥ (2^71 / C_eff)^{1/5.125}.
```

Within the verified range `K ≤ 301,994`: `M(L)/L² ≤ 7.787` gives
`n_min ≤ 7.787·L² ≈ 7.1×10^11 < 2^71` — consistent with (and weaker than)
the direct cycle exclusions of Eliahou (`K`-length `≥ 1.7×10^7`),
Hercher (`K > 7.2×10^10`), and Simons–de Weger. **Not a competitive
result:** the unconditional bound `K ≥ (2^71/C_eff)^{1/5.125}` is
many orders of magnitude below Hercher's `7.2×10^10`; it is recorded
only as a methodological note (one-line elementary bound from the
Phase-1 extremal witness formula plus a cited irrationality measure —
no continued-fraction localization or cycle-decomposition casework).
It scales automatically as the verified `n`-range grows
(`K ≥ (N_verify/C_eff)^{1/5.125}`).
- **Logical Decomposition [PROVEN hierarchy]:**
  - **Problem 1 (`[OPEN]`):** `x* ∉ Z_{>0}` (ground-state exclusion).
  - **Problem 2 (`[OPEN]`):** `F' ∩ Z_{>0} = ∅` (`τ(n) < ∞` for all `n ≥ 2`).
  - **Problem 3 (CST / Conjecture B, `[OPEN]`):** `t_descent(n) = τ(n)` for
    all `n` (coefficient stopping time equals integer descent time).
    CST alone excludes all non-trivial cycles (a cycle's minimum has
    `τ ≤ L`), and `Problem 2 ∧ Problem 3 ⟹ Collatz`.
  - *Auxiliary criterion `[OPEN]`, NOT CST:* `m_min(d) > M(d)` for all
    `d ≥ 60`. Empirically **false** at `d = 54` (`m_min = 47 < M = 103`)
    and `d = 59` (`m_min = 27 < M = 32`); would require an exponential
    lower bound on `m_min(d)` — unproven.

**Fast recurrence (division-only, verified against `K_s` definition):**

```
a_s = 1:  c_s = (R_{s-1}+1) mod 2          ∈ {0,1}
a_s = 2:  c_s = (−1)^{s+1}(3R_{s-1}+1) mod 4 ∈ {0,1,2,3}
R_s = (3R_{s-1} + 1 + c_s·3^s) / 2^{a_s}
```

**Scripts:** `residue_squeeze.py`, `y1_candidates.py`, `wrap_digits.py`,
`wrap_variants.py`, `wrap_fast.py`, `wrap_audit.py`, `mixing_check.py`.

---

## Falsified approaches (do not reuse) [PROVEN false / invalid]

- **2-adic bit-locking** (`x* ∉ Z` "proof"): invalid modular subtraction —
  multiplying `r_T` by 3 before subtracting scrambles bit `p_{t+1}` via
  carries (~half the time, verified mod `2^128` in `groundstate_bits.py`).
- **Linear-growth contradiction** (three variants): confuses `Θ(s)` growth
  with `~cs`; ratios `y_{s+1}/y_s = (3+o(1))/2^{a_s} ∈ {1.5, 0.75, …}` are
  bounded away from 1 by discreteness — no contradiction.
- **Convergent squeeze**: the upper mechanical word already survives at
  convergents; no forced drift.
- **Finite-bit complexity / Kolmogorov argument**: conflates subword
  complexity with description length.
- **`c_s` bounded→cycle "kill shot"**: `c_s=0` forever gives `R_s ~ c·N`
  linear growth, not a bounded orbit; "only Syracuse cycle is 1" is itself
  unproven; `a_s` is aperiodic regardless.
- **Tail-sum "contradiction"**: unrolled the `u_s` recurrence in the wrong
  direction (coefficients `2^{−ΔA}` should be `2^{+ΔA}`); the `R_{S_0} ≤ 1/5`
  bound is manufactured by the sign error.

## Remaining honest routes

1. Prove `R_s mod 2^k` equidistributes (uniform discrepancy / exponential-sum
   bound along the mechanical sequence) → `c_s ≥ 1` i.o. by second moment.
   Obstruction: `R_s mod 2^k` is not finite-state (tower of carries).
2. Prove delay records outpace `M(d)` — needs `τ(n) = O(n^ε)`, open.
3. Direct Diophantine attack on the `a_r`/`k_j` mechanical-shadowing
   condition — no foothold found in six attempts.

## Automata / subword-complexity probe on x* [EMPIRICAL + finite-window PROVEN]

Computed `x* = -Σ 2^{p_t}/3^t` mod `2^65536` (65,536 bits, `T = 41,350`
terms, ~4.7 min; `automata_check.py`, `kernel_check.py`; bits cached in
`xstar_bits_32768.pkl` for the `B = 2^15` run).

**Subword complexity `p_N(n)`, `N = 65,536`:**

- `p_N(n) = 2^n` exactly for `n ≤ 12` (every binary pattern of length
  ≤ 12 occurs); then `p_N(13) = 8,189`, `p_N(16) = 41,427`,
  `p_N(25) = 65,442` vs window limit `N−n+1 = 65,512` — i.e. near-maximal
  (normal-like) complexity, saturating the window.
- `p_N(2) = 4 > 3` ⟹ the binary expansion of `x*` is **not Sturmian**
  `[PROVEN, unconditional]` — Adamczewski–Bugeaud's Sturmian criterion
  does not apply. (All 4 length-2 blocks occur inside the window, and a
  Sturmian word has exactly 3 factors of every length ≥ 2.)
- Finite-window limits (the advisor's own caveat applies): this proves
  only `L + P > ~16,000` for any hypothetical rational
  representation `x* = p/q` (preperiod + period), and that `x*` is not an
  integer `< 2^{65,511}` — both already subsumed by the `2^{1,048,555}`
  certificate. It does **not** prove `x* ∉ Q` or `x* ∉ Z`; superlinear
  `p(n)` on a window is equally consistent with a period `P > N`.

**2-kernel (`B = 32,768` bits):** decimated subsequences
`(b_{2^k m + r})` are all distinct at every level `k = 0..10`; kernel size
`= 2^{k+1} − 1`, maximal possible growth `[EMPIRICAL]` — consistent with a
non-2-automatic sequence, proves nothing infinite (any aperiodic window
behaves this way up to its depth).

**Verdict:** no new obstruction. The bit sequence of `x*` looks
statistically random at every accessible scale — which is exactly what
the wrap-digit obstruction already predicts (`c_s ≥ 1` i.o. ⟺ digits
never lock). The automata route joins the six falsified reformulations:
faithful, computable, and equally unable to reach `n → ∞`.

## Carry-tower Fourier probe [EMPIRICAL, N = 100,000]

`carry_tower_probe.py` (snapshots `R_s mod 2^128` via the division-only
recurrence; `rsnap.npz`). Two measurements of `R_s mod 2^k` mixing:

**Fixed-k Fourier spectrum** (`max |S(h)|` over odd `h`, `N = 10^5`):

| k | max\|S\| | Gaussian bench `sqrt(ln 2^{k-1}/N)` |
|---|---------|------------------------------------------|
| 1 | 0.00258 | ~1/sqrt(N) scale |
| 10 | 0.00706 | 0.00790 |
| 15 | 0.00972 | 0.00985 |
| 20 | 0.01126 | 0.01148 |

Max mode tracks the Gaussian extreme-value benchmark `~sqrt(k/N)` almost
exactly through `k = 20` — **no exponential-in-k degradation**. The
carry tower does *not* produce the feared `lambda^k / sqrt(N)` blow-up
at accessible depths; decay is polynomial (`~sqrt(k)`) in `k`.

**Dynamic horizon** `k(s) = floor(c·log2 s)`, diagonal character sum
`|D_diag|` vs `1/sqrt(N) = 0.00316`:

- `c=0.5`: 0.00438; `c=1.0`: 0.00120; `c=2.0`: 0.00257; `c=3.0`: 0.00276
  (k reaches ~50 bits at `s = 10^5`).

All at random-cancellation level — equidistribution survives along a
moving bit-horizon growing logarithmically with `s`.

**Significance for the open lemma:** the obstruction is *not* an
exponential Fourier-decay bottleneck in `k`. Empirically the decay rate
is `~sqrt(k/N)` — consistent with a van der Corput / Weyl differencing
argument losing only polynomial factors in `k`. This upgrades the
remaining lemma from "possibly exponentially hard" to "plausibly within
reach of standard exponential-sum machinery" — the strongest evidence
yet that `c_s >= 1` i.o. is provable, not merely true.

## van der Corput differencing probe [EMPIRICAL, N = 100,000]

`vdc_probe.py`: exact `d`-th forward differences
`Delta_h^d R_s = sum_j (-1)^{d-j} C(d,j) R_{s+jh} mod 2^k` from the
`rsnap.npz` snapshots, character sums over `h in {1,2,4,8}`, `d = 1,2,3`,
`k = 4..40`.

- Every differenced sum `|S_d|/N` sits at random-cancellation level
  (`~0.002–0.007` vs `1/sqrt(N) = 0.00316`), for **all** `k <= 40` and
  all `d <= 3`, mean and max over `h` alike.
- Differencing neither reveals structure nor degrades: the differenced
  phases look as uniform as the original ones.

**Consequence for the Wrap Lemma:** the classical van der Corput lemma
`|S|^{2^d} <= poly(N,H) * max_h |S_d(h)|` has random-level input at
every order tested. *If* a proof can establish `|S_d(h)| = O(N^{1/2+o(1)})`
uniformly in `h <= N^{o(1)}` and `k <= O(log N)`, the lemma yields
`|S|/N = O(N^{-c})` — polynomial discrepancy decay, which is exactly
what the second-moment argument for `c_s >= 1` i.o. requires. The
empirical picture is now fully consistent with this program; the missing
piece remains a rigorous bound on the differenced sums, i.e. control of
`sum_s e(Delta_h^d R_s / 2^k)` — itself a statement about `d`-step
correlations of the carry tower.

## Falsified approach #7: Parry-Veech + Bourgain-Gamburd spectral-gap "proof" of the Wrap Lemma [REJECTED]

Proposed chain: (1) skew-product `T^1 x Z/2^k` has continuous spectrum by
Parry-Veech since `c_s` is not a coboundary; (2) uniform spectral gap by
Bourgain-Gamburd; (3) gap => exponential mixing => `|S(h)| = O(N^{-1/2})`
uniformly in `k` => vdC sufficient condition => Wrap Lemma => Problem 1.

Three independent fatal gaps:

1. **Parry-Veech inapplicable**: it covers group extensions
   `(theta,y) -> (theta+alpha, y+phi(theta))` — fiber *translation* by a
   cocycle. Our fiber map `R -> (3R+1+c_s 3^s)/2^{a_s}` is expanding
   affine with carries, not a translation; it isn't even well-defined on
   `Z/2^k` (division by `2^{a_s}` requires `k+a_s` bits — the carry
   tower). No cocycle `phi: T^1 -> Z/2^k` exists to which the theorem
   applies.
2. **Bourgain-Gamburd inapplicable**: their theorem concerns random
   walks on SU(2)/SL_2(R) with algebraic generators (char-0 Lie groups,
   escape-from-subvarieties). `Z/2^k` is a finite 2-group; the method
   does not apply. Moreover the proposal's own Step-3 computation gives
   `lambda_2 -> 1` as `k -> infinity` (the walk's gap *shrinks*), and
   "the rotation compensates" is asserted without mechanism — that
   compensation is precisely the unproved content.
3. **Orbit vs. measure**: even a correct uniform spectral gap yields
   equidistribution for the skew-product *invariant measure*, not for
   the single orbit `(theta_0=0, R_0=2)`. Orbit equidistribution needs
   unique ergodicity, which fails: `mu_graph` is a second invariant
   measure (graph-support dichotomy). This is the a.e.-vs-point
   category error (normality-of-pi trap) relocated one level up.

Non-coboundary => continuous spectrum, even where applicable, is
qualitative (Wiener-Wintner type), not the uniform-in-`k`
`O(N^{-1/2})` bound claimed.

**What would actually be needed** (unchanged): a proof that the specific
orbit `(0, 2)` is generic for the `T^1 x Z_2` skew product — i.e.
unique ergodicity on its orbit closure, or a direct Fourier bound on
`sum_s e(Delta_h^d R_s / 2^k)` (the vdC sufficient condition, now
supported by three independent empirical diagnostics at random level).

## Falsified approach #8: counting + "rationality criterion" "proof" of Problem 2 [REJECTED — circular]

Proposed chain: `g: F' -> Z_2`, `(a_r) -> g((a_r))` injective; claim
`g((a_r)) in Z_{>0}` forces `(a_r)` eventually periodic ("rationality
criterion" from automatic-sequence theory); countable `Z_{>0}` +
countable periodic sequences => only cycles => ruled out by Phase 2.

Two fatal gaps:

1. **Category error in Step 3**: the binary expansion of the 2-adic
   integer `g((a_r))` is NOT the sequence `(a_r)`. `(a_r)` is the orbit's
   valuation sequence `a_r = v_2(3y_r+1)`; `g`'s binary digits are a
   different object entirely. "Positive integer => eventually periodic
   parity sequence" is false — a divergent orbit has an aperiodic
   valuation sequence by definition. The claimed criterion is the
   conjecture restated, not a theorem.
2. **Vacuous counting**: injectivity + `Z_{>0}` countable yields only
   `|g(F') cap Z_{>0}| <= aleph_0` — consistent with ANY countable
   intersection, including all of `Z_{>0}`. No contradiction is derived.
   Disjointness requires a structural reason, which is the open content.

Also note: Step 5 (cycle elimination for periodic `(a_r)`) is correct
but handles only the case Step 3 wrongly claimed exhaustive. And the
reduction itself — Problem 2 = Wrap Lemma for ALL survival sequences —
is strictly harder than Problem 1 (the mechanical sequence is one
point in `F'`), so even a complete Problem-1 proof would not yield
Problem 2 without a uniform-in-`(a_r)` version of `c_s >= 1` i.o.

## m_min(d) vs M(d) crossover scan [EMPIRICAL, n <= 10^9, d <= 395]

`scan_tau.exe 10^9` (7.6s) gives `min{n : tau(n) = d}` exactly; `M_float(d)`
from `fast_M.py`. 205 comparable depths:

- **Failures only at isolated small d**: `d=54` (47 < 103), `d=59`
  (27 < 32) — matching the previously logged exceptions; `d=56` already
  passes (31 > 19.3).
- **From d ~ 60 the ratio `min_n/M` grows exponentially**: ratio ~5 at
  d=65, ~10^3 at d=200, ~10^6 at d=395 (`min_n = 2.18e8` vs `M = 223`).
- `log(min_n)/d` declines 0.15 -> 0.049 toward `~1/gamma ~ 0.027-0.035`,
  consistent with the conjectured `tau(n) ~ gamma log n`, `gamma ~ 30-40`;
  `log M(d)/d -> 0` (polynomial). The two curves separate at different
  exponential rates — the criterion `m_min(d) > M(d)` holds with
  exponentially growing margin for all `d >= ~60` tested.

**Proof target sharpened:** suffices to prove `tau(n) = O(n^epsilon)`
for any `epsilon < 1/5.125 ~ 0.195` — vastly weaker than the conjectured
`O(log n)`. No proven upper bound on total stopping time exists
(Lagarias); this remains a famous open problem, but the required margin
is exponential, not polynomial.

## Exact h-step unrolling of the wrap recurrence [PROVEN, verified h<=4, s<=40]

From `2^{a_s} R_s = 3 R_{s-1} + 1 + c_s 3^s`, induction gives the EXACT
identity (verified symbolically for `h = 1..4`, `s in {5,20,40}`, all
terms match to full integer precision):

```
2^{ΔA_h} R_{s+h} = 3^h R_s
    + sum_{j=1}^{h} 2^{A_{s+j-1} - A_s} · 3^{h-j} · (1 + c_{s+j} · 3^{s+j})
```

where `ΔA_h = A_{s+h} - A_s = a_{s+1} + ... + a_{s+h}`, `h <= ΔA_h <= 2h`
(since `a_r in {1,2}`).

### Conductor-lifting, stated exactly

`R_{s+h} mod 2^k` is determined by the RHS mod `2^{k + ΔA_h}`; hence by
`R_s mod 2^{k + ΔA_h}` (the `3^h` factor is a unit) together with
`(a_r, c_r)` for `r in (s, s+h]`. Since `c_{s+j}` depends only on
`R_{s+j-1} mod 2^{a_{s+j}}` (bottom <=2 bits), the entire `h`-step
character `e((R_{s+h} - R_s)/2^k)` is a function on cylinders of depth
`k + ΔA_h ~ k + 1.585 h` of the state `R_s`, driven by the deterministic
Sturmian segment `theta_s .. theta_{s+h}`.

### The structural obstruction, precisely

For `d`-fold iterated differences `Δ_h^d R_s = sum_j (-1)^{d-j} C(d,j)
R_{s+jh}`, the required precision is `k + ΔA_{dh} ~ k + 1.585 d h` bits.
**No finite quotient `Z/2^K` is invariant**: tracking `R mod 2^K` forward
one step requires `R mod 2^{K + a_{s+1}}` — precision demand grows by
`~1.585` bits/step without bound, so the only closed fiber is the full
`Z_2`. This is the carry tower in its sharpest form: every exponential
sum `sum_s e(Δ_h^d R_s / 2^k)` is a Birkhoff sum of a function on
`T^1 x Z/2^{k+O(dh)}` whose modulus *must* grow with `k`, ruling out
finite-state Markov, transfer-operator-on-finite-fiber, and
bounded-conductor Fourier methods a priori.

Note also `3^{s+j} mod 2^{k+ΔA_h}` has multiplicative order
`2^{k+ΔA_h-2}` in `s` — the injection term `c_{s+j} 3^{s+j}` is itself a
rotation-coupled character at the lifted conductor, so carry terms do
not decouple from the base rotation; they *are* the same `log_2 3`
phase at higher precision.
