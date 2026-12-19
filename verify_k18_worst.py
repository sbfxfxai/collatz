# Verify the worst case for k=18
k = 18
w = 6

# Theoretical C for v = 0^{12}1^6
C_theoretical = 2**(k-w) * (3**w - 2**w)
print(f'Theoretical C for w={w}: {C_theoretical}')

# Check if this matches
import json
with open('certificates_k18.json', 'r') as f:
    data = json.load(f)

# Check if any class has this C_v
found = False
for c in data:
    if c['C_v'] == C_theoretical:
        print(f'Found match! r={c["r"]}, w={c["w"]}')
        found = True
        break

if not found:
    print('No exact match found - actual worst case has lower C_v')
    # Find max C_v for w=6
    max_C = 0
    for c in data:
        if c['w'] == 6:
            max_C = max(max_C, c['C_v'])
    print(f'Max C_v for w=6: {max_C}')
