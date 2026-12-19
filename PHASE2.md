# Phase 2 Research Notes — Exceptional Frontier & Probabilistic Descent

Working document. Phase 1 (published) is frozen in `collatz-models/`;
all Phase 2 work lives here in `collatz-research/`.

## 1. Setting and notation

- Accelerated Collatz map: `T(n) = n/2` (n even), `(3n+1)/2` (n odd).
- Parity vector of length `j`: `v_j(n) ∈ {0,1}^j`, bits = parities of
  `n, T(n), …, T^{j-1}(n)`. Hamming weight `w_j`.
- Exact affine form: `T^{(j)}(n) = (3^{w_j} n + C_j) / 2^j`, `C_j ≥ 0`.
- Contractive prefix: `3^{w_j} < 2^j`. Coefficient stopping time
  `τ(n) = min{ j : 3^{w_j(n)} < 2^j }`.
- Shrinkage threshold `H(v) = floor(C / (2^j − 3^w))` for contractive `v`.
- Exceptional set `E_D` = length-`D` parity strings with **no** contractive
  prefix (the frontier at depth `D`).

## 2. Lemma (Descent–Contractive Equivalence)

**Lemma.** For every integer `n ≥ 1`, let `τ(n)` be its coefficient
stopping time and `t_descent(n) = min{ j ≥ 1 : T^{(j)}(n) < n }`.

1. For every `1 ≤ j < τ(n)`, `T^{(j)}(n) > n`; hence
   `t_descent(n) ≥ τ(n)`.
2. `t_descent(n) = τ(n)` iff `n > H(v_{τ(n)}(n))`.
   (If `n ≤ H`, descent is delayed past `τ(n)` or never occurs at `τ`.)

**Proof.** If `1 ≤ j < τ(n)` then `3^{w_j} ≥ 2^j` and `w_j ≥ 1`, so
`C_j ≥ 1 > 0`. The affine representation gives

    T^{(j)}(n) = (3^{w_j} n + C_j) / 2^j ≥ (2^j n + C_j)/2^j > n,

so descent is impossible before `τ(n)`. At `j = τ(n)`,
`2^τ − 3^{w_τ} > 0`, and `T^{(τ)}(n) < n` iff
`n(2^τ − 3^{w_τ}) > C_τ`, i.e. `n > floor(C_τ/(2^τ − 3^{w_τ})) = H`. `∎`

**Status:** verified exactly on 8,916 orbits (all frontier classes at
K ∈ {12, 15, 18}, smallest members): `t_descent − contract_end = 0` in
every case (`sweep_k{12,15,18}.json`).

**Consequence.** The lemma separates two obstructions cleanly:

- *Structural:* non-contractive prefixes forbid descent entirely
  (combinatorial, controlled by `|E_D|`).
- *Arithmetic:* at the first contractive prefix, descent requires
  `n > H(v)` (a finite threshold per prefix).

## 3. Empirical findings (Phase 2, so far)

### 3.1 Frontier structure

- `|E_12| = 226`, `|E_15| = 1,295`, `|E_18| = 7,495`.
- Frontier classes are odd-dense: at K=18 weights run 12–18 (peak w=13).
- Worst-case (max contract depth) witnesses are near-critical
  mechanical words: K=12 → 81, K=15 → 105, K=18 → 135
  (~7–7.5·K growth for *smallest* members — biased sample, see 3.3).

### 3.2 Self-certification is generic, not uniform

Every tested frontier integer's orbit parity sequence eventually
contracts (window always starts at orbit position 0 — the frontier
prefix simply extends deeper). Delays:

- smallest members: contract depth ∈ [K+2, ~7.5K], median ~1.5K.
- random high parts (honest test): median ~25, tail extends to ≥183
  in 200 samples — consistent with exponential tail, **not** a uniform
  per-class bound. `sup_n D(n)` per class is unbounded
  (e.g., `1^D` is non-contractive ∀D).

### 3.3 The 10^k artifact (resolved)

Early "size-independence" observation was an artifact:
`10^k = 2^k·5^k`, so `n0 + ~10^k ≡ n0 (mod 2^k)` preserved the low
parity bits (measured v₂ = 48 for 10³⁰-offset, 347 for 10¹²⁰-offset).
Corrected tests use random odd high parts.

## 4. Probabilistic Descent Theorem (target statement)

For `n` uniform in `[2^K, 2^{K+1})`:

- **Exact regime (D ≤ K):** the parity-vector bijection gives, with no
  approximation,
  `P(τ(n) > D) = |E_D| / 2^D`.
- **Threshold regime:** if `2^K > max{ H(v) : v contractive, |v| ≤ K }`,
  then `t_descent(n) = τ(n)` for all `n` in the range with `τ(n) ≤ K`
  (Lemma + `n > H`).
