#!/usr/bin/env python3
import PyPDF2
import re

with open('phase2.pdf', 'rb') as f:
    reader = PyPDF2.PdfReader(f)
    full_text = ''
    for page in reader.pages:
        full_text += page.extract_text() + '\n'

# Check for key phrases
checks = [
    ('IMPORTANT conditional', 'IMPORTANT' in full_text and 'CONDITIONAL' in full_text.upper()),
    ('H(v) <= M(|v|)', 'H(v) <= M' in full_text or 'H(v)≤M' in full_text),
    ('Conjecture B', 'Conjecture B' in full_text),
    ('Conjecture A', 'Conjecture A' in full_text),
    ('Eliahou', 'Eliahou' in full_text),
    ('17,087,914', '17,087,914' in full_text),
    ('accelerated length', 'accelerated length' in full_text.lower())
]

for name, found in checks:
    status = "YES" if found else "NO"
    print(f'{name}: {status}')

print(f'\nTotal chars: {len(full_text)}')

# Extract abstract
match = re.search(r'Abstract(.*?)(Introduction|1 Introduction)', full_text, re.DOTALL)
if match:
    abstract = match.group(0)[:1500]
    print(f'\nFirst 1500 chars of abstract:')
    print(abstract)
else:
    print('Abstract not found')
