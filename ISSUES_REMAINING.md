# Phase 2 Paper - Remaining Issues

## Status: Ready for H(v) ≤ M(|v|) verification

The paper has been updated with all mathematical corrections. The main remaining issue is **the gap between the scan range and the depth bound**.

## Critical Gap: 10^11 < m(v) ≤ 7.10×10^11

**Problem:** The two verification regions don't overlap:
- **Scan region (unconditional):** m(v) ≤ 10^11
- **Depth region (conditional on Phase 1):** |v| ≤ 17,087,914, which requires m(v) > 7.10×10^11 to work

**Prefixes with 10^11 < m(v) ≤ 7.10×10^11 are covered by neither.**

**Solutions:**
1. Extend scan to ~7.1×10^11 (or true max M)
2. Restate depth dimension as "m(v) > max M(|v|)" instead of "regardless of m(v)"
3. Acknowledge the gap explicitly (currently done in Section 5)

## Fixes Applied

### Mathematical Corrections
✅ Theorem B excludes m(v)=1 case explicitly  
✅ Corollary 1 handles m(v)=1 correctly (n≡1 mod 4, n≥5)  
✅ τ(1) = 2 (not undefined)  
✅ Typo fixed: 3^{w_j} < 2^j (not 2^{w_j})  
✅ Appendix B: "B does not imply A"  
✅ Corollary 1 labeled conditional  
✅ Corollary 3 logic fixed: exclusion needs max M(j) < 2^71  

### Consistency Updates
✅ Scan range: 10^11 (not 10^12) throughout  
✅ Max M(d) labeled "claimed, not verified"  
✅ Corollary 3 notes derivation not provided  
✅ Summary of verified region: conditional/unconditional labeled  
✅ Section 5: gap 10^11 < m(v) ≤ max M acknowledged  

### Modesty Updates
✅ Abstract: "claimed extension" to 114,208,327,603  
✅ Section 1.3: "claimed to reproduce Eliahou" (pending convention check)  
✅ Proof sketch: m(v)=1 affects all n≡1 mod 4, not just n=1  

## Remaining Issues (Low Priority)

### Citation Issues
- [ ] Terras cited as [10], but Terras is [9]
- [ ] arXiv:math/0309224 is Lagarias, not Eliahou–Johnson
- [ ] Tao's paper: *Forum of Mathematics, Pi* (2022), not *ERA* (2019)
- [ ] Rozier–Terracol [6] no longer cited, arXiv ID looks placeholder

### Convention Verification Needed
- [ ] Eliahou's 17,087,915: odd steps or total T-steps? (Appendix A says k counts all T-steps)

## Next Step: Verify Phase 1 Bound

**Run:** `python verify_H_M_bound.py`

This script will:
1. Enumerate all minimal contractive prefixes up to depth 30
2. Compute exact H(v) and M(d) for each
3. Check if H(v) ≤ M(|v|) holds
4. Report any violations

If violations are found, the entire paper's conditional results collapse. If no violations found up to depth 30, that's strong evidence (but not proof) that Phase 1 is correct.

## Files

- `phase2.tex` - Current LaTeX source
- `phase2.pdf` - Compiled paper (7 pages)
- `verify_H_M_bound.py` - Verification script for Phase 1 bound
- `ISSUES_REMAINING.md` - This file
