# E50018　CUTLASS 原生 API 的模板与失败谓词

遇到 static_assert 时先把失败特化的 target、dtype、layout、tile、alignment 填到原谓词。某条 atom 接受只能证实该层几何或类型合法，collective、epilogue 或设备入口仍可拒绝。例如 F16/BF16 M128/N24 的单 CTA SS 接受几何，同形 TS 要 N 为 16 的倍数。

适用条件为 CUDA C++，调用者具名特化/具体实现分支；构建通过只证编译。

<a id="contract"></a>

## 输入和验证

Runtime 的 can_implement 还需核指针实际对齐和 leading dimension。用一次只改一个参数的合法/非法对照定位层级，编译失败与 kernel 未注册要分开。

<a id="mx-input-pair"></a>

## MX 混合精度允许哪几种 A/B 配对

该 CUTLASS builder 的 MX_F4F6F8 分支用 UE8M0 作为 scale。A、B 可以同时使用运行时选择的 FP4/FP6/FP8 标签；也可以两者均取编译期类型，各自在 E2M1、E2M3、E3M2、E4M3、E5M2 中选。静态 E4M3 A 配动态 FP4 B 不符合这两组选择，静态 E4M3 × E2M1 满足此项，后面仍要核布局、scale vector 和 schedule。不同 CUTLASS 修订在 SM1xx 的共用 builder 或早期 SM100 builder 中施加此项约束。

<a id="activation"></a>

## fpA/intB 分发为何拒绝 FP8 激活

在固定 FlashInfer 的 TensorRT-LLM 适配器中，半精度和 float 可通过此检查；ENABLE_BF16 打开时再允许 __nv_bfloat16，且此分支内同时定义 ENABLE_FP8 才列入 __nv_fp8_e4m3。仅开启 FP8 而 BF16 分支未启用时，实际编译走 half/float 的 else 分支。此处限制 activation，不能据此断言某个 weight 类型或当前设备已执行。

<a id="radix"></a>

## 自定义 radix 分解能返回空字段元组吗

CUB 的 for_each_member_impl 要求 tuple 至少有一个成员，即 sizeof...(Ts) 非零。digit extractor 随后以反向下标序列访问成员，从最低有效字段向最高有效字段处理；单字段可通过非空检查，空元组在实例化时拒绝。

<a id="async-memory"></a>

## 异步分配的资源属性需要什么

cuda::__uninitialized_async_buffer 的属性包必须至少含一个 execution-space property。该类把属性传给类型擦除的 memory resource，并保存 stream、元素数和 alignof(T)；仅从元素类型无法决定资源可在哪个空间访问。

<a id="wmma-70-73"></a>

## 历史 SM70 WMMA · FP16 操作数

归档 Doxygen 内嵌头中的 SM70 FP16 WMMA 模板仅允许 `M×N×K` 为 `16×16×16`、`8×32×16` 或 `32×8×16`。`8×32×16` 合法；原报错文案误将中间形状印为 `8×328×16`，实际谓词比较的是 `N=32`。

<a id="wmma-72-70"></a>

## 历史 SM72 WMMA · 有符号 INT8 操作数

同版归档头的 SM72 有符号 INT8 WMMA 模板采用相同形状谓词：仅允许 `16×16×16`、`8×32×16` 或 `32×8×16`，报错文案同样将 `8×32×16` 误印为 `8×328×16`（实际比较 `N=32`）。

<a id="wmma-72-150"></a>

## 历史 SM72 WMMA · 无符号 INT8 操作数

同版归档头的 SM72 无符号 INT8 WMMA 模板同样仅允许 `16×16×16`、`8×32×16` 或 `32×8×16`，报错文案存在相同的 `8×328×16` 笔误（实际比较 `N=32`）。

<a id="predicates"></a>

## 具名实现的准入与分支

| 具名接口或字段 | 判断 | 谓词 | 结果 |
| --- | --- | --- | --- |
| `DTypeQKAccum_D` | 真 / 假的类型 | `USE_FP16_QK_REDUCTION && std::is_same_v<DTypeQ_D,half>` | `half / float` |
| `PackedQuantizedType` | 真 / 假的类型 | `std::is_same_v<T,float>` | `float / float2 @ trtllm_allreduce_fusion` |
| `QuantizedPackedType` | 真 / 假的类型 | `ELTS_PER_THREAD == 8` | `float2 / float @ trtllm_mnnvl_allreduce` |

## 相关条目

[布局、形状和访问的编译失败](../cute-cpp/E60013-compile-time-layout-predicates.md) · [CUTLASS 构建目标、候选与注册](E50017-cutlass-kernel-registration-and-targets.md)
