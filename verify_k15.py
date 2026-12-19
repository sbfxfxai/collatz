import json

k = 15
with open(f'certificates_k{k}.json') as f:
    certs = json.load(f)

contractive = [c for c in certs if c.get('is_contractive', False)]
max_threshold = max(c['threshold_float'] for c in contractive)

print(f'k={k} Verification')
print(f'=================')
print(f'Total classes: {len(certs)}')
print(f'Contractive: {len(contractive)}')
print(f'Max threshold: {max_threshold:.2f}')
print(f'Threshold bound: 65')
print(f'All within bound: {all(c["threshold_float"] <= 65 for c in contractive)}')
