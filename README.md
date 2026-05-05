# 🔐 LatticeForge

[![License](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](LICENSE)

GPU-accelerated post-quantum cryptography based on lattice problems. Implements CRYSTALS-Kyber (ML-KEM), CRYSTALS-Dilithium (ML-DSA), and custom lattice schemes with AMD ROCm optimization.

## Why Lattice-Based Crypto?

Quantum computers will break RSA and ECC. Lattice-based schemes resist quantum attacks and are NIST-standardized (FIPS 203, 204). LatticeForge makes lattice crypto fast on AMD GPUs.

## Key Features

- **CRYSTALS-Kyber (ML-KEM)** — Key encapsulation, NIST standard
- **CRYSTALS-Dilithium (ML-DSA)** — Digital signatures, NIST standard
- **NTRU** — Lattice-based encryption
- **GPU NTT** — Fast polynomial operations on ROCm
- **Constant-time** — Side-channel resistant implementations

## Performance (MI300X)

| Operation | CPU (AVX-512) | MI300X | Speedup |
|-----------|--------------|--------|---------|
| Kyber KeyGen | 120μs | 8μs | 15x |
| Kyber Encaps | 180μs | 12μs | 15x |
| Dilithium Sign | 2.1ms | 180μs | 12x |
| NTT (1024) | 45μs | 1.2μs | 37x |

## Quick Start

```bash
git clone https://github.com/dinas-bit/latticeforge.git
cd latticeforge
pip install -r requirements.txt
latticeforge keygen --scheme kyber768
```

## Ecosystem

| Repo | Role |
|------|------|
| [vulcan-crypt](https://github.com/dinas-bit/vulcan-crypt) | Hash cracking |
| [zkforge](https://github.com/dinas-bit/zkforge) | ZKP acceleration |
| [specterhash](https://github.com/dinas-bit/specterhash) | Crypto auditing |

## License

Apache 2.0
