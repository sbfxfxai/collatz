#!/usr/bin/env python3
import re

# Read the original extracted text
with open('phase2_extracted.txt', 'r', encoding='utf-8') as f:
    original = f.read()

# Read the fixed LaTeX (with τ(1) and m(v)=1 fixes)
with open('phase2_fixed.tex', 'r', encoding='utf-8') as f:
    fixed = f.read()

# Extract the full content sections from original that are missing
# 1. Conjecture B and Theorem B with both cases
conjecture_section = re.search(r'3 Conjecture B and Theorem B(.*?)(?:4 Empirical|5 The Open Frontier)', original, re.DOTALL)
print(f'Conjecture section found: {conjecture_section is not None}')
if conjecture_section:
    print(f'Length: {len(conjecture_section.group(0))}')
    
# 2. Empirical Landscape
empirical_section = re.search(r'4 Empirical Landscape(.*?)(?:5 The Open Frontier|$)', original, re.DOTALL)
print(f'Empirical section found: {empirical_section is not None}')

# 3. Open Frontier
open_frontier = re.search(r'5 The Open Frontier(.*?)(?:6 Reproducibility|$)', original, re.DOTALL)
print(f'Open Frontier found: {open_frontier is not None}')

# 4. Reproducibility
repro_section = re.search(r'6 Reproducibility(.*?)$', original, re.DOTALL)
print(f'Reproducibility found: {repro_section is not None}')

print(f'\n=== Key values found ===')
print(f'710,220,447,737: {"710,220,447,737" in original}')
print(f'301,994: {"301,994" in original}')
print(f'114,208,327,603: {"114,208,327,603" in original}')
print(f'Fatou-Grace: {"Fatou" in original}')
print(f'10,439,860,590: {"10,439,860,590" in original}')
