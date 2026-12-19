#!/usr/bin/env python3
import PyPDF2

with open('phase2.pdf', 'rb') as f:
    reader = PyPDF2.PdfReader(f)
    full_text = ''
    for page in reader.pages:
        full_text += page.extract_text() + '\n'

# Check for key computational claims
checks = [
    ('710,220,447,737', '710,220,447,737' in full_text),
    ('301,994', '301,994' in full_text),
    ('114,208,327,603', '114,208,327,603' in full_text),
    ('Fatou-Grace', 'Fatou' in full_text),
    ('semiconvergent', 'semiconvergent' in full_text.lower()),
    ('9,965,802', '9,965,802' in full_text),
    ('10,439,860,590', '10,439,860,590' in full_text),
    ('22,475,498', '22,475,498' in full_text),
    ('anti-correlation', 'anti-correlation' in full_text.lower()),
    ('SHA-256', 'SHA-256' in full_text),
    ('e567bcd6e88e05c9', 'e567bcd6e88e05c9' in full_text),
]

print('=== Phase 2 Verification ===')
for name, found in checks:
    status = "FOUND" if found else "MISSING"
    print(f'{name}: {status}')

# Check for the two-case proof
case1_found = 'Case 1' in full_text and '10^12' in full_text
case2_found = 'Case 2' in full_text and '17,087,914' in full_text
print(f'\nCase 1 proof (m(v) ≤ 10^12): {case1_found}')
print(f'Case 2 proof (|v| ≤ 17,087,914): {case2_found}')

# Check for τ(1) fix
tau1_found = 'τ(1) = 2' in full_text or 'tau(1) = 2' in full_text.lower()
print(f'\nτ(1) = 2 fix: {tau1_found}')

# Check for m(v) = 1 fix
mv1_found = 'H(10)' in full_text or 'H("10")' in full_text
print(f'm(v) = 1 fix (H("10") = 1): {mv1_found}')

# Check for Conjecture B vs A clarification
clarification = 'Conjecture B alone' in full_text and 'not' in full_text.lower()
print(f'\nConjecture B vs A clarification: {clarification}')