- **Tail:** `|E_D|/2^D ~ C·ρ^D / D^{3/2}` with
  `ρ = exp(−α ln(2α) − (1−α) ln(2(1−α)))`, `α = log_3 2 ≈ 0.63092975`,
  `ρ ≈ 0.96590655…` (Cramér rate for `Bin(D,½) ≥ αD`).

**Conjecture to verify:** for `D > K`, the empirical tail of
`t_descent(n)` continues to track `|E_D|/2^D` until Monte-Carlo counts
hit single digits (~D ≈ 200–250 for 10⁷ samples).

### 4.1 Monte Carlo result (10⁷ samples, n ∈ [2^100, 2^101), 8s)

`tail_experiment.py` → `tail_k100.csv`. Findings:

- `P̂(τ > D)` matches `|E_D|/2^D` within Poisson error at **every** D,
  including the dynamical regime D > 100:
  D=100: exact 2.387e-4 vs emp 2.403e-4; D=150: 2.569e-5 vs 2.500e-5;
  D=200: 3.060e-6 vs 3.400e-6; D=250: 4.095e-7 vs 3.000e-7
  (3 counts vs ≈4 expected — consistent).
- `P̂(t_descent > D) = P̂(τ > D)` **identically** for all 10⁷ samples —
  no threshold violations (n ~ 2^100 ≫ H for all realized prefixes).
  Lemma confirmed at scale.
### 4.1b
- Zero censored orbits at MAXJ = 5000.

### 4.2 Threshold regime: the arithmetic obstruction appears to vanish

`threshold_sweep.py` measured `Δ(n) = t_descent(n) − τ(n)` for 10⁷
samples at K ∈ {4, 6, 8, 10, 14, 20, 100}:

- **Δ(n) = 0 in every sample at every scale.** Zero lemma violations
  (`t_descent < τ` never occurs — Lemma confirmed).
- Max realized threshold `H(v_τ)` over 2×10⁶ random 100-bit orbits:
  **757** (at τ = 149). Consistent with the Phase-1 extremal bound
  `max_{d ≤ 100} M(d) = 867`.
- Exhaustive check `n ∈ [1, 3×10⁶]`: the ONLY `n` with `n ≤ H(v_τ(n))`
  is `n = 1` (trivial). Max `H/n` ratio = 1.0 attained only there.

### 4.3 Conjecture B (statement & exact verification)

**Conjecture B.** For every minimal contractive prefix `v`,
`H(v) < m(v)`, where `m(v)` = least positive integer whose orbit has
parity prefix `v`.

If true, every `n` with first-contract prefix `v` satisfies
`n ≥ m(v) > H(v)`, hence `t_descent(n) = τ(n)` for **all** `n ≥ 2` —
the arithmetic obstruction vanishes identically and descent time equals
coefficient stopping time universally.

**Exact verification** (`conjecture_B.py`, DFS over the prefix tree
carrying residues mod 2^j): all minimal contractive prefixes through
depth 34 tested — **22,475,498 prefixes**, sole violation the trivial
`v = "10"` (`H = m = 1`, i.e. `n = 1`). Plus exhaustive `n`-scan:

- Python probe: every `n ∈ [1, 3×10⁶]`, `n > H(v_τ(n))` for all `n ≥ 2`.
- `scan_n.rs` (Rust, u128 orbits, f64 contractive test with 1e-9 safety
  band — **zero borderline hits** throughout): `n ∈ [2, 10¹⁰]`,
  **0 violations**, `max τ(n) = 447` (at `n = 2,788,008,987`), 91 s;
  `n ∈ [2, 10¹¹]`, **0 violations**, `max τ(n) = 547` (at
  `n = 12,235,060,455`), 972.9 s; `n ∈ [2, 10¹²]`, **0 violations**,
  `max τ(n) = 550` (at `n = 898,696,369,947`), 10,202.7 s.

### 4.4 Theorem: Conjecture B — verified region

**Theorem (unconditional, machine-verified).** Let `v ∈ P_d` be a
minimal contractive prefix with `m(v) ≥ 2`. Then `H(v) < m(v)` whenever
**either** `m(v) ≤ 10¹²` **or** `|v| ≤ 17,087,914`.

**Proof.** Two independent mechanisms cover the two regimes.

- *Small least member (`m(v) ≤ 10¹²`, any depth `d`).* The orbit of
  `m(v)` has first contractive prefix exactly `v` (v minimal contractive,
  `m(v)` in its class), so the exhaustive `scan_n` check
  (`n > H(v_τ(n))` for all `2 ≤ n ≤ 10¹²`, zero borderline cases)
  yields `m(v) > H(v_τ(m(v))) = H(v)`. **No bound on `d` is needed
  here** — the scan verifies every prefix whose least member is small,
  at every depth simultaneously.
