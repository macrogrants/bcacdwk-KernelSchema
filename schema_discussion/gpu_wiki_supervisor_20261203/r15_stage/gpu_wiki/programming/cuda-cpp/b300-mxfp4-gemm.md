# L20D 上的 MXFP4 GEMM 怎样接输入、验输出

本页的冻结候选、证书及历史输入定位面向已有原包权限的读者；CPU 例中的字节与尺寸为人工选择。原运行设备报告为 `NVIDIA L20D`，CC 10.3，构建记录为 `10.3a`。这里的 L20D 是现有算子包的设备原名和本任务的检索入口。公开报告的 B300 SXM6 AC 有自己独立的板型依据。[设备身份](../../hardware/nvidia/B300_hardware_datasheet.md#identity)

<a id="input-contract"></a>

## 从一个字节还原两个乘数

逻辑上 A 有 M 行、B 有 N 行，两者的最后一维都是 K。每个操作数传一对张量，热入口会为非连续的 payload 和 scale 建立连续副本。payload 以字节存 E2M1，形状分别是 `(M,K/2)`、`(N,K/2)`。逻辑位置 k 取自第 `k//2` 个字节，偶数取低 4 位，奇数取高 4 位。输入工厂将字节视作 int8，解码时以无符号位型读取。每行沿 K 每 32 个元素共享一个 scale，A、B 各有形状 `(M,K/32)`、`(N,K/32)` 的 FP32 scale。量化时存的 UE8M0 指数字节已经转换成二的幂，ABI 收到的是转换后的浮点数。

对输出位置 `(i,j)`，沿 k 累加解码并乘各自 scale 后的 `A[i,k] × B[j,k]`，再乘实参 alpha（省略时为 1），加可选 C。参考路径在 FP32 中做这些运算，最后转为 D 的 dtype；其 `forward` 写回 D 并返回 `None`。原候选要求 BF16 的 D。检查调用结果时读取传入的 D；若 C 与 D 共用存储，先保存原 C 供参考计算。

原有权读者可在 KernelSchema 固定提交 `448ab852500e244b07dff024418c27e6d097f320`，算子目录 `kernel_wiki/aka-cuda-operators-20261030/operators/gemm/dense/mxfp4_gemm/`，回查 `problem/input.py:40–63,73–89` 和 `problem/reference.py:4–39`。若改用库例 89，先处理不同的分组长度、scale 类型和物理排布。[例 89 的 scale 坐标与可表示范围](../cute-cpp/b300-blockscaled-gemm-layout.md#scale-layout)

| 原文、实作或模型怎样限定这个判断 | 回源 |
|---|---|
| <a id="source-h1-case-p8-11"></a>原输入产生 byte-packed E2M1（低 nibble 在前）与每 32 元素一组的 scale；ABI 把量化时的 UE8M0 exponent 转为 FP32 powers of two。 A(M,K),B(N,K)；reference 按 LUT、重复的 scales、A@B.T、可选 alpha/C、最终 dtype 转换。；H1 仅定位；不把 FP32 scale ABI 称为 DSL 的原生 FP8 factor buffer | `../../kernel_wiki/aka-cuda-operators-20261030/operators/gemm/dense/mxfp4_gemm/problem/input.py#L75 &#124; ../../kernel_wiki/aka-cuda-operators-20261030/operators/gemm/dense/mxfp4_gemm/problem/reference.py#L5` |
| <a id="source-e01-nvf4-cublaslt"></a>mean_kernel_time_us 28.072534 us cublaslt NVFP4 4096³×1; scale CUDA_R_8F_UE4M3 (VEC16_UE4M3) 16 elements; packed E2M1; FP32 output; same operands; alpha=1 beta=0; CUDA graph 5 warmups/20 samples, 3 repetitions; PASS &#124; 独立 NVFP4 测量；H1 case 0 MXFP4/UE8M0 树和性能另列 | [固定原来源](https://github.com/Antoniomv7/gb300-microbench/tree/b6d72b970142dbed778212e25b1e73cb0abf3a38) |

<a id="reference-check"></a>

## 在 CPU 上先抓出半字节或分组错误

下面是一行 A 和一行 B 的自写人工题，K=64。前 32 项的乘积正负抵消，第二组只有前两项非零。Python 3 标准库即可运行。中间的断言能抓住 A、B 同时颠倒相邻半字节的错误，这种错误可能碰巧保留点积。

```python
def decode(packed, scales):
    magnitude = (0, 0.5, 1, 1.5, 2, 3, 4, 6)
    result = []
    for k in range(2 * len(packed)):
        nibble = (packed[k // 2] >> (4 * (k % 2))) & 15
        sign = -1 if nibble & 8 else 1
        result.append(sign * magnitude[nibble & 7] * scales[k // 32])
    return result

a = decode([0xA2] * 16 + [0x42] + [0] * 15, [1, 2])
b = decode([0x22] * 16 + [0x52] + [0] * 15, [1, 2])
assert a[31:34] == [-1, 2, 4] and b[31:34] == [1, 2, 6]
dot = sum(x * y for x, y in zip(a, b))
assert dot == 28 and 0.5 * dot + 1 == 15
```

这个结果 15 在 BF16 中可精确表示。一行 K=64 的人工题可以检查解码；它的 N=1，无法通过冻结候选的 N 门禁。

| 原文、实作或模型怎样限定这个判断 | 回源 |
|---|---|
| <a id="source-nv-cpp-p26"></a>该例以每次乘加 2 FLOP，用 2×M×N×K/1e9 除以秒（batch 固定 1）；未额外计 scale、访存或 epilogue。老 Toolkit、错误 CC、缺编译宏时存在 0 退出而未执行 kernel 的路径。 这给出算子算术强度分子的约定。B300 数据表单行未给其标定 kernel、operand form、FMA 计法或时钟；验证还应看实际 launch 和 reference。 | [固定原来源](https://github.com/NVIDIA/cutlass/blob/59b61c606fe7aa4d33e60d3e6352cbfde98361c3/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L253-L258) |
| <a id="source-h1-case-p8-10"></a>固定 H1 case 0 的 K 满足 /32 与 /256、未整除 96；N 满足 /128，M 有 128 行尾块。DSL 4.4.0 在 AB=K-major/C=N-major、UE8M0/32、BF16 的参数门禁接受这组尺寸。 1CTA M128/cluster1 与 2CTA M256/cluster2；具体维度、输入、输出仅按授权回原库查。；本轮未以私有 case 对第三方示例编译或复跑；几何尾块与数值正确性不同 | `../../kernel_wiki/aka-cuda-operators-20261030/operators/gemm/dense/mxfp4_gemm/problem/shape_cases.json#0 &#124; https://github.com/NVIDIA/cutlass/blob/c213bfdfc1f4ffb156c69d51d07efcf7f367f2fb/examples/python/CuTeDSL/blackwell/sm103_dense_blockscaled_gemm_persistent.py#L2472` |

<a id="epilogue-oracle"></a>

## 整个 D 应该是 28、14 还是 15

用公开人工尺寸 `M=129,N=128,K=256`，把上面的 A 行复制 129 次、B 行复制 128 次，沿 K 补零。第 129 行跨过第一个 128 行的块。每个点积仍为 28。让 alpha、C 依次改变，预期整个 D 的 **16,512 个 BF16 元素**分别等于 28、14、15。第三组让 C 和初值为 1 的 D 指向同一张量，期望读取的是覆盖前的 1。

已有权限的读者在固定提交的算子目录执行下列代码。只需 CPU 版 PyTorch；它运行原 `problem/reference.py` 的正常 `Model.forward`。三组分别构造新 D。

```python
import runpy
import torch

oracle = runpy.run_path("problem/reference.py")["Model"]()
def operand(rows, first, second):
    packed = torch.tensor([first] * 16 + [second] + [0] * 111, dtype=torch.uint8)
    scales = torch.tensor([1., 2.] + [1.] * 6)
    return packed.repeat(rows, 1).view(torch.int8), scales.repeat(rows, 1)

a, b = operand(129, 0xA2, 0x42), operand(128, 0x22, 0x52)
for alpha, add_old_d, expected in [(None, False, 28), (0.5, False, 14), (0.5, True, 15)]:
    d = torch.ones((129, 128), dtype=torch.bfloat16)
    result = oracle(a, b, d, c=d if add_old_d else None, alpha=alpha)
    assert result is None and torch.equal(d, torch.full_like(d, expected))
    print(expected, d.numel())
```

要在原 GPU 环境核新候选，从 `problem/shape_cases.json` 的 `["0"]["input_kwargs"]` 取参数，对参考与候选各调用一次 `problem/input.py::make(shape, seed=seed, device="cuda")`。同一 seed 配两套独立输入，按工况在每套内部保留 C/D 别名，分别调用 `problem/reference.py::Model()(**inputs)` 和 `candidate/solution.py::Model()(**inputs)`，读取写回的 D。按 `problem/metadata.json` 的 `benchmark_contract.correctness_tolerances.default` 对整个 D 核绝对容差、相对容差和允许的差异比例。上面的 CPU 原参考已实跑，改过的候选上板结果仍需自己的正确性记录。[例 89 怎样设置 alpha/beta](../cute-cpp/b300-blockscaled-gemm-layout.md#epilogue) · [DSL 的纯乘积及参考来源](../cute-dsl/b300-blockscaled-gemm.md#reference-inputs)

<a id="dispatch"></a>

## 怎样证明这个候选运行过

正常调用 `candidate/solution.py:41–55` 的 `Model.forward(a,b,d,c=...,alpha=...)`，已绑定的扩展函数 `mxfp4_forward` 直接写回 D。看固定树 `candidate/kernel.cu:366–413`。A/B 的四个输入缓冲区会按需转连续，D 必须已连续；传 C 时，它须与 D 同形状、同 dtype 且连续。热入口将省略的 alpha 置 1，省略的 C 通过空加数指针传给 native 分支。这里有三种以 K 表示的约束：

| 想决定什么 | 这个候选如何判断 |
|---|---|
| 第 k 个值要取哪个 scale？ | K32 是逻辑分组长。第 k 个值使用本行第 `k//32` 个 FP32 scale；每个组覆盖 32 个值，即 16 个 packed 字节。 |
| 形状能否进入冻结实现？ | 令 `K2=K/2` 为每行 packed 字节数。入口检查 `M≥1, N%128==0, K%64==0, K2%16==0`，两侧 scale 形状应为 `(M,K/32)`、`(N,K/32)`，D 为 BF16 的 `(M,N)`。例如 N=128 时 K=32 在此拒绝。 |
| 在 CC 10.x 上会走哪支？ | 入口通过后，native 分支要求 `cc_major≥10, K%256==0, N%128==0`。同样 N=128，K=64 会进先解量化的 fallback；K=256 在上述设备和其余参数合法时选 native。这是对冻结代码的分派判断。 |

原 case 0 的 M 有 128 行尾块，K 可被 256 整除，除以 96 有余数；96 属另一库例的单次 MMA。历史 CSV 的 case 0 有明确的 `mxf4_gemm_kernel` launch，固定候选单、双 CTA 的代码位置在 `candidate/tcgen05_kernels.cuh:52,138`。[例 89 的三层形状](../cute-cpp/b300-blockscaled-gemm-layout.md#example-89)

将 `performance/CERTIFIED_BEST.json` 的原始字节 SHA-256 对上 `performance/SELECTION.json` 的 `certificate_sha256`，再核证书的 `tree`、选择记录的 `candidate_tree`、`performance/ncu/result.json` 的 `formal_candidate_tree` 三者相等。证书 `fixed.full_pass` 和 `domain.full_pass` 都为真。它们证实这份冻结候选的原验收；profile 来自另一次执行。具体输入、时长与部署标识由原有权读者在该包内查看。历史模块与行表缺失，指令级问题可在独立公开原件练习。[同候选的 NCU 窗口](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#launch) · [公开报告的源码与 PC](../sass/b300-blockscaled-mma.md#report-source)

[按编程问题回目录](../../README.md#by-problem)

[返回 GPU Wiki 目录](../../README.md#by-problem)

| 原文、实作或模型怎样限定这个判断 | 回源 |
|---|---|
| <a id="source-h1-case-p8-12"></a>匹配原 case0 正确性证书、NCU 具名 mxf4_gemm_kernel 与可走的 native dispatch；该源的单/双 CTA 两条内联均写 kind::mxf4.block_scale.block32。 内建条件 cc major>=10、K%256、N%128；调用者还校验 ABI。历史环境 nvcc 13.1.115、编译目标 10.3a，设备原报 NVIDIA L20D CC10.3。；原报告无原模块 cubin/PC，不能把本轮 DSL 的 UTCOMMA PC 指给历史 launch | `../../kernel_wiki/aka-cuda-operators-20261030/operators/gemm/dense/mxfp4_gemm/candidate/kernel.cu#L327 &#124; ../../kernel_wiki/aka-cuda-operators-20261030/operators/gemm/dense/mxfp4_gemm/candidate/tcgen05_kernels.cuh#L52 &#124; ../../kernel_wiki/aka-cuda-operators-20261030/operators/gemm/dense/mxfp4_gemm/candidate/tcgen05_kernels.cuh#L138` |
