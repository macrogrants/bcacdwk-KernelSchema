# E50032　张量入口的输入拒绝条件

先按该 routine 的 rank、dtype、device 与实际 stride 逐个核 host guard。仅要求最后一维 stride=1 与要求整个张量 contiguous 有不同接受集合。用一块 [5,8] 存储取 [:, :4] 得 shape [5,4]、stride [8,1]，可满足前者，不满足标准行主 contiguous。

适用条件为 CUDA C++，按具名调用的 guard/exception；接受该关不保证整个调用可运行。

<a id="contract"></a>

## 输入和验证

分页 KV 检 page_table dtype、有效长度、page_size、head 映射和输出容量；量化 GEMM 另外检查 packed 逻辑 K、scale dtype/shapes 和对齐。一个 guard 通过仍需余下的检查、工具目标和已选实现。

<a id="host-guards"></a>

## FlashInfer 页表、稀疏索引与 dtype

- **DSv4 sparse MLA（FlashInfer `0cb2bc9b`）：** 要求 `head_dim = 512`，头数属于 `{8, 16, 32, 64, 128}`，稀疏索引为 `int32` 且末轴长度 `≥ 128` 并整除 4（例如宽 127 违反下界、130 违反对齐，132 才同时通过这两项）。
- **SM90 `fp8_blockscale_gemm_sm90`：** 要求 `input`/`weight` 为二维且 `K` 对齐 `BLOCK_SIZE`。输入已是 FP8 时，缺少 `input_scale`、scale 为 BF16 或位于不同设备均会被拒；输入为 BF16 时则必须省略 `input_scale`。FP8 输入配 BF16 weight 直接拒绝，满足 `K` 对齐也无法绕过。
- **检索 TSV 条件：** 在 [FlashInfer 分支条件摘录](E50032-flashinfer-guards.tsv) 中先匹配 `operation` 和 `active_branch` 定位执行分支，再读 `test` 与 `expression`；带“拆包或分配后”标记的行须先完成对应赋值后再求值。

<a id="nvfp4-output"></a>

## NVFP4 输出由谁分配，scale 起始行从哪里算？

FlashInfer `0cb2bc9b` 的 TRTLLM-gen paged context / decode 将输出格式与 KV cache 格式分别选择。NVFP4 输出要求 Q 是 FP8 E4M3FN、给定 `o_sf_scale`、`o_sf_vec_size` 为 None 或 16。 两入口随后都以 `o_sf_scale or -1.0` 调 launcher：传 2.0 时实参为 2.0；传 0.0 虽通过非 None 检查，实参会变为 −1.0。decode 的 auto 对 CC major=10 选择 TRTLLM-gen，其他 major 选择 XQA。XQA 会拒绝 NVFP4 输出以及预置或请求 LSE。

| 调用时的 out_dtype / out | 写到哪里，返回什么 |
| --- | --- |
| `"nvfp4"` / None | 新建 packed uint8 data 和 E4M3FN scale，起始行为 0，返回包装它们的 FP4Tensor。 |
| None 或 `"nvfp4"` / FP4Tensor | 解开已有 data、scale 和起始行，补全 dtype 后检查两个缓冲，再返回包着同一对张量的新 FP4Tensor。 |
| `"nvfp4"` / 单独的 uint8 Tensor | 拒绝。data 位宽即使正确，调用仍需配套的 scale 和起始行。 |
| 普通 dtype / None 或 Tensor | 省略两个 SF 参数。输出 dtype 可取 Q.dtype、FP16 或 BF16。省略 dtype 时先取预置 out.dtype，否则用 Q.dtype。新建或复用与 Q 同形状、同设备的普通 Tensor。 |

设 Q 的形状为 `[T,H,D]=[3,8,128]`。data 是 `[T,H,ceil(D/2)] = [3,8,64]`，共 1,536 B。scale 每行宽度须等于 `round_up(H*D//16,4)=64`，新分配取 `round_up(T,128)=128` 行，共 8,192 B。复用也要求行数为 128 的倍数、设备匹配且 `0 ≤ start < rows`、`start+T ≤ rows`。128 行从 125 开始恰好容纳三行，从 126 开始会在 FP4Tensor 构造时被拒。同一起点放进 256 行即可通过容量检查。宽 63 或 65 即使总字节够也不合此形状。start 的单位是 token 行，scale 的内核排布还要遵守 swizzle。[context 输出分支](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4293-L4361) · [decode 输出分支](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L2797-L2864)

<a id="lse-output"></a>

## 没有返回 LSE，调用者的 LSE 缓冲会被填吗？

TRTLLM-gen 的两个入口接受 Q 所在设备上的 FP32 `lse[T,H]`，向 CUDA 传入地址和 token、head 两个**元素** stride。设 out 为上表中选定的输出，调用成功时可分别观察缓冲和 Python 返回值。

| 调用时的 lse | return_lse | 内核收到的 LSE；Python 返回值 |
| --- | --- | --- |
| None | False | 空指针、stride 0/0；out |
| None | True | 新建 FP32 缓冲；(out, 新 lse) |
| 预置 Tensor | False | 填入预置缓冲；out |
| 预置 Tensor | True | 填入预置缓冲；(out, 同一 lse 对象) |

例如先以 NaN 填充预置缓冲，`return_lse=False` 时同步后仍可检查它。原项目用 FP16 工况分别对照四态下的值、对象和工作区边界。该组 LSE 数值测试跳过 FP8 Q 与 NVFP4 O，不能据此量化两者联合输出的误差。[LSE 传参与返回](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4373-L4427) · [预置缓冲测试](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L230-L317)

## 相关条目

[FP8、FP4 与分组 GEMM 的缩放轴](E50007-quantized-gemm-scale-contracts.md) · [attention 形状、类型和编译特化](E50031-attention-kernel-specializations.md)