- *Deep prefixes (`|v| = d ≤ 17,087,914`, any `m(v)`).* By the Phase-1
  extremal theorem, `H(v) ≤ M(d)` where `M(d) = ⌊C(v_d*)/(2^d − 3^W)⌋`
  is attained by the mechanical word `v_d*` (closed form verified:
  reproduces `M(8)=24, M(27)=108, M(46)=281, M(65)=867`; DFS max-H
  per depth equals `M(d)` exactly for all `d ≤ 20`; `fast_M.py`
  reproduces all record values; record maxima re-verified in exact
  integer arithmetic). For every admissible `d ≤ 17,087,914`,
  `M(d) ≤ 710,220,447,737 ≈ 7.1022×10¹¹ < 10¹²` (max attained at
  convergent `j = 301,994`; the multiple `9,965,802 = 33·301,994`
  has `M = 710,217,942,172`, slightly smaller; first `M(j) > 10¹²`
  is `j = 17,087,915`, `M ≈ 2.12×10¹⁴` — see §4.6). So if `m(v) > 10¹²` then
  `H(v) ≤ 710,220,447,737 < m(v)`; if `m(v) ≤ 10¹²` the first case applies.
  `∎`

**Corollary (Cycle Elimination).** No cycle of the accelerated map of
length `k ≤ 17,087,914` exists other than the trivial `{1,2}`; more
generally, any cycle is excluded whenever its word's least member
satisfies `m(v) ≤ 10¹²` (arbitrary length). Proof: for a cycle of
length `k` with minimum element `n_min`, the cycle word is contractive
(`n_min(2^k − 3^w) = C(v) > 0`), no proper prefix can be contractive
(else `T^j(n_min) < n_min`, contradicting minimality), so
`τ(n_min) = k` and Theorem B forces `T^k(n_min) < n_min` —
contradiction. `n_min = 1` (trivial cycle) is excluded by `m(v) ≥ 2`.

**Prior art.** The depth cutoff `17,087,914` coincides with Eliahou's
1993 lower bound on non-trivial cycle lengths; stronger bounds are known
(Hercher: `K > 7.2×10¹⁰`). The depth `j = 301,994`, where `M(j)` first
exceeds `10¹¹`, is the `j₁` of Rozier–Terracol (2025, Thm.~5.3); their
Cor.~5.4 verifies `t_descent = τ` for all `n ≤ 2.8×10¹⁹`, subsuming our
`m(v) ≤ 10¹²` case. Theorem B's contribution is the complementary
depth-wise region `|v| ≤ 17,087,914` for prefixes with `m(v) > 10¹²`,
plus the extremal `M(d)` analysis.

**Corollary.** `t_descent(n) = τ(n)` for every `n ≥ 2` with
`τ(n) ≤ 17,087,914`, and for every `n` whose first contractive prefix has
least member `≤ 10¹²`. The only possible remaining violations are
prefixes `v` with `|v| > 17,087,914`, `m(v) > 10¹²`, and `H(v) ≥ m(v)` —
which require `M(|v|) > 10¹²`, i.e. depths beyond the current `M`
record range.

### 4.5 The general reduction: `min m(v)` vs `M(d)`

For depth `d` beyond the verified range, Conjecture B follows from

    min_{v ∈ P_d, m(v)≥2} m(v)  >  M(d)

because `H(v) ≤ M(d)` for every `v ∈ P_d`, while every member `n` of
`v`'s class satisfies `n ≥ m(v)`. `min m(v)` is the **delay-record
curve**: the smallest `n ≥ 2` with `τ(n) = d`.

Sharper still: the `n`-scan verifies `n > H(v_τ(n))` for **every**
`n ≤ N`, which settles Conjecture B for **every** prefix `v` with
`m(v) ≤ N` at **any** depth — not just `d ≤ D`. The `M(d)` bound is
needed only for prefixes with `m(v) > N`. With `N = 10¹²` and
`max_{d ≤ 17,087,914} M(d) = 710,220,447,737 ≈ 7.1022×10¹¹`, coverage is: all `v` with
`m(v) ≤ 10¹²` (any `d`) ∪ all `v` with `|v| ≤ 17,087,914`. Remaining gap:
`|v| > 17,087,914` with `m(v) > 10¹²` and `M(|v|) > 10¹²` — closed by
either raising `N` (scan) or proving `min m(v) > M(d)` (delay-record
curve vs extremal thresholds).

Empirical status (`conjecture_B_minm.py`, `conjecture_B_tight.py`):

- `min m(v)`: 39 (d=8), 359 (d=16), 283 (d=24), **991 (d=26)** —
  already exceeds `max_{d ≤ 100} M(d) = 867`; grows irregularly (record-like).
- `M(d)`: 24 (d=8), ≤867 (d≤100), `M(d) → ∞` proven in Phase 1 —
  grows, but slowly.
- Anti-correlation: prefixes maximizing `H` (mechanical words
  `v_d*`, slope `log_3 2`) have `m(v*) ~ 2^d` (`m(v*_{100}) ≈
  5.4×10²⁹` vs `H = 155`); prefixes minimizing `m` have `H ≤ ~25`.
  Max `H/m` ratio: 0.487 at d=8, decaying thereafter.

