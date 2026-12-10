# CuTe DSL · SM103 block-scaled GEMM 先检查哪些参数

<a id="input-contract"></a>

## 运行示例自带的参数检查

本页使用 CUTLASS v4.4.0 的独立 Python 示例（`c213bfdfc1f4ffb156c69d51d07efcf7f367f2fb`）和 CuTe DSL 4.4.0 cu13 包。对 K-major 的 FP4 A/B，连续维需要凑齐 16 B，即 K 为 32 的倍数。示例支持 E8M0 搭配 32 个值一个 scale；其 E4M3 选项要求分组长 16。MMA tile 的 M 取 256 时需 cluster M 为偶数。BF16 且输出取 N-major 时，示例还会检查 N 方向 32 B 的对齐。门禁只检查传入的类型、布局和几何参数。[v4.4.0 源码第 2281–2399 行](https://github.com/NVIDIA/cutlass/blob/c213bfdfc1f4ffb156c69d51d07efcf7f367f2fb/examples/python/CuTeDSL/blackwell/sm103_dense_blockscaled_gemm_persistent.py#L2281-L2399) · [连续维与 can_implement](https://github.com/NVIDIA/cutlass/blob/c213bfdfc1f4ffb156c69d51d07efcf7f367f2fb/examples/python/CuTeDSL/blackwell/sm103_dense_blockscaled_gemm_persistent.py#L2445-L2542)

在 Python 3.12 环境安装 `python -m pip install 'nvidia-cutlass-dsl[cu13]==4.4.0'`，将工作目录切到上述定版仓的 `examples/python/CuTeDSL/blackwell`。下面只导入原示例并调用主机端谓词，输入均为人工选择。其四个结果应为 `True False False False`。[发行包](https://pypi.org/project/nvidia-cutlass-dsl/4.4.0/) · [公开示例的 BSD 文件头](https://github.com/NVIDIA/cutlass/blob/c213bfdfc1f4ffb156c69d51d07efcf7f367f2fb/examples/python/CuTeDSL/blackwell/sm103_dense_blockscaled_gemm_persistent.py#L1-L28)

```python
import cutlass
from sm103_dense_blockscaled_gemm_persistent import Sm103BlockScaledPersistentDenseGemmKernel as Gemm

def accepts(k=768, sf=cutlass.Float8E8M0FNU, tile_m=128):
    return Gemm.can_implement(cutlass.Float4E2M1FN, sf, 32, cutlass.BFloat16,
                              (tile_m, 128), (1, 1), 128, 128, k, 1,
                              "k", "k", "n", False)

print(accepts(), accepts(k=767), accepts(sf=cutlass.Float8E4M3FN), accepts(tile_m=256))
```

<a id="reference-inputs"></a>

## Python 参考读的是什么，c_tensor 写的是什么

示例先生成另存的 FP32 逻辑 `a_ref`、`b_ref`，再为 kernel 构建 A/B 类型的设备张量。逻辑 scale 的参考形状是 `(L,M或N,ceil(K/VS))`；`sfa_ref`、`sfb_ref` 沿 K 展开并裁去尾部。另一路按 128 行和四个 K 分组构成物理块，转换为给 MMA 的 scale 编码。默认参考独立计算 `sum_k((a_ref × sfa_ref) × (b_ref × sfb_ref))`；它从逻辑参考张量取值。kernel 的 `c_tensor` 是结果缓冲区，比较时将其回读为 FP32，BF16 的检查为 `atol=tolerance, rtol=1e-2`。改用有舍入或饱和的新编码时，应另从实际 payload 和 scale 解码重算一次，才可区分量化误差与 kernel 计算误差。[A/B 的参考与设备表示](https://github.com/NVIDIA/cutlass/blob/c213bfdfc1f4ffb156c69d51d07efcf7f367f2fb/examples/python/CuTeDSL/blackwell/sm103_dense_blockscaled_gemm_persistent.py#L2702-L2715) · [scale 的双路径](https://github.com/NVIDIA/cutlass/blob/c213bfdfc1f4ffb156c69d51d07efcf7f367f2fb/examples/python/CuTeDSL/blackwell/sm103_dense_blockscaled_gemm_persistent.py#L2735-L2815) · [实际调用和参考式](https://github.com/NVIDIA/cutlass/blob/c213bfdfc1f4ffb156c69d51d07efcf7f367f2fb/examples/python/CuTeDSL/blackwell/sm103_dense_blockscaled_gemm_persistent.py#L2847-L2869)

这个接口计算缩放后的纯 A×Bᵀ。用人工点积 28，这个例子的算式给 28；历史接口还要求在 alpha=0.5 时输出 14，加上与旧 D 共用存储、初值为 1 的 C 后输出 15。移植后二者要保持同一数学合同，需在最终转 BF16 **之前**应用 alpha 和可选的旧 C。直接对已经转成 BF16 的中间结果再做 epilogue 可能引入额外舍入。CPU 人工题的三个精确整数检查选对了分支；一般输入还须在原容差下独立验证。[L20D 三次完整写回](../cuda-cpp/b300-mxfp4-gemm.md#epilogue-oracle) · [C++ 例 89 的 epilogue](../cute-cpp/b300-blockscaled-gemm-layout.md#epilogue)

<a id="compile-target"></a>

## 参数通过后，能生成哪个目标的指令

同一组人工描述符（M=N=128、K=768、L=1、VS32、cluster 1×1），在 4.4.0 cu13 以前端 `sm_103a` 编译，得到的 PTX ISA 9.1 有 `tcgen05.mma.cta_group::1.kind::mxf4nvf4.block_scale.scale_vec::2X`，同一模块的首个 `UTCOMMA` 位于函数相对偏移 `0x2370`。本次保存的 PTX 第 779 行是组 1 的首个 `scale_vec::2X`，cubin SHA-256 为 `92620c7cb14259330327fe69289f4c53c8995cb3bebf2d12f9aa94627c423218`。改用 `sm_103` 或 `sm_103f` 仍可通过上述几何检查，但实例化 `SM103MmaMXF4Op` 会在发行包 `cutlass/cute/nvgpu/tcgen05/mma.py:321` 触发目标白名单检查，两个请求均在 cubin 生成前被拒。该检查属于这版 Python 前端。此处的成功止于虚拟描述符离线编译，尚缺该示例在目标设备的实际输出。示例源码文件头采用 BSD-3-Clause，4.4.0 wheel 的条款可在安装包的 `nvidia_cutlass_dsl-4.4.0.dist-info/licenses/LICENSE` 查看。[示例选择 VS32/VS16 atom](https://github.com/NVIDIA/cutlass/blob/c213bfdfc1f4ffb156c69d51d07efcf7f367f2fb/examples/python/CuTeDSL/blackwell/sm103_dense_blockscaled_gemm_persistent.py#L1829-L1846) · [同问题的 C++ 工具链结果](../ptx/b300-blockscaled-mma.md#build-target) · [4.4.0 发行元数据](https://pypi.org/pypi/nvidia-cutlass-dsl/4.4.0/json) · [4.4.0 包的许可条款](https://docs.nvidia.com/cutlass/4.4.0/media/docs/pythonDSL/license.html)

[按编程问题回目录](../../README.md#by-problem)
