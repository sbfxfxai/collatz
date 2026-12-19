"""
First-Prefix Certificate Framework for Collatz Conjecture Analysis.

This module implements the terminology and theorems proposed for the 
first-prefix shrinkage certificates.
"""

from typing import List, Optional, Tuple, Set
import math

def compute_tau(v: List[int]) -> float:
    """
    Compute the minimal coefficient-contracting prefix length tau(v).
    tau(v) = min{j >= 1 : 3^w_j < 2^j}
    Returns float('inf') if no such j exists.
    """
    w_j = 0
    for j, bit in enumerate(v, 1):
        if bit == 1:
            w_j += 1
        if 3**w_j < 2**j:
            return j
    return float('inf')

def compute_path_constant(v: List[int]) -> int:
    """
    Compute the path constant C(v) for a parity vector v.
    Formula: C_{i+1} = 3^{v_i} * C_i + v_i * 2^i
    """
    c = 0
    for i, bit in enumerate(v):
        c = (3**bit) * c + bit * (2**i)
    return c

def compute_h_v(v: List[int]) -> Optional[int]:
    """
    Compute the first-prefix certificate H(v).
    H(v) = floor( C(v_tau) / (2^tau - 3^w_tau) )
    Returns None if tau(v) is infinite.
    """
    tau = compute_tau(v)
    if tau == float('inf'):
        return None
    
    tau = int(tau)
    v_tau = v[:tau]
    w_tau = sum(v_tau)
    c_v_tau = compute_path_constant(v_tau)
    
    denominator = 2**tau - 3**w_tau
    return c_v_tau // denominator

def get_parity_vector(r: int, k: int) -> List[int]:
    """Get the parity vector for residue r mod 2^k."""
    v = []
    curr = r
    for _ in range(k):
        if curr % 2 == 1:
            v.append(1)
            curr = (3 * curr + 1) // 2
        else:
            v.append(0)
            curr = curr // 2
    return v

def analyze_depth(k: int):
    """
    Analyze all residue classes at depth k.
    Finds H_K and the exceptional set E_K.
    Also finds the max threshold at depth exactly k for contractive classes.
    """
    num_classes = 2**k
    exceptional_set = []
    max_h_prefix = 0
    max_h_exact = 0
    
    for r in range(num_classes):
        v = get_parity_vector(r, k)
        
        # First-prefix threshold
        h_prefix = compute_h_v(v)
        if h_prefix is None:
            exceptional_set.append(r)
        else:
            if h_prefix > max_h_prefix:
                max_h_prefix = h_prefix
        
        # Exact depth threshold (if contractive at k)
        w_k = sum(v)
        if 3**w_k < 2**k:
            c_k = compute_path_constant(v)
            h_exact = c_k // (2**k - 3**w_k)
            if h_exact > max_h_exact:
                max_h_exact = h_exact
                
    return max_h_prefix, exceptional_set, max_h_exact

if __name__ == "__main__":
    # Small test
    for k in [5, 8, 12]:
        h_k, e_k = analyze_depth(k)
        print(f"Depth K={k}:")
        print(f"  H_K = {h_k}")
        print(f"  |E_K| = {len(e_k)} / {2**k}")
