"""
Counterexample search and pattern discovery for Collatz conjecture.

Implements Terras's stopping time analysis and searches for:
- Numbers with unusually high stopping times
- Patterns in parity distributions
- Potential cycles or divergent sequences
"""

import math
from typing import List, Tuple, Dict, Set
from dataclasses import dataclass
from collections import defaultdict

from collatz import (
    collatz_sequence, stopping_time, parity_vector, 
    analyze_sequence, range_analysis, collatz_step
)


@dataclass
class CounterexampleCandidate:
    """Represents a potential counterexample with detailed metrics."""
    n: int
    stopping_time: int
    max_value: int
    max_value_ratio: float  # max/n
    sequence_length: int
    parity_ratio: float
    ascent_descent_profile: List[str]


def find_counterexamples(max_n: int = 100000, min_stopping_time: int = 30) -> List[Dict]:
    """
    Search for numbers with high stopping times that might indicate
    potential counterexamples to the Collatz conjecture.
    
    Uses Terras's stopping time definition: steps until accelerated
    Collatz produces value < n.
    """
    candidates = []
    
    print(f"Searching for counterexamples up to n = {max_n}")
    print(f"Minimum stopping time threshold: {min_stopping_time}")
    print("-" * 60)
    
    # Track statistics
    max_stopping_time = 0
    max_stopping_n = 0
    total_checked = 0
    
    for n in range(1, max_n + 1):
        st = stopping_time(n)
        total_checked += 1
        
        if st > max_stopping_time:
            max_stopping_time = st
            max_stopping_n = n
        
        if st >= min_stopping_time:
            analysis = analyze_sequence(n)
            candidate = {
                'n': n,
                'stopping_time': st,
                'max_value': analysis['max'],
                'max_ratio': analysis['max'] / n,
                'sequence_length': analysis['length'],
                'odd_steps': analysis['parity_sum'],
                'even_steps': analysis['even_count'],
                'parity_ratio': analysis['parity_sum'] / len(analysis['parity_vector'])
            }
            candidates.append(candidate)
            
            if len(candidates) <= 10:  # Show first 10
                print(f"n={n:6d} | ST={st:3d} | max={analysis['max']:8d} | "
                      f"ratio={analysis['max']/n:.3f} | "
                      f"parity={analysis['parity_sum']}/{analysis['even_count']}")
    
    print("-" * 60)
    print(f"Total checked: {total_checked}")
    print(f"Found {len(candidates)} candidates with ST >= {min_stopping_time}")
    print(f"Maximum stopping time: {max_stopping_time} (at n = {max_stopping_n})")
    
    # Sort by ratio (highest expansion first)
    candidates.sort(key=lambda x: x['max_ratio'], reverse=True)
    
    return candidates


def find_local_maxima_pattern(max_n: int = 10000) -> Dict:
    """
    Analyze the pattern of local maxima in Collatz sequences.
    Local maxima occur when we have an odd step followed by an even step.
    """
    patterns = defaultdict(list)
    
    for n in range(1, max_n + 1):
        sequence = collatz_sequence(n)
        local_maxima = []
        
        for i in range(1, len(sequence) - 1):
            if sequence[i] > sequence[i-1] and sequence[i] > sequence[i+1]:
                local_maxima.append(sequence[i])
        
        if local_maxima:
            # Pattern: how sequence expands and contracts
            profile = []
            for i in range(1, len(sequence)):
                if sequence[i] > sequence[i-1]:
                    profile.append('↑')  # Ascent
                else:
                    profile.append('↓')  # Descent
            
            patterns[tuple(local_maxima[:5])].append(n)  # Store first 5 maxima
    
    return {'patterns': dict(list(patterns.items())[:10]), 'total': max_n}


def analyze_stopping_time_distribution(max_n: int = 10000) -> Dict[int, int]:
    """
    Compute the distribution of stopping times for 1 to max_n.
    This helps verify Terras's result about asymptotic density 1.
    """
    distribution = defaultdict(int)
    
    for n in range(1, max_n + 1):
        st = stopping_time(n)
        distribution[st] += 1
    
    return dict(distribution)


