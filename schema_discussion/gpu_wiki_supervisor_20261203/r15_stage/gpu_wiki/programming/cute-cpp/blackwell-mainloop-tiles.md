# Blackwell GEMM · 按数据格式、CTA 范围和布局选择 tile

先给输入选对格式和对齐，再按稠密性、1SM/2SM 选择下表。每个 M 后面只列这一组实际出现的 N。K 中的 MMA-K 指所选原子指令的 K；不等于整个问题的 K。TN/TT/NT/NN 分别表示两侧布局，空/否没有被计成支持。举例：FP4 的某个 blockscaled 专用调度可以只允许 TN，即便别的浮点种类对同一 M/N 列四种布局也不能代用。

[先读 A/B 对齐及 kind](blackwell-gemm-layout-support.md)

## float8_t x float8_t (Row 9,18 of Table 2)

| 稠密性 / 参与 SM | 配对的 M、N、K | 可用的 A/B 布局 | DispatchPolicy | 定版原行 |
|---|---|---|---|---|
| <a id="tile-3dfdaadb59cf"></a>Dense / 1SM | M=64,128、N=64,128,192,256；K=128 | TN, TT, NT, NN | `KernelTmaWarpSpecialized1SmSm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L271) 等 3 个定版正文 |
| <a id="tile-16d5ad3c7211"></a>Dense / 2SM | M=128,256、N=64,128,192,256；K=128 | TN, TT, NT, NN | `KernelTmaWarpSpecialized2SmSm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L279) 等 3 个定版正文 |
| <a id="tile-86bc7245b002"></a>Sparse / 1SM | M=128、N=64,128,192,256；K=128 | TN, TT, NT, NN | `KernelSparseTmaWarpSpecialized1SmSm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L287) 等 3 个定版正文 |
| <a id="tile-1371311fcc78"></a>Sparse / 2SM | M=256、N=64,128,192,256；K=128 | TN, TT, NT, NN | `KernelSparseTmaWarpSpecialized2SmSm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L291) 等 3 个定版正文 |

## float8_t x {float4_t, float6_t}

| 稠密性 / 参与 SM | 配对的 M、N、K | 可用的 A/B 布局 | DispatchPolicy | 定版原行 |
|---|---|---|---|---|
| <a id="tile-e64d6a950543"></a>Dense / 1SM | M=64,128、N=64,192；K=128 | TN, NN | `KernelTmaWarpSpecialized1SmSm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L213) 等 3 个定版正文 |
| <a id="tile-86a7a7ae8d9a"></a>Dense / 1SM | M=64,128、N=128,256；K=128 | TN, TT, NT, NN | `KernelTmaWarpSpecialized1SmSm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L214) 等 3 个定版正文 |
| <a id="tile-e0c3612f0647"></a>Dense / 2SM | M=128,256、N=64,128,192；K=128 | TN, NN | `KernelTmaWarpSpecialized2SmSm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L221) 等 3 个定版正文 |
| <a id="tile-49ed585ed2ba"></a>Dense / 2SM | M=128,256、N=256；K=128 | TN, TT, NT, NN | `KernelTmaWarpSpecialized2SmSm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L224) 等 3 个定版正文 |
| <a id="tile-cebd7d2a7b05"></a>Sparse / 1SM | M=128、N=128,256；K=128 | TN, TT, NT, NN | `KernelSparseTmaWarpSpecialized1SmSm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L229) 等 3 个定版正文 |
| <a id="tile-9bec7b0d99e1"></a>Sparse / 1SM | M=128、N=128,256；K=256 | TN, TT, NT, NN | `KernelSparseTmaWarpSpecialized1SmSm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L230) 等 3 个定版正文 |
| <a id="tile-b6488434e91a"></a>Sparse / 2SM | M=256、N=128；K=256 | TN, NN | `KernelSparseTmaWarpSpecialized2SmSm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L234) 等 3 个定版正文 |
| <a id="tile-040dd56a95b1"></a>Sparse / 2SM | M=256、N=128；K=128 | TN, TT, NN | `KernelSparseTmaWarpSpecialized2SmSm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L233) 等 3 个定版正文 |
| <a id="tile-14c17a1f09dc"></a>Sparse / 2SM | M=256、N=256；K=128 | TN, TT, NT, NN | `KernelSparseTmaWarpSpecialized2SmSm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L235) 等 3 个定版正文 |
| <a id="tile-c44001b6842d"></a>Sparse / 2SM | M=256、N=256；K=256 | TN, TT, NT, NN | `KernelSparseTmaWarpSpecialized2SmSm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L236) 等 3 个定版正文 |