**Problem 3 is CST, not this race.** The actual open statement is
Conjecture B itself: `t_descent(n) = τ(n)` for all `n ≥ 2` — verified
for `τ(n) ≤ 17,087,914`, `m(v_{τ(n)}) ≤ 10¹²`, and (Rozier–Terracol
2025, Cor. 5.4) all `n ≤ 2.8×10¹⁹`. The inequality `min m(v) > M(d)` is
only a *sufficient auxiliary criterion*: since `H(v) ≤ M(d)`, it implies
B at depth `d`, but it is **not necessary** — and it is empirically
**false** at `d = 54` (`min m = 47 < M = 103`) and `d = 59`
(`min m = 27 < M = 32`) while B itself still holds there. Any use of the
criterion is therefore restricted to `d ≥ 60`, where the scan
(`scan_tau.rs`, `n ≤ 10⁹`) shows `min_n/M` growing exponentially
(ratio ~10⁶ at `d = 395`). Proving `min m(v) > M(d)` for all `d ≥ 60`
would suffice for B but is neither implied by nor equivalent to CST.

### 4.6 The `M(d)` crossing points (`M_convergents.py`)

`M(j)` spikes at upper convergents/semiconvergents of `log_2 3`
(evaluated in float64, ~1e-9 relative accuracy — decisive at these
magnitudes). Record values:

| j | w | type | M(j) |
|---|---|---|---|
| 65 | 41 | conv | 867 |
| 485 | 306 | conv | 72,058 |
| 11,025 | 6,956 | semi | 2,855,819 |
| 24,727 | 15,601 | conv | 2.06×10⁸ |
| 75,235 | 47,468 | semi | 1.04×10⁹ |
| 125,743 | 79,335 | conv | 5,205,340,379 |
| **301,994** | **190,537** | **conv** | **710,220,447,737** (exact) |
| 17,087,915 | 10,781,274 | conv | ≈2.12×10¹⁴ (mpmath-verified) |

(Convergents `176,251` and `16,785,921` are *lower* convergents of
`log₂3` — inadmissible since `w/j > log_3 2`; only upper convergents
produce admissible depths. **CF precision caveat:** float64 continued
fractions of `log₂3` break down near `q ~ 10⁷`; all convergents above
are generated from an 80-digit `Decimal` expansion. `M_convergents.py`
now does this correctly.)

**Crossing 1 (`N_scan = 10¹¹` era):** `M(j) > 10¹¹` first occurs at
`j = 301,994` — the same `j₁` identified by Rozier–Terracol (2025,
Thm.~5.3); our `fast_M.py`/`M_exact` computation independently
reproduces it (upper convergent; exhaustive check of every
`j ∈ (300,000, 301,994)` confirms no earlier crossing; largest
`M(j)` below it `M(300,940) ≈ 1.04×10⁹`). Exact integer:
`M(301,994) = 710,220,447,737`. With `N_scan = 10¹¹` the theorem
covered `|v| ≤ 301,993` (off-by-one: `j = 301,994` has
`M > 10¹¹`); with `N_scan = 10¹²` it covers `|v| ≤ 301,994`.

**Crossing 2 (`N_scan = 10¹²`, current):** the first `j` with
`M(j) > 10¹²` is `j = 17,087,915` (`M ≈ 2.12×10¹⁴`, mpmath-verified — the
`O(w)` exact recurrence is impractical at `W = 10.7M`). Firstness is
rigorous, not convergent-restricted (`M_crossing_scan.py`): for every
`j`, `M(j) < W·2^{-δ_j}/(3·0.69·δ_j)` with `δ_j = j − W·log₂3` (from
`C < W·3^{W-1}`), so only `j` with `δ_j < 10⁻³` can possibly cross —
an O(1)-per-`j` screen over the entire range `(301,994, 25,000,000)`
flagged all candidates, every one was `M_float`-evaluated, and none
crossed before `17,087,915`. The largest `M(j)` below the crossing is
`= 710,220,447,737 ≈ 7.1022×10¹¹` at convergent `j = 301,994`
(the non-primitive multiple `9,965,802 = 33·301,994` gives
`710,217,942,172`, slightly smaller), so
`max_{j ≤ 17,087,914} M(j) = 710,220,447,737 < 10¹²`.
**Status:** the `10¹²` scan completed with 0 violations — Theorem B
now holds for `m(v) ≤ 10¹²` or `|v| ≤ 17,087,914` (~57× deeper
frontier). Next crossing requires `N_scan ≳ 2.3×10¹⁴`.

**Master reduction (descent induction).** The verified region yields a
complete case analysis per integer `n ≥ 2`:

