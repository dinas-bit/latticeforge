# 🔐 LatticeForge

[![License](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](LICENSE)
[![ROCm](https://img.shields.io/badge/ROCm-6.0+-red.svg)]()

GPU-accelerated post-quantum cryptography on AMD ROCm.

## Performance (MI300X)

| Operation | CPU | MI300X | Speedup |
|-----------|-----|--------|---------|
| Kyber KeyGen | 120μs | 8μs | 15x |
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
