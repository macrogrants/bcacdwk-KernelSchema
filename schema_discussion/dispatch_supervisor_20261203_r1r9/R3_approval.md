# R3 委托裁决记录

2026-12-03。产品基准为 `2d5e8bd0da39182f040e0a8c9e2b66c9e33eb0e9`。

- [x] **批准 R6 B 修 grouped 的四个活导航和两个版本号。** 在 `gemm/grouped/fp8_scaled_grouped_gemm/`，`root.yaml` 第 8、323 行和 `wide.yaml` 第 9、254 行分别对应 `META_DATA.Dispatch.when`、Item 为 `DESIGN.Tile_pipeline::MAIN` 的 `REALIZATION.Require[].Reason`。四处各只将文件名 `dispatch.md` 改为 `dispatch.yaml`。两文件第 5 行 `META_DATA.Version` 分别由 5→6、2→3。旧页移除后，这两种导航仍要能分别回答“代码怎样选”和“驻留结论来自哪批样本”。
- [x] **批准 R6 B 修 dense 的一个 Reason 和一个版本号。** 在 `gemm/dense/bf16_nvfp4_gemm/simt_warp_row.yaml`，只改第 138 行 `REALIZATION.Require[1].Reason`（上一行 Choice 为 `Replay binding by shape`）及第 5 行 `META_DATA.Version` 2→3。原句把任何 API 失败都写成永久回普通发射，独立读取该节点会得到错误的失败语义。cfg170/171 在 `N >= 8192 && N*K <= 32000000` 时符合这项图门槛。Reason 应说明录制期间未执行，重放成功在调用方流提交一次。结束捕获或实例化失败会禁用图，并在调用方流为本次普通提交一次。`cudaGraphLaunch` 失败由 `TORCH_CHECK` 抛错。
