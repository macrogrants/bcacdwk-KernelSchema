# PORTABLE · 输入与测试条件（49）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-71cb862fad3a4"></a> `_check_group_gemm_fp8_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 `scale_major_mode` 不属于 `['MN', 'K']`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7137)

<a id="rule-a17678a61eac2"></a> `_check_group_gemm_mxfp8_mxfp4_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 `(非（is_sm12x_supported(a.device)）) and (mma_sm not in [1, 2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7373)

<a id="rule-89a02865d6a60"></a> `_check_group_gemm_mxfp8_mxfp4_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 `(非（is_sm12x_supported(a.device)）) and (tile_k not in [128, 256])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7381)

<a id="rule-e2687ff5fd8fc"></a> `_check_group_gemm_mxfp8_mxfp4_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 `(非（is_sm12x_supported(a.device)）) and (tile_m not in [128])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7375)

<a id="rule-481fd0ca8ebec"></a> `_check_group_gemm_mxfp8_mxfp4_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 `(非（is_sm12x_supported(a.device)）) and (tile_n not in [64, 128, 192, 256])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7377)

<a id="rule-22e0c67fcca0b"></a> `_check_group_gemm_mxfp8_mxfp4_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 `a.dtype` 不属于 `[torch.float8_e4m3fn, torch.float8_e5m2]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7348)

<a id="rule-3d927d55f82a6"></a> `_check_group_gemm_mxfp8_mxfp4_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 `a.shape[1]` 不等于 `k`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7407)

<a id="rule-8eb4bbaddafbb"></a> `_check_group_gemm_mxfp8_mxfp4_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 `a_scale.dtype` 不等于 `torch.uint8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7354)

<a id="rule-caf2fad5392c4"></a> `_check_group_gemm_mxfp8_mxfp4_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 `b.dtype` 不等于 `torch.uint8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7352)

<a id="rule-b88a2e25680cc"></a> `_check_group_gemm_mxfp8_mxfp4_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 `b.shape[0]` 不等于 `num_groups`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7398)

<a id="rule-bc01ef7a8435a"></a> `_check_group_gemm_mxfp8_mxfp4_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 `b_scale.dtype` 不等于 `torch.uint8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7356)

<a id="rule-997ffd739c486"></a> `_check_group_gemm_mxfp8_mxfp4_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 `k % align_k` 不等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7416)

<a id="rule-755e784db67ab"></a> `_check_group_gemm_mxfp8_mxfp4_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 `m_indptr.dtype` 不等于 `torch.int32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7358)

<a id="rule-97ad5c64d57ef"></a> `_check_group_gemm_mxfp8_mxfp4_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 `n % align_n` 不等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7414)

<a id="rule-369abba4f6e04"></a> `_check_group_gemm_mxfp8_mxfp4_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 `out_dtype` 不属于 `[torch.bfloat16, torch.float16]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7392)

<a id="rule-528fe58872235"></a> `_check_group_gemm_mxfp8_mxfp4_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 `swap_ab` 不属于 `[True, False]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7360)

<a id="rule-edcf24e26b38d"></a> `_check_group_gemm_mxfp8_mxfp4_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 （`is_sm12x_supported(a.device)`） 且 （`mma_sm` 不属于 `[1]`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7364)

<a id="rule-30cf98d47ca70"></a> `_check_group_gemm_mxfp8_mxfp4_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 （`is_sm12x_supported(a.device)`） 且 （`tile_k` 不属于 `[128]`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7370)

<a id="rule-8b75af71cdf86"></a> `_check_group_gemm_mxfp8_mxfp4_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 （`is_sm12x_supported(a.device)`） 且 （`tile_m` 不属于 `[128]`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7366)

<a id="rule-6df936dff4bea"></a> `_check_group_gemm_mxfp8_mxfp4_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 （`is_sm12x_supported(a.device)`） 且 （`tile_n` 不属于 `[32, 64, 128]`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7368)

<a id="rule-14314ef9d9364"></a> `_check_group_gemm_mxfp8_mxfp4_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 （`out` 对象不同于 `None`） 且 （`out.dtype` 不等于 `out_dtype`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7423)

<a id="rule-8dfc3df409824"></a> `_check_group_gemm_mxfp8_mxfp4_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 （`out` 对象不同于 `None`） 且 （`out.shape` 不等于 `out_shape`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7421)

<a id="rule-255a4f5081bb9"></a> `_check_group_gemm_nvfp4_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 `a.dtype` 不属于 `[torch.uint8]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7588)