## 常规输入格式

| 稠密性 / 参与 SM | 配对的 M、N、K | 可用的 A/B 布局 | DispatchPolicy | 定版原行 |
|---|---|---|---|---|
| <a id="tile-be639967635d"></a>Dense / 1SM | M=64,128、N=64,128,192,256；K=(4*MMA-K) | TN, TT, NT, NN | `KernelTmaWarpSpecialized1SmSm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L155) 等 3 个定版正文 |
| <a id="tile-9c96da3ba4ec"></a>Dense / 2SM | M=128,256、N=64,128,192,256；K=(4*MMA-K) | TN, TT, NT, NN | `KernelTmaWarpSpecialized2SmSm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L163) 等 3 个定版正文 |
| <a id="tile-0aea8415eccb"></a>Sparse / 1SM | M=128、N=64,128,192,256；K=(2/4*MMA-K) | TN, TT, NT, NN | `KernelSparseTmaWarpSpecialized1SmSm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L171) 等 3 个定版正文 |
| <a id="tile-2a7f9cbccfaa"></a>Sparse / 2SM | M=256、N=64,128,192,256；K=(2/4*MMA-K) | TN, TT, NT, NN | `KernelSparseTmaWarpSpecialized2SmSm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L175) 等 3 个定版正文 |

## mx_float4_t x mx_float4_t (Row 2 and 13 of Table 3)

| 稠密性 / 参与 SM | 配对的 M、N、K | 可用的 A/B 布局 | DispatchPolicy | 定版原行 |
|---|---|---|---|---|
| <a id="tile-af7963815279"></a>Dense / 1SM | M=128、N=128,192,256；K=256 | TN | `KernelTmaWarpSpecialized1SmMxf4Sm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L313) 等 3 个定版正文 |
| <a id="tile-a51d0b3c9fd4"></a>Dense / 2SM | M=256、N=128,192,256；K=256 | TN | `KernelTmaWarpSpecialized2SmMxf4Sm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L316) 等 3 个定版正文 |
| <a id="tile-841b4055cea8"></a>Sparse / 1SM | M=128、N=128,256；K=256 | TN | `KernelSparseTmaWarpSpecialized1SmNvf4Sm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L319) 等 3 个定版正文 |
| <a id="tile-9214c14cf62a"></a>Sparse / 2SM | M=256、N=128,256；K=256 | TN | `KernelSparseTmaWarpSpecialized2SmNvf4Sm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L321) 等 3 个定版正文 |

## mx_float4_t x mx_float4_t (Row 3 and 14 of Table 3)

