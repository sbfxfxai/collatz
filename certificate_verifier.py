"""
Standalone Collatz Certificate Verifier (Audit-Strengthened).

This script independently verifies shrinkage certificates by reconstructing
all affine parameters from the stored parity prefix. It ensures arithmetic
correctness, prefix minimality, and rigorous descent coverage.
"""

import json
import sys

def reconstruct(prefix: str):
    """Reconstruct weight and path constant from parity prefix."""
    if not isinstance(prefix, str) or not prefix:
        raise ValueError("Invalid parity prefix")
    if any(bit not in "01" for bit in prefix):
        raise ValueError("Parity prefix must contain only 0 and 1")

    C = 0
    w = 0
    for i, bit in enumerate(prefix):
        v = int(bit)
        w += v
        C = (3**v) * C + v * (2**i)
    return w, C

def verify_certificate(cert: dict):
    """
    Independently verify a certificate by reconstructing parameters.
    Returns the calculated threshold H.
    """
    prefix = cert["parity_prefix"]
    d = len(prefix)
    
    # 1. Independent Reconstruction
    w, C = reconstruct(prefix)
    
    # 2. Structural Consistency
    if cert["depth"] != d:
        raise ValueError(f"Depth mismatch: stored {cert['depth']}, actual {d}")
    if cert["weight"] != w:
        raise ValueError(f"Weight mismatch: stored {cert['weight']}, actual {w}")
    if cert["constant"] != C:
        raise ValueError(f"Constant mismatch: stored {cert['constant']}, actual {C}")
    
    # 3. Contractivity Check
    D_coeff = 2**d - 3**w
    if D_coeff <= 0:
        raise ValueError("Prefix is not contractive (3^w >= 2^d)")
    
    # 4. Minimality Verification
    # No proper prefix should be contractive
    prefix_w = 0
    for j, bit in enumerate(prefix[:-1], start=1):
        prefix_w += int(bit)
        if 3**prefix_w < 2**j:
            raise ValueError(f"Prefix is not minimal: contractive at depth {j}")
            
    # 5. Threshold Verification
    expected_h = C // D_coeff
    if cert["threshold"] != expected_h:
        raise ValueError(f"Threshold mismatch: stored {cert['threshold']}, expected {expected_h}")
        
    # 6. Descent Verification
    # Ensure (2^d - 3^w) * (H + 1) > C
    if D_coeff * (expected_h + 1) <= C:
        raise ValueError("Strict descent inequality failed for n = H + 1")
        
    return expected_h

def verify_dataset(filename: str):
    """Load and perform a complete structural audit of the dataset."""
    try:
        with open(filename, 'r') as f:
            data = json.load(f)
    except Exception as e:
        print(f"Error loading {filename}: {e}")
        return

    K = data["max_depth"]
    certificates = data["certificates"]
    
    print(f"Auditing {filename} (Max Depth K={K})...")
    
    seen_prefixes = set()
    total_covered_classes = 0
    max_h = 0
    
    try:
        for cert in certificates:
            prefix = cert["parity_prefix"]
            
            # Uniqueness check
            if prefix in seen_prefixes:
                raise ValueError(f"Duplicate prefix found: {prefix}")
            seen_prefixes.add(prefix)
            
            # Depth constraint
            if len(prefix) > K:
                raise ValueError(f"Prefix {prefix} exceeds max depth K={K}")
                
            # Arithmetic and minimality verification
            h = verify_certificate(cert)
            
            # Coverage tracking: each prefix of length d covers 2^(K-d) classes at depth K
            total_covered_classes += 2**(K - len(prefix))
            max_h = max(max_h, h)

        # Stage 2: Independent exhaustive tree completeness check
        expected_prefixes = set()
        stack = [("", 0, 0)]
        while stack:
            pref, w_cur, d_cur = stack.pop()
            if d_cur == K:
                continue
            for bit in (0, 1):
                w_next = w_cur + bit
                d_next = d_cur + 1
                p_next = pref + str(bit)
                if 3**w_next < 2**d_next:
                    expected_prefixes.add(p_next)
                else:
                    stack.append((p_next, w_next, d_next))
        if seen_prefixes != expected_prefixes:
            raise ValueError(
                f"Dataset incomplete or mismatched: expected {len(expected_prefixes)} prefixes, got {len(seen_prefixes)}"
            )
            
        print(f"✅ Audit Successful:")
        print(f"  Certificates Verified: {len(certificates)}")
        print(f"  Residue Classes Covered: {total_covered_classes}")
        print(f"  Exceptional Frontier Size: {2**K - total_covered_classes}")
        print(f"  Global First-Prefix Bound H_K: {max_h}")
        
        return True
    except Exception as e:
        print(f"❌ Audit Failed: {e}")
        return False

if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    if len(sys.argv) < 2:
        print("Usage: python certificate_verifier.py <dataset.json>")
        sys.exit(1)
    verify_dataset(sys.argv[1])
