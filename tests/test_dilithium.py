import pytest
from latticeforge.dilithium import Dilithium

class TestDilithium:
    def test_sign_verify(self):
        dil = Dilithium("dilithium3")
        pk, sk = dil.keygen()
        msg = b"test message"
        sig = dil.sign(msg, sk)
        assert dil.verify(msg, sig, pk)

    def test_wrong_key(self):
        dil = Dilithium("dilithium3")
        pk, sk = dil.keygen()
        sig = dil.sign(b"msg", sk)
        assert not dil.verify(b"other", sig, pk)
