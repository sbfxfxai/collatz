"""
Corrected Mathematical Framework for Collatz Certificate Verification.

This module implements theoretical proofs and extremal path constant 
derivations, including formula-based worst-case threshold calculation.
"""

import math
from typing import List, Tuple, Optional
from fractions import Fraction

def compute_path_constant(vec: List[int]) -> int:
    """Compute path constant C(v) via recurrence."""
    C = 0
    for i, v in enumerate(vec):
        C = (3**v) * C + v * (2**i)
    return C

def closed_form_C_worst_case(k: int, w: int) -> int:
    """
    Theoretical maximum path constant C(v) for fixed k and w.
    Attained by the vector 0^{k-w} 1^w.
    """
    if w == 0: return 0
    return 2**(k-w) * (3**w - 2**w)

def find_worst_case_threshold_formula(k: int) -> Tuple[int, int, int]:
    """
    Find the worst-case shrinkage threshold N0_max(k) using the 
    extremal path constant formula for each admissible weight w.
    
    Returns: (best_w, max_C, max_threshold)
    """
    max_h = 0
    best_w = 0
    max_C = 0
    
    # Admissible weight: 3^w < 2^k => w < k * log2 / log3
    max_w = int(k * math.log(2) / math.log(3))
    
    for w in range(1, max_w + 1):
        C_w = closed_form_C_worst_case(k, w)
        denominator = 2**k - 3**w
        threshold = C_w // denominator
        
        if threshold > max_h:
            max_h = threshold
            best_w = w
            max_C = C_w
            
    return best_w, max_C, max_h

if __name__ == "__main__":
    print("="*60)
    print("EXTREMAL THRESHOLD ANALYSIS (FORMULA-BASED)")
    print("="*60)
    
    for k in [12, 15, 18]:
        w, C, h = find_worst_case_threshold_formula(k)
        print(f"\nDepth K={k}:")
        print(f"  Worst-case weight w: {w}")
        print(f"  Max Path Constant C_max: {C}")
        print(f"  Max Threshold N0_max(K): {h}")
        
    print("\n" + "="*60)
