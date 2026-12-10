// SPDX-License-Identifier: Apache-2.0
// Adapted from QuACK, microbenchmarks/gpu_pipe_microbench.cu (0735c7d4,
// commit author Tri Dao). See LICENSE-quack.txt.
// Modified for GPU Wiki: retain five B300 paired cases, fix the launch size
// and number of iterations, and print the counts and baselines side by side.
#include <cuda_runtime.h>

#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <vector>

namespace {
constexpr int threads = 256;
constexpr int steps = 16;
constexpr int iterations = 50000;
enum class Shared { none, read, write };

void check(cudaError_t error) {
    if (error != cudaSuccess) {
        std::fprintf(stderr, "CUDA: %s\n", cudaGetErrorString(error));
        std::exit(1);
    }
}

__device__ __forceinline__ void write_shared(unsigned addr, uint4 v) {
    asm volatile("st.shared.v4.u32 [%0], {%1,%2,%3,%4};"
                 :: "r"(addr), "r"(v.x), "r"(v.y), "r"(v.z), "r"(v.w) : "memory");
}

__device__ __forceinline__ void read_shared(unsigned addr) {
    asm volatile("{ .reg .u32 x,y,z,w; ld.volatile.shared.v4.u32 {x,y,z,w}, [%0]; }"
                 :: "r"(addr) : "memory");
}

template<Shared mode, bool r4>
__global__ void measure(int niter, unsigned long long *times, unsigned *sink) {
    extern __shared__ unsigned char raw[];
    unsigned base = (static_cast<unsigned>(__cvta_generic_to_shared(raw)) + 127u) & ~127u;
    int tid = threadIdx.x;
    uint4 value = make_uint4(0x89abcdefu + tid, 0x76543210u + tid,
                             0xfedcba98u + tid, 0x01234567u + tid);
    float chains[8] = {tid + 0.125f, tid + 17.25f, tid + 33.375f, tid + 49.5f,
                       tid + 65.625f, tid + 81.75f, tid + 97.875f, tid + 113.0f};
    if constexpr (mode == Shared::read) {
#pragma unroll
        for (int step = 0; step < steps; ++step)
            write_shared(base + (step * threads + tid) * 16, value);
    }
    __syncthreads();
    asm volatile("" ::: "memory");
    auto start = clock64();
    for (int iter = 0; iter < niter; ++iter) {
#pragma unroll
        for (int step = 0; step < steps; ++step) {
            unsigned addr = base + (step * threads + tid) * 16;
            if constexpr (mode == Shared::read) read_shared(addr);
            if constexpr (mode == Shared::write) write_shared(addr, value);
            if constexpr (r4) {
#pragma unroll
                for (int j = 0; j < 4; ++j) {
                    float &chain = chains[(step * 4 + j) % 8];
                    asm volatile("redux.sync.max.f32 %0, %1, 0xffffffff;"
                                 : "=f"(chain) : "f"(chain));
                }
            }
        }
    }
    asm volatile("" ::: "memory");
    __syncthreads();
    auto stop = clock64();
    if (tid == 0) {
        unsigned check_word = 0;
#pragma unroll
        for (int i = 0; i < 8; ++i) check_word ^= __float_as_uint(chains[i]);
        times[blockIdx.x] = stop - start;
        sink[blockIdx.x] = check_word ^ static_cast<unsigned>(stop);
    }
}

template<Shared mode, bool r4>
double run(const char *label, int grid, int capacity, int default_shared,
           unsigned long long *times, unsigned *sink) {
    auto kernel = measure<mode, r4>;
    int bytes = mode == Shared::none ? 0 : capacity;
    check(cudaFuncSetCacheConfig(kernel, cudaFuncCachePreferShared));
    check(cudaFuncSetAttribute(kernel, cudaFuncAttributePreferredSharedMemoryCarveout,
                               cudaSharedmemCarveoutMaxShared));
    if (bytes > default_shared)
        check(cudaFuncSetAttribute(kernel, cudaFuncAttributeMaxDynamicSharedMemorySize, bytes));
    int max_blocks = 0;
    check(cudaOccupancyMaxActiveBlocksPerMultiprocessor(&max_blocks, kernel, threads, bytes));
    for (int launch = 0; launch < 2; ++launch) {
        measure<mode, r4><<<grid, threads, bytes>>>(iterations, times, sink);
        check(cudaGetLastError());
        check(cudaDeviceSynchronize());
    }
    std::vector<unsigned long long> elapsed(grid);
    check(cudaMemcpy(elapsed.data(), times, grid * sizeof(*times), cudaMemcpyDeviceToHost));
    auto slowest = *std::max_element(elapsed.begin(), elapsed.end());
    double shared_bytes = mode == Shared::none ? 0.0 : double(iterations) * steps * threads * 16;
    double warp_instructions = r4 ? double(iterations) * steps * (threads / 32) * 4 : 0.0;
    std::printf("%-9s %8d %8d %13llu %14.0f %12.0f %10.3f %10.3f\n", label, bytes,
                max_blocks, slowest, shared_bytes, warp_instructions,
                shared_bytes / slowest, warp_instructions / slowest);
    return double(slowest);
}
}  // namespace

int main() {
    int devices = 0;
    cudaError_t status = cudaGetDeviceCount(&devices);
    if (status != cudaSuccess || devices == 0) {
        std::fprintf(stderr, "No CUDA device available (%s)\n", cudaGetErrorString(status));
        return 77;
    }
    cudaDeviceProp prop{};
    check(cudaGetDeviceProperties(&prop, 0));
    if (prop.major != 10 || prop.minor != 3) {
        std::fprintf(stderr, "This sm_103a example requires a CC 10.3 GPU (got %d.%d).\n",
                     prop.major, prop.minor);
        return 77;
    }
    int grid = prop.multiProcessorCount;
    int default_shared = int(prop.sharedMemPerBlock);
    int optin = int(prop.sharedMemPerBlockOptin);
    int capacity = std::min(optin > 0 ? optin : default_shared, int(prop.sharedMemPerMultiprocessor));
    if (capacity < threads * steps * 16 + 128) {
        std::fprintf(stderr, "Insufficient dynamic shared memory: %d bytes\n", capacity);
        return 1;
    }
    unsigned long long *times;
    unsigned *sink;
    check(cudaMalloc(&times, grid * sizeof(*times)));
    check(cudaMalloc(&sink, grid * sizeof(*sink)));
    std::printf("GPU %s, CC %d.%d, grid=%d threads=%d iterations=%d steps=%d\n",
                prop.name, prop.major, prop.minor, grid, threads, iterations, steps);
    std::puts("case      dynSMEM_B occLimit  maxCTAcycles   shared_B/CTA warp-inst/CTA   SMEM_B/clk   redux/clk");
    double read = run<Shared::read, false>("read", grid, capacity, default_shared, times, sink);
    double write = run<Shared::write, false>("write", grid, capacity, default_shared, times, sink);
    double redux = run<Shared::none, true>("r4", grid, capacity, default_shared, times, sink);
    double read_mix = run<Shared::read, true>("read+r4", grid, capacity, default_shared, times, sink);
    double write_mix = run<Shared::write, true>("write+r4", grid, capacity, default_shared, times, sink);
    std::printf("read+r4  observed/max %.4f observed/sum %.4f\n",
                read_mix / std::max(read, redux), read_mix / (read + redux));
    std::printf("write+r4 observed/max %.4f observed/sum %.4f\n",
                write_mix / std::max(write, redux), write_mix / (write + redux));
    check(cudaFree(times));
    check(cudaFree(sink));
}
