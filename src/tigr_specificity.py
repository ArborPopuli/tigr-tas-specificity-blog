#!/usr/bin/env python3
"""
tigr_specificity.py -- a small specificity model for TIGR-Tas dual-spacer, PAM-free guides.

WHAT THIS IS
  A pure-Python (numpy) helper that encodes the published single-mismatch
  classification of an 18-nt TIGR-Tas target and computes expected off-target
  counts under a simple random-genome (Poisson) model.

WHAT THIS IS NOT
  Not a genome scanner. It does not search a real genome; it gives the
  i.i.d.-genome expectation.  Repeats make the real numbers worse (see README).

POSITIONS (1-based, 18-nt target; 1-9 = spacer A half, 10-18 = spacer B half)
  tolerated : 1, 2, 8, 10, 17, 18
  nickase   : 7, 12
  dead      : 3, 4, 5, 6, 9, 11, 13, 14, 15, 16      (seed = 5,6 and 14,15)

SOURCE OF THE CLASSES
  Faure et al., Science 388:eadv9789 (2025), experimental mismatch classification;
  re-used by Macedonska et al., bioRxiv (2026). Cross-checked against
  Guan 2026 (SpTasH), Zhou 2026 (SpTasH), Cai 2026 (ParTasR, yeast).
"""

from __future__ import annotations
import numpy as np

N = 18
TOLERATED = (1, 2, 8, 10, 17, 18)
NICKASE = (7, 12)
DEAD = tuple(p for p in range(1, N + 1) if p not in TOLERATED + NICKASE)


def class_of(pos: int) -> str:
    """Class of a 1-based position: 'tolerated' | 'nickase' | 'dead'."""
    if pos in TOLERATED:
        return "tolerated"
    if pos in NICKASE:
        return "nickase"
    return "dead"


def classify(mismatch_positions) -> str:
    """Class of a candidate site given its 1-based mismatch positions."""
    mm = list(mismatch_positions)
    if not mm:
        return "perfect"
    kinds = {class_of(p) for p in mm}
    if "dead" in kinds:
        return "dead"           # a seed/interior mismatch -> predicted inactive
    if "nickase" in kinds:
        return "nickase"
    return "tolerated" if len(mm) == 1 else "multi-tolerant"


def expected_offtargets(genome_size: float, cls: str = "perfect") -> float:
    """Expected number of random sites of a class in an i.i.d. genome of size G."""
    p18 = 4.0 ** -N
    if cls == "perfect":
        return genome_size * p18
    if cls == "tolerated":
        return genome_size * len(TOLERATED) * 3 * p18
    if cls == "nickase":
        return genome_size * len(NICKASE) * 3 * p18
    if cls == "dead":
        return genome_size * len(DEAD) * 3 * p18
    raise ValueError(cls)


def lambda_active(genome_size: float) -> float:
    """Poisson mean of *active* off-targets (perfect + tolerated + nickase) per guide."""
    return sum(expected_offtargets(genome_size, c)
               for c in ("perfect", "tolerated", "nickase"))


def p_clean_guide(genome_size: float) -> float:
    """P(a random 18-mer has zero active off-targets in an i.i.d. genome of size G)."""
    return float(np.exp(-lambda_active(genome_size)))


if __name__ == "__main__":
    print("TIGR-Tas specificity model (i.i.d.-genome Poisson baseline)")
    print("tolerated:", TOLERATED)
    print("nickase  :", NICKASE)
    print("dead     :", DEAD)
    for G, name in [(4.6e6, "E. coli"), (1.2e7, "yeast"), (3e9, "human")]:
        print(f"\n{name}: G={G:.2e}  lambda={lambda_active(G):.3g}  "
              f"P(clean)={p_clean_guide(G):.3f}")
        for c in ("perfect", "tolerated", "nickase", "dead"):
            print(f"   E[{c:10s}] = {expected_offtargets(G, c):.4g}")
