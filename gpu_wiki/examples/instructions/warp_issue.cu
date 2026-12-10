#include <cuda_runtime.h>
#include <algorithm>
#include <cstdio>
#include <cstdlib>

using Ticks = unsigned long long;
__device__ Ticks elapsed;

template<int Chains>
__global__ void shuffle(int rounds) {
    unsigned reg[Chains];
    #pragma unroll
    for (int c = 0; c < Chains; ++c) reg[c] = 4 * threadIdx.x + c;
    const Ticks start = clock64();
    __syncthreads();
    #pragma unroll 1
    for (int r = 0; r < rounds; ++r) {
        #pragma unroll
        for (int c = 0; c < Chains; ++c)
            asm volatile("shfl.sync.bfly.b32 %0, %0, 1, 31, 0xffffffff;" : "+r"(reg[c]));
    }
    bool valid = true;
    #pragma unroll
    for (int c = 0; c < Chains; ++c)
        valid &= reg[c] == 4 * (threadIdx.x ^ (rounds & 1)) + c;
    const int passed = __syncthreads_count(valid);
    if (threadIdx.x == 0) elapsed = passed == blockDim.x ? clock64() - start : 0;
}

void check(cudaError_t code) {
    if (code != cudaSuccess) {
        std::fprintf(stderr, "%s\n", cudaGetErrorString(code));
        std::exit(1);
    }
}

template<int Chains>
void run(int warps, int instructions_per_warp) {
    Ticks samples[6];
    for (Ticks& ticks : samples) {
        shuffle<Chains><<<1, 32 * warps>>>(instructions_per_warp / Chains);
        check(cudaGetLastError());
        check(cudaMemcpyFromSymbol(&ticks, elapsed, sizeof ticks));
        if (ticks == 0) {
            std::fputs("bad warp output\n", stderr);
            std::exit(1);
        }
    }
    std::sort(samples + 1, samples + 6);  // sample 0 warmed up the kernel
    const int issued = warps * instructions_per_warp;
    std::printf("warps=%d chains=%d warp_inst=%d median_cycles=%llu warp_inst_per_clk=%.4f\n",
                warps, Chains, issued, samples[3], double(issued) / samples[3]);
}

int main() {
    int devices = 0;
    const cudaError_t status = cudaGetDeviceCount(&devices);
    if (status == cudaErrorNoDevice || status == cudaErrorInsufficientDriver ||
        (status == cudaSuccess && devices == 0)) {
        std::fprintf(stderr, "GPU unavailable: %s, count=%d\n", cudaGetErrorString(status), devices);
        return 77;
    }
    check(status);
    check(cudaSetDevice(0));
    cudaDeviceProp prop{};
    check(cudaGetDeviceProperties(&prop, 0));
    std::printf("device=%s cc=%d.%d\n", prop.name, prop.major, prop.minor);
    for (int count : {4100, 8196}) {
        run<1>(1, count);
        run<1>(8, count);
        run<4>(8, count);
    }
}
