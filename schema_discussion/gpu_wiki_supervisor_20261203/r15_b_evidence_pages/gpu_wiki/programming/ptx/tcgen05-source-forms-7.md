# tcgen05 · 精确指令变体（7）

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-tcgen05-st-sync-aligned-16x128b-x32-unpack-16b-b32-3db0012"></a> **`tcgen05.st.sync.aligned.16x128b.x32.unpack::16b.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 32；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L5154)

<a id="form-tcgen05-st-sync-aligned-16x128b-x4-b32-33a0da1"></a> **`tcgen05.st.sync.aligned.16x128b.x4.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L4861)

<a id="form-tcgen05-st-sync-aligned-16x128b-x4-unpack-16b-b32-d08beee"></a> **`tcgen05.st.sync.aligned.16x128b.x4.unpack::16b.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L4888)

<a id="form-tcgen05-st-sync-aligned-16x128b-x64-b32-6fc4cf7"></a> **`tcgen05.st.sync.aligned.16x128b.x64.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 64；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L5239)

<a id="form-tcgen05-st-sync-aligned-16x128b-x64-unpack-16b-b32-e52ddbb"></a> **`tcgen05.st.sync.aligned.16x128b.x64.unpack::16b.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 64；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L5356)

<a id="form-tcgen05-st-sync-aligned-16x128b-x8-b32-ad2711b"></a> **`tcgen05.st.sync.aligned.16x128b.x8.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 8；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L4917)

<a id="form-tcgen05-st-sync-aligned-16x128b-x8-unpack-16b-b32-fb797d7"></a> **`tcgen05.st.sync.aligned.16x128b.x8.unpack::16b.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 8；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L4950)

<a id="form-tcgen05-st-sync-aligned-16x256b-x1-b32-005bac1"></a> **`tcgen05.st.sync.aligned.16x256b.x1.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 1；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L4134)

<a id="form-tcgen05-st-sync-aligned-16x256b-x1-unpack-16b-b32-fce32be"></a> **`tcgen05.st.sync.aligned.16x256b.x1.unpack::16b.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 1；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L4158)

<a id="form-tcgen05-st-sync-aligned-16x256b-x16-b32-76ed3ee"></a> **`tcgen05.st.sync.aligned.16x256b.x16.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 16；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L4407)

<a id="form-tcgen05-st-sync-aligned-16x256b-x16-unpack-16b-b32-fd92228"></a> **`tcgen05.st.sync.aligned.16x256b.x16.unpack::16b.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 16；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L4476)

<a id="form-tcgen05-st-sync-aligned-16x256b-x2-b32-b3e7cab"></a> **`tcgen05.st.sync.aligned.16x256b.x2.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 2；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L4183)

<a id="form-tcgen05-st-sync-aligned-16x256b-x2-unpack-16b-b32-903652d"></a> **`tcgen05.st.sync.aligned.16x256b.x2.unpack::16b.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 2；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L4210)

<a id="form-tcgen05-st-sync-aligned-16x256b-x32-b32-ac0e46d"></a> **`tcgen05.st.sync.aligned.16x256b.x32.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 32；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L4561)

<a id="form-tcgen05-st-sync-aligned-16x256b-x32-unpack-16b-b32-73c6237"></a> **`tcgen05.st.sync.aligned.16x256b.x32.unpack::16b.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 32；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L4678)

<a id="form-tcgen05-st-sync-aligned-16x256b-x4-b32-80945e5"></a> **`tcgen05.st.sync.aligned.16x256b.x4.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L4239)

<a id="form-tcgen05-st-sync-aligned-16x256b-x4-unpack-16b-b32-6cf74ad"></a> **`tcgen05.st.sync.aligned.16x256b.x4.unpack::16b.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L4272)

<a id="form-tcgen05-st-sync-aligned-16x256b-x8-b32-2a17b55"></a> **`tcgen05.st.sync.aligned.16x256b.x8.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 8；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L4309)

<a id="form-tcgen05-st-sync-aligned-16x256b-x8-unpack-16b-b32-15293bd"></a> **`tcgen05.st.sync.aligned.16x256b.x8.unpack::16b.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 8；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L4354)

<a id="form-tcgen05-st-sync-aligned-16x32bx2-x1-b32-f16bea8"></a> **`tcgen05.st.sync.aligned.16x32bx2.x1.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 1；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L6168)

<a id="form-tcgen05-st-sync-aligned-16x32bx2-x1-unpack-16b-b32-6a3f203"></a> **`tcgen05.st.sync.aligned.16x32bx2.x1.unpack::16b.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 1；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L6192)

<a id="form-tcgen05-st-sync-aligned-16x32bx2-x128-b32-b219685"></a> **`tcgen05.st.sync.aligned.16x32bx2.x128.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 128；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L6691)

<a id="form-tcgen05-st-sync-aligned-16x32bx2-x128-unpack-16b-b32-3b1daa1"></a> **`tcgen05.st.sync.aligned.16x32bx2.x128.unpack::16b.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 128；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L6808)

