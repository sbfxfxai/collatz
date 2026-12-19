import json

# Load k=18 results
with open('certificates_k18.json', 'r') as f:
    data = json.load(f)

contractive = [c for c in data if c['is_contractive']]
print(f'k=18: {len(data)} total, {len(contractive)} contractive')

# Find max threshold
max_threshold = max(c['threshold_float'] for c in contractive)
print(f'Max threshold: {max_threshold}')

# Find worst case
worst = max(contractive, key=lambda c: c['threshold_float'])
print(f'Worst: w={worst["w"]}, C_v={worst["C_v"]}')

# Check top 5
print('\nTop 5 worst:')
sorted_c = sorted(contractive, key=lambda c: c['threshold_float'], reverse=True)[:5]
for c in sorted_c:
    print(f'w={c["w"]}, C_v={c["C_v"]}, threshold={c["threshold_float"]:.2f}')
