# PORTABLE primitives · 编译时的形状与类型条件（12）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## kernel_checkpointing_ssu_common · `::load_tile_async`

<a id="gate-5c04bc40c6575b5f"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_` 生效时，`size<1>(ThrLayout{}) * VAL_COLS_PER_THREAD` 必须等于 `SmemSwizzle<input_t>::ATOM_COLS`。 [flashinfer@0cb2bc9b 第 365 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L365)

## kernel_checkpointing_ssu_common · `::make_aliased_swizzled_layout_rc`

<a id="gate-f040ac690c119d47"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_` 生效时，`COLS` 可被 `S::ATOM_COLS` 整除。 [flashinfer@0cb2bc9b 第 273 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L273)

<a id="gate-94cea6a66640be09"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_` 生效时，`LOGICAL_ROWS` 可被 `S::ATOM_ROWS` 整除。 [flashinfer@0cb2bc9b 第 271 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L271)

<a id="gate-23b210adffbd89c6"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_` 生效时，`LOG_M_TILES` 可被 `PHYS_M_TILES` 整除。 [flashinfer@0cb2bc9b 第 277 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L277)

## kernel_checkpointing_ssu_common · `::make_state_b_s2r`

<a id="gate-41230602522c84a9"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_，条件分支 (sizeof(state_t) == 2)，前项的 else 分支` 生效时，`state_t 的字节数` 必须等于 `4`。 [flashinfer@0cb2bc9b 第 1214 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1214)

## kernel_checkpointing_ssu_common · `::make_swizzled_layout_rc`

<a id="gate-91ff195119f71605"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_` 生效时，`ROWS` 可被 `S::ATOM_ROWS` 整除。 [flashinfer@0cb2bc9b 第 239 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L239)

<a id="gate-a4015db90cdafa88"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_` 生效时，`ROW_STRIDE` 可被 `S::ATOM_COLS` 整除。 [flashinfer@0cb2bc9b 第 240 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L240)

<a id="gate-309c93f496c26139"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_` 生效时，`ROW_STRIDE` 最小为 `COLS`。 [flashinfer@0cb2bc9b 第 242 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L242)

## kernel_checkpointing_ssu_common · `::make_swizzled_layout_rc_transpose`

<a id="gate-912f7e7b6ec55d8a"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_` 生效时，`COLS` 可被 `S::ATOM_COLS` 整除。 [flashinfer@0cb2bc9b 第 303 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L303)

<a id="gate-d34c368aff6df914"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_` 生效时，`ROWS` 可被 `S::ATOM_ROWS` 整除。 [flashinfer@0cb2bc9b 第 302 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L302)

## kernel_checkpointing_ssu_common · `::next_multiple_of`

<a id="gate-c2472027189ab9ec"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_` 生效时，同时满足：（`Y` 必须大于 `0`）；（`(Y & (Y - 1))` 必须等于 `0`）。 [flashinfer@0cb2bc9b 第 74 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L74)

## kernel_checkpointing_ssu_common · `::pipelined_kloop_gemm`

<a id="gate-c5062ba25f0c50c6"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_` 生效时，`NumKTiles` 最小为 `NumStages - 1`。 [flashinfer@0cb2bc9b 第 1365 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1365)

<a id="gate-5b7a3fdfa9822ab3"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_` 生效时，`NumNTiles` 最小为 `1`。 [flashinfer@0cb2bc9b 第 1366 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1366)

<a id="gate-29aef5230cd7bc38"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_` 生效时，`NumStages` 最小为 `2`。 [flashinfer@0cb2bc9b 第 1364 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1364)

## kernel_checkpointing_ssu_common · `::precompute_dB_coeff`

<a id="gate-b0e97e729e4559b4"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_` 生效时，以下任选一项：（`DB_COEFFS_PER_LANE` 必须等于 `2`）；（`DB_COEFFS_PER_LANE` 必须等于 `4`）。 [flashinfer@0cb2bc9b 第 1101 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1101)

## kernel_checkpointing_ssu_common · `Pair::operator[]`

<a id="gate-8e4f1d00bbd59135"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_` 生效时，以下任选一项：（`I` 必须等于 `0`）；（`I` 必须等于 `1`）。 [flashinfer@0cb2bc9b 第 103 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L103)

