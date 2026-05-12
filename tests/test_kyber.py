import pytest
from latticeforge.kyber import Kyber

class TestKyber:
    def test_keygen(self):
        kyber = Kyber("kyber768")
        pk, sk = kyber.keygen()
        assert len(pk) == 32
        assert len(sk) == 32 * 3

    def test_encaps_decaps(self):
        kyber = Kyber("kyber768")
        pk, sk = kyber.keygen()
        ct, K = kyber.encaps(pk)
        K2 = kyber.decaps(ct, sk)
        assert K == K2

    def test_variants(self):
        assert "kyber512" in Kyber.available_variants()
        assert "kyber1024" in Kyber.available_variants()