<a id="form-tcgen05-st-sync-aligned-16x32bx2-x16-b32-08389a6"></a> **`tcgen05.st.sync.aligned.16x32bx2.x16.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 16；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L6369)

<a id="form-tcgen05-st-sync-aligned-16x32bx2-x16-unpack-16b-b32-5e0599e"></a> **`tcgen05.st.sync.aligned.16x32bx2.x16.unpack::16b.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 16；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L6402)

<a id="form-tcgen05-st-sync-aligned-16x32bx2-x2-b32-b373a04"></a> **`tcgen05.st.sync.aligned.16x32bx2.x2.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 2；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L6216)

<a id="form-tcgen05-st-sync-aligned-16x32bx2-x2-unpack-16b-b32-4db775b"></a> **`tcgen05.st.sync.aligned.16x32bx2.x2.unpack::16b.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 2；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L6240)

<a id="form-tcgen05-st-sync-aligned-16x32bx2-x32-b32-3a01aa1"></a> **`tcgen05.st.sync.aligned.16x32bx2.x32.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 32；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L6439)

<a id="form-tcgen05-st-sync-aligned-16x32bx2-x32-unpack-16b-b32-35bce31"></a> **`tcgen05.st.sync.aligned.16x32bx2.x32.unpack::16b.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 32；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L6484)

<a id="form-tcgen05-st-sync-aligned-16x32bx2-x4-b32-15eb709"></a> **`tcgen05.st.sync.aligned.16x32bx2.x4.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L6264)

<a id="form-tcgen05-st-sync-aligned-16x32bx2-x4-unpack-16b-b32-372e3e4"></a> **`tcgen05.st.sync.aligned.16x32bx2.x4.unpack::16b.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L6288)

<a id="form-tcgen05-st-sync-aligned-16x32bx2-x64-b32-6089183"></a> **`tcgen05.st.sync.aligned.16x32bx2.x64.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 64；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L6537)

<a id="form-tcgen05-st-sync-aligned-16x32bx2-x64-unpack-16b-b32-da11e24"></a> **`tcgen05.st.sync.aligned.16x32bx2.x64.unpack::16b.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 64；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L6606)

<a id="form-tcgen05-st-sync-aligned-16x32bx2-x8-b32-4984be6"></a> **`tcgen05.st.sync.aligned.16x32bx2.x8.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 8；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L6313)

<a id="form-tcgen05-st-sync-aligned-16x32bx2-x8-unpack-16b-b32-0d584cc"></a> **`tcgen05.st.sync.aligned.16x32bx2.x8.unpack::16b.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 8；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L6340)

<a id="form-tcgen05-st-sync-aligned-16x64b-x1-b32-4c28c35"></a> **`tcgen05.st.sync.aligned.16x64b.x1.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 1；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L5442)

<a id="form-tcgen05-st-sync-aligned-16x64b-x1-unpack-16b-b32-4b26711"></a> **`tcgen05.st.sync.aligned.16x64b.x1.unpack::16b.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 1；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L5466)

<a id="form-tcgen05-st-sync-aligned-16x64b-x128-b32-3c78050"></a> **`tcgen05.st.sync.aligned.16x64b.x128.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 128；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L5965)

<a id="form-tcgen05-st-sync-aligned-16x64b-x128-unpack-16b-b32-beeda49"></a> **`tcgen05.st.sync.aligned.16x64b.x128.unpack::16b.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 128；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L6082)

<a id="form-tcgen05-st-sync-aligned-16x64b-x16-b32-4bdc18b"></a> **`tcgen05.st.sync.aligned.16x64b.x16.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 16；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L5643)

<a id="form-tcgen05-st-sync-aligned-16x64b-x16-unpack-16b-b32-1fd656a"></a> **`tcgen05.st.sync.aligned.16x64b.x16.unpack::16b.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 16；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L5676)

<a id="form-tcgen05-st-sync-aligned-16x64b-x2-b32-62d9e20"></a> **`tcgen05.st.sync.aligned.16x64b.x2.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 2；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L5490)

<a id="form-tcgen05-st-sync-aligned-16x64b-x2-unpack-16b-b32-02fff5a"></a> **`tcgen05.st.sync.aligned.16x64b.x2.unpack::16b.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 2；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L5514)

<a id="form-tcgen05-st-sync-aligned-16x64b-x32-b32-43220be"></a> **`tcgen05.st.sync.aligned.16x64b.x32.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 32；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L5713)

<a id="form-tcgen05-st-sync-aligned-16x64b-x32-unpack-16b-b32-90f7f74"></a> **`tcgen05.st.sync.aligned.16x64b.x32.unpack::16b.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 32；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L5758)

<a id="form-tcgen05-st-sync-aligned-16x64b-x4-b32-a35c978"></a> **`tcgen05.st.sync.aligned.16x64b.x4.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L5538)

<a id="form-tcgen05-st-sync-aligned-16x64b-x4-unpack-16b-b32-3d2779f"></a> **`tcgen05.st.sync.aligned.16x64b.x4.unpack::16b.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L5562)

