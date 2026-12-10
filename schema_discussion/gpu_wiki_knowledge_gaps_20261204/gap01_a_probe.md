# R1A 本机回验与原图校读

临时原件及编译输出位于 `~/gpu_wiki_gap_collect_20261204/gap01_a_*`。下列都是固定源码与本机宿主可以复核的结果。没有运行 B300、H100 或 NVLink multicast GPU kernel。

## SM103 block-scaled mainloop

在 `reference-projects/cutlass` 的 `e8ecfad75b44d1ad56264f5001d877e9e47fe080`，从例 89 取原来的配置和两个 CollectiveBuilder。临时 `gap01_a_stage.cu` 源 SHA256 为 `a6eeaaf2911ae77e88b6a791cf1ba8ae8ea4d73663b5e5d6604cad7c374cc66d`。保留到第151行，接下面的宿主读取函数和匹配的 `#endif`。工具为 nvcc V13.1.115；目标 sm_103a；宿主编译器 gcc-toolset-13；c++17 和 --expt-relaxed-constexpr；三个 include root 为 include、tools/util/include、examples/common。

```cpp
template<class M> void dump() {
  printf("%d %d %d %u %u %zu %zu\n",
         M::DispatchPolicy::Stages, M::DispatchPolicy::LoadSFPipelineStageCount,
         M::SF_BUFFERS_PER_TILE_K, M::ABTmaTransactionBytes, M::SFTransactionBytes,
         sizeof(typename M::TensorStorage), sizeof(typename M::PipelineStorage));
}
int main() { dump<CollectiveMainloop1Sm>(); dump<CollectiveMainloop2Sm>(); }
```

| 原版例89的默认类型 | AB 级数 | scale 级数 | 每个K tile 的scale buffer | AB TMA barrier 字节 | SF barrier 字节 | TensorStorage B | PipelineStorage B |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1SM，128×256×768，VS16 | 4 | 7 | 4 | 49152 | 4608 | 228864 | 176 |
| 2SM，256×256×768，VS16 | 6 | 7 | 4 | 65536 | 9216 | 228864 | 208 |

按同一 checkout 核 `include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl:69–88` 的两次整数除法、`include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp:315–322` 的 AtomThrShape 倍数及 `:1121–1129` 的每组 scale 使用频次。barrier byte count 按具体发起协议解释。上述数字用 `sizeof` 和编译期常量读取，无运行时 DRAM 计数或带宽。

## PTX 至 SASS

输入按 `reference-projects/flashinfer@0cb2bc9b` 内嵌 NVIDIA Apache-2.0 具名 f16x8 load-reduce、store 包装器的参数形态自写。模块独立声明两个 64-bit 地址，下面两句以四个 32-bit 临时结果串起。禁止借该静态入口推断设备地址已映射到 multicast。

```ptx
multimem.ld_reduce.global.add.v4.f16x2 {v0,v1,v2,v3},[inptr];
multimem.st.global.v4.f16x2 [outptr],{v0,v1,v2,v3};
```

PTX ISA 9.1，ptxas 13.1.115；分别改变 `.target` 和 `ptxas -arch` 后调用 `cuobjdump --dump-sass`。入口 `mm_example` 两个目标均得到相对 PC 0x20 的 `LDGMC.E.ADD.F16x8.RN.STRONG.SYS`，及 0x50 的 `STG.E.128`。sm_90 cubin SHA256 `33ed31c5be0b9f9a4495b9ea499ffc5dc5cd5adba90c6ddd54cddd220dc53bba`，sm_103 cubin SHA256 `9ec5724d41fa0e7be4cf6f9643f8b7c8e2add50d4d0cca4b82b586ada1da4c81`。sm_80 两句均报 requires .target sm_90 or higher，退出255。每个目标的输入及通过目标的反汇编在 `gap01_a_mm_sm_*`。

## NCU 报告处理反例

对 AKA `e09aea9a` 的 `row_key.py:75–133` 用 `python3 -B` 直接调用 `diff_captures`，同 key 一边的 `counters.bytes=None` 变为 8，返回 `a=None, b=8.0, delta=8.0`。有序两行 `K:7,K:11` 与单行 `K:11` 比较，返回 `status=same`。比较器构造字典时重复键取末项，数字缺值差分回退到零；展示差值前需要保留输入的缺值状态与唯一性。

对 `source_metrics.py:142–189` 的真实 `collect` 函数注入 SDK 输入服务的可控替身，令同一 metric 可加，correlation 两个实例都来自绝对 0x1020，源行为 p.cu:9，cubin base 为 0x1000，值 3、5。源行返回 `sectors.sum=8.0, coverage={32}`，SASS 的相对地址32返回 `sectors.sum=3, coverage=1`。这揭示该实现的重复键处理。人工数不能称为 NCU 采到的设备样本。

## CUTLASS 原图

检查固定对象中的原始 PNG。3.0 图有 A100/A40/H100/L40 图例及百分比纵轴；3.1 图改为同一 H100 SXM5 的两个 K、相对于前一套软件的 speedup。3.1 README 的图链接指向后者，旁边说明仍描述四卡。2.8 图的图例为 A100、A2、Titan V、2080Ti；2.2 图只有 2080Ti、A100、Titan V。3.5.1 的 FP8 图给百分比增幅。3.0、3.1、2.8、2.2、3.5.1-FP8 的图 SHA256 分别是问题表 A01、A02 所载，以及 `a34e6788b0eee5b96593c1a9ec25cca7faf4d5339517fadac849ddb595877891`、`8426bfafa8168de1a7f29f3b3ba4fb17b591fc8e23f75035156e5062aaa0be15`、`58a2a240a0a14cb23534efff348fd724a7c74e737d044eca760e6d88f022d352`。近似值读到整数百分数或百分之一倍，只有图，未找到这些柱高的精确原始数据表；保留“约”及原图可分辨精度。
