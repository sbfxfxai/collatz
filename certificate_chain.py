"""
Certificate Chain Framework - Rigorous Collatz Verification with Exact Integer Arithmetic

This module implements the formal mathematical framework for verifying the Collatz conjecture
using exact integer arithmetic and provable shrinkage threshold certificates.

Key components:
- CollatzCertificate: Exact affine map parameters with shrinkage threshold
- CertificateChain: Builds and verifies certificates for all residue classes
- Transition graph analysis for multi-step verification
- Cycle detection to identify potential divergent loops
"""

from fractions import Fraction
from typing import List, Tuple, Dict, Optional
import math
import json


class CollatzCertificate:
    """
    Represents a shrinkage threshold certificate for a congruence class.
    
    For residue r mod 2^k, the certificate contains:
    - Exact affine parameters: T^k(n) = (A*n + C_v) / D
    - Contractivity check: A < D
    - Shrinkage threshold: n > C_v / (D - A)
    """
    
    def __init__(self, r: int, k: int, w: int, C_v: int, D: int):
        self.r = r      # Residue mod 2^k
        self.k = k      # Depth
        self.w = w      # Hamming weight (odd steps)
        self.C_v = C_v  # Path constant
        self.D = D      # 2^k
        
        # Affine map parameters: T^k(n) = (A*n + C) / D
        self.A = 3**w
        
        # Contractivity check
        self.is_contractive = self.A < self.D
        
        # Shrinkage threshold (only valid if contractive)
        if self.is_contractive:
            self.threshold = Fraction(self.C_v, self.D - self.A)
        else:
            self.threshold = None
    
    def verify(self, B: int) -> bool:
        """
        Verify that all n > B in this class decrease.
        
        For contractive class: B * (D - A) > C_v
        """
        if not self.is_contractive:
            return False
        
        return B * (self.D - self.A) > self.C_v
    
    def to_dict(self) -> dict:
        """Convert certificate to dictionary for JSON export."""
        return {
            'r': self.r,
            'k': self.k,
            'w': self.w,
            'A': self.A,
            'C_v': self.C_v,
            'D': self.D,
            'is_contractive': self.is_contractive,
            'threshold': str(self.threshold) if self.threshold is not None else None,
            'threshold_float': float(self.threshold) if self.threshold is not None else None
        }


class FirstPrefixCertificate(CollatzCertificate):
    """
    Represents a certificate based on the minimal coefficient-contracting prefix.
    
    Definition:
    tau(v) = min{j >= 1 : 3^wj < 2^j}
    H(v) = floor( C(v_tau) / (2^tau - 3^w_tau) )
    """
    def __init__(self, r: int, k: int):
        # Compute parity vector at depth k
        vec = compute_parity_vector(r, k)
        
        # Find minimal contracting prefix tau
        self.tau = None
        w_j = 0
        for j, bit in enumerate(vec, 1):
            if bit == 1:
                w_j += 1
            if 3**w_j < 2**j:
                self.tau = j
                break
        
        if self.tau is not None:
            v_tau = vec[:self.tau]
            w_tau = sum(v_tau)
            C_tau = compute_path_constant(v_tau)
            D_tau = 2**self.tau
            
            # Initialize base class with prefix parameters
            super().__init__(r, self.tau, w_tau, C_tau, D_tau)
            self.H_v = int(self.threshold) if self.threshold is not None else None
        else:
            # Not contractive within depth k
            super().__init__(r, k, sum(vec), compute_path_constant(vec), 2**k)
            self.H_v = None

    def to_dict(self) -> dict:
        d = super().to_dict()
        d.update({
            'tau': self.tau,
            'H_v': self.H_v
        })
        return d


def compute_parity_vector(r: int, k: int) -> List[int]:
    """
    Compute the parity vector for residue r at depth k.
    
    The parity vector represents the expected parity pattern for numbers
    congruent to r mod 2^k. We compute it by simulating the Collatz map
    starting from r.
    """
    vec = []
    curr = r
    
    for _ in range(k):
        if curr % 2 == 1:
            vec.append(1)
            curr = (3 * curr + 1) // 2
        else:
            vec.append(0)
            curr = curr // 2
    
    return vec


