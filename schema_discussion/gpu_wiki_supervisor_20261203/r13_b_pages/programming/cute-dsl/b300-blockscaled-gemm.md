# CuTe DSL 的门禁、scale 布局和编译目标

H5 编排读稿。内部合同与 ATH 正式接口材料沿用原受众。

<a id="input-contract"></a>

## 通过 can_implement 要满足哪些条件

4.4.0+cu13 示例从 (L,M或N,ceil(K/VS)) 构造逻辑 scale，以 MN 的 32×4 与 K 方向的四组组织物理块。reference 独立展开 scale 并裁到实际 K。UE8M0/32、AB K-major 是可选路径。在同版实际调用中，UE4M3/32、不对齐 K、M256 与奇数 cluster M、FP4 A 取 M-major 分别被门禁拒绝。

<a id="compile-target"></a>

## 为什么 103f 能过 shape、不能生成本版 atom

同一 M128/VS32 输入先过三种请求目标的 dtype/shape，随后的 SM103MmaMXF4Op 只接受白名单中的 100a/103a，generic 103 与 103f 都报 OpError。相同问题使用独立 C++ 前端能否编译，应查该前端的模块。发行包版本、base/cu13 overlay、用户实际 import 的代码和编译靶分别登记。

<a id="compiled-modules"></a>

## 三个成功模块各自发出什么

在 103a 上，M128 的 VS32 用 scale_vec::2X，VS16 用 ::4X；后者的首个 UTCOMMA.BLOCK16 在自己的 0x2670。M256、cluster(2,1) 的 VS32 发 group::2，首个 UTCOMMA.2CTA 在自己的 0x28d0。对照时分别携带 PTX SHA、cubin SHA 及函数；全部属于离线编译。

DSL 自己的三组 PTX/cubin 对；与例 89 分别取各自对象。[按完整函数和 cubin 核相对偏移](../sass/b300-blockscaled-mma.md#same-cubin)

<a id="pipeline"></a>

## Python 编排怎样落到实际操作

从构造实际 MMA/copy atom 的 helper 下钻，核 CTA group、scale layout 和 shared 描述符。生产者的 barrier、消费者读取与后续 TMEM drain 共享 stage 的生命周期。运行时是否走到这个 kernel，需 wrapper 的有效分发和对应 launch。

[厂商 4.4.0 发行元数据](https://pypi.org/pypi/nvidia-cutlass-dsl/4.4.0/json) · [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/python/CuTeDSL/cute/blackwell/kernel/blockscaled_gemm/sm103_dense_blockscaled_gemm_persistent.py)

编辑原证索引。[r08_a_dsl.tsv](../../../r08_a_dsl.tsv) · [r12_a_frontend.tsv](../../../r12_a_frontend.tsv) · [r12_a_licenses.tsv](../../../r12_a_licenses.tsv)
