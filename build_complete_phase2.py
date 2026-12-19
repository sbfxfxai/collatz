#!/usr/bin/env python3
import re

# Read the original extracted text (has all computational details)
with open('phase2_extracted.txt', 'r', encoding='utf-8') as f:
    original = f.read()

# Read the fixed LaTeX (with τ(1) and m(v)=1 fixes)
with open('phase2_fixed.tex', 'r', encoding='utf-8') as f:
    fixed = f.read()

# Extract sections from original that need to be restored to fixed version
# Case 1 and Case 2 from Conjecture B section
case1_2_match = re.search(r'Case 1:.*?Case 2:.*?Proof\.', original, re.DOTALL)
print(f'Case 1 and Case 2 found: {case1_2_match is not None}')

# The full Conjecture B and Theorem B section (sections 3 and 4)
conjecture_theorem = re.search(r'3 Conjecture B and Theorem B(.*?)(?=4 Empirical)', original, re.DOTALL)
print(f'Theorem B section found: {conjecture_theorem is not None}')
if conjecture_theorem:
    print(f'Length: {len(conjecture_theorem.group(1))}')

# Extract Remark 6 which has the conditional extension
remark6_match = re.search(r'Remark 6(.*?)Remark 7', original, re.DOTALL)
print(f'Remark 6 found: {remark6_match is not None}')

# Extract Proposition 1
prop1_match = re.search(r'Proposition 1(.*?)Proof sketch', original, re.DOTALL)
print(f'Proposition 1 found: {prop1_match is not None}')

# Check for anti-correlation section
anti_correlation = 'anti-correlation' in original.lower()
print(f'Anti-correlation: {anti_correlation}')

# Check for exhaustive prefix verification
exhaustive_verify = '22,475,498' in original
print(f'Exhaustive verify (22,475,498): {exhaustive_verify}')

# Check for SHA-256 hashes
sha_hashes = 'e567bcd6e88e05c9' in original
print(f'SHA-256 hashes: {sha_hashes}')
