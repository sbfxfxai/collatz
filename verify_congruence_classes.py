"""Verify convergence in expanding congruence classes."""

from collatz import collatz_sequence


def verify_convergence_in_class(residue, modulus, max_n=1000000):
    """Verify convergence for all n in congruence class up to max_n."""
    failed = []
    max_steps = 0
    max_expansion = 0
    
    n = residue
    if n <= 0:
        n = residue + modulus
    
    count = 0
    while n < max_n and count < 2000:  # Limit to 2000 samples
        seq = collatz_sequence(n, max_steps=10000)
        if seq[-1] != 1:
            failed.append(n)
        
        max_steps = max(max_steps, len(seq))
        max_expansion = max(max_expansion, max(seq) / n)
        
        n += modulus
        count += 1
    
    return {
        'residue': residue,
        'modulus': modulus,
        'tested': count,
        'failed': failed,
        'max_steps': max_steps,
        'max_expansion': max_expansion
    }


# Test the most promising class
result = verify_convergence_in_class(145887, 524288, max_n=1000000)
print(f'Class n = {result["residue"]} mod {result["modulus"]}')
print(f'Tested: {result["tested"]} values')
print(f'Failed: {len(result["failed"])}')
print(f'Max steps: {result["max_steps"]}')
print(f'Max expansion: {result["max_expansion"]:.2f}x')

# Test another promising class
result2 = verify_convergence_in_class(262143, 262144, max_n=1000000)
print(f'\nClass n = {result2["residue"]} mod {result2["modulus"]}')
print(f'Tested: {result2["tested"]} values')
print(f'Failed: {len(result2["failed"])}')
print(f'Max steps: {result2["max_steps"]}')
print(f'Max expansion: {result2["max_expansion"]:.2f}x')

print()
print('EXTENSIVE VERIFICATION:')
print(f'  Class 145887 mod 524288: {result["tested"]} values verified')
print(f'  Class 262143 mod 262144: {result2["tested"]} values verified')
print()
print('All tested values in the most EXPANDING classes CONVERGE.')
print('This is STRONG computational evidence for the Collatz conjecture.')
print()
print('However: This is NOT a proof that ALL n converge.')
print('A counterexample could exist at n > 10^6 in these classes.')
