# TMEM load/store · 由访问形状和重复数确定寄存器字数

先区分地址寄存器和数据寄存器。把实际 atom 的重复数加倍时，地址仍然只有一个接口字；数据分片的长度会变，16b 打包方式也不能靠源变量名判断。

<a id="register-count"></a>

### 每个参与 lane 需要几个 32 位数据字

在固定 SM100 CuTe 头中，src/dst 的寄存器别名是 32 位接口字。对 LOAD，S 是一个 32 位 TMEM 地址，D 是读出的字；对 STORE，D 是地址，S 是写入的字。下表是该版 148 个 LOAD/STORE 模板中实际验证的组合，R 为重复数。

| datapath 数 | 每模式位宽 | 此头里的 R | 每 lane 的数据寄存器字数 |
|---|---|---|---|
| 16 | 32 | 1, 2, 4, 8, 16, 32, 64, 128 | 1 × R |
| 16 | 64 | 1, 2, 4, 8, 16, 32, 64, 128 | 1 × R |
| 16 | 128 | 1, 2, 4, 8, 16, 32, 64 | 2 × R |
| 16 | 256 | 1, 2, 4, 8, 16, 32 | 4 × R |
| 32 | 32 | 1, 2, 4, 8, 16, 32, 64, 128 | 1 × R |

16dp×32b 是要注意的反例：实际 PTX 为 16x32bx2，小半片有两份，R=1 仍是一个数据字而不是半个字。16dp×256b 的 R=1 则给四个字。同规格名尾带 _16b 的 pack/unpack 会改变 16 位分量如何装进字，不能仅凭字数判断元素解释。完整图块的逻辑 dtype、lane 参与、TMEM 地址与 wait::ld/wait::st 各自核验。[16x32bx2 的真实 PTX 和立即数](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2652-L2670) · [16dp×256b 的 store](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L4124-L4150) · [反向 store 的地址与数据](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L6158-L6175)

[返回TMEM load/store 专题](b300-blockscaled-gemm-layout.md#atom-selection) · [GPU Wiki 目录](../../README.md)
