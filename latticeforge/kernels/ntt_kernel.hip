/*
 * LatticeForge NTT HIP Kernel
 * Optimized for lattice polynomial operations (Kyber/Dilithium)
 */
#include <hip/hip_runtime.h>
#include <stdint.h>

#define Q 3329
#define N 256

__global__ void ntt_forward(
    int16_t *poly,
    const int16_t *roots,
    uint32_t n
) {
    uint32_t idx = blockIdx.x * blockDim.x + threadIdx.x;
    if (idx >= n / 2) return;

    uint32_t m = 1;
    uint32_t k = 0;
    // Bit-reversal + butterfly
    for (uint32_t len = n / 2; len > 0; len >>= 1) {
        uint32_t start = (idx / len) * (len * 2) + (idx % len);
        int32_t w = roots[k + (idx % len)];
        int32_t u = poly[start];
        int32_t t = (w * poly[start + len]) % Q;
        if (t < 0) t += Q;
        poly[start] = (u + t) % Q;
        poly[start + len] = (u - t + Q) % Q;
        __syncthreads();
        k += len;
    }
}

__global__ void pointwise_mul(
    const int16_t *a,
    const int16_t *b,
    int16_t *c,
    uint32_t n,
    uint32_t q
) {
    uint32_t idx = blockIdx.x * blockDim.x + threadIdx.x;
    if (idx >= n) return;
    int32_t product = (int32_t)a[idx] * b[idx];
    c[idx] = product % q;
}