| 稠密性 / 参与 SM | 配对的 M、N、K | 可用的 A/B 布局 | DispatchPolicy | 定版原行 |
|---|---|---|---|---|
| <a id="tile-e115531aa164"></a>Dense / 1SM | M=128、N=192；K=128 | TN, NN | `KernelTmaWarpSpecialized1SmMxf8f6f4Sm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L328) 等 3 个定版正文 |
| <a id="tile-44a51977b44d"></a>Dense / 1SM | M=128、N=128,256；K=128 | TN, TT, NT, NN | `KernelTmaWarpSpecialized1SmMxf8f6f4Sm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L327) 等 3 个定版正文 |
| <a id="tile-037b1404854c"></a>Dense / 2SM | M=256、N=128,192；K=128 | TN, NN | `KernelTmaWarpSpecialized2SmMxf8f6f4Sm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L330) 等 3 个定版正文 |
| <a id="tile-ab1fd385bf6a"></a>Dense / 2SM | M=256、N=256；K=128 | TN, TT, NT, NN | `KernelTmaWarpSpecialized2SmMxf8f6f4Sm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L332) 等 3 个定版正文 |
| <a id="tile-f14d28795981"></a>Sparse / 1SM | M=128、N=128,192,256；K=256 | TN, TT, NT, NN | `KernelSparseTmaWarpSpecialized1SmMxf8f6f4Sm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L333) 等 3 个定版正文 |
| <a id="tile-e59c6d7e1809"></a>Sparse / 2SM | M=256、N=128,192；K=256 | TN, NN | `KernelSparseTmaWarpSpecialized2SmMxf8f6f4Sm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L336) 等 3 个定版正文 |
| <a id="tile-948a82f78b06"></a>Sparse / 2SM | M=256、N=256；K=256 | TN, TT, NT, NN | `KernelSparseTmaWarpSpecialized2SmMxf8f6f4Sm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L338) 等 3 个定版正文 |

## {float4_t, float6_t} x float8_t

| 稠密性 / 参与 SM | 配对的 M、N、K | 可用的 A/B 布局 | DispatchPolicy | 定版原行 |
|---|---|---|---|---|
| <a id="tile-0058ddcc3287"></a>Dense / 1SM | M=64、N=64,128,192,256；K=128 | TN, TT | `KernelTmaWarpSpecialized1SmSm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L242) 等 3 个定版正文 |
| <a id="tile-29428bc2f85d"></a>Dense / 1SM | M=128、N=64,128,192,256；K=128 | TN, TT, NT, NN | `KernelTmaWarpSpecialized1SmSm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L246) 等 3 个定版正文 |
| <a id="tile-3cfdb40672da"></a>Dense / 2SM | M=128、N=128,192,256；K=128 | TN, TT | `KernelTmaWarpSpecialized2SmSm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L251) 等 3 个定版正文 |
| <a id="tile-2f5ebcd71970"></a>Dense / 2SM | M=128、N=64；M=256、N=64,128,192,256；K=128 | TN, TT, NT, NN | `KernelTmaWarpSpecialized2SmSm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L250) 等 3 个定版正文 |
| <a id="tile-adb0be5e4fbb"></a>Sparse / 1SM | M=128、N=128,256；K=128 | NT, NN | `KernelSparseTmaWarpSpecialized1SmSm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L258) 等 3 个定版正文 |
| <a id="tile-ad1e88203f1f"></a>Sparse / 1SM | M=128、N=128,256；K=256 | TN, TT, NT, NN | `KernelSparseTmaWarpSpecialized1SmSm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L259) 等 3 个定版正文 |
| <a id="tile-bbea6bb73c02"></a>Sparse / 2SM | M=256、N=128,256；K=128 | NT, NN | `KernelSparseTmaWarpSpecialized2SmSm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L262) 等 3 个定版正文 |
| <a id="tile-95bd9d5d1bd4"></a>Sparse / 2SM | M=256、N=128,256；K=256 | TN, TT, NT, NN | `KernelSparseTmaWarpSpecialized2SmSm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L263) 等 3 个定版正文 |

## {float4_t, float6_t} x {float4_t, float6_t}

| 稠密性 / 参与 SM | 配对的 M、N、K | 可用的 A/B 布局 | DispatchPolicy | 定版原行 |
|---|---|---|---|---|
| <a id="tile-56f270b11572"></a>Dense / 1SM | M=64、N=64,192；K=128 | TN | `KernelTmaWarpSpecialized1SmSm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L184) 等 3 个定版正文 |
| <a id="tile-333bbed5f2a1"></a>Dense / 1SM | M=128、N=64,192；K=128 | TN, NN | `KernelTmaWarpSpecialized1SmSm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L188) 等 3 个定版正文 |
| <a id="tile-17fcf0af7723"></a>Dense / 1SM | M=64、N=128,256；K=128 | TN, TT | `KernelTmaWarpSpecialized1SmSm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L185) 等 3 个定版正文 |
| <a id="tile-ec2b0dde9a39"></a>Dense / 1SM | M=128、N=128,256；K=128 | TN, TT, NT, NN | `KernelTmaWarpSpecialized1SmSm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L189) 等 3 个定版正文 |
| <a id="tile-d1e09e1ac626"></a>Dense / 2SM | M=128、N=64,128,192；K=128 | TN | `KernelTmaWarpSpecialized2SmSm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L192) 等 3 个定版正文 |
| <a id="tile-079e594eecd7"></a>Dense / 2SM | M=256、N=64,128,192；K=128 | TN, NN | `KernelTmaWarpSpecialized2SmSm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L196) 等 3 个定版正文 |
| <a id="tile-a74ca8b48ded"></a>Dense / 2SM | M=128、N=256；K=128 | TN, TT | `KernelTmaWarpSpecialized2SmSm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L195) 等 3 个定版正文 |
| <a id="tile-563d1dc9d7ce"></a>Dense / 2SM | M=256、N=256；K=128 | TN, TT, NT, NN | `KernelTmaWarpSpecialized2SmSm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L199) 等 3 个定版正文 |
| <a id="tile-d4f4d853e622"></a>Sparse / 1SM | M=128、N=128,256；K=128 | NT, NN | `KernelSparseTmaWarpSpecialized1SmSm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L200) 等 3 个定版正文 |
| <a id="tile-0ee4606085c1"></a>Sparse / 1SM | M=128、N=128,256；K=256 | TN, TT, NT, NN | `KernelSparseTmaWarpSpecialized1SmSm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L201) 等 3 个定版正文 |
| <a id="tile-ac55f4f218e2"></a>Sparse / 2SM | M=256、N=128；K=128 | NN | `KernelSparseTmaWarpSpecialized2SmSm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L204) 等 3 个定版正文 |
| <a id="tile-634204551954"></a>Sparse / 2SM | M=256、N=256；K=128 | NT, NN | `KernelSparseTmaWarpSpecialized2SmSm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L206) 等 3 个定版正文 |
| <a id="tile-52c35465c3e4"></a>Sparse / 2SM | M=256、N=128；K=256 | TN, NN | `KernelSparseTmaWarpSpecialized2SmSm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L205) 等 3 个定版正文 |
| <a id="tile-ce5d6a15504f"></a>Sparse / 2SM | M=256、N=256；K=256 | TN, TT, NT, NN | `KernelSparseTmaWarpSpecialized2SmSm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L207) 等 3 个定版正文 |

## {mx_float4_t, mx_float6_t, mx_float8_t} x mx_float8_t

| 稠密性 / 参与 SM | 配对的 M、N、K | 可用的 A/B 布局 | DispatchPolicy | 定版原行 |
|---|---|---|---|---|
| <a id="tile-4f4b43c2539f"></a>Dense / 1SM | M=128、N=128,192,256；K=128 | TN, TT, NT, NN | `KernelTmaWarpSpecialized1SmMxf8f6f4Sm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L359) 等 3 个定版正文 |
| <a id="tile-c37daf8f4ada"></a>Dense / 2SM | M=256、N=128,192,256；K=128 | TN, TT, NT, NN | `KernelTmaWarpSpecialized2SmMxf8f6f4Sm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L362) 等 3 个定版正文 |
| <a id="tile-7edd066828ab"></a>Sparse / 1SM | M=128、N=128,192,256；K=256 | TN, TT, NT, NN | `KernelSparseTmaWarpSpecialized1SmMxf8f6f4Sm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L365) 等 3 个定版正文 |
| <a id="tile-0d451e59fd00"></a>Sparse / 2SM | M=256、N=128,192,256；K=256 | TN, TT, NT, NN | `KernelSparseTmaWarpSpecialized2SmMxf8f6f4Sm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L368) 等 3 个定版正文 |

## {mx_float4_t, mx_float6_t, mx_float8_t} x {mx_float4_t, mx_float6_t}

| 稠密性 / 参与 SM | 配对的 M、N、K | 可用的 A/B 布局 | DispatchPolicy | 定版原行 |
|---|---|---|---|---|
| <a id="tile-dc9df2627e2f"></a>Dense / 1SM | M=128、N=192；K=128 | TN, NN | `KernelTmaWarpSpecialized1SmMxf8f6f4Sm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L344) 等 3 个定版正文 |
| <a id="tile-168f3d0ecc74"></a>Dense / 1SM | M=128、N=128,256；K=128 | TN, TT, NT, NN | `KernelTmaWarpSpecialized1SmMxf8f6f4Sm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L343) 等 3 个定版正文 |
| <a id="tile-c144c43c938e"></a>Dense / 2SM | M=256、N=128,192；K=128 | TN, NN | `KernelTmaWarpSpecialized2SmMxf8f6f4Sm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L346) 等 3 个定版正文 |
| <a id="tile-add6c5f5d535"></a>Dense / 2SM | M=256、N=256；K=128 | TN, TT, NT, NN | `KernelTmaWarpSpecialized2SmMxf8f6f4Sm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L348) 等 3 个定版正文 |
| <a id="tile-27c8a4ba5892"></a>Sparse / 1SM | M=128、N=128,192,256；K=256 | TN, TT, NT, NN | `KernelSparseTmaWarpSpecialized1SmMxf8f6f4Sm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L349) 等 3 个定版正文 |
| <a id="tile-cea966413ebd"></a>Sparse / 2SM | M=256、N=128,192；K=256 | TN, NN | `KernelSparseTmaWarpSpecialized2SmMxf8f6f4Sm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L352) 等 3 个定版正文 |
| <a id="tile-c130553d420e"></a>Sparse / 2SM | M=256、N=256；K=256 | TN, TT, NT, NN | `KernelSparseTmaWarpSpecialized2SmMxf8f6f4Sm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L354) 等 3 个定版正文 |

