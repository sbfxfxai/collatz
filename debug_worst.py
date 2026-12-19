import json
with open('certificates_k12.json', 'r') as f:
    data = json.load(f)

contractive = [c for c in data if c['is_contractive']]
sorted_c = sorted(contractive, key=lambda c: c['threshold_float'], reverse=True)[:5]
print('Top 5 thresholds from actual data:')
for c in sorted_c:
    print(f'w={c["w"]}, C_v={c["C_v"]}, threshold={c["threshold_float"]:.2f}')

print()
print('The corrected_math find_worst_case_threshold function finds:')
print('w=6, C_v=6734, threshold=2.00')
print()
print('This is WRONG - it should find w=4, C_v=5600, threshold=32.00')
print()
print('The bug is that find_worst_case_threshold only looks at')
print('ONE residue per vector, not ALL residues.')