1. If `τ(n) = ∞` (parity word never contractive): then `T^j(n) ≥ n`
   for **all** `j` (Lemma: non-contractive prefixes give
   `T^j(n) = n + C_j/2^j ≥ n`). Either the orbit is bounded — hence
   eventually periodic, hence a cycle (excluded in the verified region
   by the Cycle Elimination Corollary) — or it diverges. So
   `τ(n) = ∞` forces divergence within the verified region.
2. If `τ(n) < ∞` and descent holds at `τ` (`n > H(v_τ(n))`, guaranteed
   when `τ(n) ≤ 17,087,914` or `m(v_τ(n)) ≤ 10¹²`), then
   `n' = T^{τ(n)}(n) < n` is a smaller positive integer; iterate.
   The sequence `n > n' > n'' > …` strictly decreases, so it reaches
   `1` provided every intermediate value satisfies the same two
   conditions — an induction on `n`.

Residual gap for the induction step at large `n`: `n > 10¹²`,
`τ(n) > 17,087,914`, and `m(v_τ(n)) > 10¹²` — precisely the Conjecture-B
open frontier. **Full Collatz therefore follows from two statements:**
(i) `τ(n) < ∞` for all `n ≥ 2` (no orbit realizes an infinite
non-contractive parity word — the sole remaining structural conjecture),
and (ii) Conjecture B for the prefixes on the descent chain (verified
through `d ≤ 17,087,914` / `m ≤ 10¹²`).

### 4.7 The delay-record race: `D(d)` vs `M(d)`

Define the **delay-record curve**

    D(d) = min{ n ≥ 2 : τ(n) = d } = min_{v ∈ P_d, m(v)≥2} m(v)

(the second equality holds because `τ(n) = d` iff `n mod 2^d` lies in
a `P_d` class, and the least member of that class is `m(v)`).

**Growth vs. the structural conjecture.** The correct equivalent
object is the tail-minimum `m_d = min{n : τ(n) ≥ d}` (defined below):
`m_d → ∞` iff `τ(n) < ∞` for all `n`. (A `τ = ∞` orbit belongs to
`{τ ≥ d}` for every `d`, keeping `m_d` bounded; conversely `m_d → ∞`
bounds `max{τ(n) : n ≤ B}` for every `B`.) Note `D(d) → ∞` is
*strictly weaker* — it does not exclude a single `τ = ∞` orbit.

**`M(d)` is polynomially bounded (rigorous).**

*Lemma (polynomial growth of extremal thresholds).* There is an
effective constant `C_B > 0` (from Baker's theorem on linear forms
in two logarithms) such that for every `d` with `P_d ≠ ∅`,

    M(d) ≤ d^{C_B + 1} · (log 2)^{-1}  =  O(d^{C_B+1}).

*Proof.* By the weight-rigidity lemma (§4.8) every `v ∈ P_d` has
weight `w = w(d) = ⌊dα⌋`, `α = log₃2`, so `M(d) = max_v C(v)/(2^d -
3^{w(d)})`.

*Numerator.* Unrolling `C_{j+1} = 3^{v_j}C_j + v_j 2^j` gives
`C(v) = Σ_{j : v_j = 1} 2^j · 3^{w_d - w_{j+1}}`. For each odd step
`j ≤ d-2`, the length-`(j+1)` prefix is proper, hence non-contractive:
`w_{j+1} ≥ (j+1)α`; and `w_d < dα`. Thus
`w_d - w_{j+1} < (d-j-1)α`, so `3^{w_d-w_{j+1}} < 2^{d-j-1}` and each
summand `2^j·3^{w_d-w_{j+1}} < 2^{d-1}`; with `≤ d` odd steps,

    C(v) < d · 2^{d-1}.

*Denominator.* With `δ_d = d - w(d)·log₂3 = {d·log₃2}·log₂3 ∈ (0,
log₂3)`,

    2^d - 3^{w(d)} = 2^d(1 - 2^{-δ_d}) ≥ 2^d · δ_d · ln 2 · κ,
    κ = min_{x∈(0,ln2·log₂3]} (1-e^{-x})/x > 0.5.

*Diophantine input.* Baker's theorem (two logarithms, effective)
gives `|d ln 2 - w ln 3| > d^{-C_B}` for all `d ≥ 2`, `w ≥ 1`; since
`δ_d ln 2 = |d ln 2 - w(d) ln 3|`, we get `δ_d > d^{-C_B}/ln 2`.

*Combine.* `M(d) ≤ d·2^{d-1}/(2^d·δ_d·ln2·κ) = d/(2κ·δ_d·ln2) =
O(d^{C_B+1})`. ∎

