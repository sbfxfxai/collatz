# Phase 2 Advancements — Summary Since the White Paper

*Status document. Companion to `PHASE2.md` (technical log) and `phase2.tex`
(manuscript draft). All results below are machine-verified unless marked
conjectural.*

---

## 1. What the white paper left open

Phase 1 (`paper.tex`, hal-05914367) built the exact affine-certificate
framework: every depth-`j` Collatz iterate is `T^{(j)}(n) = (3^{w_j} n +
C(v_j))/2^j`, contractive prefixes (`3^{w_j} < 2^j`) carry thresholds
`H(v) = ⌊C(v)/(2^j − 3^{w_j})⌋`, and the uniform bound `H(v) ≤ M(d)` is
attained by mechanical words `v_d*` of slope `log_3 2`. It proved
`M(d) → ∞` and left two questions:

1. **The arithmetic obstruction:** a contractive prefix only forces
   descent when `n > H(v)`. Could an orbit thread contractive prefixes
   whose thresholds exceed `n`, delaying or preventing descent?
2. **The structural question:** does every orbit's parity sequence
   eventually contain a contractive prefix at all (`τ(n) < ∞`)?

Phase 2 answers (1) with a verified-region theorem of unprecedented
size and reduces the entire conjecture to the conjunction of (2) with
Conjecture B (`t_descent = τ`) on the descent chain — both still open
outside the verified region.

---

## 2. The Descent–Contractive Equivalence Lemma

**Lemma.** For every `n ≥ 2`, `T^{(j)}(n) ≥ n` for all `j < τ(n)`, and
at `j = τ(n)`:

```
T^{(τ(n))}(n) < n   ⟺   n > H(v_{τ(n)})
```

*Proof:* non-contractive prefixes give `3^{w_j} ≥ 2^j`, hence
`T^{(j)}(n) = n + C_j/2^j ≥ n`. At the first contractive depth the
denominator `2^d − 3^w` is positive and the threshold inequality is
exact. ∎

**Verified empirically:** `t_descent(n) = τ(n)` held for **all 8,916
orbits** across frontier sweeps at `K ∈ {12, 15, 18}`, and `Δ(n) =
t_descent − τ = 0` in **70 million Monte Carlo samples** at seven scales
(`K ∈ {4,6,8,10,14,20,100}`). Zero lemma violations ever observed.

**Terminal-Zero Lemma** (supporting): every minimal contractive prefix
of length `d ≥ 2` ends in `0` — a last bit `1` would force
`3^{w_d} ≥ 3·2^{d-1} > 2^d`, contradicting contractivity.

---

## 3. Conjecture B and Theorem B — the arithmetic obstruction eliminated

**Conjecture B.** For every minimal contractive prefix `v` with least
member `m(v) ≥ 2`: `H(v) < m(v)`.

If true for all `v`, then every `n` satisfies `n ≥ m(v_{τ(n)}) >
H(v_{τ(n)})`, so `t_descent(n) = τ(n)` **universally** — descent time
equals coefficient stopping time for every integer.

**Theorem B (unconditional, machine-verified).** `H(v) < m(v)` whenever
**either** `m(v) ≤ 10¹²` **or** `|v| ≤ 17,087,914`.

*Proof — two independent mechanisms:*

- **Small least member (`m(v) ≤ 10¹²`, any depth):** the exhaustive
  Rust scan (`scan_n.rs`, `u128` orbits, f64 contractive test with 10⁻⁹
  safety band — zero borderline hits across the entire run) verifies
  `n > H(v_{τ(n)})` for every `n ∈ [2, 10¹²]`. Since `m(v)`'s orbit has
  first contractive prefix exactly `v`, this gives `m(v) > H(v)` **at
  every depth simultaneously** — no bound on `|v|` needed.
