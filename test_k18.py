import time
from certificate_chain import CertificateChain

for k in [12, 15, 18]:
    print(f'\n=== k={k} ===')
    start = time.time()
    chain = CertificateChain(k)
    chain.generate_all_certificates()
    elapsed = time.time() - start
    
    contractive = [c for c in chain.certificates.values() if c.is_contractive]
    if contractive:
        max_threshold = max(float(c.threshold) for c in contractive)
        B = chain.find_minimum_bound()
        print(f'Contractive: {len(contractive)}')
        print(f'Max threshold: {max_threshold:.2f}')
        print(f'Bound B: {B}')
        print(f'Time: {elapsed:.1f}s')
    else:
        print('No contractive classes found')
