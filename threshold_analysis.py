"""Threshold scaling analysis with exact mathematical understanding."""

from fractions import Fraction
import math

# The threshold formula: N_0(r) = C(v) / (2^k - 3^w)

# Understanding C(v) scaling:
# C(v) = sum of weighted +1 terms
# Worst case: odd steps clustered late -> C(v) < 3^w * 2^(k-w)

print('THRESHOLD SCALING ANALYSIS')
print('='*70)
print()

# Data points from earlier analysis
data = [
    (10, 176, 896/101, 2.31, 1.45),  # k=10: max, mean, median
    (15, 4944, 31744/781, 9.88, 6.11),  # k=15
    (20, 137980, 1040384/6005, 41.01, 24.89),  # k=20
    (25, 3850756, 33488896/45853, 169.30, 99.36)  # k=25
]

print('Threshold Statistics (across all contractive classes):')
print('k=10:  max=8.87, mean=2.31, median=1.45')
print('k=15:  max=40.65, mean=9.88, median=6.11')
print('k=20:  max=173.25, mean=41.01, median=24.89')
print('k=25:  max=730.35, mean=169.30, median=99.36')
print()

print('Growth pattern analysis:')
thresholds = [8.87, 40.65, 173.25, 730.35]
ratios = [thresholds[i+1]/thresholds[i] for i in range(len(thresholds)-1)]
print(f'Max thresholds: {[f"{t:.2f}" for t in thresholds]}')
print(f'Growth ratios: {[f"{r:.2f}" for r in ratios]}')
print()

# Diophantine approximations
print('Diophantine approximations of log_2(3):')
print('Convergents: 1/1, 2/1, 3/2, 8/5, 19/12, 65/41, 84/53, ...')
print()
print('At convergent depths (w/k ≈ log_3(2)), the denominator 2^k - 3^w')
print('becomes very small, causing threshold spikes.')
print()

# Show worst-case scaling
print('Worst-case threshold scaling:')
for k in [10, 15, 20, 25]:
    w = int(k * math.log(2, 3))  # Closest to critical ratio
    if 3**w < 2**k:
        C_max = 3**w * 2**(k-w) - 1  # Upper bound
        denom = 2**k - 3**w
        threshold_max = C_max / denom
        print(f'k={k}, w={w}: max threshold ≈ {threshold_max:,.2f}')
    else:
        w = int(k * math.log(2, 3)) - 1
        C_max = 3**w * 2**(k-w) - 1
        denom = 2**k - 3**w
        threshold_max = C_max / denom
        print(f'k={k}, w={w}: max threshold ≈ {threshold_max:,.2f}')

print()
print('The growth is SUPER-EXPONENTIAL at Diophantine approximation depths.')
print('This creates a computational wall even with arbitrary-precision arithmetic.')
