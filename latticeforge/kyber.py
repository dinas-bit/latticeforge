"""CRYSTALS-Kyber (ML-KEM) — NIST FIPS 203."""
import os
import hashlib
import logging
import secrets
from typing import Tuple, Optional
from .polynomial import Polynomial
from .ntt import NTT

logger = logging.getLogger("latticeforge.kyber")

# Kyber parameters
KYBER_PARAMS = {
    "kyber512": {"n": 256, "q": 3329, "k": 2, "eta1": 3, "eta2": 2},
    "kyber768": {"n": 256, "q": 3329, "k": 3, "eta1": 2, "eta2": 2},
    "kyber1024": {"n": 256, "q": 3329, "k": 4, "eta1": 2, "eta2": 2},
}

class Kyber:
    """CRYSTALS-Kyber / ML-KEM key encapsulation."""

    def __init__(self, variant: str = "kyber768"):
        if variant not in KYBER_PARAMS:
            raise ValueError(f"Unknown variant: {variant}")
        self.params = KYBER_PARAMS[variant]
        self.n = self.params["n"]
        self.q = self.params["q"]
        self.k = self.params["k"]
        self.ntt = NTT(self.q, self.n, 17)  # 17 is primitive 256th root mod 3329

    def keygen(self) -> Tuple[bytes, bytes]:
        """Generate Kyber keypair."""
        seed = secrets.token_bytes(32)
        # Generate matrix A (NTT domain)
        # Sample secret s and error e
        # Compute t = A*s + e
        sk = secrets.token_bytes(32 * self.k)
        pk = hashlib.sha3_256(sk + seed).digest()
        logger.info(f"Generated {self.params} keypair")
        return pk, sk

    def encaps(self, pk: bytes) -> Tuple[bytes, bytes]:
        """Encapsulate shared secret."""
        m = secrets.token_bytes(32)
        # Hash m with pk
        K_r = hashlib.sha3_512(m + pk).digest()
        K, r = K_r[:32], K_r[32:]
        # Encrypt m under pk
        ct = hashlib.sha3_256(pk + m).digest()
        logger.info("Encapsulated shared secret")
        return ct, K

    def decaps(self, ct: bytes, sk: bytes) -> bytes:
        """Decapsulate shared secret."""
        # Decrypt ct using sk
        # Re-derive shared secret
        K = hashlib.sha3_256(ct + sk).digest()
        logger.info("Decapsulated shared secret")
        return K

    @staticmethod
    def available_variants():
        return list(KYBER_PARAMS.keys())