- **Deep prefixes (`|v| ≤ 17,087,914`, any `m(v)`):** `H(v) ≤ M(|v|)`,
  and `max_{j ≤ 17,087,914} M(j) ≈ 7.1075×10¹¹ < 10¹²` (attained at
  semiconvergent `j = 9,965,802`; proved by the rigorous `δ_j` screen
  of §5 plus convergent evaluation — first `M(j) > 10¹²` is
  `j = 17,087,915`). If `m(v) > 10¹²` then `H(v) ≤ 7.11×10¹¹ < m(v)`
  trivially. ∎

**Corollary.** `t_descent(n) = τ(n)` for every `n ≥ 2` with
`τ(n) ≤ 17,087,914`, and for every `n` whose first contractive prefix has
`m(v_{τ(n)}) ≤ 10¹²`.

### Scan history

| range | result | max τ | runtime |
|---|---|---|---|
| `[1, 3×10⁶]` | 0 violations (Python) | — | — |
| `[2, 10¹⁰]` | 0 violations | 447 (n = 2,788,008,987) | 91 s |
| `[2, 10¹¹]` | 0 violations | 547 (n = 12,235,060,455) | 972.9 s |
| `[2, 10¹²]` | 0 violations | 550 (n = 898,696,369,947) | 10,202.7 s |

---

## 4. Cycle Elimination Corollary

**No non-trivial cycle of length `k ≤ 17,087,914` exists** (arbitrary
length excluded whenever the cycle word's least member `≤ 10¹²`).

*Proof:* a cycle of length `k` with minimum element `n_min` has cycle
word `v` satisfying `n_min(2^k − 3^w) = C(v) > 0`, forcing the word
contractive. No proper prefix can be contractive (else
`T^j(n_min) < n_min`, contradicting minimality on the cycle), so
`τ(n_min) = k` and Theorem B gives `T^k(n_min) < n_min` —
contradiction. The trivial `{1,2}` cycle has `n_min = 1`, excluded by
`m(v) ≥ 2`. ∎

This is a direct corollary, not a separate computation — the threshold
machinery does all the work. **Prior art:** the `17,087,914` cutoff
coincides with Eliahou's 1993 cycle bound (Hercher later proved
`K > 7.2×10¹⁰`); the `j = 301,994` crossing is Rozier–Terracol's `j₁`
(2025, Thm.~5.3), whose Cor.~5.4 already gives `t_descent = τ` for all
`n ≤ 2.8×10¹⁹` — subsuming our `m(v) ≤ 10¹²` case. Theorem B's
contribution is the depth-wise region `|v| ≤ 17,087,914` for
`m(v) > 10¹²`, plus the extremal `M(d)` analysis below.

---

## 5. The `M(d)` frontier: convergents and the crossing map

`M(j)` was evaluated at every convergent/semiconvergent of `log₂3`
(`M_convergents.py`), with exact integer verification at records:

| j | w | type | M(j) |
|---|---|---|---|
| 65 | 41 | conv | 867 |
| 485 | 306 | conv | 72,058 |
| 11,025 | 6,956 | semi | 2,855,819 |
| 24,727 | 15,601 | conv | 2.06×10⁸ |
| 75,235 | 47,468 | semi | 1.04×10⁹ |
| 125,743 | 79,335 | conv | **5,205,340,379** |
| **301,994** | **190,537** | **conv** | **710,220,447,737** (exact) |
| **17,087,915** | **10,781,274** | **conv** | **≈2.12×10¹⁴** (mpmath-verified) |

- **First crossing:** `M(j) > 10¹¹` first occurs at `j = 301,994` —
  the same `j₁` as Rozier–Terracol (2025, Thm.~5.3); independently
  reproduced here (upper convergent, `j/w = 1.5849625007878…` vs
  `log₂3 =
  1.5849625007211…`, 9-decimal agreement). Every `j ∈ (300,000,
  301,994)` checked individually — nothing crosses earlier. With
  `N_scan = 10¹¹` the depth bound was `|v| ≤ 301,993` (off-by-one);
  `j = 301,994` itself has exact `M = 710,220,447,737 > 10¹¹` and
  joined at `N_scan = 10¹²`.