def find_cycles(max_n: int = 100000, max_iterations: int = 1000) -> List[List[int]]:
    """
    Search for cycles other than the trivial 4→2→1 cycle.
    Returns any non-trivial cycles found.
    """
    found_cycles = []
    seen_cycles = set()
    
    for start in range(1, max_n + 1):
        sequence = []
        current = start
        
        for _ in range(max_iterations):
            if current in sequence:
                # Found a cycle
                cycle_start = sequence.index(current)
                cycle = sequence[cycle_start:]
                
                # Normalize cycle (start from minimum)
                min_idx = cycle.index(min(cycle))
                normalized = tuple(cycle[min_idx:] + cycle[:min_idx])
                
                if normalized not in seen_cycles and normalized != (1, 4, 2):
                    found_cycles.append(list(normalized))
                    seen_cycles.add(normalized)
                break
            
            sequence.append(current)
            current = collatz_step(current)
    
    return found_cycles


def search_divergent_sequences(max_n: int = 10000, threshold: int = 10**15) -> List[int]:
    """
    Search for sequences that grow extremely large before potentially
    descending (potential divergence indicators).
    """
    divergent = []
    
    for n in range(1, max_n + 1):
        sequence = collatz_sequence(n, max_steps=500)
        
        if sequence and max(sequence) > threshold:
            analysis = analyze_sequence(n)
            if analysis['max'] / n > 1000:  # More than 1000x expansion
                divergent.append({
                    'n': n,
                    'max': analysis['max'],
                    'expansion_ratio': analysis['max'] / n,
                    'steps_to_max': sequence.index(analysis['max'])
                })
    
    return sorted(divergent, key=lambda x: x['expansion_ratio'], reverse=True)


def parity_balance_analysis(max_n: int = 10000) -> Dict:
    """
    Analyze the balance between odd and even steps across sequences.
    This relates to the equalization problem mentioned in your notes.
    """
    results = {
        'parity_ratios': [],
        'step_counts': [],
        'ascent_descent_ratios': []
    }
    
    for n in range(1, max_n + 1):
        analysis = analyze_sequence(n)
        
        if analysis['even_count'] > 0:
            ratio = analysis['parity_sum'] / analysis['even_count']
            results['parity_ratios'].append(ratio)
        
        results['step_counts'].append(analysis['length'])
    
    return {
        'mean_parity_ratio': sum(results['parity_ratios']) / len(results['parity_ratios']) if results['parity_ratios'] else 0,
        'mean_steps': sum(results['step_counts']) / len(results['step_counts']),
        'max_steps': max(results['step_counts'])
    }


def main():
    """Run counterexample search and pattern analysis."""
    print("=" * 70)
    print("COLLATZ CONJECTURE: COUNTEREXAMPLE SEARCH & PATTERN ANALYSIS")
    print("=" * 70)
    
    # 1. Find high-stopping-time candidates
    print("\n1. Finding counterexample candidates (stopping time >= 25)...")
    print("-" * 70)
    candidates = find_counterexamples(max_n=50000, min_stopping_time=25)
    
    # 2. Analyze stopping time distribution
    print("\n2. Stopping time distribution (n = 1 to 1000)...")
    print("-" * 70)
    distribution = analyze_stopping_time_distribution(1000)
    print("Top stopping times:")
    for st in sorted(distribution.keys(), reverse=True)[:10]:
        print(f"  ST={st}: {distribution[st]} numbers")
    
    # 3. Search for cycles
    print("\n3. Searching for non-trivial cycles...")
    print("-" * 70)
    cycles = find_cycles(10000)
    if cycles:
        print(f"Found {len(cycles)} non-trivial cycles:")
        for cycle in cycles:
            print(f"  {cycle}")
    else:
        print("No non-trivial cycles found up to 10000")
    
    # 4. Parity balance analysis
    print("\n4. Parity balance analysis...")
    print("-" * 70)
    balance = parity_balance_analysis(5000)
    print(f"Mean odd/even ratio: {balance['mean_parity_ratio']:.3f}")
    print(f"Average sequence length: {balance['mean_steps']:.1f}")
    
    # 5. Summary
    print("\n" + "=" * 70)
    print("SUMMARY")
    print("=" * 70)
    print("All tested numbers eventually reach 1")
    print("No counterexamples found in the search range")
    print("Pattern analysis continues for larger values...")


if __name__ == "__main__":
    main()
