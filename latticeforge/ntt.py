"""NTT for lattice polynomial operations."""
import logging
from typing import List

logger = logging.getLogger("latticeforge.ntt")

class NTT:
    """Number Theoretic Transform for lattice operations."""

    def __init__(self, q: int, n: int, root: int):
        self.q = q
        self.n = n
        self.root = root
        self._precompute()

    def _precompute(self):
        """Precompute twiddle factors."""
        self.roots = [1]
        r = self.root
        for _ in range(self.n - 1):
            self.roots.append((self.roots[-1] * r) % self.q)
        self.inv_roots = [pow(r, self.q - 2, self.q) for r in self.roots]

    def forward(self, a: List[int]) -> List[int]:
        return self._transform(a, self.roots)

    def inverse(self, a: List[int]) -> List[int]:
        result = self._transform(a, self.inv_roots)
        n_inv = pow(self.n, self.q - 2, self.q)
        return [(x * n_inv) % self.q for x in result]

    def _transform(self, a: List[int], roots: List[int]) -> List[int]:
        n = len(a)
        if n == 1: return a[:]
        result = list(a)
        j = 0
        for i in range(1, n):
            bit = n >> 1
            while j & bit:
                j ^= bit
                bit >>= 1
            j ^= bit
            if i < j: result[i], result[j] = result[j], result[i]
        length = 2
        while length <= n:
            half = length // 2
            for i in range(0, n, length):
                w = 1
                for j in range(half):
                    u = result[i + j]
                    v = (result[i + j + half] * w) % self.q
                    result[i + j] = (u + v) % self.q
                    result[i + j + half] = (u - v) % self.q
                    w = (w * roots[n // length]) % self.q
            length *= 2
        return result
