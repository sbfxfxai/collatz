"""Analyze threshold distribution for a given k value."""

import json
import math
from collections import Counter

def analyze_thresholds(k):
    filename = f'certificates_k{k}.json'
    with open(filename) as f:
        certs = json.load(f)
    
    contractive = [c for c in certs if c.get('is_contractive', False)]
    expanding = [c for c in certs if not c.get('is_contractive', False)]
    
    thresholds = [c['threshold_float'] for c in contractive]
    max_t = max(thresholds)
    min_t = min(thresholds)
    avg_t = sum(thresholds) / len(thresholds)
    
    # Binning for histogram
    bins = {}
    for t in thresholds:
        bin_key = int(t)
        bins[bin_key] = bins.get(bin_key, 0) + 1
    
    print(f'\n=== k={k} Threshold Analysis ===')
    print(f'Total: {len(certs):,}')
    print(f'Contractive: {len(contractive):,}')
    print(f'Expanding: {len(expanding):,}')
    print(f'\nThreshold Statistics:')
    print(f'  Max: {max_t:.2f}')
    print(f'  Min: {min_t:.2f}')
    print(f'  Mean: {avg_t:.2f}')
    print(f'  Median: {sorted(thresholds)[len(thresholds)//2]:.2f}')
    
    # Diophantine spike detection
    # Look for unusually high thresholds in small bins
    high_thresholds = [t for t in thresholds if t > avg_t * 2]
    print(f'\nHigh thresholds (>2× mean): {len(high_thresholds)}')
    
    # Show top 10 worst cases
    top10 = sorted(contractive, key=lambda c: c['threshold_float'], reverse=True)[:10]
    print('\nTop 10 worst-case classes:')
    for c in top10:
        print(f'  r={c["r"]}: threshold={c["threshold_float"]:.2f}, A={c["A"]}, D={c["D"]}')
    
    # Verify bound
    B = int(max_t) + 1
    print(f'\nMinimum bound B = {B}')
    print(f'All within bound: {all(t <= B for t in thresholds)}')
    
    return {
        'k': k,
        'total': len(certs),
        'contractive': len(contractive),
        'max_threshold': max_t,
        'bound': B
    }

# Analyze all available k values
for k in [12, 15, 18]:
    analyze_thresholds(k)
