import json
import math

with open('certificates_k12.json', 'r') as f:
    data = json.load(f)

contractive = [c for c in data if c['is_contractive']]
print('Top 10 worst thresholds at k=12:')
sorted_contractive = sorted(contractive, key=lambda c: c['threshold_float'], reverse=True)[:10]
for c in sorted_contractive:
    print(f'r={c["r"]:4d}, w={c["w"]}, C_v={c["C_v"]}, A={c["A"]}, D={c["D"]}, threshold={c["threshold_float"]:.2f}')

# Now let's compute what the theoretical worst should be
k = 12
print(f'\nAnalyzing w values for k={k}:')
print('w   3^w   2^k-3^w   C_max (for 0^{k-w}1^w)   Threshold')
print('-'*70)
for w in range(1, 8):
    if 3**w >= 2**k:
        continue
    C = 2**(k-w) * (3**w - 2**w)
    D = 2**k - 3**w
    threshold = C // D
    print(f'{w:2d}  {3**w:4d}   {D:6d}    {C:12d}                  {threshold:5d}')

# Now let's check what the actual worst C_v values are for each w
print('\nActual max C_v for each w:')
actual_max = {}
for c in contractive:
    w = c['w']
    if w not in actual_max or c['C_v'] > actual_max[w]['C_v']:
        actual_max[w] = c

for w in sorted(actual_max.keys()):
    c = actual_max[w]
    print(f'w={w:2d}: max_C_v={c["C_v"]}, r={c["r"]}, threshold={c["threshold_float"]:.2f}')