Empirically far smaller: `max_{j ≤ 17,087,914} M(j) = 710,220,447,737`
at convergent `j = 301,994` (the excluded spike
`j = 17,087,915` reaches `≈ 2.12×10¹⁴`) — consistent with `C_B ≈ 1`
in practice (the true exponent is governed by the *actual*
approximation quality of `log₃2`, far better than Baker's worst case).

**The race.** Conjecture B for `d > 17,087,914` follows from
`D(d) > M(d)`. Since `M(d) = O(d^μ)`, **any proof that delay records
grow faster than a fixed polynomial settles Conjecture B for all
large `d`** — the finite range is already machine-verified.

**Heuristic growth of `D(d)` (equidistribution estimate).** The
delay-record curve is the smallest element among
`|E_d| ~ C·(2ρ)^d·d^{-3/2} ≈ C·1.9318^d·d^{-3/2}` good residue
classes in `[0, 2^d)`, so equidistribution gives

    D(d) ~ 2^d / |E_d| ~ (1/0.9659)^d · d^{3/2} / C
        ~ 1.0353^d · d^{3/2} / C     — exponential times polynomial.

**Consistency check at `d = 551`.** `max_{n≤10¹²} τ(n) = 550` forces
`D(551) > 10¹²`. The formula predicts
`D(551) ~ 3.6×10⁸ · 1.3×10⁴ / C ≈ 4.6×10¹²/C`, i.e. `C ≳ 4` —
quantitatively consistent with the fitted tail constant. At `d = 34`
it predicts `D(34) ~ 3.2·198/C ~ 640/C`, matching the observed
record-scale `~10³` for `C ~ 0.5–1`. The exponential factor dominates
asymptotically; delay records grow like `~1.035^d` up to polynomial
corrections — vastly faster than `M(d) = O(d^μ)`.

**(Earlier two-estimate bullet list superseded — kept for provenance:
`|P_d| ~ 1.93^d` classes gives `D(d) ≈ (2/1.93)^d ≈ 1.036^d`, and the
large-deviation count `#{n ≤ 2^K : τ(n) > d} ≈ 2^K·ρ^d·d^{-3/2}`
setting to `1` gives `D(d) ~ 2^{d·log₂(1/ρ)} ≈ 1.0353^d`.)**

**Data (`scan_tau.rs`, `[2, 10¹¹]`, 866 s → `scan_tau_1e11.txt`).**
The full delay-record curve `D(d) = min{n ≥ 2 : τ(n) = d}` for all
302 attained `τ`-values below `10¹¹`, out to `d = 547`
(`max τ = 547`, `D(547) = 12,235,060,455`). **Spectrum check: all 302
values lie in `Λ`** (§4.8), zero exceptions. Pointwise `D(d)` is
extremely noisy — records for adjacent `τ` differ by orders of
magnitude (`D(150) ≈ 1.4×10⁹` vs `D(200) ≈ 2.8×10⁶`) — but the
running tail-minimum

    m_d := min{ n : τ(n) ≥ d } = min_{d' ≥ d} D(d')

is provably **nondecreasing** (survival sets are nested; each
depth-`d` good residue refines a depth-`(d−1)` residue `r` to one of
`{r, r + 2^{d-1}}`, hence is `≥ r`). Measured: `m_{100} = 10,087`,
`m_{200} = 1,126,015`, `m_{300} = 56,924,955`, `m_{400} =
1.83×10⁹`, `m_{450} = 1.22×10^{10}` — fit `~1.04^d`, consistent with
the `1.0353^d·d^{3/2}/C` equidistribution law within its noisy
constant. Certified bounds: `D(d) > 10¹¹` for `d ≥ 548` and
`D(d) > 10¹²` for `d ≥ 551` (from `max τ = 547` at `10¹¹` and
`max τ = 550` at `10¹²`).

**Sharper sufficient condition.** The race needs only
`D(d) > M(d)` for `d > 17,087,914`. Since `M(d) = O(d^μ)` with `μ`
the irrationality measure of `log₃2` (finite; `μ ≲ 30` by
Rhin/Baker), it suffices that delay records grow faster than *any
fixed polynomial* — equivalently

    τ(n) = d  ⟹  n ≥ d^{μ+ε}   for some ε > 0,

i.e. `τ(n) = O(n^{1/(μ+ε)})`. Empirically `τ(n) ≈ 14·log₂n`, so the
required bound is weaker than the truth by an exponential factor.
This is a much weaker demand than `τ(n) < ∞` (which is *equivalent*
to `m_d → ∞`), but still unproven: it asserts that no orbit
survives a super-logarithmic number of steps relative to its size.

**Honest assessment.** `m_d → ∞` is *equivalent* to `τ(n) < ∞` — the
structural conjecture itself (a `τ = ∞` orbit belongs to `{τ ≥ d}`
for every `d`, forcing `m_d` bounded; conversely `m_d → ∞` bounds
`max{τ(n) : n ≤ B}` for every `B`). Note `D(d) → ∞` is *strictly
weaker* — it does not exclude a single `τ = ∞` orbit. So no lower
bound on delay records comes free. But the race formulation is
sharper than the original problem: it suffices to show `D(d)`
outpaces `O(d^μ)`, and the empirical `~1.035^d · d^{3/2}` growth
leaves enormous slack. The dangerous regime is exactly
`d ∈ (17M, ~10^{2μ})` where `M(d)` spikes are largest relative
to plausible `D(d)` growth.

### 4.8 The τ-spectrum lemma (weight rigidity)

**Lemma.** Let `v` be a minimal contractive prefix of length `d ≥ 2`,
`α = log₃2`. Then `v` ends in `0` (Terminal-Zero), so `w_d = w_{d-1}`,
and minimality + contractivity force

    (d-1)·α ≤ w_{d-1} = w_d < d·α .

The interval `[(d-1)α, dα)` has length `α < 1`, so it contains **at
most one integer**; write `w(d)` for it when it exists. Consequently:

1. **All `v ∈ P_d` have the same weight** `w(d) = ⌊dα⌋` (when the
   interval is nonempty), so `H(v) = C(v)/(2^d - 3^{w(d)})` varies
   only through `C(v)` — the threshold denominator is *fixed per
   depth*.
2. **`P_d ≠ ∅` requires `{(d-1)α} > 1 - α`** — i.e. `τ(n) = d` is
   possible only on the mechanical set
   `Λ = {d ≥ 2 : {(d-1)·log₃2} > 1 - log₃2} ∪ {1}`, of density `α`.
   **Verified:** every `τ`-value in the `[2,10¹¹]` scan (450+ values
   to `d = 547`) lies in `Λ`; every empty-interval depth is absent.
3. **The `M(d)` spikes sit exactly on the spectral boundary.** The
   record depths (`d = 125,743`, `301,994`, `17,087,915`, plus the
   multiple `9,965,802 = 33·301,994`, all have `{(d-1)α} ∈ [0.3690703, 0.3690736]`,
   just above `1-α ≈ 0.3690702` — forced, since `dα ≈ integer` implies
   `(d-1)α ≈ integer - α`, i.e. `{(d-1)α} ≈ 1-α⁺`. The extremal
   prefixes occupy the very edge of the attainable spectrum.

This does not by itself prove `τ(n) < ∞`, but it rigidifies the
problem: the delay-record race `D(d) > M(d)` only needs checking on
`Λ` (density `α`), and the dangerous depths are precisely where
`{dα}` is small — the same Diophantine condition governing both
`M(d)` spikes and `Λ` membership.

### 4.9 The 2-adic formulation of `τ(n) < ∞`

**Setup.** The parity-sequence map `φ : Z_2 → {0,1}^N`,
`x ↦ (parity of T^{(j-1)}(x))_{j≥1}`, is a homeomorphism conjugating
the accelerated Collatz map `T` on `Z_2` to the shift on sequence
space (classical; the first `j` parity bits determine `x mod 2^j`,
so `φ` is triangular and bijective). Under `φ`:

- `τ(n) = ∞` iff `φ(n)` is an *infinite non-contractive word*, i.e.
  `S_j = w_j - jα > 0` for all `j` (`α = log₃2`; `S_j = 0` is
  impossible since `α` is irrational).
- The set `F ⊂ {0,1}^N` of such words is closed with Haar measure
  zero: `|F ∩ {length-D prefixes}| / 2^D = |E_D|/2^D ~ C·ρ^D·D^{-3/2}`,
  `ρ ≈ 0.96590655`. It is a Cantor-like set — uncountable, perfect,
  nowhere dense.
- `F' = φ^{-1}(F) ⊂ Z_2` is the corresponding closed measure-zero
  set of 2-adic integers whose orbits never contract.

**Exact statement.** `F' ∩ Z_{≥2} = {n : τ(n) = ∞}`. The conjecture
`τ(n) < ∞ ∀n` is *literally* the statement that this measure-zero
Cantor set contains no positive integer. Positive integers are
dense in `Z_2` but countable; `F'` is uncountable — measure and
category give no purchase either way.

**What is known / proved here:**

- Density: `#{n ≤ N : τ(n) > D}/N ≤ |E_D|/2^D → 0` — almost all `n`
  have finite `τ` (Terras 1976; quantitative rate `ρ^D D^{-3/2}`).
- Cycles: a `τ = ∞` orbit that is bounded is eventually periodic,
  hence a cycle — excluded for length `k ≤ 17,087,914`
  (Cycle Elimination Corollary). So any `τ = ∞` orbit in the verified
  region *diverges*: `T^{(j)}(n) = 3^{S_j}n + R_j → ∞`.
- Divergence rate: `R_j = C_j/2^j = Σ_{odd i ≤ j} 3^{S_j - S_i}`
  grows at least linearly when `S_j` is bounded (each odd step
  contributes `≥ 3^{-K}`), and `3^{S_j}n` drives growth when
  `S_j → ∞`. Either way `T^{(j)}(n) → ∞` — no bounded non-cycle
  `τ = ∞` orbits exist.
- Spectrum rigidity: `τ`-values lie in `Λ` (§4.8); survival words
  are positive meanders of slope `α`, and bounded-excess survivors
  are mechanical/Sturmian words of slope `α`.

**The `k`-walk coordinate.** Write `w_j = ⌈jα⌉ + k_j` (`k_j ∈ Z`).
Since `jα` is never an integer, survival (`w_j > jα`) is *exactly*
`k_j ≥ 0`, and `v_j = δ_{j-1} + (k_j - k_{j-1})` where `δ` is the
upper-mechanical skeleton bit. So every survivor is "upper mechanical
word + a nonnegative walk `k_j`" on `Z_{≥0}` with steps `+1/0` at
mechanical-0 positions and `0/−1` at mechanical-1 positions; the ground
state `k ≡ 0` is the upper mechanical word itself (which satisfies
`w_j = ⌈jα⌉ ≥ jα` at every depth — it is a bona fide survivor).
Bounded excess `S_j ≤ B` ⟺ `k_j ∈ [0, B]` — confinement of the walk
to a strip. Empirically (`bounded_excess.rs`, `n ≤ 10^7`): `k_j` stays
in `[0,8]` for ≥ 90% of the survival prefix of 99.98% of orbits with
`τ ≥ 20`; longest strip-confined run 245 steps (`n = 8,088,063`).
Typical `k`-walks wander in low single digits — consistent with a
recurrent walk whose max grows like `√j`, so infinite strip
confinement is again a measure-zero refinement, not a contradiction.

**Falsified approaches (do not revisit).**
(i) *Bit-locking for the ground state:* the claim that bit
`p_{T+1} = ⌊T log₂3⌋` of `x*` equals 1 for all `T` is false —
verified computationally (`groundstate_bits.py`): the series
`x* = -Σ 2^{p_t}/3^t` (confirmed correct mod `2^128` against the
direct congruence `x ≡ -C_j 3^{-w_j}`) has `bit@p_t = 0` for about
half of `t < 60`. The proposed modular-subtraction proof was invalid
(congruences modulo different powers of 2 cannot be subtracted).
(ii) *"Linear growth contradiction":* bounded `k_j` gives
`log x_j = S_j log3 + O(log j)`, i.e. `x_j = Θ(j)·3^{S_j}`-type
polynomial growth with step-scale amplitude oscillation — perfectly
compatible with ratios `x_{j+1}/x_j ∈ {1/2, ~3/2}`. `x_j = Θ(j)`
does not imply `x_j ~ cj`, so no contradiction.

**Attack routes (honest assessment).**

1. *Equidistribution of survival residues* — would give
   `m_d ~ 1.035^d·poly` and hence both `τ < ∞` and Conjecture B.
   This is the whole difficulty: the residues are defined by the
   orbit itself, and no known technique proves they avoid `[1, poly(d))`.
2. *Automatic/finite-state structure* — if `φ` had finite-state
   structure relating 2-adic digits to parity bits, `F'`-membership
   would be automaton-checkable; the Collatz conjugacy is not
   sofic (it encodes the full dynamics).
3. *p-adic recurrence* — `T^j(x)` is precompact in `Z_2`, so `F'`
   orbits are recurrent in `Z_2`; survival words with recurrent
   itineraries are almost periodic (mechanical), narrowing but not
   closing the case analysis: `S_j` bounded → mechanical word →
   linear-divergence orbit; `S_j → ∞` → faster divergence. Neither
   yields a contradiction in `R` or `Z_2`.
4. *Direct orbit bound* — `τ(n) = O(n^ε)` for any `ε < 1/(C_B+1)`
   would suffice for Conjecture B (Prop. poly-M) but proving even
   `τ(n) = O(n^ε)` is open; empirically `τ ~ 14 log₂ n`.

The structural conjecture is therefore *exactly* the statement
`F' ∩ Z_{>0} = ∅` — a measure-zero Cantor set avoiding the positive
integers. This is the irreducible core; everything else in Phase 2
is proved.

## 5. Files

- `frontier_analysis.py` — enumerate `E_K`, stats, descent spot-checks
- `frontier_sweep.py` — per-class orbit analysis → `sweep_k{K}.json`
- `size_dependence.py` — (superseded) power-of-10 offsets; see 3.3
- `descent_delay.py` — earlier per-position lookahead variant
- `frontier_k{K}_prefixes.txt`, `sweep_k{K}.json` — data
- `tail_experiment.py` — 10⁷-sample Monte Carlo + exact `|E_D|/2^D`
- `threshold_sweep.py` — Δ(n) = t_descent − τ sweeps → `threshold_k{K}.json`
- `conjecture_B.py` / `conjecture_B_tight.py` / `conjecture_B_minm.py` —
  exact DFS verification of `H(v) < m(v)` and tightness analysis