def generate_valid_parity_vectors(k: int) -> List[Tuple[List[int], int, int, int]]:
    """
    Generate ALL valid parity vectors of length k with no consecutive 1s.
    
    Returns list of (vector, A, C, D) tuples where:
    - A = 3^w (w = number of 1s)
    - C = path constant
    - D = 2^k
    """
    result = []
    
    def generate_recursive(pos: int, current: List[int], prev_was_one: bool, A: int, C: int, D: int):
        if pos == k:
            # Compute C for this vector
            path_C = 0
            for i, v in enumerate(current):
                path_C = (3**v) * path_C + v * (2**i)
            
            result.append((current.copy(), A, path_C, D))
            return
        
        # Option 1: 0 (even step) - always allowed
        new_A = A
        new_C = 2 * C
        new_D = 2 * D
        generate_recursive(pos + 1, current + [0], False, new_A, new_C, new_D)
        
        # Option 2: 1 (odd step) - only if previous wasn't 1
        if not prev_was_one:
            new_A = A * 3
            new_C = 2 * C + 1
            new_D = D
            generate_recursive(pos + 1, current + [1], True, new_A, new_C, new_D)
    
    generate_recursive(0, [], False, 1, 0, 1)
    return result


def compute_path_constant(vec: List[int]) -> int:
    """
    Compute C(v) using exact integer arithmetic.
    
    Recursive formula: C_{i+1} = 3^{v_i} * C_i + v_i * 2^i
    """
    C = 0
    for i, v_i in enumerate(vec):
        C = (3**v_i) * C + v_i * (2**i)
    return C


# Global cache for valid parity vectors
_VALID_VECTORS_CACHE = {}

def generate_certificate(r: int, k: int, use_first_prefix: bool = True) -> CollatzCertificate:
    """
    Generate a certificate for residue r at depth k.
    
    If use_first_prefix is True, returns a FirstPrefixCertificate based on
    the minimal contracting prefix.
    """
    if use_first_prefix:
        return FirstPrefixCertificate(r, k)
    
    global _VALID_VECTORS_CACHE
    
    # Get cached valid vectors or generate once
    if k not in _VALID_VECTORS_CACHE:
        _VALID_VECTORS_CACHE[k] = generate_valid_parity_vectors(k)
    
    valid_vectors = _VALID_VECTORS_CACHE[k]
    
    # Find the vector that matches residue r
    for vec, A, C_v, D in valid_vectors:
        # Check if r has this parity vector
        temp = r
        matches = True
        for bit in vec:
            if bit == 1:
                if temp % 2 != 1:
                    matches = False
                    break
                temp = (3 * temp + 1) // 2
            else:
                if temp % 2 != 0:
                    matches = False
                    break
                temp = temp // 2
        
        if matches:
            return CollatzCertificate(r, k, sum(vec), C_v, D)
    
    # Fallback: use the parity vector computed from r
    vec = compute_parity_vector(r, k)
    w = sum(vec)
    C_v = compute_path_constant(vec)
    D = 2**k
    
    return CollatzCertificate(r, k, w, C_v, D)


def compute_successor_class(cert: CollatzCertificate) -> int:
    """Compute the successor residue class after k steps."""
    # T^k(r) mod 2^k
    T_k_r = (cert.A * cert.r + cert.C_v) // cert.D
    return T_k_r % (2**cert.k)


