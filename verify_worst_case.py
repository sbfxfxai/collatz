import json
import math

def worst_case_threshold(k):
    """Compute theoretical worst-case threshold."""
    w_max = int(k * math.log(2, 3))
    max_threshold = 0
    best_w = 0
    
    for w in range(1, w_max + 1):
        if 3**w >= 2**k:
            continue
        C = 2**(k-w) * (3**w - 2**w)
        D = 2**k - 3**w
        threshold = C // D
        if threshold > max_threshold:
            max_threshold = threshold
            best_w = w
    
    return max_threshold, best_w

print('Theoretical worst-case thresholds for v = 0^{k-w}1^w')
print('='*60)
print('k   w_best  N0_max  2^(floor(k/3)+1)  Match')
print('-'*60)

for k in [10, 12, 15, 18, 20, 25]:
    n0_max, w_best = worst_case_threshold(k)
    predicted = 2**(k//3 + 1)
    match = 'Yes' if n0_max == predicted else 'No'
    print(f'{k:2d}  {w_best:5d}  {n0_max:7d}  {predicted:16d}  {match}')

print('='*60)

print('\nNow checking actual k=12 worst case...')
with open('certificates_k12.json', 'r') as f:
    data = json.load(f)

contractive = [c for c in data if c['is_contractive']]
max_threshold = max(c['threshold_float'] for c in contractive)
print(f'Max threshold: {max_threshold}')

worst = max(contractive, key=lambda c: c['threshold_float'])
print(f'Worst: r={worst["r"]}, k={worst["k"]}, w={worst["w"]}, C_v={worst["C_v"]}')
print(f'A={worst["A"]}, D={worst["D"]}')

k = 12
w = worst["w"]
C_expected = 2**(k-w) * (3**w - 2**w)
print(f'Expected C: {C_expected}, Match: {C_expected == worst["C_v"]}')

print('\nChecking if w matches floor(k*log_3(2)):')
print(f'k*log_3(2) = {k * math.log(2, 3):.6f}')
print(f'floor = {int(k * math.log(2, 3))}, actual w = {w}')