<a id="rule-f92eaf31e530b"></a> `_check_group_gemm_nvfp4_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 `a.shape[1] * 2` 不等于 `k`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7661)

<a id="rule-fc8b1f2fa9fd2"></a> `_check_group_gemm_nvfp4_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 `a_scale.device` 不等于 `a.device`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7648)

<a id="rule-0046b3694c15b"></a> `_check_group_gemm_nvfp4_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 `a_scale.dtype` 不等于 `torch.uint8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7592)

<a id="rule-463704f21fd2a"></a> `_check_group_gemm_nvfp4_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 `b.device` 不等于 `a.device`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7644)

<a id="rule-282fc3f6f1517"></a> `_check_group_gemm_nvfp4_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 `b.dtype` 不等于 `torch.uint8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7590)

<a id="rule-9d9ccddc7b892"></a> `_check_group_gemm_nvfp4_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 `b.shape[0]` 不等于 `num_groups`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7638)

<a id="rule-87a28304da948"></a> `_check_group_gemm_nvfp4_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 `b_scale.device` 不等于 `b.device`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7652)

<a id="rule-ecc190801438d"></a> `_check_group_gemm_nvfp4_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 `b_scale.dtype` 不等于 `torch.uint8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7594)

<a id="rule-216f36e805a04"></a> `_check_group_gemm_nvfp4_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 `k % align_k` 不等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7670)

<a id="rule-eb08cf21dc98b"></a> `_check_group_gemm_nvfp4_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 `m_indptr.dtype` 不等于 `torch.int32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7596)

<a id="rule-e4b1c96dc6424"></a> `_check_group_gemm_nvfp4_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 `n % align_n` 不等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7668)

<a id="rule-40c3ee1865eca"></a> `_check_group_gemm_nvfp4_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 `out_dtype` 不属于 `[torch.bfloat16, torch.float16]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7619)

<a id="rule-247f40ef203d0"></a> `_check_group_gemm_nvfp4_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 `swap_ab` 不属于 `[True, False]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7608)

<a id="rule-1f058402cfe5f"></a> `_check_group_gemm_nvfp4_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 `tile_k` 不属于 `[128, 256]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7606)

<a id="rule-8514ac06a1d4a"></a> `_check_group_gemm_nvfp4_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 `tile_m` 不属于 `[128]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7602)

<a id="rule-3a08f05c8fc79"></a> `_check_group_gemm_nvfp4_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 `tile_n` 不属于 `[32, 64, 128]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7604)

<a id="rule-a21555233df0d"></a> `_check_group_gemm_nvfp4_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 （`alpha` 对象不同于 `None`） 且 （`alpha.device` 不等于 `a.device`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7629)

<a id="rule-e531e7dea1b0e"></a> `_check_group_gemm_nvfp4_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 （`alpha` 对象不同于 `None`） 且 （`alpha.dtype` 不等于 `torch.float32`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7598)

<a id="rule-5fea23e195731"></a> `_check_group_gemm_nvfp4_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 （`alpha` 对象不同于 `None`） 且 （`alpha.dtype` 不等于 `torch.float32`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7627)

<a id="rule-052bcf15338e3"></a> `_check_group_gemm_nvfp4_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 （`alpha` 对象不同于 `None`） 且 （（`alpha.numel()` 不等于 `0`） 且 （`alpha.shape` 不等于 `(num_groups,)`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7633)

<a id="rule-484e6aab23a26"></a> `_check_group_gemm_nvfp4_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 （`out` 对象不同于 `None`） 且 （`out.dtype` 不等于 `out_dtype`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7677)

<a id="rule-1efa5e4861a90"></a> `_check_group_gemm_nvfp4_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 （`out` 对象不同于 `None`） 且 （`out.shape` 不等于 `out_shape`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7675)

<a id="rule-fa7e6116263f2"></a> `_check_m_grouped_fp8_gemm_nt_masked_problem_size`。抛出 `ValueError` 的分支条件为 `a.dtype` 不等于 `torch.float8_e4m3fn`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L1519)

<a id="rule-ac3cafdf2204f"></a> `_check_m_grouped_fp8_gemm_nt_masked_problem_size`。抛出 `ValueError` 的分支条件为 `b.dtype` 不等于 `torch.float8_e4m3fn`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L1521)

<a id="rule-fa11011036e7d"></a> `_check_m_grouped_fp8_gemm_nt_masked_problem_size`。抛出 `ValueError` 的分支条件为 `d.dtype` 不等于 `torch.bfloat16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L1523)

