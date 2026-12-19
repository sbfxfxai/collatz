"""
Modular Sieve Generator - Focus Search on High-Expansion Candidates

Since brute-force has verified Collatz up to 2^68, finding counterexamples
requires focusing computational power on the only possible candidates:

Parity vectors with c/k >= log2(3) ≈ 0.6309 (the "divergent" vectors)

For each surviving vector of length k:
- Compute the exact congruence class modulo 2^k
- Test only numbers in that congruence class
"""

import math
from typing import List, Tuple, Dict, Set
from collections import defaultdict


def generate_parity_vectors(k: int, min_ratio: float = 0.0, max_ratio: float = 1.0) -> List[Tuple[List[int], int, float]]:
    """
    Generate all parity vectors of length k within the specified ratio range.
    
    Returns list of (parity_vector, odd_count, ratio) tuples.
    """
    vectors = []
    
    for i in range(2 ** k):
        # Convert integer to binary parity vector
        parity_vector = [(i >> (k - 1 - j)) & 1 for j in range(k)]
        c = sum(parity_vector)
        ratio = c / k if k > 0 else 0
        
        if min_ratio <= ratio <= max_ratio:
            vectors.append((parity_vector, c, ratio))
    
    return vectors


def compute_affine_map(parity_vector: List[int]) -> Tuple[float, int]:
    """
    Compute the affine map T^k(n) = m * n + B for a parity vector.
    
    Returns (multiplier m, offset B) where:
    - m = 3^c / 2^k
    - B is the constant offset computed from the parity pattern
    """
    k = len(parity_vector)
    c = sum(parity_vector)
    
    # Multiplier: 3^c / 2^k
    multiplier = (3 ** c) / (2 ** k)
    
    # Compute offset B by finding T^k(0)
    # For each step: if parity=1: n -> (3n+1)/2, if parity=0: n -> n/2
    n = 0
    for p in parity_vector:
        if p == 1:  # Odd step: (3n+1)/2
            n = (3 * n + 1) // 2
        else:  # Even step: n/2
            n = n // 2
    
    return multiplier, n  # n is actually B_v


def compute_congruence_classes(k: int) -> Dict[int, List[Tuple[List[int], int, float]]]:
    """
    Group parity vectors by their resulting congruence class.
    
    For a parity vector v, the transformation is:
    n -> (3^c/2^k) * n + B_v
    
    For integer results, we need n ≡ r (mod 2^k) for some residue r.
    
    Returns mapping: residue -> list of vectors that produce that residue
    """
    congruence_map = defaultdict(list)
    
    for i in range(2 ** k):
        parity_vector = [(i >> (k - 1 - j)) & 1 for j in range(k)]
        multiplier, B = compute_affine_map(parity_vector)
        
        # Find the valid residue classes
        # n must be such that all intermediate steps produce integers
        # This means n must be ≡ r (mod 2^k) for the appropriate r
        
        # For now, we track the B value and multiplier
        congruence_map[B].append((parity_vector, sum(parity_vector), multiplier))
    
    return dict(congruence_map)


def sieve_high_expansion_candidates(k: int, 
                                    min_multiplier: float = 1.0,
                                    modulus_threshold: int = 10**6) -> Dict:
    """
    Generate candidate congruence classes for high-expansion search.
    
    Filters for:
    - Multiplier >= 1.0 (potential expansion)
    - modulus 2^k <= threshold (manageable search space)
    
    Returns dict with:
    - 'candidates': list of (residue, modulus, multiplier, B) tuples
    - 'statistics': summary counts
    """
    DIVERGENCE_THRESHOLD = math.log2(3)
    
    results = {
        'k': k,
        'total_vectors': 2 ** k,
        'divergent_threshold': DIVERGENCE_THRESHOLD,
        'candidates': [],
        'statistics': {}
    }
    
    congruence_map = compute_congruence_classes(k)
    
    for B, vectors in congruence_map.items():
        for parity_vector, c, multiplier in vectors:
            ratio = c / k
            
            # Filter for high-expansion candidates
            if multiplier >= min_multiplier:
                results['candidates'].append({
                    'residue': B,
                    'modulus': 2 ** k,
                    'multiplier': multiplier,
                    'B': B,
                    'odd_steps': c,
                    'total_steps': k,
                    'ratio': ratio,
                    'parity_vector': parity_vector
                })
    
    # Sort by expansion potential (highest first)
    results['candidates'].sort(key=lambda x: x['multiplier'], reverse=True)
    
    # Compute statistics
    results['statistics'] = {
        'candidate_count': len(results['candidates']),
        'max_multiplier': max(c['multiplier'] for c in results['candidates']) if results['candidates'] else 0,
        'min_multiplier': min(c['multiplier'] for c in results['candidates']) if results['candidates'] else 0,
        'avg_multiplier': sum(c['multiplier'] for c in results['candidates']) / len(results['candidates']) if results['candidates'] else 0
    }
    
    return results


