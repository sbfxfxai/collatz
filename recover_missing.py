#!/usr/bin/env python3
import re

# Read the original extracted text
with open('phase2_extracted.txt', 'r', encoding='utf-8') as f:
    original = f.read()

# Check what's in the original
checks = [
    ('max M(d) = 710,220,447,737', '710,220,447,737' in original),
    ('convergent screening', 'convergent' in original.lower()),
    ('Fatou-Grace', 'Fatou' in original),
    ('semiconvergent', 'semiconvergent' in original.lower()),
    ('114,208,327,604', '114,208,327,604' in original),
    ('Remark 6', 'Remark 6' in original),
    ('Section 5', '5 The Open Frontier' in original),
    ('Anti-correlation', 'anti-correlation' in original.lower()),
    ('10,439,860,590', '10,439,860,590' in original),
]

for name, found in checks:
    status = "FOUND" if found else "MISSING"
    print(f'{name}: {status}')

# Find Section 5
section5_match = re.search(r'5 The Open Frontier(.*?)(?:\\section|\\appendix|$)', original, re.DOTALL)
if section5_match:
    print(f'\nSection 5 length: {len(section5_match.group(0))}')

# Find the M(d) derivation
print(f'\nLooking for M(d) derivation...')
# The derivation involves Fatou-Grace theorem, semiconvergents, etc.
