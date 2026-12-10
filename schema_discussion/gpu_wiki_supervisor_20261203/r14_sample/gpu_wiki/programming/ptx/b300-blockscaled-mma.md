# PTX · 用例 89 验证 SM103 的 block-scaled MMA

<a id="build-target"></a>

## 让 PTX 和 cubin 来自同一个输入

问题是“这版编译器到底为这份 CUDA 输入生成了什么”。例 89 的两个配置调用 CuTe 的 SM103 Ultra atom。VS16 单 CTA 分支在定版头文件第 1937 行使用 `tcgen05.mma.cta_group::1.kind::mxf4nvf4.block_scale.block16`，双 CTA 分支在第 2006 行使用 `cta_group::2`。形状、分组大小、源操作数与累加类型应先从调用方的实际实例恢复。[例 89 的类型与 tile](../cute-cpp/b300-blockscaled-gemm-layout.md#example-89) · [单 CTA atom](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1921-L1941) · [双 CTA atom](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1990-L2010)

取干净的 CUTLASS `e8ecfad75b44d1ad56264f5001d877e9e47fe080`。在可写的临时目录执行下列 Bash，`CUTLASS46` 填该源码目录的绝对路径。核过的 Linux x86-64 工具为 nvcc / ptxas 13.1.115。显式产出 PTX，并把刚生成的那个文件作为 ptxas 的唯一输入；这样可从反汇编一直查回编译目标。命令无需 GPU。[例 89 固定源码](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu)

```bash
git -C "$CUTLASS46" rev-parse HEAD
nvcc --version
ptxas --version
target=103a
src="$CUTLASS46/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu"
nvcc -std=c++17 --expt-relaxed-constexpr --expt-extended-lambda \
    -I"$CUTLASS46/include" -I"$CUTLASS46/tools/util/include" -I"$CUTLASS46/examples/common" \
    -arch="compute_$target" -ptx "$src" -o "$target.ptx" &&
  ptxas -arch="sm_$target" -O3 "$target.ptx" -o "$target.cubin" &&
  cuobjdump --dump-sass "$target.cubin" > "$target.sass"
```

`103a.ptx` 的头是 `.version 9.1`、`.target sm_103a`。组 1 的首处 block16 在第 4523 行，组 2 在第 12515 行，各自在自己的 entry 内有八处。保存 PTX、cubin、完整函数名，接下来就能查出同一函数的机器指令偏移。[查两份函数的 SASS](../sass/b300-blockscaled-mma.md#same-cubin)

同一命令分别把 `target` 改为 `103f`、`103`，并使用各自的输出文件。13.1.115 的 `compute_103f → sm_103f` 同样生成完整例 89 的两个 block16 函数，cubin SHA-256 为 `5bedcfb5dc16cec5e69afd4851d79d8f08eb56a44bcfdd9c4fa889091c9f783c`。通用 `compute_103` 在 nvcc 的 PTX 验证阶段报告 16 处 MMA 不受支持，没有成功的 cubin。PTX ISA 的 Matrix Shape Target ISA Note 对 K96 单列 `sm_103a`；上面的 family 结果只证实这一工具版本能汇编该对象。要确认目标卡正确性还需实际运行例 89 的 host-reference 比较。Python 4.4.0 另有自己的架构门禁。[PTX ISA 9.1 的 K96 注记](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#tcgen05-matrix-shape-target-isa-note) · [CuTe DSL 实际门禁](../cute-dsl/b300-blockscaled-gemm.md#compile-target)

[按编程问题回目录](../../README.md#by-problem)
