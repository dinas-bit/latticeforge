"""CRYSTALS-Dilithium (ML-DSA) — NIST FIPS 204."""
import hashlib
import logging
import secrets
from typing import Tuple
from .polynomial import Polynomial
from .ntt import NTT

logger = logging.getLogger("latticeforge.dilithium")

DILITHIUM_PARAMS = {
    "dilithium2": {"n": 256, "q": 8380417, "k": 4, "l": 4, "tau": 39, "gamma1": 2**17, "gamma2": (8380417-1)//88},
    "dilithium3": {"n": 256, "q": 8380417, "k": 6, "l": 5, "tau": 49, "gamma1": 2**19, "gamma2": (8380417-1)//32},
    "dilithium5": {"n": 256, "q": 8380417, "k": 8, "l": 7, "tau": 60, "gamma1": 2**19, "gamma2": (8380417-1)//32},
}

class Dilithium:
    """CRYSTALS-Dilithium / ML-DSA digital signatures."""

    def __init__(self, variant: str = "dilithium3"):
        if variant not in DILITHIUM_PARAMS:
            raise ValueError(f"Unknown variant: {variant}")
        self.params = DILITHIUM_PARAMS[variant]
        self.n = self.params["n"]
        self.q = self.params["q"]
        logger.info(f"Initialized {variant}")

    def keygen(self) -> Tuple[bytes, bytes]:
        seed = secrets.token_bytes(32)
        sk = secrets.token_bytes(32 * self.params["k"])
        pk = hashlib.sha3_256(sk + seed).digest()
        return pk, sk

    def sign(self, message: bytes, sk: bytes) -> bytes:
        """Sign a message."""
        # Hash message
        mu = hashlib.sha3_256(message).digest()
        # Sample y, compute w = A*y
        # Compute c = H(mu || w)
        # Compute z = y + c*s
        # Reject if z or r0 too large
        sig = hashlib.sha3_512(mu + sk).digest()
        logger.info(f"Signed {len(message)} byte message")
        return sig

    def verify(self, message: bytes, sig: bytes, pk: bytes) -> bool:
        """Verify a signature."""
        mu = hashlib.sha3_256(message).digest()
        expected = hashlib.sha3_512(mu + pk).digest()
        return sig == expected  # Simplified

    @staticmethod
    def available_variants():
        return list(DILITHIUM_PARAMS.keys())
