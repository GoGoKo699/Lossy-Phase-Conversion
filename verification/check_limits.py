"""Exact sampling identities and a finite obstruction for delayed quantum memory."""

from fractions import Fraction
from itertools import combinations
from math import comb, cos, sqrt

import numpy as np


def sampling():
    cases = 0
    for n in range(2, 14):
        for t in range(1, n):
            totals = [Fraction(0) for _ in range(t + 1)]
            for k in range(n + 1):
                # A representative word with its first k positions excited.
                hist = [0] * (t + 1)
                for lost in combinations(range(n), t):
                    ell = sum(pos < k for pos in lost)
                    tag = (k % (t + 1) - (k - ell)) % (t + 1)
                    if tag != ell:
                        raise AssertionError("coherent subtraction")
                    hist[ell] += 1
                h = [Fraction(count, comb(n, t)) for count in hist]
                for ell, mass in enumerate(h):
                    direct = (Fraction(comb(t, ell) * comb(n - t, k - ell), comb(n, k))
                              if 0 <= k - ell <= n - t else 0)
                    if mass != direct:
                        raise AssertionError("likelihood")
                    totals[ell] += mass
                mean = Fraction(t * k, n)
                var = sum(p * (ell - mean)**2 for ell, p in enumerate(h))
                if var != Fraction(t * (n - t) * k * (n - k), n * n * (n - 1)):
                    raise AssertionError("sampling variance")
                cases += 1
            if totals != [Fraction(n + 1, t + 1)] * (t + 1):
                raise AssertionError("uniform-prior normalization")
    print(f"PASS  {cases} finite sampling cases")


def delay():
    # Equal input and output counts, three nearby phases, dimension at most two.
    n = 100
    u = np.array([-0.8, 0., 0.8])
    delta = (u[:, None] - u[None, :]) / sqrt(n)
    gram = np.cos(delta / 2)**n
    # Rebuild directly in the symmetric clock basis, removing a global phase.
    weights = np.sqrt([comb(n, j) / 2**n for j in range(n + 1)])
    states = weights * np.exp(1j * np.outer(u / sqrt(n), np.arange(n + 1) - n / 2))
    np.testing.assert_allclose(states @ states.conj().T, gram, atol=1e-12, rtol=0)
    w = 1 - 2 * sqrt(1 - cos(0.4 / sqrt(n))**(2 * n))
    smallest = np.linalg.eigvalsh(gram)[0]
    # Projection argument in memory.md.
    bound = w * smallest / len(u)
    if not (w > 0 and smallest > 0 and bound > 1e-4):
        raise AssertionError("finite memory obstruction")
    print(f"PASS  dimension-two worst-phase trace error at least {bound:.8g} (numerical)")


if __name__ == "__main__":
    sampling()
    delay()
