// An independent CUDA example. One thread follows one shuffled cycle of indices.
// Build and verify for your device with the commands in README.md.
#include <cuda_runtime.h>
#include <algorithm>
#include <charconv>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <numeric>
#include <random>
#include <vector>

using Index = std::uint32_t;
using Ticks = unsigned long long;

struct Sample {
    Ticks ticks;
    Index last;
};

__global__ void chase(const Index* next, Index count, Index steps, Index start_mask, Sample* result) {
    const Ticks start = clock64();
    // The caller passes zero. The first address still consumes the clock register.
    Index node = static_cast<Index>(start) & start_mask;
    #pragma unroll 1
    for (Index i = 0; i < steps; ++i) {
        const Index* address = next + node;
        asm volatile("ld.global.cg.u32 %0, [%1];" : "=r"(node) : "l"(address) : "memory");
    }
    // The validity check consumes the final load before accepting its end time.
    if (node < count) {
        const Ticks end = clock64();
        *result = {end - start, node};
    }
}

void check(cudaError_t code, const char* operation) {
    if (code != cudaSuccess) {
        std::fprintf(stderr, "%s: %s\n", operation, cudaGetErrorString(code));
        std::exit(1);
    }
}

bool positive(const char* arg, Index& result) {
    const char* end = arg + std::strlen(arg);
    auto parsed = std::from_chars(arg, end, result);
    return parsed.ec == std::errc{} && parsed.ptr == end && result > 0;
}

int main(int argc, char** argv) {
    const bool host_only = argc >= 2 && std::strcmp(argv[1], "--self-check") == 0;
    const int first_arg = host_only ? 2 : 1;
    Index count = host_only ? 257u : 65536u;
    Index steps = host_only ? 1031u : 262144u;
    if (argc != first_arg &&
        (argc != first_arg + 2 || !positive(argv[first_arg], count) || !positive(argv[first_arg + 1], steps))) {
        std::fprintf(stderr, "usage: chase [--self-check] [positive_entries positive_steps]\n");
        return 2;
    }
    if (!host_only) {
        int devices = 0;
        const cudaError_t status = cudaGetDeviceCount(&devices);
        if (status == cudaErrorNoDevice || status == cudaErrorInsufficientDriver ||
            (status == cudaSuccess && devices == 0)) {
            std::fprintf(stderr, "GPU unavailable: %s, count=%d\n", cudaGetErrorString(status), devices);
            return 77;
        }
        check(status, "enumerate devices");
        check(cudaSetDevice(0), "select device");
    }

    std::vector<Index> order(count), next(count);
    std::iota(order.begin(), order.end(), 0u);
    std::mt19937 random(7);
    // Keep zero at the beginning so the expected last node has a simple index.
    std::shuffle(order.begin() + 1, order.end(), random);
    for (std::size_t i = 0; i < count; ++i) {
        next[order[i]] = order[(i + 1) % count];
    }
    const Index expected = order[steps % count];
    if (host_only) {
        Index node = 0;
        for (Index i = 0; i < count; ++i) {
            node = next[node];
            if (node >= count || (node == 0) != (i + 1 == count)) {
                std::fprintf(stderr, "ring failed at hop %u\n", i + 1);
                return 1;
            }
        }
        for (Index i = 0; i < steps; ++i) node = next[node];
        if (node != expected) {
            std::fprintf(stderr, "bad CPU terminal index: got %u, expected %u\n", node, expected);
            return 1;
        }
        std::printf("CPU single cycle OK: entries=%u bytes=%zu steps=%u last=%u\n",
                    count, next.size() * sizeof(Index), steps, node);
        return 0;
    }

    cudaDeviceProp prop{};
    check(cudaGetDeviceProperties(&prop, 0), "device properties");
    Index* gpu_next = nullptr;
    Sample* gpu_result = nullptr;
    const std::size_t bytes = next.size() * sizeof(Index);
    check(cudaMalloc(&gpu_next, bytes), "allocate ring");
    check(cudaMalloc(&gpu_result, sizeof(Sample)), "allocate result");
    check(cudaMemcpy(gpu_next, next.data(), bytes, cudaMemcpyHostToDevice), "copy ring");
    auto measure = [&](Index iterations, Index want) {
        check(cudaMemset(gpu_result, 0xff, sizeof(Sample)), "initialize result");
        chase<<<1, 1>>>(gpu_next, count, iterations, 0, gpu_result);
        check(cudaGetLastError(), "launch chase");
        Sample sample{};
        check(cudaMemcpy(&sample, gpu_result, sizeof(Sample), cudaMemcpyDeviceToHost), "read result");
        if (sample.last != want) {
            std::fprintf(stderr, "bad terminal index: got %u, expected %u\n", sample.last, want);
            std::exit(1);
        }
        return sample.ticks;
    };
    measure(count, 0);
    std::vector<Ticks> times(7);
    for (Ticks& t : times) t = measure(steps, expected);
    std::sort(times.begin(), times.end());
    std::printf("device=%s cc=%d.%d entries=%u bytes=%zu steps=%u last=%u samples=7 min/median/max_cycles=%llu/%llu/%llu median_cycles_per_step=%.3f\n",
                prop.name, prop.major, prop.minor, count, bytes, steps, expected, times.front(), times[3], times.back(),
                static_cast<double>(times[3]) / steps);
    check(cudaFree(gpu_result), "free result");
    check(cudaFree(gpu_next), "free ring");
}
