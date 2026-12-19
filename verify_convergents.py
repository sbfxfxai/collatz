"""
Verify Diophantine Convergents - Confirm Spike Depths

This script computes max thresholds for k=1 to k=30 and verifies
which depths correspond to convergents of log₂(3).
"""

from fractions import Fraction
import math


def compute_max_threshold(k: int) -> tuple:
    """
    Compute the maximum shrinkage threshold for depth k.
    
    Returns (max_threshold, k_with_max, w_with_max).
    """
    max_threshold = Fraction(0, 1)
    max_k = 0
    max_w = 0
    
    # Generate all valid parity vectors (no consecutive 1s)
    valid_vectors = []
    
    def generate_recursive(pos, current, prev_was_one):
        if pos == k:
            valid_vectors.append(current.copy())
            return
        
        # Option 1: 0 (even step) - always allowed
        generate_recursive(pos + 1, current + [0], False)
        
        # Option 2: 1 (odd step) - only if previous wasn't 1
        if not prev_was_one:
            generate_recursive(pos + 1, current + [1], True)
    
    generate_recursive(0, [], False)
    
    # Compute threshold for each valid vector
    for vec in valid_vectors:
        w = sum(vec)
        A = 3**w
        D = 2**k
        
        if A < D:  # Contractive
            # Compute C(v)
            C = 0
            for i, v in enumerate(vec):
                C = (3**v) * C + v * (2**i)
            
            threshold = Fraction(C, D - A)
            if threshold > max_threshold:
                max_threshold = threshold
                max_w = w
    
    return max_threshold, max_w


def continued_fraction_convergents(x: float, max_denom: int = 100) -> list:
    """Compute continued fraction convergents of x."""
    convergents = []
    
    a = int(x)
    p0, q0 = a, 1
    p1, q1 = a * 1 + 1, 1
    
    convergents.append((p0, q0))
    
    while q1 <= max_denom:
        convergents.append((p1, q1))
        
        x = 1 / (x - a)
        a = int(x)
        
        p2 = a * p1 + p0
        q2 = a * q1 + q0
        
        p0, q0 = p1, q1
        p1, q1 = p2, q2
    
    return convergents


def main():
    """Run convergent verification."""
    print("=" * 70)
    print("DIOPHANTINE CONVERGENT VERIFICATION")
    print("=" * 70)
    
    # Compute log2(3)
    log2_3 = math.log2(3)
    print(f"log₂(3) = {log2_3:.10f}")
    
    # Get convergents
    convergents = continued_fraction_convergents(log2_3, max_denom=100)
    print(f"\nContinued fraction convergents of log₂(3):")
    for p, q in convergents[:10]:
        print(f"  {p}/{q} = {p/q:.10f} (error: {abs(log2_3 - p/q):.2e})")
    
    # Compute max thresholds for k=1 to 30
    print(f"\n{'=' * 70}")
    print("MAX THRESHOLD COMPUTATION (k = 1 to 30)")
    print(f"{'=' * 70}")
    
    results = []
    
    for k in range(1, 31):
        max_thresh, w = compute_max_threshold(k)
        baseline = 1.33**k
        spike_factor = float(max_thresh) / baseline if baseline > 0 else 0
        
        results.append({
            'k': k,
            'max_threshold': float(max_thresh),
            'w': w,
            'baseline': baseline,
            'spike_factor': spike_factor
        })
        
        # Check if this k corresponds to a convergent
        is_convergent = any(q == k for p, q in convergents[:6])
        spike_marker = "SPIKE" if is_convergent and spike_factor > 3 else ""
        
        print(f"k={k:2d}: max={float(max_thresh):.2f}, w={w:2d}, "
              f"baseline={baseline:.2f}, factor={spike_factor:.2f}x {spike_marker}")
    
    # Identify actual spike depths
    print(f"\n{'=' * 70}")
    print("SPIKE ANALYSIS")
    print(f"{'=' * 70}")
    
    # Find depths with significant spikes (factor > 3)
    spike_depths = [r['k'] for r in results if r['spike_factor'] > 3]
    
    print(f"Depths with significant spikes (factor > 3): {spike_depths}")
    
    # Check against convergents
    convergent_k = [q for p, q in convergents[:10] if q <= 30]
    print(f"Convergent depths (k ≤ 30): {convergent_k}")
    
    # Verify overlap
    overlap = set(spike_depths) & set(convergent_k)
    print(f"Overlap (true spikes at convergent depths): {sorted(overlap)}")
    
    # Quantify spike magnitudes
    print(f"\n{'=' * 70}")
    print("SPIKE MAGNITUDE QUANTIFICATION")
    print(f"{'=' * 70}")
    
    for k in sorted(overlap):
        r = next(x for x in results if x['k'] == k)
        print(f"k={k} (convergent w/k = {r['w']}/{k}):")
        print(f"  Max threshold: {r['max_threshold']:.2f}")
        print(f"  Baseline (1.33^k): {r['baseline']:.2f}")
        print(f"  Spike factor: {r['spike_factor']:.2f}x")


if __name__ == "__main__":
    main()