def print_sieve_results(results: Dict, top_n: int = 20):
    """Print formatted sieve results."""
    print(f"\n{'=' * 70}")
    print(f"MODULAR SIEVE RESULTS (k = {results['k']})")
    print(f"{'=' * 70}")
    
    print(f"Total parity vectors:    {results['total_vectors']:,}")
    print(f"Divergence threshold:    c/k > {results['divergent_threshold']:.5f}")
    print(f"High-expansion candidates: {results['statistics']['candidate_count']:,}")
    print(f"\nMultiplier statistics:")
    print(f"  Max: {results['statistics']['max_multiplier']:.5f}")
    print(f"  Min: {results['statistics']['min_multiplier']:.5f}")
    print(f"  Avg: {results['statistics']['avg_multiplier']:.5f}")
    
    print(f"\nTop {top_n} candidates (by expansion potential):")
    print("-" * 70)
    
    for i, candidate in enumerate(results['candidates'][:top_n]):
        residue = candidate['residue']
        modulus = candidate['modulus']
        print(f"{i+1:3d}. n ≡ {residue:5d} (mod {modulus:5d}) | "
              f"mult={candidate['multiplier']:.4f} | "
              f"odd={candidate['odd_steps']}/{candidate['total_steps']} | "
              f"parity: {''.join(['↑' if b else '↓' for b in candidate['parity_vector'][:16]])}...")


def generate_candidates_for_search(k: int, min_multiplier: float = 1.0) -> List[Tuple[int, int, List[int]]]:
    """
    Generate actual candidate numbers to test.
    
    For each congruence class that allows expansion, generate numbers
    in that class and test their Collatz behavior.
    
    Returns list of (n, congruence_class, parity_vector) tuples.
    """
    sieve = sieve_high_expansion_candidates(k, min_multiplier)
    
    candidates = []
    
    for cond in sieve['candidates'][:50]:  # Top 50 by multiplier
        residue = cond['residue']
        modulus = cond['modulus']
        parity_vector = cond['parity_vector']
        
        # Generate several candidates in this congruence class
        for multiple in range(1, 20):
            n = residue + multiple * modulus
            if n > 0:  # Ensure positive
                candidates.append((n, residue, modulus, parity_vector))
    
    return candidates


def verify_candidate(n: int, parity_vector: List[int]) -> bool:
    """
    Verify if a candidate's actual trajectory matches the predicted parity vector.
    
    Returns True if the trajectory follows the predicted parity pattern.
    """
    sequence = [n]
    actual_parity = []
    
    while n != 1 and len(actual_parity) < len(parity_vector):
        if n % 2 != 0:
            n = 3 * n + 1
            actual_parity.append(1)
        else:
            n = n // 2
            actual_parity.append(0)
        sequence.append(n)
    
    return actual_parity == parity_vector[:len(actual_parity)]


def analyze_convergence_by_congruence(k: int) -> Dict:
    """
    Analyze convergence behavior within each congruence class.
    
    For each residue class mod 2^k, test multiple numbers and
    check if they all converge to 1.
    """
    sieve = sieve_high_expansion_candidates(k)
    
    results = {
        'k': k,
        'convergence_by_residue': {}
    }
    
    for cond in sieve['candidates'][:20]:  # Analyze top 20
        residue = cond['residue']
        modulus = cond['modulus']
        
        # Test several numbers in this class
        converged = 0
        tested = 0
        
        for multiple in range(1, 50):
            n = residue + multiple * modulus
            if n > 0:
                tested += 1
                # Check if this number eventually reaches 1
                temp = n
                for _ in range(1000):  # Safety limit
                    if temp == 1:
                        converged += 1
                        break
                    if temp % 2 == 0:
                        temp = temp // 2
                    else:
                        temp = 3 * temp + 1
        
        if tested > 0:
            results['convergence_by_residue'][residue] = {
                'tested': tested,
                'converged': converged,
                'convergence_rate': converged / tested
            }
    
    return results


def main():
    """Run modular sieve analysis."""
    print("=" * 70)
    print("COLLATZ MODULAR SIEVE GENERATOR")
    print("=" * 70)
    
    # Analyze different k values
    for k in [10, 12, 15]:
        print(f"\n{'=' * 70}")
        print(f"K = {k} STEPS")
        print(f"{'=' * 70}")
        
        results = sieve_high_expansion_candidates(k, min_multiplier=1.0)
        print_sieve_results(results, top_n=15)
    
    # Detailed analysis for k=12
    print(f"\n{'=' * 70}")
    print("DETAILED ANALYSIS: k = 12")
    print(f"{'=' * 70}")
    
    # Generate candidate numbers
    candidates = generate_candidates_for_search(12, min_multiplier=1.0)
    print(f"\nGenerated {len(candidates)} candidate numbers for testing")
    print(f"Top candidates:")
    for n, residue, modulus, parity in candidates[:5]:
        print(f"  n = {n:,} (mod {modulus}), residue {residue}")
    
    # Verify first few candidates
    print("\nVerifying first 3 candidates:")
    for n, residue, modulus, parity in candidates[:3]:
        verified = verify_candidate(n, parity)
        print(f"  n = {n:,}: {'VERIFIED' if verified else 'NOT VERIFIED'}")
    
    # Convergence analysis
    conv_results = analyze_convergence_by_congruence(12)
    print(f"\nConvergence analysis for top congruence classes:")
    for residue, stats in list(conv_results['convergence_by_residue'].items())[:5]:
        print(f"  n ≡ {residue} (mod 4096): {stats['converged']}/{stats['tested']} converged "
              f"({100*stats['convergence_rate']:.1f}%)")


if __name__ == "__main__":
    main()