<a id="rule-17fe2c98831aa"></a> `_check_m_grouped_fp8_gemm_nt_masked_problem_size`。抛出 `ValueError` 的分支条件为 `get_major_type_cd(d)` 不等于 `MajorTypeCD.NMajor`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L1529)

<a id="rule-d52c5a96e5425"></a> `_check_m_grouped_fp8_gemm_nt_masked_problem_size`。抛出 `ValueError` 的分支条件为 `major_a` 不等于 `MajorTypeAB.KMajor`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L1485)

<a id="rule-423c237215812"></a> `_check_m_grouped_fp8_gemm_nt_masked_problem_size`。抛出 `ValueError` 的分支条件为 `major_b` 不等于 `MajorTypeAB.KMajor`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L1487)

<a id="rule-609b80d3673b7"></a> `_check_m_grouped_fp8_gemm_nt_masked_problem_size`。抛出 `ValueError` 的分支条件为 `masked_m.dtype` 不等于 `torch.int32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L1525)

<a id="rule-7f7186ae987d9"></a> `_check_m_grouped_fp8_gemm_nt_masked_problem_size`。抛出 `ValueError` 的分支条件为 以下条件不成立（`masked_m.is_contiguous()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L1490)

<a id="rule-d99d9e6857688"></a> `_check_m_grouped_fp8_gemm_nt_masked_problem_size`。抛出 `ValueError` 的分支条件为 （`expected_m` 不超过 `0`） 或 （`m` 不超过 `0`） 或 （`n` 不超过 `0`） 或 （`k` 不超过 `0`） 或 （`num_groups` 不超过 `0`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L1515)

<a id="rule-41e95228ff808"></a> `_check_m_grouped_fp8_gemm_nt_masked_problem_size`。抛出 `ValueError` 的分支条件为 （`m` 不等于 `m_`） 或 （`n` 不等于 `n_`） 或 （`k` 不等于 `k_`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L1511)

<a id="rule-f41da02f17f81"></a> `_check_m_grouped_fp8_gemm_nt_masked_problem_size`。抛出 `ValueError` 的分支条件为 （`num_groups` 不等于 `num_groups_`） 或 （`num_groups` 不等于 `num_groups__`） 或 （`num_groups` 不等于 `num_groups___`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L1507)

<a id="rule-e895ca14557d5"></a> `_check_mm_bf16_problem_size`。抛出 `ValueError` 的分支条件为 `a.dtype` 不等于 `torch.bfloat16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L439)

<a id="rule-cf08bd680ea87"></a> `_check_mm_bf16_problem_size`。抛出 `ValueError` 的分支条件为 `b.dtype` 不等于 `torch.bfloat16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L443)

<a id="rule-3557024eb1fdd"></a> `_check_mm_bf16_problem_size`。抛出 `ValueError` 的分支条件为 （`bias` 对象不同于 `None`） 且 （`bias.dtype` 不等于 `torch.bfloat16`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L448)

<a id="rule-6bc5e9c3c165a"></a> `_check_mm_bf16_problem_size`。抛出 `ValueError` 的分支条件为 （`out` 对象不同于 `None`） 且 （`out.device` 不等于 `a.device`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L458)

<a id="rule-aa5f860859397"></a> `_check_mm_bf16_problem_size`。抛出 `ValueError` 的分支条件为 （`out` 对象不同于 `None`） 且 （`out.dtype` 不等于 `out_dtype`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L462)

<a id="rule-d1404bcf6c701"></a> `_check_mm_bf16_problem_size`。抛出 `ValueError` 的分支条件为 （`out` 对象不同于 `None`） 且 （`out.shape` 不等于 `(a.shape[0], b.shape[1])`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L454)

<a id="rule-45be058b2ddbb"></a> `_check_mm_fp4_problem_size`。抛出 `ValueError` 的分支条件为 `a.shape[1]` 不等于 `b.shape[0]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L5357)

<a id="rule-d16ecf5f271f6"></a> `_check_mm_fp4_problem_size`。抛出 `ValueError` 的分支条件为 `out_dtype` 不属于 `(torch.bfloat16, torch.float16)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L5382)

<a id="rule-52bca76c6df28"></a> `_check_mm_fp4_problem_size`。抛出 `ValueError` 的分支条件为 （`a.dtype` 不属于 `{torch.uint8, get_native_fp4_dtype()}`） 或 （`b.dtype` 不属于 `{torch.uint8, get_native_fp4_dtype()}`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L5364)

