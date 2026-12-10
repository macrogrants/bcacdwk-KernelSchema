# L20D 的 MXFP4 GEMM 怎样接输入、验输出

H5 编排读稿。内部合同与 ATH 正式接口材料沿用原受众。

<a id="input-contract"></a>

## 同一份 payload 要配哪种 scale

A 和 B 均按一个字节两个 E2M1 解码，低 nibble 在前。把逻辑 K 每 32 项相同的 scale 展开后，计算 A×Bᵀ，再按实参应用 alpha 和 C，最后转到 D 的 dtype 并写回。原题把量化时的 UE8M0 转成 FP32 二次幂送入 ABI，冻结候选另要求 BF16 D。公开示例 89 默认 UE4M3/16，两侧 scale 均要分组、重编码并依示例布局排列。用相同 CUTLASS 类型在主机往返，2⁻⁹ 原值可表示，2⁻¹² 得 0，2⁹ 得 448。应把重编码后的数据也送进独立参考，逐项检查可表示性。

同一 case 的 ABI 与计时窗；正确性 record 与 profile 属两个过程。[计时列怎样对应同一 capture](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#launch)

<a id="dispatch"></a>

## 如何确认这一支真的运行

固定算子包 448ab852 的 certificate、selection、NCU result 均选中同一候选树。源码包含单/双 CTA 的 block32 实现和 K%256、N%128 等门禁。历史记录确有 mxf4_gemm_kernel。每条指令是否落在该 launch 的执行路径，仍需历史模块、行表和 PC 数据。

同一认证树、case 与具名 launch；原 cubin 缺。[计时列怎样对应同一 capture](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#launch)

<a id="reference-check"></a>

## 尾行与三种 K 如何验

自写解码控制可以取人工 K=34，对前 32 项正负交替，再让余下两项使用第二组 scale，点积应为 7。该输入检验解码、nibble 顺序及组边界。原 case 0 有 M 尾块，K 可被 256 整除，除以 atom K96 有余数。fixed/domain 通过对应同候选树。库例换了 scale、tile 或尾部谓词后需在自己的实际调用上核输出。

编辑原证索引。[r08_a_programming.tsv](../../../r08_a_programming.tsv) · [r12_a_case.tsv](../../../r12_a_case.tsv) · [r12_b_scales.tsv](../../../r12_b_scales.tsv)