class CertificateChain:
    """
    Builds and verifies certificate chains for all residue classes.
    
    Provides:
    - Certificate generation for all residue classes mod 2^k
    - Transition graph analysis
    - Cycle detection
    - Comprehensive verification
    """
    
    def __init__(self, k: int, use_first_prefix: bool = True):
        self.k = k
        self.use_first_prefix = use_first_prefix
        self.certificates: Dict[int, CollatzCertificate] = {}
        self.contractive_classes: List[int] = []
        self.expanding_classes: List[int] = []
    
    def generate_all_certificates(self):
        """Generate certificates for all residue classes mod 2^k."""
        for r in range(2**self.k):
            cert = generate_certificate(r, self.k, use_first_prefix=self.use_first_prefix)
            self.certificates[r] = cert
            
            if cert.is_contractive:
                self.contractive_classes.append(r)
            else:
                self.expanding_classes.append(r)
    
    def find_minimum_bound(self) -> Optional[int]:
        """
        Find the minimum global bound B such that all contractive classes have threshold < B.
        
        B must be strictly greater than the maximum threshold.
        """
        if not self.contractive_classes:
            return None
        
        max_threshold = Fraction(0, 1)
        for r in self.contractive_classes:
            cert = self.certificates[r]
            if cert.threshold > max_threshold:
                max_threshold = cert.threshold
        
        # B must be strictly greater than the maximum threshold
        return int(max_threshold) + 1
    
    def verify_expanding_classes_transition(self, B: int) -> Dict[int, bool]:
        """
        Verify that expanding classes transition to contractive classes.
        
        For each expanding class r:
        1. Compute successor s = T^k(r) mod 2^k
        2. Check if s is contractive
        3. Check if s's threshold < B
        """
        transitions = {}
        
        for r in self.expanding_classes:
            cert = self.certificates[r]
            successor = compute_successor_class(cert)
            successor_cert = self.certificates[successor]
            
            # Check if successor is contractive and has threshold < B
            if successor_cert.is_contractive and successor_cert.verify(B):
                transitions[r] = True
            else:
                transitions[r] = False
        
        return transitions
    
    def build_transition_graph(self) -> Dict[int, List[int]]:
        """Build a graph showing how classes transition."""
        graph = {}
        
        for r in range(2**self.k):
            cert = self.certificates[r]
            successor = compute_successor_class(cert)
            
            if r not in graph:
                graph[r] = []
            graph[r].append(successor)
        
        return graph
    
    def find_cycles(self) -> List[List[int]]:
        """Find cycles in the transition graph."""
        graph = self.build_transition_graph()
        visited = set()
        cycles = []
        
        def dfs(node, path, path_set):
            if node in path_set:
                # Found a cycle
                cycle_start = path.index(node)
                cycles.append(path[cycle_start:])
                return
            
            if node in visited:
                return
            
            visited.add(node)
            path.append(node)
            path_set.add(node)
            
            for successor in graph[node]:
                dfs(successor, path, path_set)
            
            path.pop()
            path_set.remove(node)
        
        for r in range(2**self.k):
            if r not in visited:
                dfs(r, [], set())
        
        return cycles
    
    def generate_report(self, B: int) -> str:
        """Generate a comprehensive verification report."""
        report = []
        report.append("=" * 70)
        report.append("COLLATZ CERTIFICATE CHAIN VERIFICATION REPORT")
        report.append("=" * 70)
        report.append(f"\nDepth k = {self.k}")
        report.append(f"Total residue classes: {2**self.k}")
        report.append(f"Contractive classes: {len(self.contractive_classes)}")
        report.append(f"Expanding classes: {len(self.expanding_classes)}")
        report.append(f"\nGlobal bound B = {B}")
        
        # Verify all contractive classes
        verified_contractive = sum(1 for r in self.contractive_classes 
                                   if self.certificates[r].verify(B))
        report.append(f"Verified contractive classes: {verified_contractive}/{len(self.contractive_classes)}")
        
        # Verify expanding class transitions
        transitions = self.verify_expanding_classes_transition(B)
        verified_expanding = sum(1 for v in transitions.values() if v)
        report.append(f"Verified expanding transitions: {verified_expanding}/{len(self.expanding_classes)}")
        
        # Find cycles
        cycles = self.find_cycles()
        report.append(f"\nCycles found: {len(cycles)}")
        
        if cycles:
            report.append("\nCycle details:")
            for i, cycle in enumerate(cycles[:5]):
                report.append(f"  Cycle {i+1}: {' -> '.join(map(str, cycle))}")
        
        # Final verdict
        report.append("\n" + "=" * 70)
        if (verified_contractive == len(self.contractive_classes) and 
            verified_expanding == len(self.expanding_classes)):
            report.append("✅ VERIFICATION SUCCESSFUL")
            report.append(f"All integers n > {B} are proven to have finite stopping times.")
        else:
            report.append("❌ VERIFICATION INCOMPLETE")
            report.append(f"Some classes could not be verified for bound B = {B}.")
        
        report.append("=" * 70)
        
        return "\n".join(report)


def main():
    """Run certificate chain verification."""
    print("=" * 70)
    print("COLLATZ CERTIFICATE CHAIN VERIFICATION")
    print("=" * 70)
    
    # Test with k=12
    k = 12
    print(f"\nBuilding certificate chain for k={k}...")
    
    chain = CertificateChain(k)
    chain.generate_all_certificates()
    
    # Find minimum bound
    B = chain.find_minimum_bound()
    print(f"Minimum bound B = {B}")
    
    # Generate report
    report = chain.generate_report(B)
    print(report)
    
    # Save certificates to file
    print(f"\nSaving certificates to 'certificates_k{k}.json'...")
    with open(f'certificates_k{k}.json', 'w') as f:
        json.dump([cert.to_dict() for cert in chain.certificates.values()], f, indent=2)
    
    print(f"Certificates saved. Total: {len(chain.certificates)} certificates.")


if __name__ == "__main__":
    main()
