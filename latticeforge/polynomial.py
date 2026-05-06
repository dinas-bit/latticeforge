"""Polynomial ring operations for lattice crypto."""
import logging
from typing import List

logger = logging.getLogger("latticeforge.polynomial")

class Polynomial:
    """Polynomial in R_q = Z_q[X]/(X^n + 1)."""

    def __init__(self, coeffs: List[int], q: int, n: int):
        self.coeffs = [c % q for c in coeffs]
        self.q = q
        self.n = n
        while len(self.coeffs) < n:
            self.coeffs.append(0)
        self.coeffs = self.coeffs[:n]

    def add(self, other: "Polynomial") -> "Polynomial":
        return Polynomial([(a + b) % self.q for a, b in zip(self.coeffs, other.coeffs)], self.q, self.n)

    def sub(self, other: "Polynomial") -> "Polynomial":
        return Polynomial([(a - b) % self.q for a, b in zip(self.coeffs, other.coeffs)], self.q, self.n)

    def mul(self, other: "Polynomial") -> "Polynomial":
        """Negacyclic convolution (schoolbook, slow)."""
        result = [0] * self.n
        for i in range(self.n):
            for j in range(self.n):
                idx = i + j
                if idx >= self.n:
                    result[idx - self.n] = (result[idx - self.n] - self.coeffs[i] * other.coeffs[j]) % self.q
                else:
                    result[idx] = (result[idx] + self.coeffs[i] * other.coeffs[j]) % self.q
        return Polynomial(result, self.q, self.n)

    def scale(self, factor: int) -> "Polynomial":
        return Polynomial([(c * factor) % self.q for c in self.coeffs], self.q, self.q)

    def center(self) -> List[int]:
        return [c if c <= self.q // 2 else c - self.q for c in self.coeffs]

    def __repr__(self):
        return f"Poly(n={self.n}, q={self.q}, coeffs={self.coeffs[:5]}...)"
