"""Benchmark for lattice operations."""
import time
import logging
from typing import Dict
from .kyber import Kyber
from .dilithium import Dilithium

logger = logging.getLogger("latticeforge.benchmark")

class BenchmarkRunner:
    def bench_kyber_keygen(self, variant="kyber768", iterations=1000):
        kyber = Kyber(variant)
        start = time.perf_counter()
        for _ in range(iterations):
            kyber.keygen()
        elapsed = time.perf_counter() - start
        return {"operation": f"{variant} KeyGen", "iterations": iterations,
                "avg_us": elapsed / iterations * 1e6}

    def bench_kyber_encaps(self, variant="kyber768", iterations=1000):
        kyber = Kyber(variant)
        pk, _ = kyber.keygen()
        start = time.perf_counter()
        for _ in range(iterations):
            kyber.encaps(pk)
        elapsed = time.perf_counter() - start
        return {"operation": f"{variant} Encaps", "iterations": iterations,
                "avg_us": elapsed / iterations * 1e6}

    def bench_dilithium_sign(self, variant="dilithium3", iterations=100):
        dil = Dilithium(variant)
        pk, sk = dil.keygen()
        start = time.perf_counter()
        for _ in range(iterations):
            dil.sign(b"benchmark", sk)
        elapsed = time.perf_counter() - start
        return {"operation": f"{variant} Sign", "iterations": iterations,
                "avg_us": elapsed / iterations * 1e6}

    def run_all(self):
        return [self.bench_kyber_keygen(), self.bench_kyber_encaps(), self.bench_dilithium_sign()]

    def print_results(self, results):
        print("\nLATTICEFORGE BENCHMARK")
        print("=" * 55)
        for r in results:
            print(f"  {r['operation']:25s} | avg {r['avg_us']:8.1f}μs")
        print("=" * 55)