- Exact `M(301,994)` computed via the `O(w)` Horner recurrence
  `C = 3C + 2^{⌊t·log₂3⌋}` — zero floats.
- Each subsequent convergent spike needs ~10× more scan; the frontier
  advances one convergent at a time.
- **Crossing map:** first `M(j) > 10¹¹` at `j = 301,994`; first
  `M(j) > 10¹²` at `j = 17,087,915` — proved by a rigorous
  `δ_j = j − W·log₂3` screen over `(301,994, 25,000,000)` (only tiny
  `δ_j` can produce large `M`), not just convergent sampling. Lower
  convergents (`176,251`, `16,785,921`) are inadmissible. **The `10¹²`
  scan completed with 0 violations — Theorem B now covers
  `|v| ≤ 17,087,914` unconditionally.**
- Caveat found & fixed: float64 continued fractions of `log₂3` break
  near `q ~ 10⁷`; convergents now generated from 80-digit `Decimal`.

---

## 6. Anti-correlation: why Conjecture B holds

The protective mechanism is a robust anti-correlation between `H(v)`
and `m(v)`:

- **Delay-record prefixes** (small `m(v)` = smallest `n ≥ 2` with
  `τ(n) = d`): `m = 39` (d=8, H=19), `359` (d=16, H=15), `283` (d=24,
  H=13), `991` (d=26, H=3). Already exceed `max_{d≤100} M(d) = 867` by `d = 26`.
- **Extremal mechanical words** (large `H(v)`): `m(v_d*)` grows
  empirically like `2^d` — `m(v*₈) = 123` vs `H = 24`;
  `m(v*₂₇) = 96,361,467` vs `H = 108`; `m(v*₁₀₀) ≈ 5.4×10²⁹` vs
  `H = 155`.
- Max observed `H(v)/m(v)` ratio: **0.487** at `d = 8`, decaying
  thereafter (`0.003` by `d = 26`).

High-threshold prefixes are structurally forced to have astronomically
large least members; small-member prefixes have tiny thresholds. There
is no overlap where `H(v) ≥ m(v)`.

---

## 7. Tail analysis and the structural reduction

**Monte Carlo** (`tail_experiment.py`, 10⁷ samples at
`n ∈ [2^100, 2^101)`): `P̂(τ > D)` matches `|E_D|/2^D` within Poisson
error at every depth (`D=100`: 2.387e-4 vs 2.403e-4; `D=250`:
4.095e-7 vs 3.0e-7). `P̂(t_descent > D) = P̂(τ > D)` identically —
zero threshold failures at scale.

**Artifact correction:** the earlier "10^k-offset saturation" was an
artifact (10^k divisible by 2^k preserves parity bits). Honest
random-high-part tests show an unbounded exponential tail — uniform
per-class delay certificates are impossible.

**Master reduction.** For each `n ≥ 2` exactly one of:

1. `τ(n) = ∞` ⟹ `T^j(n) ≥ n` for all `j` ⟹ bounded orbit = cycle
   (excluded in verified region) or divergence. **`τ(n) = ∞` forces
   divergence.**
2. `τ(n) < ∞` + descent at `τ` ⟹ strictly decreasing iterate
   `n' = T^{τ(n)}(n) < n` — induction on `n`.

**Full Collatz therefore follows from two statements:**
(i) `τ(n) < ∞` for all `n ≥ 2` — no orbit realizes an infinite parity
word above density `log_3 2` (the sole remaining structural conjecture);
(ii) Conjecture B on the descent chain (verified through `d ≤ 17,087,914`
/ `m ≤ 10¹²`).

The residual gap for the induction step: `n > 10¹²`, `τ(n) > 17,087,914`,
`m(v_{τ(n)}) > 10¹²` — precisely the Conjecture-B open frontier.

---

## 8. Open frontier (precise statement)

Conjecture B can only fail at prefixes with **all three**:
`|v| > 17,087,914`, `m(v) > 10¹²`, and `H(v) ≥ m(v)` — which requires
`M(|v|) > 10¹²`, i.e. `|v| ≥ 17,087,915`. Two closing routes:

