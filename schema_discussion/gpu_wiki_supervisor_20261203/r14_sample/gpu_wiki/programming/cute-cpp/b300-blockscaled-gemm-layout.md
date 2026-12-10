# CuTe C++ · 为例 89 的两个操作数生成 scale 布局

<a id="example-89"></a>

## 选定实现与输入类型

NVIDIA CUTLASS 例 89（`e8ecfad75b44d1ad56264f5001d877e9e47fe080`）用 E2M1 输入。A 在矩阵合同中为 row-major，B 为 column-major；在 kernel 的坐标中依次写成 `(M,K,L)`、`(N,K,L)`，两者沿 K 连续。对齐各 32 个 FP4 元素，即 16 B。这个配置用 UE4M3 scale，每 16 个 K 元素共用一个值，FP32 累加，C、D 为 BF16。它定义了主循环 tile `(128,256,768)` 和 `(256,256,768)` 两种实现。单次 Ultra MMA 的 K 是 96；问题的 K 由调用者提供。[例 89 的类型、对齐与 tile](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L84-L111) · [MMA traits 的 K 与 major](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L4658-L4665)

模板的层级会改变哪些 tile 可用。例如 `N=64` 符合底层 Ultra atom 的 N 粒度，例 89 使用的 collective 只收 CTA N 为 128、192、256。实际运行例 89 还要通过工具链和设备检查，程序会核 CC 是否恰为 10.3，随后核 `can_implement`、执行并与 host GEMM 的输出比较。启用引用实现后还需看到原程序的验证结果，单看退出码可能只经过设备门禁。此页的实证范围是主机布局与离线构建。[atom 门禁](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1901-L1926) · [collective 门禁](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L135-L146) · [host 校验](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L437-L468) · [设备检查](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L552-L571)

<a id="scale-layout"></a>

## 用三个坐标验 scale 的地址

给一个人工问题 `M=128,N=256,K=64,L=1`。SFA 有 128 行，SFB 有 256 行，每行只有 4 个 scale。每个 scale 在 16 个逻辑 K 坐标上广播；行之间还有交错。例 89 分别用 `tile_atom_to_shape_SFA` 与 `tile_atom_to_shape_SFB` 把相同的问题形状映到各自布局。下面用同一 SM103 配置查询元素偏移，足以在分配缓冲区前发现把 B 当作 A、把 scale 当作普通行主序的两类错误。[例 89 构造两侧 layout](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L374-L391) · [SM103 的 shape 与 stride](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm103_blockscaled_layout.hpp#L48-L112)

```cpp
#include <cute/tensor.hpp>
#include <cutlass/detail/sm103_blockscaled_layout.hpp>
#include <cassert>
#include <cstdio>

int main() {
  using Config = cutlass::detail::Sm103BlockScaledConfig<16>;
  auto problem = cute::make_shape(128, 256, 64, 1);
  auto a = Config::tile_atom_to_shape_SFA(problem);
  auto b = Config::tile_atom_to_shape_SFB(problem);
  assert(a(0, 0, 0) == a(0, 15, 0));
  assert(a(0, 16, 0) == 1 && a(1, 0, 0) == 16);
  std::printf("SFA %d, SFB %d\n", int(cute::cosize(a)), int(cute::cosize(b)));
}
```

把上例存为 `scale.cu`，令 `CUTLASS46` 指向上述提交的源码目录。用 `nvcc -std=c++17 -I"$CUTLASS46/include" scale.cu -o scale` 编译并运行 `./scale`，输出 `SFA 512, SFB 1024`。这是本例的物理元素数，每个 UE4M3 元素占 1 B。第一行的下一个分组偏移为 1，相邻一行第一个分组的偏移为 16。程序只执行主机代码。

接原 L20D 算子时，要把每个 FP32 的 K32 scale 拆成两份 K16 scale，按例 89 布局放在两个逻辑组的对应地址，还要检查转换后的数值。用此版 `cutlass::float_ue4m3_t` 在主机将合成的二次幂往返转换，2⁻⁹ 可精确回读，2⁻¹² 回读 0，2⁹ 回读 448。后一种值即使排对位置，也会改变乘积。比较两种实现时，从各自实际编码的输入重算参考，并单独报告转换误差。[L20D 参考算式](../cuda-cpp/b300-mxfp4-gemm.md#reference-check) · [例 89 生成 PTX](../ptx/b300-blockscaled-mma.md#build-target) · [CUTLASS 文件许可](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/LICENSE.txt)

<a id="epilogue"></a>

## 接旧接口时，C 的系数设多少

例 89 的 epilogue 在输出转换前计算 `alpha × dot + beta × C`，命令行默认 `--alpha=1 --beta=0`。历史 CUDA 在有 C 时使用系数 1。用相同、可精确表示的人工输入，若 dot=28，默认例 89 得 28；`--alpha=0.5 --beta=0` 得 14；C 每项为 1 时，`--alpha=0.5 --beta=1` 才得到 15。传入 C 时应保留原输入的值；若历史调用将 C/D 别名，做对照时先保存旧 D 供计算参考，例 89 自带的测试使用独立 C 和 D。默认 host reference 只核本次选择的 alpha/beta 和输入。该例的 CLI 自行生成矩阵，复现人工三值要传入对应的矩阵和 scale。两份输出均在最终 BF16 回写后核全矩阵。[三次整 D 参考](../cuda-cpp/b300-mxfp4-gemm.md#epilogue-oracle) · [例 89 的 CLI 默认值](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L229-L255) · [传给 kernel 的参数](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L411-L428) · [host reference](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L449-L466)

[按编程问题回目录](../../README.md#by-problem)
