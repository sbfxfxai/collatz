"""
Verify M(d) for admissible depths through depth 30, and check H(v) <= M(|v|)
for ALL minimal contractive prefixes at each depth via exhaustive DFS.
"""
from mpmath import mp, log, floor
mp.dps = 80

log23 = log(2) / log(3)   # = log_3(2)  ~ 0.6309

def is_admissible(d):
    return int(floor(d * log23)) > int(floor((d-1) * log23))

def M_exact(d):
    """M(d) for the mechanical (extremal) word of length d."""
    w = 0
    C = 0
    for j in range(1, d + 1):
        b = int(floor(j * log23)) - int(floor((j - 1) * log23))
        if b == 1:
            C = 3 * C + (1 << (j - 1))
            w += 1
    denom = (1 << d) - (3 ** w)
    if denom <= 0:
        return None, C, w, denom
    return C // denom, C, w, denom

def enumerate_min_contractive_prefixes(max_depth):
    """
    DFS over parity words. At each node track (depth, weight, path_constant).
    A node is a minimal contractive prefix if 3^w < 2^d (contractive)
    and all proper prefixes had 3^w >= 2^j (non-contractive).
    Yields (d, w, C, m) where m = least positive integer realizing the prefix.
    """
    # State: (d, w, C)  -- depth, weight, path constant
    # Non-contractive means 3^w >= 2^d
    # We append bits 0 or 1; stop once we hit contractive
    stack = [(0, 0, 0)]  # (depth, weight, C)
    results = []
    while stack:
        d, w, C = stack.pop()
        if d > max_depth:
            continue
        for b in (0, 1):
            d2 = d + 1
            if b == 0:
                w2, C2 = w, C
            else:
                w2 = w + 1
                C2 = 3 * C + (1 << d)
            # check contractivity
            pow2 = 1 << d2
            pow3 = 3 ** w2
            if pow3 < pow2:
                # contractive -- this is a minimal contractive prefix
                denom = pow2 - pow3
                H = C2 // denom
                # least member m(v): smallest n >= 1 with parity prefix = this word
                # The residue class mod 2^d2 is determined by the orbit:
                # n ≡ r (mod 2^d2) where r is the unique solution to the orbit system.
                # For the mechanical word, we can compute m via the formula:
                # m(v) = r mod 2^d, r = 2^d2 * something + residue
                # Actually compute m directly: iterate over residues mod 2^d2
                # The residue class: n ≡ r (mod 2^d2) determined by the prefix.
                # Use the fact that the parity prefix fixes n mod 2^d.
                # We compute the residue r in [0, 2^d2) with the given parity word.
                # r = 0 initially; apply each step backward.
                # Actually: the least member is the smallest odd n >= 1 in the residue class.
                # Compute r by the standard residue formula:
                # Starting from the last bit, the parity prefix determines n mod 2^d2.
                # Build the bits array
                bits = []
                # reconstruct bits from the DFS path -- we need to track them
                # Instead recompute: given (d2, w2, C2), find r mod 2^d2
                # Use: T^d2(n) >= 1 and T^d2(n) = (3^w2 * n + C2) / 2^d2
                # For n to be a valid starting point: n must be odd (for the first bit to be odd)
                # Actually m(v) can be computed as the unique solution to 
                # 3^w2 * n + C2 ≡ 0 (mod 2^d2) with n odd and minimal
                # Since 3^w2 is odd and 2^d2 is a power of 2:
                # n ≡ -C2 * (3^w2)^{-1} (mod 2^d2)
                inv3w = pow(int(pow3), -1, int(pow2))  # modular inverse
                r = (-C2 * inv3w) % int(pow2)
                if r == 0:
                    r = int(pow2)
                # r is the residue; least positive n in this class
                m = r if r > 0 else int(pow2)
                results.append((d2, w2, C2, H, m, denom))
            else:
                # non-contractive, keep going if depth < max_depth
                if d2 < max_depth:
                    stack.append((d2, w2, C2))
    return results

print("Computing M(d) for admissible depths 1..30:")
print(f"{'d':>4}  {'w':>4}  {'M(d)':>15}")
max_M = 0
M_by_depth = {}
for d in range(1, 31):
    if not is_admissible(d):
        continue
    M_val, C_val, w_val, denom = M_exact(d)
    if M_val is None:
        continue
    M_by_depth[d] = M_val
    if M_val > max_M:
        max_M = M_val
    print(f"{d:>4}  {w_val:>4}  {M_val:>15,}")

print(f"\nmax M(d) for d<=30: {max_M:,}")

print("\nEnumerating all minimal contractive prefixes through depth 30:")
print("Checking H(v) <= M(|v|) for each...")
prefixes = enumerate_min_contractive_prefixes(30)
print(f"Found {len(prefixes)} minimal contractive prefixes through depth 30")
violations = [(d,w,C,H,m,den) for d,w,C,H,m,den in prefixes
              if d in M_by_depth and H > M_by_depth[d]]
print(f"Violations of H(v) <= M(|v|): {len(violations)}")
if violations:
    print("VIOLATION examples:")
    for d,w,C,H,m,den in violations[:10]:
        print(f"  d={d}, H={H}, M(d)={M_by_depth[d]}, m={m}")
else:
    print("H(v) <= M(|v|) confirmed for all prefixes through depth 30.")

# Also show depth distribution
from collections import Counter
depth_counts = Counter(d for d,*_ in prefixes)
print("\nPrefix counts by depth (sample):")
for d in sorted(depth_counts)[:15]:
    print(f"  depth {d}: {depth_counts[d]} prefixes")
