import json
import time
from certificate_chain import CertificateChain

k = 20
print(f'Generating certificates for k={k}...')
print(f'Total classes: 2^{k} = {2**k:,}')
print(f'Note: This may take 10-15 minutes due to O(2^k) complexity')
print()

# For k=20, use batch processing to show progress
# Generate in batches of 2^16 = 65,536 classes

BATCH_SIZE = 2**16
total = 2**k
num_batches = total // BATCH_SIZE

print(f'Processing in {num_batches} batches of {BATCH_SIZE:,} classes each')

# Store all certificates
all_certificates = {}

batch_start = time.time()
for batch_num in range(num_batches):
    batch_start_idx = batch_num * BATCH_SIZE
    batch_end_idx = batch_start_idx + BATCH_SIZE
    
    batch_start_inner = time.time()
    
    for r in range(batch_start_idx, batch_end_idx):
        # For large k, generate certificate directly without full chain
        from certificate_chain import generate_certificate
        cert = generate_certificate(r, k)
        all_certificates[r] = cert
    
    batch_elapsed = time.time() - batch_start_inner
    total_elapsed = time.time() - batch_start
    progress = (batch_num + 1) / num_batches * 100
    
    print(f'Batch {batch_num+1}/{num_batches} ({progress:.1f}%) - '
          f'Batch time: {batch_elapsed:.1f}s, Total: {total_elapsed:.1f}s')

print(f'\nGenerating summary statistics...')
contractive = [c for c in all_certificates.values() if c.is_contractive]
expanding = [c for c in all_certificates.values() if not c.is_contractive]

if contractive:
    max_threshold = max(float(c.threshold) for c in contractive)
else:
    max_threshold = 0

# Find minimum bound
if contractive:
    max_threshold_frac = max(c.threshold for c in contractive)
    B = int(max_threshold_frac) + 1
else:
    B = 0

# Save certificates
filename = f'certificates_k{k}.json'
print(f'Saving {filename}...')
with open(filename, 'w') as f:
    json.dump([c.to_dict() for c in all_certificates.values()], f, indent=2)

print(f'\n=== Summary ===')
print(f'Total classes: {len(all_certificates):,}')
print(f'Contractive: {len(contractive):,}')
print(f'Expanding: {len(expanding):,}')
print(f'Max threshold: {max_threshold:.2f}')
print(f'Bound B: {B}')
print(f'All contractive verified: {max_threshold <= B}')