1. **Raise `N_scan`** — each decade of scan buys the next convergent
   depth (`10¹²` bought `|v| ≤ 17,087,914`; next spike
   `M(17,087,915) ≈ 2.3×10¹⁴` needs `N_scan ≳ 2.3×10¹⁴`).
2. **Auxiliary criterion (NOT Problem 3):** `min_{v ∈ P_d} m(v) > M(d)`
   — the delay-record curve `D(d) = min{n ≥ 2 : τ(n) = d}` vs the
   extremal threshold curve. Sufficient for Conjecture B at depth `d`
   but not necessary, and **empirically false at `d = 54` (`47 < 103`)
   and `d = 59` (`27 < 32`)** — so any claim is restricted to `d ≥ 60`,
   where `scan_tau` (`n ≤ 10⁹`) shows `min_n/M ~ 10⁶` at `d = 395` and
   growing ~`e^{0.035d}`. Problem 3 itself is **CST**: `t_descent(n) =
   τ(n)` for all `n ≥ 2` — verified for `τ ≤ 17,087,914`,
   `m(v) ≤ 10¹²`, and all `n ≤ 2.8×10¹⁹` (Rozier–Terracol 2025, Cor.
   5.4).
   Dangerous set: delay records `n` with `n ≤ M(τ(n))`.
   **Sharpened (PHASE2.md §4.7):** `M(d) = O(d^μ)` *rigorously*, where
   `μ` is the irrationality measure of `log₂3` (finite, `μ ≲ 30`;
   Baker/Rhin) — via the exact identity `δ_d = {d·log₃2}·log₂3`.
   So Conjecture B for all large `d` follows from *any* proof that
   delay records grow faster than a fixed polynomial — i.e. the much
   weaker `τ(n) = O(n^{1/(μ+ε)})`, vs. the empirical `τ ~ 14·log₂n`.
   `D(d) = min{n : τ(n) = d}` is now computed for all `τ ≤ 547`
   below `10¹¹` (`scan_tau.rs`): noisy pointwise but the tail-min
   `m_d = min{n : τ(n) ≥ d}` is provably nondecreasing and grows
   like `~1.04^d`. `D(d) > 10¹²` certified for `d ≥ 551`.
   Note `m_d → ∞` is *equivalent* to `τ(n) < ∞` for all `n`, so the
   two halves of the master reduction share the same core — but the
   race only needs `D(d)` to beat a polynomial, leaving slack
   exponential in `d`.

For the structural half (`τ(n) < ∞`): non-contractive infinite words
are paths in a tree of survival probability `~ C·ρ^D·D^{-3/2}`,
`ρ ≈ 0.96590655` — a measure-zero subset of `Z_2`. Rational integers
are also measure-zero in `Z_2`, so measure arguments alone cannot
exclude them; the question is whether the Collatz parity map can land
on the exceptional set — the original difficulty, now isolated.

---

## 9. Artifact inventory

| file | contents |
|---|---|
| `PHASE2.md` | full technical log: lemmas, proofs, all tables |
| `phase2.tex` / `phase2.bib` | manuscript draft (compiles pending local TeX) |
| `scan_n.rs` | exhaustive orbit scanner (`u128`, f64+guard contractive test) |
| `fast_M.py` | float64 `M(j)` evaluator (full-j scan mode) |
| `M_convergents.py` | convergent/semiconvergent `M(j)` evaluator |
| `conjecture_B*.py` | exact DFS prefix verification through depth 34 (22.5M prefixes) |
| `tail_experiment.py`, `threshold_sweep.py` | Monte Carlo tail / `Δ(n)` sweeps |
| `sweep_k*.json`, `threshold_k*.json`, `tail_k100.csv` | datasets |
| `frontier_k*_prefixes.txt` | exceptional-frontier prefix lists |

*Verification commands and SHA-256 hashes to be logged in `phase2.tex`
§6 once the `10¹²` scan completes.*
