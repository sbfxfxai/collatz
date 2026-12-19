"""
Collatz Conjecture (3n+1 problem) Analysis Library

This module implements efficient Collatz sequence computation and analysis
tools based on Terras's work on stopping time and parity distributions.
"""

import sys
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass
from functools import lru_cache


def collatz_step(n: int) -> int:
    """Standard Collatz step: 3n+1 for odd, n/2 for even."""
    if n % 2 == 0:
        return n // 2
    return 3 * n + 1


def collatz_accelerated(n: int) -> int:
    """
    Terras's accelerated Collatz function.
    For odd n: (3n+1)/2 (combines 3n+1 then immediate n/2 since 3n+1 is even)
    For even n: n/2
    """
    if n % 2 == 0:
        return n // 2
    return (3 * n + 1) // 2


def collatz_sequence(n: int, max_steps: int = 10000) -> List[int]:
    """Generate Collatz sequence starting from n."""
    if n <= 0:
        raise ValueError("Starting value must be positive")
    
    sequence = [n]
    current = n
    
    for _ in range(max_steps):
        if current == 1:
            break
        current = collatz_step(current)
        sequence.append(current)
    
    return sequence


def stopping_time(n: int) -> int:
    """
    Compute Terras's stopping time χ(n): minimum steps for accelerated
    Collatz to produce value < n.
    """
    if n <= 0:
        raise ValueError("Starting value must be positive")
    
    steps = 0
    current = n
    
    while True:
        current = collatz_accelerated(current)
        steps += 1
        if current < n:
            return steps
        if steps > 10000:  # Safety limit
            return -1  # Indeterminate


def parity_vector(n: int) -> List[int]:
    """
    Compute the parity vector (binary sequence of odd/even steps)
    for the Collatz sequence starting from n.
    1 = odd step, 0 = even step
    """
    sequence = collatz_sequence(n)
    return [bit % 2 for bit in sequence[:-1]]  # Exclude final 1


def analyze_sequence(n: int) -> Dict:
    """Comprehensive analysis of Collatz sequence for n."""
    sequence = collatz_sequence(n)
    parity = parity_vector(n)
    stop_time = stopping_time(n)
    
    return {
        'start': n,
        'length': len(sequence),
        'max': max(sequence) if sequence else 0,
        'peak_position': sequence.index(max(sequence)) if sequence else 0,
        'stopping_time': stop_time,
        'parity_sum': sum(parity),  # Count of odd steps
        'even_count': len(parity) - sum(parity),
        'final_value': sequence[-1] if sequence else 0,
        'sequence': sequence,
        'parity_vector': parity
    }


# Memoization for repeated analysis
@lru_cache(maxsize=10000)
def memoized_stopping_time(n: int) -> int:
    """Cached stopping time computation."""
    return stopping_time(n)


def range_analysis(start: int, end: int) -> Dict:
    """
    Analyze a range of starting values.
    Returns statistics about stopping times, sequence lengths, etc.
    """
    results = {
        'range': (start, end),
        'count': end - start + 1,
        'stopping_times': [],
        'sequence_lengths': [],
        'max_values': [],
        'parity_ratios': []
    }
    
    for n in range(start, end + 1):
        analysis = analyze_sequence(n)
        results['stopping_times'].append(analysis['stopping_time'])
        results['sequence_lengths'].append(analysis['length'])
        results['max_values'].append(analysis['max'])
        
        # Parity ratio: odd steps / total steps
        total = len(analysis['parity_vector'])
        if total > 0:
            ratio = analysis['parity_sum'] / total
        else:
            ratio = 0
        results['parity_ratios'].append(ratio)
    
    # Compute summary statistics
    results['stopping_time_mean'] = sum(results['stopping_times']) / len(results['stopping_times'])
    results['stopping_time_max'] = max(results['stopping_times'])
    results['sequence_length_mean'] = sum(results['sequence_lengths']) / len(results['sequence_lengths'])
    results['parity_ratio_mean'] = sum(results['parity_ratios']) / len(results['parity_ratios'])
    
    return results


def find_high_stopping_time(start: int, end: int, min_stopping_time: int = 20) -> List[int]:
    """Find numbers with unusually high stopping times in range."""
    high_stopping = []
    
    for n in range(start, end + 1):
        st = stopping_time(n)
        if st >= min_stopping_time:
            high_stopping.append((n, st))
    
    return sorted(high_stopping, key=lambda x: x[1], reverse=True)


def main():
    """Demo: Run basic analysis on sample numbers."""
    print("Collatz Conjecture Analysis Demo")
    print("=" * 50)
    
    test_values = [7, 27, 97, 703, 3139]
    
    for n in test_values:
        print(f"\n--- Analysis for n = {n} ---")
        analysis = analyze_sequence(n)
        print(f"Sequence length: {analysis['length']}")
        print(f"Maximum value: {analysis['max']}")
        print(f"Peak position: {analysis['peak_position']}")
        print(f"Stopping time: {analysis['stopping_time']}")
        print(f"Odd steps: {analysis['parity_sum']}")
        print(f"Even steps: {analysis['even_count']}")
        print(f"Final value: {analysis['final_value']}")
        print(f"Parity ratio (odd/total): {analysis['parity_sum'] / len(analysis['parity_vector']):.3f}")
    
    # Range analysis
    print("\n" + "=" * 50)
    print("Range analysis: 1-100")
    print("=" * 50)
    results = range_analysis(1, 100)
    print(f"Average stopping time: {results['stopping_time_mean']:.2f}")
    print(f"Max stopping time: {results['stopping_time_max']}")
    print(f"Average sequence length: {results['sequence_length_mean']:.2f}")
    print(f"Average parity ratio: {results['parity_ratio_mean']:.3f}")


if __name__ == "__main__":
    main()