<a id="form-tcgen05-st-sync-aligned-16x64b-x64-b32-d21cba1"></a> **`tcgen05.st.sync.aligned.16x64b.x64.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 64；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L5811)

<a id="form-tcgen05-st-sync-aligned-16x64b-x64-unpack-16b-b32-7bc8bc5"></a> **`tcgen05.st.sync.aligned.16x64b.x64.unpack::16b.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 64；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L5880)

<a id="form-tcgen05-st-sync-aligned-16x64b-x8-b32-1c51852"></a> **`tcgen05.st.sync.aligned.16x64b.x8.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 8；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L5587)

<a id="form-tcgen05-st-sync-aligned-16x64b-x8-unpack-16b-b32-8ea4fb1"></a> **`tcgen05.st.sync.aligned.16x64b.x8.unpack::16b.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 8；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L5614)

<a id="form-tcgen05-st-sync-aligned-32x32b-x1-b32-5430bfb"></a> **`tcgen05.st.sync.aligned.32x32b.x1.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 1；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L6894)

<a id="form-tcgen05-st-sync-aligned-32x32b-x1-unpack-16b-b32-f69edc8"></a> **`tcgen05.st.sync.aligned.32x32b.x1.unpack::16b.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 1；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L6918)

<a id="form-tcgen05-st-sync-aligned-32x32b-x128-b32-20b849a"></a> **`tcgen05.st.sync.aligned.32x32b.x128.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 128；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L7417)

<a id="form-tcgen05-st-sync-aligned-32x32b-x128-unpack-16b-b32-f96b943"></a> **`tcgen05.st.sync.aligned.32x32b.x128.unpack::16b.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 128；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L7534)

<a id="form-tcgen05-st-sync-aligned-32x32b-x16-b32-62b8628"></a> **`tcgen05.st.sync.aligned.32x32b.x16.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 16；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L7095)

<a id="form-tcgen05-st-sync-aligned-32x32b-x16-unpack-16b-b32-4880a1b"></a> **`tcgen05.st.sync.aligned.32x32b.x16.unpack::16b.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 16；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L7128)

<a id="form-tcgen05-st-sync-aligned-32x32b-x2-b32-2e5d21c"></a> **`tcgen05.st.sync.aligned.32x32b.x2.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 2；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L6942)

<a id="form-tcgen05-st-sync-aligned-32x32b-x2-unpack-16b-b32-a3ba078"></a> **`tcgen05.st.sync.aligned.32x32b.x2.unpack::16b.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 2；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L6966)

<a id="form-tcgen05-st-sync-aligned-32x32b-x32-b32-a9913d8"></a> **`tcgen05.st.sync.aligned.32x32b.x32.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 32；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L7165)

<a id="form-tcgen05-st-sync-aligned-32x32b-x32-unpack-16b-b32-a96bc7f"></a> **`tcgen05.st.sync.aligned.32x32b.x32.unpack::16b.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 32；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L7210)

<a id="form-tcgen05-st-sync-aligned-32x32b-x4-b32-ac7afb6"></a> **`tcgen05.st.sync.aligned.32x32b.x4.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L6990)

<a id="form-tcgen05-st-sync-aligned-32x32b-x4-unpack-16b-b32-c9b6d26"></a> **`tcgen05.st.sync.aligned.32x32b.x4.unpack::16b.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L7014)

<a id="form-tcgen05-st-sync-aligned-32x32b-x64-b32-926bf1b"></a> **`tcgen05.st.sync.aligned.32x32b.x64.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 64；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L7263)

<a id="form-tcgen05-st-sync-aligned-32x32b-x64-unpack-16b-b32-042584b"></a> **`tcgen05.st.sync.aligned.32x32b.x64.unpack::16b.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 64；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L7332)

<a id="form-tcgen05-st-sync-aligned-32x32b-x8-b32-ed50de0"></a> **`tcgen05.st.sync.aligned.32x32b.x8.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 8；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L7039)

<a id="form-tcgen05-st-sync-aligned-32x32b-x8-unpack-16b-b32-1fb8f80"></a> **`tcgen05.st.sync.aligned.32x32b.x8.unpack::16b.b32`**。按 warp 所选访问形状将寄存器数据存入 TMEM。该形式的向量宽或重复数为 8；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L7066)

<a id="form-tcgen05-wait-ld-sync-aligned-11367d3"></a> **`tcgen05.wait::ld.sync.aligned`**。第五代 Tensor Core 操作，按次级操作选择 Tensor Memory、描述符或 barrier。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/barrier.h#L927)

<a id="form-tcgen05-wait-st-sync-aligned-d637bf7"></a> **`tcgen05.wait::st.sync.aligned`**。第五代 Tensor Core 操作，按次级操作选择 Tensor Memory、描述符或 barrier。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/barrier.h#L940)

[返回tcgen05 专题](operand-and-synchronization-contracts.md#operands) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](operand-and-synchronization-contracts-operands-guide.md#category-0ce000a65)