## nv_float4_t x nv_float4_t (Row 1 and 12 of Table 3)

| 稠密性 / 参与 SM | 配对的 M、N、K | 可用的 A/B 布局 | DispatchPolicy | 定版原行 |
|---|---|---|---|---|
| <a id="tile-6801a74a1fc2"></a>Dense / 1SM | M=128、N=128,192,256；K=256 | TN | `KernelTmaWarpSpecialized1SmNvf4Sm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L299) 等 3 个定版正文 |
| <a id="tile-8cfba36f2c44"></a>Dense / 2SM | M=256、N=128,192,256；K=256 | TN | `KernelTmaWarpSpecialized2SmNvf4Sm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L302) 等 3 个定版正文 |
| <a id="tile-7a69a1485595"></a>Sparse / 1SM | M=128、N=128,256；K=256 | TN | `KernelSparseTmaWarpSpecialized1SmNvf4Sm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L305) 等 3 个定版正文 |
| <a id="tile-ac3227d1ee2f"></a>Sparse / 2SM | M=256、N=128,256；K=256 | TN | `KernelSparseTmaWarpSpecialized2SmNvf4Sm100` | [代表 e8ecfad7](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L307) 等 3 个定版正文 |

[返回Blackwell GEMM 专题](b300-blockscaled-gemm-layout.md#versioned-sources) · [GPU Wiki 目录](../../README.md)