<a id="rule-7557953cc3731"></a> `_check_mm_fp4_problem_size`。抛出 `ValueError` 的分支条件为 （`a.ndim` 不等于 `2`） 或 （`b.ndim` 不等于 `2`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L5355)

<a id="rule-9c45cc716072e"></a> `_check_mm_fp4_problem_size`。抛出 `ValueError` 的分支条件为 （`a_descale.dtype` 不属于 `{torch.float8_e4m3fn, torch.uint8}`） 或 （`b_descale.dtype` 不属于 `{torch.float8_e4m3fn, torch.uint8}`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L5372)

<a id="rule-d9ff37153da4f"></a> `_check_mm_fp4_problem_size`。抛出 `ValueError` 的分支条件为 （`alpha` 对象不同于 `None`） 且 （`alpha.dtype` 不等于 `torch.float`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L5377)

<a id="rule-8bf0db2a9dbcb"></a> `_check_mm_fp4_problem_size`。抛出 `ValueError` 的分支条件为 （`alpha` 对象不同于 `None`） 且 （`alpha.numel()` 不等于 `1`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L5379)

<a id="rule-30b2a357b0d5d"></a> `_check_mm_fp4_problem_size`。抛出 `ValueError` 的分支条件为 （`use_nvfp4`） 且 （`block_size` 不等于 `16`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L5388)

<a id="rule-79723ac9b841b"></a> `_check_mm_fp4_problem_size`。抛出 `ValueError` 的分支条件为 （以下条件不成立（`use_nvfp4`）） 且 （`block_size` 不等于 `32`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L5390)

<a id="rule-071c95886a8d0"></a> `_check_mm_mxfp8_problem_size`。抛出 `ValueError` 的分支条件为 `(非（a_descale.ndim == 1）) and (a_descale.ndim == 2) and (a.shape[1] % sf_vec_size != 0)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4233)

<a id="rule-aab76919ae9d1"></a> `_check_mm_mxfp8_problem_size`。抛出 `ValueError` 的分支条件为 `(非（a_descale.ndim == 1）) and (a_descale.ndim == 2) and (a_descale.shape != expected_shape)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4239)

<a id="rule-3c681c529373e"></a> `_check_mm_mxfp8_problem_size`。抛出 `ValueError` 的分支条件为 `(非（a_descale.ndim == 1）) and (非（a_descale.ndim == 2）)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4244)

<a id="rule-bdbff984bfca6"></a> `_check_mm_mxfp8_problem_size`。抛出 `ValueError` 的分支条件为 `(非（b_descale.ndim == 1）) and (b_descale.ndim == 2) and (b.shape[0] % sf_vec_size != 0)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4257)

<a id="rule-86acc21a1e1bd"></a> `_check_mm_mxfp8_problem_size`。抛出 `ValueError` 的分支条件为 `(非（b_descale.ndim == 1）) and (b_descale.ndim == 2) and (b_descale.shape != expected_shape)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4263)

<a id="rule-bff3be35eabf9"></a> `_check_mm_mxfp8_problem_size`。抛出 `ValueError` 的分支条件为 `(非（b_descale.ndim == 1）) and (非（b_descale.ndim == 2）)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4268)

<a id="rule-7228ad5847dad"></a> `_check_mm_mxfp8_problem_size`。抛出 `ValueError` 的分支条件为 `a.dtype` 不等于 `torch.float8_e4m3fn`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4205)

<a id="rule-a0b008caaa5f5"></a> `_check_mm_mxfp8_problem_size`。抛出 `ValueError` 的分支条件为 `a.shape[1]` 不等于 `b.shape[0]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4190)

<a id="rule-77ee340593f12"></a> `_check_mm_mxfp8_problem_size`。抛出 `ValueError` 的分支条件为 `a_descale.dtype` 不等于 `torch.uint8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4212)

<a id="rule-096442076cb8f"></a> `_check_mm_mxfp8_problem_size`。抛出 `ValueError` 的分支条件为 `b.dtype` 不等于 `torch.float8_e4m3fn`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4208)

