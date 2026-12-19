"""
Visualization and pattern analysis for Collatz sequences.

Creates plots for:
- Sequence trajectories
- Parity distributions
- Stopping time patterns
- Ascent/descent profiles
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
from typing import List, Dict, Tuple
import numpy as np

from collatz import collatz_sequence, stopping_time, parity_vector, analyze_sequence


def plot_sequence(n: int, save_path: str = None):
    """Plot the Collatz sequence trajectory for n."""
    sequence = collatz_sequence(n)
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
    
    # Main sequence plot
    ax1.plot(range(len(sequence)), sequence, 'b-', linewidth=1.5, alpha=0.8)
    ax1.scatter(range(len(sequence)), sequence, c=range(len(sequence)), 
                cmap='viridis', s=30, zorder=5)
    ax1.set_xlabel('Step', fontsize=12)
    ax1.set_ylabel('Value', fontsize=12)
    ax1.set_title(f'Collatz Sequence for n = {n}\n'
                  f'Max: {max(sequence):,}, Length: {len(sequence)}', fontsize=14)
    ax1.grid(True, alpha=0.3)
    ax1.axhline(y=1, color='r', linestyle='--', alpha=0.5, label='y=1')
    ax1.legend()
    
    # Log scale plot
    log_seq = [np.log2(x) if x > 0 else 0 for x in sequence]
    ax2.plot(range(len(log_seq)), log_seq, 'g-', linewidth=1.5, alpha=0.8)
    ax2.scatter(range(len(log_seq)), log_seq, c=range(len(log_seq)), 
                cmap='viridis', s=30, zorder=5)
    ax2.set_xlabel('Step', fontsize=12)
    ax2.set_ylabel('log₂(Value)', fontsize=12)
    ax2.set_title(f'Log₂ Scale Trajectory', fontsize=14)
    ax2.grid(True, alpha=0.3)
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches='tight')
        plt.close()
    else:
        plt.show()


def plot_parity_profile(n: int, save_path: str = None):
    """Plot the parity (odd/even) profile of a sequence."""
    sequence = collatz_sequence(n)
    parity = [x % 2 for x in sequence[:-1]]  # 1=odd, 0=even
    
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 8))
    
    # Parity heatmap
    ax1.imshow([parity], cmap='RdYlGn', aspect='auto', vmin=0, vmax=1,
               extent=[0, len(parity), 0, 1])
    ax1.set_xlabel('Step', fontsize=12)
    ax1.set_yticks([])
    ax1.set_title(f'Parity Profile (Red=Odd, Green=Even) for n = {n}', fontsize=14)
    
    # Cumulative parity counts
    odd_count = [sum(parity[:i+1]) for i in range(len(parity))]
    even_count = [i + 1 - odd_count[i] for i in range(len(parity))]
    
    ax2.plot(range(len(odd_count)), odd_count, 'r-', label='Odd steps', alpha=0.8)
    ax2.plot(range(len(even_count)), even_count, 'g-', label='Even steps', alpha=0.8)
    ax2.set_xlabel('Step', fontsize=12)
    ax2.set_ylabel('Cumulative Count', fontsize=12)
    ax2.set_title('Cumulative Odd/Even Step Counts', fontsize=14)
    ax2.legend()
    ax2.grid(True, alpha=0.3)
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches='tight')
        plt.close()
    else:
        plt.show()


def plot_ascent_descent_profile(n: int, save_path: str = None):
    """Plot the ascent/descent pattern using arrow notation."""
    sequence = collatz_sequence(n)
    
    # Generate profile
    profile = []
    for i in range(1, len(sequence)):
        if sequence[i] > sequence[i-1]:
            profile.append('↑')  # Ascent
        else:
            profile.append('↓')  # Descent
    
    # Create visualization
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(16, 8))
    
    # Arrow profile
    ax1.text(0.5, 0.5, ' '.join(profile[:100]), 
             transform=ax1.transAxes, fontsize=10, family='monospace',
             verticalalignment='center', horizontalalignment='center',
             bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
    ax1.set_axis_off()
    ax1.set_title(f'Ascent/Descent Profile for n = {n} (first 100 steps)', fontsize=14)
    
    # Value trajectory with ascent/descent markers
    colors = ['red' if sequence[i] > sequence[i-1] else 'green' 
              for i in range(1, len(sequence))]
    
    ax2.scatter(range(1, len(sequence)), sequence[1:], c=colors, s=20, alpha=0.6)
    ax2.plot(range(len(sequence)), sequence, 'b-', alpha=0.3, linewidth=1)
    ax2.set_xlabel('Step', fontsize=12)
    ax2.set_ylabel('Value', fontsize=12)
    ax2.set_title(f'Trajectory with Ascent/Descent', fontsize=14)
    ax2.grid(True, alpha=0.3)
    
    # Legend
    red_patch = plt.Line2D([0], [0], marker='o', color='w', markerfacecolor='red', 
                          markersize=10, label='Ascent (↑)')
    green_patch = plt.Line2D([0], [0], marker='o', color='w', markerfacecolor='green', 
                            markersize=10, label='Descent (↓)')
    ax2.legend(handles=[red_patch, green_patch])
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches='tight')
        plt.close()
    else:
        plt.show()


def plot_stopping_time_heatmap(max_n: int = 100, save_path: str = None):
    """Create heatmap of stopping times for range 1 to max_n."""
    stopping_times = []
    for i in range(1, max_n + 1):
        stopping_times.append(stopping_time(i))
    
    # Reshape for heatmap
    side = int(np.ceil(np.sqrt(max_n)))
    heatmap_data = [[0] * side for _ in range(side)]
    for i, st in enumerate(stopping_times):
        row = i // side
        col = i % side
        heatmap_data[row][col] = st
    
    fig, ax = plt.subplots(figsize=(12, 10))
    im = ax.imshow(heatmap_data, cmap='viridis', origin='lower')
    ax.set_xlabel('Column', fontsize=12)
    ax.set_ylabel('Row', fontsize=12)
    ax.set_title(f'Stopping Time Heatmap (1 to {max_n})', fontsize=14)
    
    cbar = plt.colorbar(im, ax=ax)
    cbar.set_label('Stopping Time', fontsize=12)
    
    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches='tight')
        plt.close()
    else:
        plt.show()


def plot_parity_distribution(max_n: int = 1000, save_path: str = None):
    """Plot distribution of parity ratios across range."""
    parity_ratios = []
    
    for n in range(1, max_n + 1):
        analysis = analyze_sequence(n)
        if analysis['parity_sum'] + analysis['even_count'] > 0:
            ratio = analysis['parity_sum'] / (analysis['parity_sum'] + analysis['even_count'])
            parity_ratios.append(ratio)
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
    
    # Histogram
    ax1.hist(parity_ratios, bins=50, edgecolor='black', alpha=0.7)
    ax1.set_xlabel('Parity Ratio (odd/total)', fontsize=12)
    ax1.set_ylabel('Frequency', fontsize=12)
    ax1.set_title(f'Parity Ratio Distribution (1 to {max_n})', fontsize=14)
    ax1.axvline(x=np.mean(parity_ratios), color='r', linestyle='--', 
                label=f'Mean: {np.mean(parity_ratios):.3f}')
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    
    # Cumulative distribution
    sorted_ratios = sorted(parity_ratios)
    ax2.plot(sorted_ratios, np.linspace(0, 1, len(sorted_ratios)))
    ax2.set_xlabel('Parity Ratio', fontsize=12)
    ax2.set_ylabel('Cumulative Frequency', fontsize=12)
    ax2.set_title('Cumulative Parity Ratio Distribution', fontsize=14)
    ax2.grid(True, alpha=0.3)
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches='tight')
        plt.close()
    else:
        plt.show()


def plot_stopping_time_distribution(max_n: int = 1000, save_path: str = None):
    """Plot distribution of stopping times."""
    stopping_times = []
    for n in range(1, max_n + 1):
        stopping_times.append(stopping_time(n))
    
    # Count frequencies
    freq = {}
    for st in stopping_times:
        freq[st] = freq.get(st, 0) + 1
    
    sorted_st = sorted(freq.keys())
    counts = [freq[st] for st in sorted_st]
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
    
    # Bar plot
    ax1.bar(sorted_st, counts, alpha=0.7, edgecolor='black')
    ax1.set_xlabel('Stopping Time', fontsize=12)
    ax1.set_ylabel('Count', fontsize=12)
    ax1.set_title(f'Stopping Time Distribution (1 to {max_n})', fontsize=14)
    ax1.axvline(x=np.mean(stopping_times), color='r', linestyle='--',
                label=f'Mean: {np.mean(stopping_times):.2f}')
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    
    # Log scale
    ax2.semilogy(sorted_st, counts, 'o-', alpha=0.7)
    ax2.set_xlabel('Stopping Time', fontsize=12)
    ax2.set_ylabel('Count (log scale)', fontsize=12)
    ax2.set_title('Log Scale Stopping Time Distribution', fontsize=14)
    ax2.grid(True, alpha=0.3)
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches='tight')
        plt.close()
    else:
        plt.show()


def plot_high_expansion_sequences(candidates: List[Dict], top_n: int = 10, 
                                  save_path: str = None):
    """Plot sequences with highest expansion ratios."""
    fig, axes = plt.subplots(min(top_n, 4), 2, figsize=(14, 4 * min(top_n, 4)))
    
    if top_n <= 2:
        axes = [axes] if isinstance(axes, plt.Axes) else axes
    
    for idx, candidate in enumerate(candidates[:top_n]):
        row = idx // 2
        col = idx % 2
        ax = axes[row] if top_n <= 2 else axes[row, col]
        
        n = candidate['n']
        sequence = collatz_sequence(n)
        
        ax.plot(range(len(sequence)), sequence, 'b-', linewidth=1.2, alpha=0.8)
        ax.scatter(range(len(sequence)), sequence, c=range(len(sequence)), 
                   cmap='viridis', s=25, zorder=5)
        ax.set_yscale('log')
        ax.set_xlabel('Step', fontsize=10)
        ax.set_ylabel('Value (log scale)', fontsize=10)
        ax.set_title(f'n = {n}, ST = {candidate["stopping_time"]}, '
                    f'Peak = {candidate["max_value"]:,} (ratio: {candidate["max_ratio"]:.1f}×)', 
                    fontsize=11)
        ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches='tight')
        plt.close()
    else:
        plt.show()


def main():
    """Generate visualizations."""
    print("Generating Collatz visualizations...")
    
    # Single sequences
    print("  - Sequence for n=27")
    plot_sequence(27, 'viz/sequence_27.png')
    
    print("  - Ascent/descent profile for n=27")
    plot_ascent_descent_profile(27, 'viz/ascent_descent_27.png')
    
    print("  - Parity profile for n=27")
    plot_parity_profile(27, 'viz/parity_27.png')
    
    # Distributions
    print("  - Stopping time distribution")
    plot_stopping_time_distribution(500, 'viz/stopping_dist.png')
    
    print("  - Parity distribution")
    plot_parity_distribution(500, 'viz/parity_dist.png')
    
    # Run analysis to get candidates
    from search import find_counterexamples
    print("  - Finding high-expansion candidates...")
    candidates = find_counterexamples(max_n=10000, min_stopping_time=30)
    
    if candidates:
        print("  - High expansion sequences")
        plot_high_expansion_sequences(candidates, top_n=4, save_path='viz/high_expansion.png')
    
    print("\nVisualizations saved to 'viz/' directory")


if __name__ == "__main__":
    import os
    os.makedirs('viz', exist_ok=True)
    main()