## kernel_checkpointing_ssu_common · `Pair<__nv_fp8_e4m3>::operator[]`

<a id="gate-6a5d6cab4730fa4c"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_` 生效时，以下任选一项：（`I` 必须等于 `0`）；（`I` 必须等于 `1`）。 [flashinfer@0cb2bc9b 第 138 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L138)

## kernel_checkpointing_ssu_common · `Pair<int8_t>::operator[]`

<a id="gate-9505ca431490eb71"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_` 生效时，以下任选一项：（`I` 必须等于 `0`）；（`I` 必须等于 `1`）。 [flashinfer@0cb2bc9b 第 122 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L122)

## kernel_checkpointing_ssu_common · `SmemSwizzle`

<a id="gate-dcead65e29510f50"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_` 生效时，`Copy_prop::vec_bytes % Elem 的字节数` 必须等于 `0`。 [flashinfer@0cb2bc9b 第 219 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L219)

## kernel_selective_state_update_mtp_async_horizontal · `::selective_state_update_kernel_async_horizontal_mtp`

<a id="gate-8187cad84ad95562"></a> `DIM` 可被 `CTAS_PER_HEAD` 整除。 [flashinfer@0cb2bc9b 第 394 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_async_horizontal.cuh#L394)

<a id="gate-000abf2ccb71d786"></a> `DIM_PER_CTA` 可被 `ROWS_PER_PASS` 整除。 [flashinfer@0cb2bc9b 第 395 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_async_horizontal.cuh#L395)

## kernel_selective_state_update_mtp_async_horizontal · `::update_state_async_horizontal`

<a id="gate-eb8380ea937d5066"></a> `DIM_PER_CTA` 可被 `ROWS_PER_PASS` 整除。 [flashinfer@0cb2bc9b 第 165 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_async_horizontal.cuh#L165)

<a id="gate-104e977741993f3f"></a> `DSTATE` 可被 `lanesPerRow` 整除。 [flashinfer@0cb2bc9b 第 164 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_async_horizontal.cuh#L164)

<a id="gate-8ae1cbea1e843767"></a> `elemsPerTileMember` 可被 `2` 整除。 [flashinfer@0cb2bc9b 第 166 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_async_horizontal.cuh#L166)

## kernel_selective_state_update_mtp_horizontal · `::role_load_horizontal`

<a id="gate-977ab9660cb5c625"></a> `DIM` 可被 `TMA_STATE_ROWS` 整除。 [flashinfer@0cb2bc9b 第 99 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_horizontal.cuh#L99)

## kernel_selective_state_update_mtp_horizontal · `::role_update_state_horizontal`

<a id="gate-4c4a91040cd36495"></a> `DIM` 可被 `TMA_STATE_ROWS` 整除。 [flashinfer@0cb2bc9b 第 175 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_horizontal.cuh#L175)

<a id="gate-df86c89b9727ccac"></a> `DSTATE` 可被 `lanesPerRow` 整除。 [flashinfer@0cb2bc9b 第 174 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_horizontal.cuh#L174)

<a id="gate-78750992732e0aa4"></a> `TMA_STATE_ROWS` 可被 `horiz::ROWS_PER_PASS` 整除。 [flashinfer@0cb2bc9b 第 176 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_horizontal.cuh#L176)

<a id="gate-c85a996bd585c6ce"></a> `elemsPerTileMember` 可被 `2` 整除。 [flashinfer@0cb2bc9b 第 188 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_horizontal.cuh#L188)

## kernel_selective_state_update_mtp_horizontal · `::selective_state_update_kernel_horizontal_mtp`

<a id="gate-6bba1c4fcaac1399"></a> `HEADS_PER_GROUP` 可被 `HEADS_PER_CTA` 整除。 [flashinfer@0cb2bc9b 第 459 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_horizontal.cuh#L459)

## kernel_selective_state_update_mtp_simple · `::load_simple`

<a id="gate-6f82896b0a59d2be"></a> `DIM_PER_CTA` 可被 `INPUT_PACK` 整除。 [flashinfer@0cb2bc9b 第 162 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_simple.cuh#L162)

<a id="gate-18dcee8e685669b5"></a> `DSTATE` 可被 `INPUT_PACK` 整除。 [flashinfer@0cb2bc9b 第 160 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_simple.cuh#L160)

<a id="gate-3a8545e150bfc4ef"></a> `DSTATE` 可被 `STATE_PACK` 整除。 [flashinfer@0cb2bc9b 第 161 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_simple.cuh#L161)

## kernel_selective_state_update_mtp_simple · `::selective_state_update_kernel_simple_mtp`

<a id="gate-bd3a07ce61e0f51f"></a> `DIM` 可被 `CTAS_PER_HEAD` 整除。 [flashinfer@0cb2bc9b 第 579 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_simple.cuh#L579)

<a id="gate-fbbe20413fe128fb"></a> `DIM_PER_CTA` 可被 `ROWS_PER_PASS` 整除。 [flashinfer@0cb2bc9b 第 580 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_simple.cuh#L580)

## kernel_selective_state_update_mtp_simple · `::update_state_simple`

<a id="gate-0c4e8603bd67f1a5"></a> `DIM_PER_CTA` 可被 `ROWS_PER_PASS` 整除。 [flashinfer@0cb2bc9b 第 300 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_simple.cuh#L300)

<a id="gate-e5958727de657f04"></a> `DSTATE` 可被 `lanesPerRow` 整除。 [flashinfer@0cb2bc9b 第 299 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_simple.cuh#L299)

<a id="gate-e91c5216c26a91b4"></a> `elemsPerTileMember` 可被 `2` 整除。 [flashinfer@0cb2bc9b 第 301 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_simple.cuh#L301)

## kernel_selective_state_update_mtp_vertical · `::role_update_state`

<a id="gate-0db9bec41813b7b1"></a> `rowsPerWarp` 可被 `rowsPerWarpPerPass` 整除。 [flashinfer@0cb2bc9b 第 194 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_vertical.cuh#L194)

## kernel_selective_state_update_stp · `::invokeSelectiveStateUpdate`

<a id="gate-4666a5d537a60499"></a> 当 `编译分支 FLASHINFER_MAMBA_ENABLE_SM90` 生效时，同时满足：（`DSTATE` 可被 `stageCols` 整除）；（`DSTATE` 最小为 `stageCols`）。 [flashinfer@0cb2bc9b 第 1327 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_stp.cuh#L1327)

<a id="gate-9e4567d323c7eea6"></a> 当 `条件分支 (PHILOX_ROUNDS > 0)` 生效时，`state_t`、`half` 必须满足“类型相同”。 [flashinfer@0cb2bc9b 第 1195 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_stp.cuh#L1195)

## kernel_selective_state_update_stp · `::selective_state_update_kernel_producer_consumer_horizontal`

<a id="gate-aeafab6dc33cb7aa"></a> 当 `编译分支 FLASHINFER_MAMBA_ENABLE_SM90，条件分支 (warp == consumerWarps)，前项的 else 分支` 生效时，`lanesPerRow` 最小为 `1`。 [flashinfer@0cb2bc9b 第 1146 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_stp.cuh#L1146)

## lane_mask.pass · `::test_bitwise_operators`

<a id="gate-80e58c2d35a0abcc"></a> `lane_mask&`、`decltype(cuda::std::declval<lane_mask&>() &= lane_mask{})` 必须满足“类型相同”。 [cccl@87686768 第 81 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L81)

<a id="gate-17b029846b12cb32"></a> `lane_mask&`、`decltype(cuda::std::declval<lane_mask&>() <<= 1)` 必须满足“类型相同”。 [cccl@87686768 第 132 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L132)

<a id="gate-5596ed2cbb055352"></a> `lane_mask&`、`decltype(cuda::std::declval<lane_mask&>() >>= 1)` 必须满足“类型相同”。 [cccl@87686768 第 149 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L149)

<a id="gate-dab0837ed60f48df"></a> `lane_mask&`、`decltype(cuda::std::declval<lane_mask&>() ^= lane_mask{})` 必须满足“类型相同”。 [cccl@87686768 第 115 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L115)

<a id="gate-896971004750a6eb"></a> `lane_mask&`、`decltype(cuda::std::declval<lane_mask&>() &#124;= lane_mask{})` 必须满足“类型相同”。 [cccl@87686768 第 98 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L98)

<a id="gate-b481f4fc48e5d44f"></a> `lane_mask`、`decltype(lane_mask{} & lane_mask{})` 必须满足“类型相同”。 [cccl@87686768 第 73 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L73)

<a id="gate-77485961b596caaa"></a> `lane_mask`、`decltype(lane_mask{} << 1)` 必须满足“类型相同”。 [cccl@87686768 第 124 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L124)

<a id="gate-bfbbb265aa8f96f3"></a> `lane_mask`、`decltype(lane_mask{} >> 1)` 必须满足“类型相同”。 [cccl@87686768 第 141 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L141)

<a id="gate-88a9daac552b22ec"></a> `lane_mask`、`decltype(lane_mask{} ^ lane_mask{})` 必须满足“类型相同”。 [cccl@87686768 第 107 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L107)

<a id="gate-27a5555290f4d172"></a> `lane_mask`、`decltype(lane_mask{} &#124; lane_mask{})` 必须满足“类型相同”。 [cccl@87686768 第 90 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L90)

<a id="gate-3cad8c75e13061eb"></a> `lane_mask`、`decltype(~lane_mask{})` 必须满足“类型相同”。 [cccl@87686768 第 158 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L158)

<a id="gate-a4f2db7e9b3349ad"></a> `noexcept(cuda::std::declval<lane_mask&>() <` 最大为 `1)`。 [cccl@87686768 第 133 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L133)

<a id="gate-471801dfb74e25c4"></a> `noexcept(cuda::std::declval<lane_mask&>() >` 最小为 `1)`。 [cccl@87686768 第 150 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L150)

## lane_mask.pass · `::test_comparison_operators`

<a id="gate-08c2334e48c521e6"></a> `bool`、`decltype(lane_mask{} != lane_mask{})` 必须满足“类型相同”。 [cccl@87686768 第 178 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L178)

<a id="gate-98c76453699dd8f5"></a> `bool`、`decltype(lane_mask{} == lane_mask{})` 必须满足“类型相同”。 [cccl@87686768 第 172 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L172)

<a id="gate-ee8cdda43f06a16a"></a> `noexcept(lane_mask{}` 必须不同于 `lane_mask{})`。 [cccl@87686768 第 179 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L179)

<a id="gate-4ecaadf305566dce"></a> `noexcept(lane_mask{}` 必须等于 `lane_mask{})`。 [cccl@87686768 第 173 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L173)

## lane_mask.pass · `::test_constructors`

<a id="gate-fc37ca5e9551477f"></a> `cuda::std::uint32_t`、`lane_mask` 必须不满足“可转换到后者”。 [cccl@87686768 第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L34)

## lane_mask.pass · `::test_conversion_operators`

<a id="gate-90687f5deaf89197"></a> `lane_mask`、`cuda::std::uint32_t` 必须不满足“可转换到后者”。 [cccl@87686768 第 58 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L58)

## lane_mask.pass · `::test_member_functions`

<a id="gate-eb2a77a53200c0b9"></a> `cuda::std::uint32_t`、`decltype(lane_mask{}.value())` 必须满足“类型相同”。 [cccl@87686768 第 45 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L45)

## lane_mask.pass · `::test_static_methods`

<a id="gate-50c53927ce9afde4"></a> `lane_mask`、`decltype(lane_mask::all())` 必须满足“类型相同”。 [cccl@87686768 第 195 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L195)

<a id="gate-e3f21e6f0eb74f63"></a> `lane_mask`、`decltype(lane_mask::all_active())` 必须满足“类型相同”。 [cccl@87686768 第 203 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L203)

<a id="gate-874a6085057fd055"></a> `lane_mask`、`decltype(lane_mask::all_greater())` 必须满足“类型相同”。 [cccl@87686768 第 235 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L235)

<a id="gate-caa4414cd7e17d98"></a> `lane_mask`、`decltype(lane_mask::all_greater_equal())` 必须满足“类型相同”。 [cccl@87686768 第 243 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L243)

<a id="gate-27e38337cfce3357"></a> `lane_mask`、`decltype(lane_mask::all_less())` 必须满足“类型相同”。 [cccl@87686768 第 219 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L219)

<a id="gate-89297e0a7f1cdef4"></a> `lane_mask`、`decltype(lane_mask::all_less_equal())` 必须满足“类型相同”。 [cccl@87686768 第 227 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L227)

<a id="gate-cf66b95eae24743d"></a> `lane_mask`、`decltype(lane_mask::all_not_equal())` 必须满足“类型相同”。 [cccl@87686768 第 251 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L251)

<a id="gate-4a05938efb654cfe"></a> `lane_mask`、`decltype(lane_mask::none())` 必须满足“类型相同”。 [cccl@87686768 第 187 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L187)

<a id="gate-7dbe693d260155ad"></a> `lane_mask`、`decltype(lane_mask::this_lane())` 必须满足“类型相同”。 [cccl@87686768 第 211 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L211)

## launch · `::__launch_impl`

<a id="gate-7cd7835c3f62430c"></a> 当 `编译分支 _CUDAX__LAUNCH_LAUNCH` 生效时，`decltype(__conf.hierarchy())`、`no_init_t` 必须不满足“类型相同”。 [cccl@87686768 第 109 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__launch/launch.cuh#L109)

<a id="gate-51a5ce2f51b689d5"></a> 当 `编译分支 _CUDA___LAUNCH_LAUNCH_H，编译分支 _CCCL_HAS_CTK() && !_CCCL_COMPILER(NVRTC)` 生效时，`decltype(__conf.hierarchy())`、`no_init_t` 必须不满足“类型相同”。 [cccl@87686768 第 87 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__launch/launch.h#L87)

## launch · `launch::operator->*`

<a id="gate-eb65bcba0d80f8e9"></a> 当 `编译分支 !defined(CUDASTF_DISABLE_CODE_GENERATION) && _CCCL_CUDA_COMPILATION()` 生效时，以下任选一项：（`is_extended_host_device_lambda_closure_type` 必须为真）；（`is_extended_device_lambda_closure_type` 必须为真）。 [cccl@87686768 第 194 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/launch.cuh#L194)

## launch · `launch_scope::operator->*`

<a id="gate-38608c20df99ca66"></a> 当 `编译分支 !defined(CUDASTF_DISABLE_CODE_GENERATION) && _CCCL_CUDA_COMPILATION()` 生效时，以下任选一项：（`is_extended_device_lambda_closure_type` 必须为真）；（`is_extended_host_device_lambda_closure_type` 必须为真）。 [cccl@87686768 第 320 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/launch.cuh#L320)

## launch_smoke · `::test_default_config`

<a id="gate-00fde743aae8cf11"></a> `cuda::gpu_thread.count(cuda::block, config)` 必须等于 `256`。 [cccl@87686768 第 357 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/launch/launch_smoke.cu#L357)

## launch_smoke · `dynamic_smem_single::operator()`

<a id="gate-dc291fde8f0e189f"></a> `SmemType&`、`decltype(dynamic_smem)` 必须满足“类型相同”。 [cccl@87686768 第 92 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/launch/launch_smoke.cu#L92)

<a id="gate-eaf1a5a6a1f5d93e"></a> 当 `编译分支 !_CCCL_CUDA_COMPILER(CLANG)` 生效时，`SmemType&`、`decltype(dynamic_smem)` 必须满足“类型相同”。 [cccl@87686768 第 86 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/launch/launch_smoke.cu#L86)

## launch_smoke · `dynamic_smem_span::operator()`

<a id="gate-7d71e0260db3a303"></a> `SmemType&`、`decltype(dynamic_smem[1])` 必须满足“类型相同”。 [cccl@87686768 第 106 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/launch/launch_smoke.cu#L106)

<a id="gate-4690e4d4376f9be4"></a> 当 `编译分支 !_CCCL_CUDA_COMPILER(CLANG)` 生效时，`SmemType&`、`decltype(dynamic_smem[1])` 必须满足“类型相同”。 [cccl@87686768 第 100 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/launch/launch_smoke.cu#L100)

<a id="gate-92338b322f2f9557"></a> `decltype(dynamic_smem)::extent` 必须等于 `Extent`。 [cccl@87686768 第 105 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/launch/launch_smoke.cu#L105)

<a id="gate-e19ded045c2f3867"></a> 当 `编译分支 !_CCCL_CUDA_COMPILER(CLANG)` 生效时，`decltype(dynamic_smem)::extent` 必须等于 `Extent`。 [cccl@87686768 第 99 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/launch/launch_smoke.cu#L99)

## launch_smoke · `functor_taking_config::operator()`

<a id="gate-d92e17bd810b5f4f"></a> `cuda::gpu_thread.count(cuda::block, config)` 必须等于 `BlockSize`。 [cccl@87686768 第 58 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/launch/launch_smoke.cu#L58)

<a id="gate-6bcfbca1bcb03cbc"></a> 当 `编译分支 !_CCCL_CUDA_COMPILER(CLANG)` 生效时，`cuda::gpu_thread.count(cuda::block, config)` 必须等于 `BlockSize`。 [cccl@87686768 第 52 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/launch/launch_smoke.cu#L52)

## launch_smoke · `verify_callable::operator()`

<a id="gate-c2117be826064087"></a> 当 `编译分支 !_CCCL_CUDA_COMPILER(CLANG)` 生效时，`cuda::gpu_thread.count(cuda::block, config)` 必须等于 `256`。 [cccl@87686768 第 299 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/launch/launch_smoke.cu#L299)

## launch_templates · `::launch_ffpa_attn_fwd_template`

<a id="gate-13490840e21f908d"></a> `Br` 必须等于 `Bc`。 [ffpa-attn@3f960c61 第 339 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/launch_templates.cuh#L339)

## layout · `::alignment_for_swizzle`

<a id="gate-bf488d4f5bdb2872"></a> 同时满足：（`B` 最小为 `0`）；（`M` 最小为 `0`）。 [cutlass@e8ecfad7 第 424 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/layout.hpp#L424)

<a id="gate-cc39b93d8d7e7026"></a> 同时满足：（`B` 最小为 `0`）；（`M` 最小为 `0`）。 [hpc-ops@383b07ad 第 421 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/detail/layout.hpp#L421)

## layout · `::coalesce`

<a id="gate-84758a7b4127a9f5"></a> 以下任选一项：（`Shape` 必须满足整型条件）；（`Shape` 必须满足元组类型条件）。 [cutlass@e8ecfad7 第 900 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout.hpp#L900)

<a id="gate-0e1c7a339635f04a"></a> 当 `条件分支 (is_tuple<IntTuple>::value)` 生效时，`tuple_size<IntTuple>::value` 最大为 `Layout<Shape,Stride>::rank`。 [cutlass@e8ecfad7 第 883 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout.hpp#L883)

## layout · `::coalesce_x`

<a id="gate-6729d2202373f096"></a> 当 `条件分支 (is_tuple<IntTuple>::value)` 生效时，`tuple_size<IntTuple>::value` 最大为 `Layout<Shape,Stride>::rank`。 [cutlass@e8ecfad7 第 848 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout.hpp#L848)

## layout · `::complement`

<a id="gate-cb357b305a2f9a53"></a> 当 `条件分支 (is_constant<0, Stride>::value)，前项的 else 分支` 生效时，以下任选一项：（`R` 必须等于 `1`）；（`Stride` 必须满足编译期静态形状或布局条件）。 [cutlass@e8ecfad7 第 1188 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout.hpp#L1188)

## layout · `::composition`

<a id="gate-8ba709be23eab89b"></a> 当 `条件分支 (is_tuple<Tiler>::value)` 生效时，`tuple_size<Tiler>::value` 最大为 `Layout<LShape,LStride>::rank`。 [cutlass@e8ecfad7 第 1150 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout.hpp#L1150)

## layout · `::composition_impl`

<a id="gate-bd05a1ab9b2f809c"></a> 当 `条件分支 (is_tuple<RShape>::value)，前项的 else 分支，条件分支 (is_scaled_basis<RStride>::value)，前项的 else 分支，条件分支 (is_constant<0, RStride>::value)，前项的 else 分支，条件分支 (is_integral<LShape>::value)，前项的 else 分支，条件分支 (is_constant<1, decltype(next_shape)>::value or is_constant<1, decltype(rest_shape)>::value)，前项的 else 分支，条件分支 (is_static<decltype(new_shape)>::value and is_static<decltype(rest_shape)>::value)` 生效时，`(rest_shape % new_shape)` 必须等于 `Int<0>{}`。 [cutlass@e8ecfad7 第 1101 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout.hpp#L1101)

<a id="gate-7f954459a92ae7b9"></a> 当 `条件分支 (is_tuple<RShape>::value)，前项的 else 分支，条件分支 (is_scaled_basis<RStride>::value)，前项的 else 分支，条件分支 (is_constant<0, RStride>::value)，前项的 else 分支，条件分支 (is_integral<LShape>::value)，前项的 else 分支，条件分支 (is_static<decltype(curr_shape)>::value and is_static<decltype(rest_stride)>::value)` 生效时，以下任选一项：（`(rest_stride % curr_shape)` 必须等于 `Int<0>{}`）；（`rest_stride` 必须小于 `curr_shape`）。 [cutlass@e8ecfad7 第 1077 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout.hpp#L1077)

## layout · `::domain_distribute`

<a id="gate-fe67da4c63d1f42d"></a> `ShapeB` 必须满足整型条件。 [cutlass@e8ecfad7 第 1453 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout.hpp#L1453)

<a id="gate-f1de42596bd864ea"></a> `ShapeB` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 1454 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout.hpp#L1454)

<a id="gate-5077e320a0d861b0"></a> `decltype(flat_shape_a)` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 1458 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout.hpp#L1458)

## layout · `::filter`

<a id="gate-0e2bbdf0893cfb18"></a> 当 `条件分支 (is_tuple<IntTuple>::value)` 生效时，`tuple_size<IntTuple>::value` 最大为 `Layout<Shape,Stride>::rank`。 [cutlass@e8ecfad7 第 948 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout.hpp#L948)

## layout · `::left_inverse`

<a id="gate-3eea9da6571d6a00"></a> 当 `条件分支 (is_constant<0, decltype(istride)>::value)，前项的 else 分支` 生效时，`(istride % size(result_shape))` 必须等于 `Int<0>{}`。 [cutlass@e8ecfad7 第 1350 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout.hpp#L1350)

<a id="gate-bbba1169f4c7c4be"></a> `decltype(lstride)` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 1335 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout.hpp#L1335)

## layout · `::logical_divide`

<a id="gate-c9b42bed2cbfbb17"></a> 当 `条件分支 (is_tuple<Tiler>::value)` 生效时，`tuple_size<Tiler>::value` 最大为 `Layout<LShape,LStride>::rank`。 [cutlass@e8ecfad7 第 1572 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout.hpp#L1572)

## layout · `::logical_product`

<a id="gate-697d33372e8e4fdc"></a> 当 `条件分支 (is_tuple<Tiler>::value)` 生效时，`tuple_size<Tiler>::value` 最大为 `Layout<LShape,LStride>::rank`。 [cutlass@e8ecfad7 第 1666 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout.hpp#L1666)

## layout · `::make_layout`

<a id="gate-f4a3537bd95aa6cf"></a> 以下任选一项：（`Shape` 必须满足元组类型条件）；（`Shape` 必须满足整型条件）。 [cutlass@e8ecfad7 第 337 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout.hpp#L337)

<a id="gate-976ab7c9d18c9154"></a> 以下任选一项：（`Shape` 必须满足元组类型条件）；（`Shape` 必须满足整型条件）。 [cutlass@e8ecfad7 第 347 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout.hpp#L347)

<a id="gate-1c47bc02a5e6b724"></a> 以下任选一项：（`Stride` 必须满足元组类型条件）；（`Stride` 必须满足整型条件）。 [cutlass@e8ecfad7 第 338 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout.hpp#L338)

## layout · `::take`

<a id="gate-a39de967cfca99eb"></a> 同时满足：（`0` 最大为 `B`）；（`E` 最大为 `Layout<Shape,Stride>::rank`）。 [cutlass@e8ecfad7 第 512 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout.hpp#L512)

<a id="gate-78dea3544555ddb0"></a> `B` 必须小于 `E`。 [cutlass@e8ecfad7 第 511 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout.hpp#L511)

## layout · `::tile_to_shape`

<a id="gate-280d6e9748396e37"></a> 当 `条件分支 (is_static<decltype(target_shape)>::value)` 生效时，前一形状须能按后一 tiler 整分，传入 `target_shape, block_shape`。 [cutlass@e8ecfad7 第 1792 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout.hpp#L1792)

<a id="gate-e0f1561ce2efd3cd"></a> `block 的秩` 最大为 `trg_shape 的秩`。 [cutlass@e8ecfad7 第 1782 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout.hpp#L1782)

[返回PORTABLE primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
