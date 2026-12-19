# A Verified-Region Theorem for the Collatz Descent-Time Threshold Inequality

Reproducible computational artifacts and manuscript for  
**"A Verified-Region Theorem for the Collatz Descent-Time Threshold Inequality"** (Ohene, January 2027).

📄 **Full Working Paper:** [Link to HAL / Zenodo]  
💻 **GitHub Repository (Rust Scans, Python Evaluators & Datasets):** [https://github.com/sbfxfxai/collatz](https://github.com/sbfxfxai/collatz)

---

## What This Paper Proves

The paper resolves when the integer descent time of the accelerated Collatz map coincides
with its coefficient stopping time `τ(n)` — the first depth at which `3^w < 2^d`.

**Core result (Theorem B + Corollary 1):** `H(v) < m(v)` — and therefore
`t_descent(n) = τ(n)` — holds for every `n ≥ 2` whose first contractive depth satisfies
`τ(n) ≤ 10,439,860,590`, regardless of the size of `n`.

**Cycle exclusion (Corollary 2, given Bařina 2025):** No non-trivial cycle of the
accelerated map has length `k ≤ 114,208,327,603`. This is strictly weaker than
Hercher's `K ≥ 1.375×10¹¹` odd-step bound, but falls out of the framework as an
immediate corollary.

---

## Repository Contents

### Phase 2 — Verified-Region Paper (January 2027)

| File | Purpose |
|------|---------|
| `phase2.tex` / `phase2.pdf` | Full manuscript (LaTeX source and compiled PDF) |
| `phase2.bib` | Bibliography |
| `lattice_prop1_check.py` | **Main certificate** — exhaustive lattice enumeration certifying `M(d) < d/(2δ_d ln 3) < 2.8×10¹⁹` for all admissible `d ≤ 10,439,860,590`, and `< 2⁷¹` for all admissible `d ≤ 114,208,327,603` |
| `lattice_prop1_output.txt` | Saved output of the above |
| `verify_H_M_bound.py` | Exhaustive DFS check that `H(v) ≤ M(\|v\|)` for all minimal contractive prefixes through depth 30 (zero violations) |
| `verify_M_d.py` | Exact `M(d)` via dynamic programming for small depths |
| `lattice_bounds.py` | Supporting lattice-interval logic used by the certificate |
| `scan_tau.rs` / `scan_tau.exe` | Rust scan: delay-record curve `min{n : τ(n) = d}` through depth 550, range `[2, 10¹²]` |
| `scan_n.rs` / `scan_n.exe` | Rust orbit scanner for empirical Section 4 data |
| `conjecture_B.py` | Exhaustive prefix-tree DFS verifying Conjecture B through depth 34 (`22,475,498` prefixes, zero non-trivial violations) |

### Phase 1 — Exact Affine Certificates (December 2026)

| File | Purpose |
|------|---------|
| `paper.tex` / `WHITE_PAPER.md` | Phase 1 manuscript |
| `certificate_verifier.py` | Standalone verifier for depth-18 first-prefix tree |
| `first_prefix_tree_k18.json` | Complete depth-18 certificate tree (1,752 leaves) |
| `extremal_M_1_to_100.csv` | Exact `M(j)` and cumulative maxima `H_j` for 64 contracting depths through `j = 100` |
| `max_threshold_witnesses.json` | Depth-8 extremal witness (`11011010`, `H = 24`) |
| `certificate_chain.py` | Exact-depth residue-class certificate generator |
| `certificates_k{12,15,18}.json` | Certificate datasets |

---

## Quick Reproduction

Requires Python 3.11+ and `mpmath` (`pip install mpmath`).

### 1 — Lattice certificate (Theorem B Case 2 + Corollary 2)

```bash
python lattice_prop1_check.py
```

Expected output (runs in ~2 s):
```
Proposition 1 certificate: M(d) < d/(2*delta_d*ln3) for all d in [1, D_MAX]
D_MAX = 10,439,860,590
Threshold (Rozier-Terracol): 2.800e+19
Threshold (Barina):           2.361183e+21

Part 1: Verify bound < 2.80e+19 for all admissible d <= 10,439,860,590
    CERTIFIED: no admissible d <= 10,439,860,590 has bound >= 2.80e+19
    => Theorem B Case 2 is rigorous (given Prop 1 + Rozier-Terracol)

Part 2: First d > 10,439,860,590 with bound >= 2.80e+19
    First failure: d=10,439,860,591, bound=5.1564e+20, delta=9.2145e-12
    => confirms depth cutoff D_MAX = 10,439,860,590

Part 3: First d with bound >= 2^71 (Barina threshold)
    First j with bound >= 2^71: j=114,208,327,604
    delta=5.016228e-12, bound=1.0362e+22
    => Corollary 3 cutoff: k <= 114,208,327,603
```

### 2 — H(v) ≤ M(|v|) verification through depth 30

```bash
python verify_H_M_bound.py
```

Expected: `NO VIOLATIONS FOUND up to depth 30` (zero violations, ~1 s).

### 3 — Conjecture B exhaustive prefix check through depth 34

```bash
python conjecture_B.py
```

Expected: `22,475,498` minimal contractive prefixes tested, sole violation is the
trivial prefix `v = 10` with `H = m = 1` (orbit of `n = 1`).

### 4 — Phase 1: depth-18 first-prefix tree

```bash
python certificate_verifier.py first_prefix_tree_k18.json
```

Expected:
```
✅ Audit Successful:
  Certificates Verified: 1752
  Residue Classes Covered: 254649
  Exceptional Frontier Size: 7495
  Global First-Prefix Bound H_K: 24
```

---

## License & Citation

See `CITATION.cff` for full citation metadata.

To cite the Phase 2 paper:
```
Ohene. "A Verified-Region Theorem for the Collatz Descent-Time Threshold Inequality."
Saibon LLC / Pamo Capital Partners, January 2027.
Repository: https://github.com/sbfxfxai/collatz
```
