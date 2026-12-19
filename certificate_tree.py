"""
Certificate Tree Architecture for Collatz Conjecture Analysis (Audit-Improved).

This module implements a memory-efficient prefix-certificate generator that 
identifies minimal coefficient-contracting prefixes and provides an exhaustive 
cross-checker for the exceptional frontier.
"""

import math
import json
import time
from typing import Dict, List, Optional, Tuple

class CertificateTree:
    """
    Memory-efficient prefix-certificate generator.
    """
    def __init__(self, max_depth: int):
        self.max_depth = max_depth
        # Store only certified nodes: (depth, weight, constant, threshold, prefix)
        self.certified_nodes: List[dict] = []
        # Store current frontier as (depth, weight, constant, prefix)
        self.frontier: List[Tuple[int, int, int, str]] = [(0, 0, 0, "")]
        
    def build(self):
        """Build the tree layer by layer, pruning certified branches."""
        for d in range(self.max_depth):
            next_frontier = []
            for depth, weight, constant, prefix in self.frontier:
                # Generate two children
                for bit in [0, 1]:
                    new_depth = depth + 1
                    new_weight = weight + bit
                    new_constant = (3**bit) * constant + bit * (2**depth)
                    new_prefix = prefix + str(bit)
                    
                    # Check for contraction: 3^w < 2^d
                    if 3**new_weight < 2**new_depth:
                        denominator = 2**new_depth - 3**new_weight
                        threshold = new_constant // denominator
                        self.certified_nodes.append({
                            'depth': new_depth,
                            'weight': new_weight,
                            'constant': new_constant,
                            'threshold': threshold,
                            'parity_prefix': new_prefix
                        })
                    else:
                        # Still non-contractive, keep in frontier
                        next_frontier.append((new_depth, new_weight, new_constant, new_prefix))
            self.frontier = next_frontier
            
    def analyze(self):
        """Analyze the results with detailed metrics."""
        max_h_global = 0
        total_covered = 0
        for node in self.certified_nodes:
            if node['threshold'] > max_h_global:
                max_h_global = node['threshold']
            total_covered += 2**(self.max_depth - node['depth'])
            
        num_exceptional = len(self.frontier)
        
        # Cross-verify: total classes must be 2^K
        total_classes = total_covered + num_exceptional
        assert total_classes == 2**self.max_depth, f"Coverage mismatch: {total_classes} != {2**self.max_depth}"
        
        # Frontier structure analysis
        weight_dist = {}
        for _, weight, _, _ in self.frontier:
            weight_dist[weight] = weight_dist.get(weight, 0) + 1
            
        return {
            'depth': self.max_depth,
            'certified_count': len(self.certified_nodes),
            'covered_classes': total_covered,
            'exceptional_count': num_exceptional,
            'max_h_global': max_h_global,
            'exceptional_weight_dist': weight_dist
        }

    def export_certificates(self, filename: str):
        """Export certified prefix nodes to JSON."""
        with open(filename, 'w') as f:
            json.dump({
                'max_depth': self.max_depth,
                'num_certificates': len(self.certified_nodes),
                'certificates': self.certified_nodes
            }, f, indent=2)

def exhaustive_frontier_check(max_depth: int) -> int:
    """
    Independently verify the exceptional frontier size by exhaustive 
    enumeration of all 2^K parity vectors.
    """
    exceptional_count = 0
    for r in range(2**max_depth):
        w = 0
        temp_r = r
        is_exceptional = True
        for j in range(1, max_depth + 1):
            bit = temp_r % 2
            if bit == 1:
                w += 1
            if 3**w < 2**j:
                is_exceptional = False
                break
            temp_r //= 2
        if is_exceptional:
            exceptional_count += 1
    return exceptional_count

if __name__ == "__main__":
    for k in [12, 15, 18]:
        print(f"\n--- Depth K={k} Audit ---")
        start = time.time()
        tree = CertificateTree(k)
        tree.build()
        results = tree.analyze()
        tree.export_certificates(f"certificates_k{k}.json")
        
        # Independent Frontier Verification
        print("Running independent frontier audit...")
        verified_frontier = exhaustive_frontier_check(k)
        
        end = time.time()
        print(f"Completed in {end - start:.2f}s")
        print(f"  Certified Prefix Nodes: {results['certified_count']}")
        print(f"  Covered Classes: {results['covered_classes']}")
        print(f"  Exceptional Frontier (Tree): {results['exceptional_count']}")
        print(f"  Exceptional Frontier (Audit): {verified_frontier}")
        print(f"  Global Bound H_K: {results['max_h_global']}")
        print(f"  Exceptional Weight Distribution: {results['exceptional_weight_dist']}")
        
        assert results['exceptional_count'] == verified_frontier, "Frontier audit mismatch!"
        print(f"  ✅ Results cross-verified successfully.")