<a id="rule-ef7e3ed3bd7e7"></a> `_check_mm_mxfp8_problem_size`。抛出 `ValueError` 的分支条件为 `b_descale.dtype` 不等于 `torch.uint8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4215)

<a id="rule-ab91f91e0dbbe"></a> `_check_mm_mxfp8_problem_size`。抛出 `ValueError` 的分支条件为 （`a.ndim` 不等于 `2`） 或 （`b.ndim` 不等于 `2`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4186)

<a id="rule-8a4d786648333"></a> `_check_mm_mxfp8_problem_size`。抛出 `ValueError` 的分支条件为 （`a_descale.ndim` 等于 `1`） 且 （`a_descale.shape[0]` 不等于 `expected_len`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4227)

<a id="rule-6bcdbeb6667cf"></a> `_check_mm_mxfp8_problem_size`。抛出 `ValueError` 的分支条件为 （`b.shape[1]` 小于 `min_n`） 或 （`a.shape[1]` 小于 `min_k`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4198)

<a id="rule-302829c88861d"></a> `_check_mm_mxfp8_problem_size`。抛出 `ValueError` 的分支条件为 （`b_descale.ndim` 等于 `1`） 且 （`b_descale.shape[0]` 不等于 `expected_len`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4251)

<a id="rule-4440553069a72"></a> `_check_mm_mxfp8_problem_size`。抛出 `ValueError` 的分支条件为 （`out` 对象不同于 `None`） 且 （`out.device` 不等于 `a.device`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4279)

<a id="rule-0bfc54905b1aa"></a> `_check_mm_mxfp8_problem_size`。抛出 `ValueError` 的分支条件为 （`out` 对象不同于 `None`） 且 （`out.dtype` 不等于 `out_dtype`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4283)

<a id="rule-ca023266bce1d"></a> `_check_mm_mxfp8_problem_size`。抛出 `ValueError` 的分支条件为 （`out` 对象不同于 `None`） 且 （`out.shape` 不等于 `expected_shape`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4275)

<a id="rule-6b90d4cea8d5e"></a> `_check_sm120_dsv4_kv_cache_layout`。抛出 `ValueError` 的分支条件为 `(非（kv_layout == 'HND'）) and (kv_layout == 'NHD') and (kv_cache.size(2) != 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L747)

<a id="rule-025dba787423a"></a> `_check_sm120_dsv4_kv_cache_layout`。抛出 `ValueError` 的分支条件为 `(非（kv_layout == 'HND'）) and (非（kv_layout == 'NHD'）)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L752)

<a id="rule-af4b212b60d6b"></a> `_check_sm120_dsv4_kv_cache_layout`。抛出 `ValueError` 的分支条件为 `kv_cache.ndim` 不等于 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L738)

<a id="rule-ca1da6f7d78b7"></a> `_check_sm120_dsv4_kv_cache_layout`。抛出 `ValueError` 的分支条件为 （`kv_layout` 等于 `'HND'`） 且 （`kv_cache.size(1)` 不等于 `1`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L741)

<a id="rule-845cb0f59191a"></a> `_check_sm120_sparse_v32_kv_cache`。抛出 `ValueError` 的分支条件为 `kv_cache.dtype` 不等于 `torch.uint8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L468)

<a id="rule-fb32c8a9d58fb"></a> `_check_sm120_sparse_v32_kv_cache`。抛出 `ValueError` 的分支条件为 （`kv_cache.ndim` 等于 `3`） 且 （`kv_cache.size(-1)` 不等于 `656`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L474)

<a id="rule-2664651772aea"></a> `_check_sm120_sparse_v32_kv_cache`。抛出 `ValueError` 的分支条件为 （`kv_cache.ndim` 等于 `4`） 且 （（`kv_cache.size(1)` 不等于 `1`） 或 （`kv_cache.size(-1)` 不等于 `656`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L481)

<a id="rule-6e76cfcf23221"></a> `_check_trtllm_gen_mla_shape`。抛出 `ValueError` 的分支条件为 `(非（kv_cache.ndim == 3）) and (kv_cache.ndim != 4)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L650)

<a id="rule-c6b689a062d86"></a> `_check_trtllm_gen_mla_shape`。抛出 `ValueError` 的分支条件为 `(非（query.ndim == 4）) and (query.ndim == 3) and (batch_size is None or max_q_len is None)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L636)

<a id="rule-19fe8f43ea83a"></a> `_check_trtllm_gen_mla_shape`。抛出 `ValueError` 的分支条件为 `(非（query.ndim == 4）) and (非（query.ndim == 3）)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L643)

<a id="rule-4ac7c0f1117a0"></a> `_check_trtllm_gen_mla_shape`。抛出 `ValueError` 的分支条件为 `(非（sparse_mla_top_k > 0）) and (block_num % (128 / block_size) != 0)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L694)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
