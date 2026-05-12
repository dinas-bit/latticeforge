import pytest
from latticeforge.polynomial import Polynomial

class TestPolynomial:
    def test_add(self):
        a = Polynomial([1, 2, 3, 0], q=3329, n=4)
        b = Polynomial([4, 5, 6, 0], q=3329, n=4)
        c = a.add(b)
        assert c.coeffs == [5, 7, 9, 0]

    def test_sub(self):
        a = Polynomial([5, 7, 9, 0], q=3329, n=4)
        b = Polynomial([4, 5, 6, 0], q=3329, n=4)
        c = a.sub(b)
        assert c.coeffs == [1, 2, 3, 0]
