# B300 的两套 INT8 分母

NVIDIA Blackwell Ultra Datasheet 编号 4169750，页尾标 Oct25。NVIDIA 资料入口的发布日期为 2025-10-06，页面修改日期为 2026-08-18。2026-12-04 从当前 HGX 与 GB300 官网分别跟到资料入口、原 PDF，入口仍指向相同的 438824 字节。七页 PDF 的 SHA-256 为 `ccdffc064731cc160016f4c7a77ecfa37983038bcaf60e39190ba4175b39c7c8`，与历史凭据完全一致。已把第五页临时渲染到 135 dpi，直接按视觉分区、列头、上标和页下脚注核对。第七页版权行核版号。[原件第 5 页](https://dam-cdn.nvd.orangelogic.com/AssetLink/1k0p832eq8r5ca0u5383ie5o4tp3bst1.pdf#page=5) · [发布入口](https://resources.nvidia.com/en-us-blackwell-architecture/blackwell-ultra-datasheet)

## 为什么单卡会出现 153.5 与 187.5 TOPS

| 读者拿到的硬件对象 | 原厂量与版面位置 | 可复算的量 |
| --- | --- | --- |
| HGX B300 内的一颗 GPU | 第五页横条 Individual Blackwell Ultra GPU Specifications 下方，右侧 HGX；INT8 Tensor Core² 印 307 TOPS | 脚注 2 给定 dense 为 sparse 的一半。307 / 2 = **153.5 dense TOPS**。307 是单 GPU sparse 的厂商印值。 |
| HGX B300 八张 SXM 的平台 | 另一份官网 HGX Specifications，HGX B300 / Form Factor 为 8× Blackwell Ultra SXM；INT8 Tensor Core² 写 3 POPS，脚注 2 同样说明 sparse、dense 减半。当前页面响应的 Last-Modified 为 2026-11-04，此项是响应元数据。 | 十进制 3 × 1000 / 8 = **375 sparse TOPS/GPU**，375 / 2 = **187.5 dense TOPS/GPU**。两数是从八卡整数字样均分的结果。 |
| GB300 NVL72 内的一颗 GPU | 同一 PDF 下半表左列，INT8 Tensor Core² 印 330 TOPS | 同脚注 330 / 2 = **165 dense TOPS**。上半左列的 72 GPU + 36 Grace CPU 指整架。 |
| 整套 GB300 NVL72 | 另一个官网 NVL72 技术规格的 72 GPU 系统行列 INT8 Tensor Core 24 POPS，该表说明 Tensor 默认含稀疏。 | 单卡列与平台列的显示精度各自保留。330 × 72 / 1000 = 23.76 POPS，可与 24 并读。 |

PDF 第五页**上半没有系统 INT8 行**，给出的系统算力仅 FP4、FP8/FP6。HGX 官网的 3 POPS 是可独立复读的第二处原厂来源。若用 PDF 单 GPU 307 × 8 得到 2456 TOPS，即 2.456 POPS，与网页印作 3 POPS 有出入。两处材料都没有给出足以解释这项出入的未舍入规格、时钟或 SKU 条件。若需要回答 HGX 单 GPU 发布值，引用 307 与脚注换算 153.5；若要复现均摊算法，保留 3 POPS、8 和 375/187.5。两表都是发布规格，给不了持续 IMMA 的工作量或时间窗。[HGX 平台的规格与脚注](https://www.nvidia.com/en-us/data-center/hgx/#specifications) · [GB300 NVL72 平台规格](https://www.nvidia.com/en-us/data-center/gb300-nvl72/) · [Blackwell Ultra 第 5 页](https://dam-cdn.nvd.orangelogic.com/AssetLink/1k0p832eq8r5ca0u5383ie5o4tp3bst1.pdf#page=5)

## 交叉读同页的其它行

- FP4 的脚注 1 按 sparse、dense 成对列印。HGX 单 GPU 为 18、14 PFLOPS，平台 144、108 PFLOPS；108 / 8 = 13.5，与单 GPU 所印 14 分别引述。GB300 NVL72 单 GPU 为 20、15 PFLOPS，平台 1440、1080 PFLOPS。把 FP4 的 dense 当作 sparse 的一半会覆盖原表的明示值。
- 带脚注 2 的 HGX 单 GPU FP8/FP6 为 9 sparse、4.5 dense PFLOPS，FP16/BF16 为 4.5 sparse、2.25 dense PFLOPS，TF32 为 2.2 sparse、1.1 dense PFLOPS。FP16/BF16 的右格单位原印 `PLFOPS`；HGX 网站 36 PFLOPS / 8、同 PDF 左格 5 PFLOPS 支持将单位校读为 PFLOPS。左列 GB300 NVL72 单 GPU 的对应 sparse 印值依次为 10、5、2.5 PFLOPS。
- 无脚注 2 的 HGX 单 GPU FP32 为 75 TFLOPS，合列 FP64/FP64 Tensor Core 为 1.2 TFLOPS；左列分别是 80 与 1.3 TFLOPS。合列没有按独立指令拆数。
- HGX 单 GPU 的 HBM3E 为 270 GB、7.7 TB/s，TDP 可配置至 1100 W，左列为 279 GB、8 TB/s、1400 W。上半的 HGX 平台 2.1 TB、62 TB/s、14.4 TB/s 是总快速内存、总内存带宽、总 NVLink Switch 带宽三项；NVL72 对应 37 TB、576 TB/s、130 TB/s。下半的互连 1.8 TB/s NVLink、256 GB/s PCIe Gen6 跨两列居中，与整机交换带宽各有分母。脚注 3 挂在解码器行，不修饰计算行。

以上均是按厂规版本写的读表说明。由当前两份 B300 产品入口找到的资料仍是 Oct25 PDF；官网 HGX 平台表是独立载体，网页更新时间无法给 PDF 凭空产生新版号。[原始版面与脚注](https://dam-cdn.nvd.orangelogic.com/AssetLink/1k0p832eq8r5ca0u5383ie5o4tp3bst1.pdf#page=5) · [HGX 平台](https://www.nvidia.com/en-us/data-center/hgx/#specifications)
