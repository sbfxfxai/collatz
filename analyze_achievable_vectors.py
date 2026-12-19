"""
Analyze which parity vectors are achievable by residues mod 2^k.
"""
import math

def get_parity_from_residue(r, k):
    """Get parity vector for residue r at depth k."""
    vec = []
    curr = r
    for _ in range(k):
        if curr % 2 == 1:
            vec.append(1)
            curr = 3 * curr + 1
        else:
            vec.append(0)
            curr = curr // 2
    return vec

def compute_path_constant(vec):
    """Compute C(v) using recurrence."""
    C = 0
    for i, v in enumerate(vec):
        C = (3**v) * C + v * (2**i)
    return C

def count_achievable_vectors(k):
    """Count unique parity vectors achievable by residues mod 2^k."""
    vectors = {}
    for r in range(2**k):
        vec = tuple(get_parity_from_residue(r, k))
        if vec not in vectors:
            vectors[vec] = []
        vectors[vec].append(r)
    return vectors

def analyze_w_distribution(k):
    """Analyze w distribution for achievable vectors."""
    vectors = count_achievable_vectors(k)
    
    w_counts = {}
    w_max_C = {}
    
    for vec, residues in vectors.items():
        w = sum(vec)
        C = compute_path_constant(list(vec))
        
        w_counts[w] = w_counts.get(w, 0) + 1
        
        if w not in w_max_C or C > w_max_C[w][0]:
            w_max_C[w] = (C, residues[:3])  # Store top 3 residues
    
    return w_counts, w_max_C

# Analyze for k=12
k = 12
vectors = count_achievable_vectors(k)
w_counts, w_max_C = analyze_w_distribution(k)

print(f'k={k}: Total achievable parity vectors: {len(vectors)}')
print(f'Total possible: 2^{k} = {2**k}')
print()

# Show w distribution
print('w distribution for achievable vectors:')
print('w   Count   Max C_v')
print('-'*30)
for w in sorted(w_counts.keys()):
    count = w_counts[w]
    C, residues = w_max_C[w]
    print(f'{w:2d}  {count:5d}  {C:8d}  (e.g., r={residues[0]})')

print()

# Show theoretical vs actual for highest w
w_theoretical_max = int(k * (math.log(2) / math.log(3)))
print(f'Theoretical max w for contractive: floor(k*log_3(2)) = {w_theoretical_max}')

for w in range(w_theoretical_max, min(w_theoretical_max + 3, k)):
    if w in w_counts:
        C, _ = w_max_C[w]
        print(f'w={w}: achievable, max_C_v={C}')
    else:
        print(f'w={w}: NOT achievable')
