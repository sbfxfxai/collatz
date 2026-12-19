import json
import time
from certificate_chain import CertificateChain, _VALID_VECTORS_CACHE

k = 18
print(f'Generating certificates for k={k}...')
print(f'Total classes: 2^{k} = {2**k:,}')

start = time.time()
chain = CertificateChain(k)
chain.generate_all_certificates()
elapsed = time.time() - start

print(f'\nCompleted in {elapsed:.1f}s ({elapsed/60:.2f} minutes)')

# Save certificates
filename = f'certificates_k{k}.json'
print(f'Saving {filename}...')
with open(filename, 'w') as f:
    json.dump([c.to_dict() for c in chain.certificates.values()], f, indent=2)

# Summary
contractive = [c for c in chain.certificates.values() if c.is_contractive]
expanding = [c for c in chain.certificates.values() if not c.is_contractive]
max_threshold = max(float(c.threshold) for c in contractive)
B = chain.find_minimum_bound()

print(f'\n=== Summary ===')
print(f'Total classes: {len(chain.certificates):,}')
print(f'Contractive: {len(contractive):,}')
print(f'Expanding: {len(expanding):,}')
print(f'Max threshold: {max_threshold:.2f}')
print(f'Bound B: {B}')
print(f'All contractive verified: {max_threshold <= B}')

# Clear cache for next k
_VALID_VECTORS_CACHE.clear()
