# 读指令探针的条件

按所需操作选择字段。对应的表给原条件、单位、测量或模型身份及固定版本出典。 [返回主题](instructions.md#activation-math) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## dead paths的方法与判读 · 测法及适用条件

| 测量主题 | 已知条件或失败原因 | 取得方法与原定位 |
| --- | --- | --- |
| <a id="v-72dc49d60edb"></a>compute_units_ext/04e72f76 | 编译器折叠后回边中的被测指令数不符，此结构的读数作废。；负对照 | `get d:compute_units_ext/04e72f76` |
| <a id="v-939c4dd8485f"></a>compute_units_ext/07d3340b | 编译器折叠后回边中的被测指令数不符，此结构的读数作废。；负对照 | `get d:compute_units_ext/07d3340b` |
| <a id="v-51008737247a"></a>compute_units_ext/0b4917ee | 来源以每线程寄存器乘线程数判为启动受限，故无有效性能测量。；[1024 threads]；负对照 | `get d:compute_units_ext/0b4917ee` |
| <a id="v-84882addc957"></a>compute_units_ext/13efea2f | 来源以每线程寄存器乘线程数判为启动受限，故无有效性能测量。；[1024 threads]；负对照 | `get d:compute_units_ext/13efea2f` |
| <a id="v-67b9a38e4198"></a>compute_units_ext/1970807f | 来源以每线程寄存器乘线程数判为启动受限，故无有效性能测量。；[928 threads]；负对照 | `get d:compute_units_ext/1970807f` |
| <a id="v-c0294bae4843"></a>compute_units_ext/1cadfb7e | 来源以每线程寄存器乘线程数判为启动受限，故无有效性能测量。；[512 threads]；负对照 | `get d:compute_units_ext/1cadfb7e` |
| <a id="v-6a4da373995e"></a>compute_units_ext/24670059 | 编译器折叠后回边中的被测指令数不符，此结构的读数作废。；负对照 | `get d:compute_units_ext/24670059` |
| <a id="v-cab5aa5363bd"></a>compute_units_ext/255811ec | 编译器折叠后回边中的被测指令数不符，此结构的读数作废。；负对照 | `get d:compute_units_ext/255811ec` |
| <a id="v-46722114f29e"></a>compute_units_ext/2cc8527c | 来源以每线程寄存器乘线程数判为启动受限，故无有效性能测量。；[928 threads]；U1_unit=INT-ALU，U2_instr=IMAD，U3_fmt=int32，U4_ilp_accumulators=64，U6_dep_shape=all-independent，U7_coexist=exclusive，U8_predication=all-32-lane，U5_conc=nthreads=928，mask=0x11111111；负对照 | `get d:compute_units_ext/2cc8527c` |
| <a id="v-f3f156346ccd"></a>compute_units_ext/2da21340 | 来源以每线程寄存器乘线程数判为启动受限，故无有效性能测量。；[1024 threads]；负对照 | `get d:compute_units_ext/2da21340` |
| <a id="v-d0e71eeed4dd"></a>compute_units_ext/303b4f1d | 编译器折叠后回边中的被测指令数不符，此结构的读数作废。；负对照 | `get d:compute_units_ext/303b4f1d` |
| <a id="v-fe5f87c5cdff"></a>compute_units_ext/3508591e | 来源以每线程寄存器乘线程数判为启动受限，故无有效性能测量。；[928 threads]；负对照 | `get d:compute_units_ext/3508591e` |
| <a id="v-1a339f441003"></a>compute_units_ext/3565b10f | 编译器折叠后回边中的被测指令数不符，此结构的读数作废。；负对照 | `get d:compute_units_ext/3565b10f` |
| <a id="v-e38ec1f8886a"></a>compute_units_ext/3aab54ac | 编译器折叠后回边中的被测指令数不符，此结构的读数作废。；负对照 | `get d:compute_units_ext/3aab54ac` |
| <a id="v-fa2292130426"></a>compute_units_ext/3e98e9aa | 编译器折叠后回边中的被测指令数不符，此结构的读数作废。；负对照 | `get d:compute_units_ext/3e98e9aa` |
| <a id="v-66591db98147"></a>compute_units_ext/4a19ec08 | 编译器折叠后回边中的被测指令数不符，此结构的读数作废。；负对照 | `get d:compute_units_ext/4a19ec08` |
| <a id="v-3f650b248320"></a>compute_units_ext/4af5fad1 | 来源以每线程寄存器乘线程数判为启动受限，故无有效性能测量。；[1024 threads]；负对照 | `get d:compute_units_ext/4af5fad1` |
| <a id="v-466c52b9a2a6"></a>compute_units_ext/4bce965b | 编译器折叠后回边中的被测指令数不符，此结构的读数作废。；负对照 | `get d:compute_units_ext/4bce965b` |
| <a id="v-067a08d1d96e"></a>compute_units_ext/4dd7d410 | 编译器折叠后回边中的被测指令数不符，此结构的读数作废。；负对照 | `get d:compute_units_ext/4dd7d410` |
| <a id="v-ea221e40f257"></a>compute_units_ext/4f30909a | 编译器折叠后回边中的被测指令数不符，此结构的读数作废。；负对照 | `get d:compute_units_ext/4f30909a` |
| <a id="v-83dcbbebdc4b"></a>compute_units_ext/561b87cc | 编译器折叠后回边中的被测指令数不符，此结构的读数作废。；负对照 | `get d:compute_units_ext/561b87cc` |
| <a id="v-43644d1e7c0f"></a>compute_units_ext/57909842 | 编译器折叠后回边中的被测指令数不符，此结构的读数作废。；负对照 | `get d:compute_units_ext/57909842` |
| <a id="v-dfb31cb1d9a2"></a>compute_units_ext/58120566 | 编译器折叠后回边中的被测指令数不符，此结构的读数作废。；负对照 | `get d:compute_units_ext/58120566` |
| <a id="v-f1a2fac4d3e2"></a>compute_units_ext/597abbed | 编译器折叠后回边中的被测指令数不符，此结构的读数作废。；负对照 | `get d:compute_units_ext/597abbed` |
| <a id="v-512d5f787383"></a>compute_units_ext/64ccdb18 | 编译器折叠后回边中的被测指令数不符，此结构的读数作废。；负对照 | `get d:compute_units_ext/64ccdb18` |
| <a id="v-e1734a82ae15"></a>compute_units_ext/6931940e | 来源以每线程寄存器乘线程数判为启动受限，故无有效性能测量。；[1024 threads]；负对照 | `get d:compute_units_ext/6931940e` |
| <a id="v-b4e5eeeb5ffa"></a>compute_units_ext/6c4d4b04 | 编译器折叠后回边中的被测指令数不符，此结构的读数作废。；负对照 | `get d:compute_units_ext/6c4d4b04` |
| <a id="v-efbf5b5589fe"></a>compute_units_ext/714ee27a | 来源以每线程寄存器乘线程数判为启动受限，故无有效性能测量。；[1024 threads]；负对照 | `get d:compute_units_ext/714ee27a` |
| <a id="v-c9a1fa473899"></a>compute_units_ext/73a77d03 | 编译器折叠后回边中的被测指令数不符，此结构的读数作废。；负对照 | `get d:compute_units_ext/73a77d03` |
| <a id="v-06a6584d714f"></a>compute_units_ext/7476d17a | 编译器折叠后回边中的被测指令数不符，此结构的读数作废。；负对照 | `get d:compute_units_ext/7476d17a` |
| <a id="v-ebd650987a40"></a>compute_units_ext/761b4d65 | 编译器折叠后回边中的被测指令数不符，此结构的读数作废。；负对照 | `get d:compute_units_ext/761b4d65` |
| <a id="v-bf946e2118cd"></a>compute_units_ext/79c33bb7 | 编译器折叠后回边中的被测指令数不符，此结构的读数作废。；负对照 | `get d:compute_units_ext/79c33bb7` |
| <a id="v-7b9b2c350a35"></a>compute_units_ext/7a09e714 | 来源以每线程寄存器乘线程数判为启动受限，故无有效性能测量。；[928 threads]；负对照 | `get d:compute_units_ext/7a09e714` |
| <a id="v-690da753e495"></a>compute_units_ext/7b89329f | 编译器折叠后回边中的被测指令数不符，此结构的读数作废。；负对照 | `get d:compute_units_ext/7b89329f` |
| <a id="v-cf7d483e33dc"></a>compute_units_ext/80d6f18b | 编译器折叠后回边中的被测指令数不符，此结构的读数作废。；负对照 | `get d:compute_units_ext/80d6f18b` |
| <a id="v-e151d871072b"></a>compute_units_ext/84a1a0fa | 编译器折叠后回边中的被测指令数不符，此结构的读数作废。；负对照 | `get d:compute_units_ext/84a1a0fa` |
| <a id="v-a6f8f4c33f82"></a>compute_units_ext/84eaedae | 编译器折叠后回边中的被测指令数不符，此结构的读数作废。；负对照 | `get d:compute_units_ext/84eaedae` |
| <a id="v-9f75c023ece1"></a>compute_units_ext/87bda7f4 | 编译器折叠后回边中的被测指令数不符，此结构的读数作废。；负对照 | `get d:compute_units_ext/87bda7f4` |
| <a id="v-5cdfc726579e"></a>compute_units_ext/8bead608 | 编译器折叠后回边中的被测指令数不符，此结构的读数作废。；负对照 | `get d:compute_units_ext/8bead608` |
| <a id="v-cd5a188c0065"></a>compute_units_ext/95c43274 | 编译器折叠后回边中的被测指令数不符，此结构的读数作废。；负对照 | `get d:compute_units_ext/95c43274` |
| <a id="v-6144fc6bad3f"></a>compute_units_ext/9c01aa38 | 编译器折叠后回边中的被测指令数不符，此结构的读数作废。；负对照 | `get d:compute_units_ext/9c01aa38` |
| <a id="v-f5df061da902"></a>compute_units_ext/9e59760c | 来源以每线程寄存器乘线程数判为启动受限，故无有效性能测量。；[928 threads]；U1_unit=FP32-ALU，U2_instr=FFMA，U3_fmt=fp32，U4_ilp_accumulators=64，U6_dep_shape=all-independent，U7_coexist=exclusive，U8_predication=all-32-lane，U5_conc=nthreads=928，mask=0x11111111；负对照 | `get d:compute_units_ext/9e59760c` |
| <a id="v-f4e45428028d"></a>compute_units_ext/a209d0a0 | 编译器折叠后回边中的被测指令数不符，此结构的读数作废。；负对照 | `get d:compute_units_ext/a209d0a0` |
| <a id="v-5fba52490487"></a>compute_units_ext/a4021e59 | 编译器折叠后回边中的被测指令数不符，此结构的读数作废。；负对照 | `get d:compute_units_ext/a4021e59` |
| <a id="v-dc4a7187ac3c"></a>compute_units_ext/a5b92feb | 编译器折叠后回边中的被测指令数不符，此结构的读数作废。；负对照 | `get d:compute_units_ext/a5b92feb` |
| <a id="v-7b89fa37f347"></a>compute_units_ext/a6f91849 | 编译器折叠后回边中的被测指令数不符，此结构的读数作废。；负对照 | `get d:compute_units_ext/a6f91849` |
| <a id="v-a7d54388b090"></a>compute_units_ext/ab6612c8 | 编译器折叠后回边中的被测指令数不符，此结构的读数作废。；负对照 | `get d:compute_units_ext/ab6612c8` |
| <a id="v-1e6a459bdb6d"></a>compute_units_ext/ace13055 | 编译器折叠后回边中的被测指令数不符，此结构的读数作废。；负对照 | `get d:compute_units_ext/ace13055` |
| <a id="v-ad36ef7e1cc4"></a>compute_units_ext/adfb8180 | 编译器折叠后回边中的被测指令数不符，此结构的读数作废。；负对照 | `get d:compute_units_ext/adfb8180` |
| <a id="v-ba29ea4e332f"></a>compute_units_ext/aee01ac2 | 编译器折叠后回边中的被测指令数不符，此结构的读数作废。；负对照 | `get d:compute_units_ext/aee01ac2` |
| <a id="v-0bfce0e6ccba"></a>compute_units_ext/b17f6503 | 编译器折叠后回边中的被测指令数不符，此结构的读数作废。；负对照 | `get d:compute_units_ext/b17f6503` |
| <a id="v-9fac87a4ad1e"></a>compute_units_ext/b192f364 | 来源以每线程寄存器乘线程数判为启动受限，故无有效性能测量。；[928 threads]；U1_unit=INT-ALU，U2_instr=LOP3，U3_fmt=int32，U4_ilp_accumulators=64，U6_dep_shape=all-independent，U7_coexist=exclusive，U8_predication=all-32-lane，U5_conc=nthreads=928，mask=0x11111111；负对照 | `get d:compute_units_ext/b192f364` |
| <a id="v-7dbede4c05ca"></a>compute_units_ext/b923aef3 | 编译器折叠后回边中的被测指令数不符，此结构的读数作废。；负对照 | `get d:compute_units_ext/b923aef3` |
| <a id="v-013b1722caf1"></a>compute_units_ext/b9771f2e | 来源以每线程寄存器乘线程数判为启动受限，故无有效性能测量。；[1024 threads]；负对照 | `get d:compute_units_ext/b9771f2e` |
| <a id="v-c48a6f575ca4"></a>compute_units_ext/c440793a | 138 × 448 = 61824 &lt; 65536，实际 launch 失败，原吞吐字段 null；原错码未给。；[448 threads]；U1_unit=FP64-ALU，U2_instr=DFMA，U3_fmt=fp64，U4_ilp_accumulators=64，U6_dep_shape=all-independent，U7_coexist=exclusive，U8_predication=all-32-lane，U5_conc=nthreads=448，mask=0x3333；负对照 | `get d:compute_units_ext/c440793a` |
| <a id="v-ed17f99b26da"></a>compute_units_ext/cab5be9a | 编译器折叠后回边中的被测指令数不符，此结构的读数作废。；负对照 | `get d:compute_units_ext/cab5be9a` |
| <a id="v-ed2e8614942c"></a>compute_units_ext/cae99e81 | 编译器折叠后回边中的被测指令数不符，此结构的读数作废。；负对照 | `get d:compute_units_ext/cae99e81` |
| <a id="v-174c6f751a73"></a>compute_units_ext/cfb9df37 | 编译器折叠后回边中的被测指令数不符，此结构的读数作废。；负对照 | `get d:compute_units_ext/cfb9df37` |
| <a id="v-c7d0adcb21ce"></a>compute_units_ext/d1460596 | 编译器折叠后回边中的被测指令数不符，此结构的读数作废。；负对照 | `get d:compute_units_ext/d1460596` |
| <a id="v-679c67672f87"></a>compute_units_ext/d453a63b | 编译器折叠后回边中的被测指令数不符，此结构的读数作废。；负对照 | `get d:compute_units_ext/d453a63b` |
| <a id="v-cdf84407f72a"></a>compute_units_ext/e70ce038 | 来源以每线程寄存器乘线程数判为启动受限，故无有效性能测量。；[1024 threads]；负对照 | `get d:compute_units_ext/e70ce038` |
| <a id="v-9278378b0420"></a>compute_units_ext/e92aa12b | 编译器折叠后回边中的被测指令数不符，此结构的读数作废。；负对照 | `get d:compute_units_ext/e92aa12b` |
| <a id="v-cdfe57736f4b"></a>compute_units_ext/e9d55f67 | 编译器折叠后回边中的被测指令数不符，此结构的读数作废。；负对照 | `get d:compute_units_ext/e9d55f67` |
| <a id="v-865583b27e03"></a>compute_units_ext/eee0286c | 编译器折叠后回边中的被测指令数不符，此结构的读数作废。；负对照 | `get d:compute_units_ext/eee0286c` |
| <a id="v-173763d1bdd1"></a>compute_units_ext/f0cb9e7d | 来源以每线程寄存器乘线程数判为启动受限，故无有效性能测量。；[1024 threads]；负对照 | `get d:compute_units_ext/f0cb9e7d` |
| <a id="v-51a6516cc2ac"></a>compute_units_ext/f3f7f9bc | 编译器折叠后回边中的被测指令数不符，此结构的读数作废。；负对照 | `get d:compute_units_ext/f3f7f9bc` |
| <a id="v-9a17d53a39a4"></a>compute_units_ext/f5dce426 | 编译器折叠后回边中的被测指令数不符，此结构的读数作废。；负对照 | `get d:compute_units_ext/f5dce426` |
| <a id="v-21a42ca89b4a"></a>compute_units_ext/f9baccad | 138 × 416 = 57408 &lt; 65536，实际 launch 失败，原吞吐字段 null；原错码未给。；[416 threads]；U1_unit=FP64-ALU，U2_instr=DFMA，U3_fmt=fp64，U4_ilp_accumulators=64，U6_dep_shape=all-independent，U7_coexist=exclusive，U8_predication=all-32-lane，U5_conc=nthreads=416，mask=0x1111；负对照 | `get d:compute_units_ext/f9baccad` |
| <a id="v-50905b2b2696"></a>compute_units_ext/fcd334b0 | 来源以每线程寄存器乘线程数判为启动受限，故无有效性能测量。；[512 threads]；负对照 | `get d:compute_units_ext/fcd334b0` |
| <a id="v-c1d7e5eec918"></a>decompression_engine/5ae29119 | 该驱动 batch 解压接口仅开放 DEFLATE/SNAPPY/LZ4，ANS 的旧带宽非本方法实得。；D1_pair=DRAM-&gt;DRAM，D2_instr=cuMemBatchDecompressAsync，D3_fmt=ans，D5_pattern=batch-decompress，D6_align=engine，D7_hint=default，D8_resid=DMA/engine，D10_dir=decompress，D11_unit=HW-decompression-engine，D12_sparse=dense；负对照 | `get d:decompression_engine/5ae29119` |
| <a id="v-29925eb2cbff"></a>global_ld/7e611b5f | 128 位加载须满足 16B 自然对齐，此形态没有有效搬运时间。；D1_pair=DRAM-&gt;reg，D2_instr=ld.global.v4.f32，D3_fmt=fp32(4B)，D4_shape=bytes=268435456，D5_pattern=contiguous，D6_align=4B-misaligned(128-bit)，D7_hint=default，D8_resid=cold-DRAM，D10_dir=load，D11_unit=LSU，D12_sparse=dense；负对照 | `get d:global_ld/7e611b5f` |
| <a id="v-4ff8a525dd12"></a>mmu_tlb/f32b9bd1 | 接口只显出 2MB 页下约 3–4GB 的 reach 拐点，表项数、层数和相联度不可直接读。；D1_pair=TLB structure，D4_shape=quantity=L1/L2-TLB entry counts, associativity, #levels，D11_unit=MMU；负对照 | `get d:mmu_tlb/f32b9bd1` |
| <a id="v-f56a15566a96"></a>nvlink_p2p/aafaf611 | 指定的两张卡位于同一 NUMA 节点，缺跨 NUMA 设备对。；D3_fmt=raw-bytes，D6_align=256B(cudaMalloc)，D7_hint=default，D8_resid=peer-DRAM(NVLink)，D12_sparse=dense，D1_pair=peerDRAM-&gt;DRAM(cross-NUMA)，D2_instr=cudaMemcpyPeerAsync(copy-engine)，D5_pattern=contiguous，D10_dir=copy，D11_unit=copy-engine(DMA)；负对照 | `get d:nvlink_p2p/aafaf611` |
| <a id="v-ec270156da51"></a>tcgen05_mma/fb2dd286 | sm_103a 汇编不支持此 TCGEN i8 kind。；编译可接受性 | `get d:tcgen05_mma/fb2dd286` |
| <a id="v-e1d8f66f2a6a"></a>tma_bulk/9995621f | TMA 的单轴 box 超过 256 元素，被编码器拒绝。；D1_pair=DRAM-&gt;SMEM(TMA)，D2_instr=cp.async.bulk.tensor.1d.tile，D3_fmt=fp16/bf16(2B)，D4_shape=rank=1，tileX=512，tile_bytes=1024，nTilesPerCTA=1771，D5_pattern=contiguous-1D，D6_align=128B(TMA box)，D7_hint=default，D8_resid=cold-DRAM(&gt;L2)，D9_conc=grid=592，block=256，stages=4，D10_dir=load，D11_unit=TMA-unit，D12_sparse=dense；负对照 | `get d:tma_bulk/9995621f` |
| <a id="v-39faba24c0ae"></a>tma_bulk/a7fa273b | 四级缓冲所需 262144B 超过所报 232448B 容量。；D1_pair=DRAM-&gt;SMEM(TMA)，D2_instr=cp.async.bulk.tensor.2d.tile，D3_fmt=fp16/bf16(2B)，D4_shape=rank=2，tileX=256，tileY=128，tile_bytes=65536，nTilesPerCTA=27，D5_pattern=contiguous-2D-tile，D6_align=128B(TMA box)，D7_hint=default，D8_resid=cold-DRAM(&gt;L2)，D9_conc=grid=592，block=256，stages=4，D10_dir=load，D11_unit=TMA-unit，D12_sparse=dense；负对照 | `get d:tma_bulk/a7fa273b` |
| <a id="v-9b2c72ac8199"></a>v8_align/4d241bbb | 该具体向量宽度与指针偏移违反自然对齐，报告运行错误，无法计带宽。；负对照 | `get d:v8_align/4d241bbb` |
| <a id="v-8ffdd34605df"></a>v8_align/4e021050 | 该具体向量宽度与指针偏移违反自然对齐，报告运行错误，无法计带宽。；负对照 | `get d:v8_align/4e021050` |
| <a id="v-d8b9a34ded04"></a>v8_align/594cf4f6 | 该具体向量宽度与指针偏移违反自然对齐，报告运行错误，无法计带宽。；负对照 | `get d:v8_align/594cf4f6` |
| <a id="v-ac829d83086a"></a>v8_align/64e4f02c | 该具体向量宽度与指针偏移违反自然对齐，报告运行错误，无法计带宽。；负对照 | `get d:v8_align/64e4f02c` |
| <a id="v-b13e6b6818b6"></a>v8_align/d6b43576 | 该具体向量宽度与指针偏移违反自然对齐，报告运行错误，无法计带宽。；负对照 | `get d:v8_align/d6b43576` |
| <a id="v-e6ca96a6c7b6"></a>v8_align/e1faa2f3 | 该具体向量宽度与指针偏移违反自然对齐，报告运行错误，无法计带宽。；负对照 | `get d:v8_align/e1faa2f3` |
| <a id="v-d86f85d6b484"></a>compute_units_ext/f9baccad | compute_units_ext/f9baccad &#124; 修订 &#124; 138 × 416 = 57408，小于 65536，余 8128；保留 DFMA 配置失败状态，删除总寄存器超上限的归因。 | `get d:compute_units_ext/f9baccad` |
| <a id="v-f857904c3ceb"></a>compute_units_ext/c440793a | compute_units_ext/c440793a &#124; 修订 &#124; 138 × 448 = 61824，小于 65536，余 3712；保留 DFMA 配置失败状态，删除总寄存器超上限的归因。 | `get d:compute_units_ext/c440793a` |

## 激活函数与 MUFU的方法与判读 · 测法及适用条件

| 测量主题 | 已知条件或失败原因 | 取得方法与原定位 |
| --- | --- | --- |
| <a id="v-b20d52c170ac"></a>data/idioms/activation_math.md | 本页原机为 NVIDIA B300，目标与环境参数见本行；FP4 专页的环境字段单独按原文。；[NVIDIA B300, sm_103a, CUDA 13.2]；[10.3, 148 SM, 228 KB, 13.2] | `get p:data/idioms/activation_math.md` `2` |
| <a id="v-58c2c6b68f87"></a>data/idioms/activation_math.md | 作者对族页赋予实测标签，单项区分编译、运行、推断或受阻。 | `get p:data/idioms/activation_math.md` `3` |
| <a id="v-a3ea829e5a22"></a>data/idioms/activation_math.md | 近似超越函数和 FMA 的依赖/发射，及激活函数精度、整段流量与融合估算。 来源中的参数与具名操作见同一行的条件字段。；[CUDA 13.2, ncu 2026.1, compute_103a, sm_103a]；[13.2, 2026.1] | `get p:data/idioms/activation_math.md` `7` |
| <a id="v-dae4b75d35c2"></a>data/idioms/activation_math.md | 未搭建双 GEMM 的 MoE 完整流水，NN=2 的 SMEM/驻留代价与融合反转点仍需真实流水核验。；[2, 2] | `get p:data/idioms/activation_math.md` `63` |
| <a id="v-de47bbd99239"></a>data/idioms/activation_math.md | 约 60µs 的中间 BF16 转换节省依赖该未测完整流水，是估算。；[~60us] | `get p:data/idioms/activation_math.md` `64` |
| <a id="v-026385fe3335"></a>data/idioms/activation_math.md | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法；具体取法遵各 finding。 | `get p:data/idioms/activation_math.md` `68` |

## cvt quant的方法与判读 · 测法及适用条件

| 测量主题 | 已知条件或失败原因 | 取得方法与原定位 |
| --- | --- | --- |
| <a id="v-d1ab0cf6a359"></a>data/idioms/cvt_quant.md | 本族保留指令行为和 SASS；系统参数扫量另参 前期资料 B 的 format_xbytes.jsonl, memory.md, cross_ref.md 对应 cells。；[12] | `get p:data/idioms/cvt_quant.md` `2` |
| <a id="v-c3f5a29453f6"></a>data/idioms/cvt_quant.md | 本页原机为 NVIDIA B300，目标与环境参数见本行；FP4 专页的环境字段单独按原文。；[NVIDIA B300, sm_103a, CUDA 13.2]；[10.3, 148 SM, 228 KB, 13.2] | `get p:data/idioms/cvt_quant.md` `3` |
| <a id="v-ad1e0870e33d"></a>data/idioms/cvt_quant.md | 作者对族页赋予实测标签，单项区分编译、运行、推断或受阻。 | `get p:data/idioms/cvt_quant.md` `4` |
| <a id="v-b41b5439c8b1"></a>data/idioms/cvt_quant.md | 覆盖窄化/舍入、打包、块级 scale、吞吐和量化误差。 来源中的参数与具名操作见同一行的条件字段。；[CUDA 13.2, ncu 2026.1]；[13.2, 2026.1] | `get p:data/idioms/cvt_quant.md` `8` |
| <a id="v-a318b41d5ac8"></a>data/idioms/cvt_quant.md | 量化页未独自搭建完整 FP8/FP4 GEMM，消费端正确性引用 TCGEN 的对应记录。；[4096/4096, 16384/16384] | `get p:data/idioms/cvt_quant.md` `54` |
| <a id="v-c550cad602f4"></a>data/idioms/cvt_quant.md | K512 的量化占比小于 0.2% 是估算和独立核对，仍缺真实融合尾声分段计时。；[&lt;0.2%, 512] | `get p:data/idioms/cvt_quant.md` `55` |
| <a id="v-8b710da8e885"></a>data/idioms/cvt_quant.md | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法；具体取法遵各 finding。 | `get p:data/idioms/cvt_quant.md` `59` |

## dequant bitops的方法与判读 · 测法及适用条件

| 测量主题 | 已知条件或失败原因 | 取得方法与原定位 |
| --- | --- | --- |
| <a id="v-4bf931d23bf7"></a>data/idioms/dequant_bitops.md | 本族保留指令行为和 SASS；系统参数扫量另参 前期资料 B 的 format_xbytes.jsonl, memory.md, cross_ref.md 对应 cells。；[12] | `get p:data/idioms/dequant_bitops.md` `2` |
| <a id="v-a010e0981f49"></a>data/idioms/dequant_bitops.md | 本页原机为 NVIDIA B300，目标与环境参数见本行；FP4 专页的环境字段单独按原文。；[NVIDIA B300, sm_103a, CUDA 13.2]；[10.3, 148 SM, 228 KB, 13.2] | `get p:data/idioms/dequant_bitops.md` `3` |
| <a id="v-12c2e7e7305d"></a>data/idioms/dequant_bitops.md | 作者对族页赋予实测标签，单项区分编译、运行、推断或受阻。 | `get p:data/idioms/dequant_bitops.md` `4` |
| <a id="v-f89cab7ff1de"></a>data/idioms/dequant_bitops.md | 按 PRMT/LOP3/移位组合检查低位格式解包及对 GEMM 的输入合同。 来源中的参数与具名操作见同一行的条件字段。；[CUDA 13.2, ncu 2026.1]；[13.2, 2026.1] | `get p:data/idioms/dequant_bitops.md` `8` |
| <a id="v-72b0eb087d5f"></a>data/idioms/dequant_bitops.md | 本族实证的消费端为 warp MMA，反量化直连 TCGEN 的完整 GEMM 没有重建。；[5] | `get p:data/idioms/dequant_bitops.md` `56` |
| <a id="v-bf90a4c654e9"></a>data/idioms/dequant_bitops.md | 解码下一 tile 与 TCGEN 同时活跃的真实 NCU 重叠度未测。；[1, &gt;0] | `get p:data/idioms/dequant_bitops.md` `57` |
| <a id="v-4c995ffb519f"></a>data/idioms/dequant_bitops.md | 12.8 不支持 sm_103a，当前跨版本 SASS 对照只能支持 sm_90a；缺 12.6。；[sm_103a, sm_90a]；[12.8, 12.6] | `get p:data/idioms/dequant_bitops.md` `58` |
| <a id="v-e96dbada5a73"></a>data/idioms/dequant_bitops.md | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法；具体取法遵各 finding。 | `get p:data/idioms/dequant_bitops.md` `62` |

## fence的方法与判读 · 测法及适用条件

| 测量主题 | 已知条件或失败原因 | 取得方法与原定位 |
| --- | --- | --- |
| <a id="v-e0b6e70ab183"></a>data/idioms/fence.md | 本页原机为 NVIDIA B300，目标与环境参数见本行；FP4 专页的环境字段单独按原文。；[NVIDIA B300, sm_103a, CUDA 13.2]；[10.3, 148 SM, 228 KB, 13.2] | `get p:data/idioms/fence.md` `3` |
| <a id="v-e1a335f3b9d1"></a>data/idioms/fence.md | 作者对族页赋予实测标签，单项区分编译、运行、推断或受阻。 | `get p:data/idioms/fence.md` `4` |
| <a id="v-7398fee54d80"></a>data/idioms/fence.md | 按线程范围、代理和发布方向对齐 PTX、SASS、完成机制与计时。 来源中的参数与具名操作见同一行的条件字段。；[sm_103a, CUDA 13.2, compute_103a]；[10.3, 148 SM, 233472 B, 13.2] | `get p:data/idioms/fence.md` `9` |
| <a id="v-fe3d2d5d246d"></a>data/idioms/fence.md | 常规 mbarrier 事务完成路径未复现漏 fence 导致的错误；硬件时序与编译器自动插 fence 是限定条件。 | `get p:data/idioms/fence.md` `59` |
| <a id="v-557773b87ea5"></a>data/idioms/fence.md | 应单列泛型写向异步存储发布、描述符修改、relaxed cluster arrive 三类位置的正式排序需求。 | `get p:data/idioms/fence.md` `60` |
| <a id="v-62808cda28a1"></a>data/idioms/fence.md | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法；具体取法遵各 finding。 | `get p:data/idioms/fence.md` `64` |

## fp4 operand layout的方法与判读 · 测法及适用条件

| 测量主题 | 已知条件或失败原因 | 取得方法与原定位 |
| --- | --- | --- |
| <a id="v-01c151a4d2bb"></a>data/idioms/fp4_operand_layout.md | 本页原机为 NVIDIA B300，目标与环境参数见本行；FP4 专页的环境字段单独按原文。；[NVIDIA B300, sm_103a] | `get p:data/idioms/fp4_operand_layout.md` `3` |
| <a id="v-0d9a85a67d3f"></a>data/idioms/fp4_operand_layout.md | 作者对族页赋予实测标签，单项区分编译、运行、推断或受阻。 FP4 的 M128N128K64 以独立随机 scale 验证，16384/16384。；[16384/16384, 0] | `get p:data/idioms/fp4_operand_layout.md` `4` |
| <a id="v-275cae29aea9"></a>data/idioms/fp4_operand_layout.md | 两份 CUDA 布局实现与端到端测试相连，FP4 INTER 逐元素对照、描述符及 UE4M3 位型均已核过。；[0] | `get p:data/idioms/fp4_operand_layout.md` `5` |
| <a id="v-3b9177559fd1"></a>data/idioms/fp4_operand_layout.md | 对齐 FP4 A/B 在 SMEM 的布局、SF 的 TMEM 地址及 block-scale 描述符。 来源中的参数与具名操作见同一行的条件字段。 | `get p:data/idioms/fp4_operand_layout.md` `8` |

## 工作集与指针链延迟的方法与判读 · 测法及适用条件

| 测量主题 | 已知条件或失败原因 | 取得方法与原定位 |
| --- | --- | --- |
| <a id="v-bb91a58fce18"></a>data/idioms/latency.md | 依赖加载的 L1/L2/DRAM/SMEM 层级应查 B 的 latency 主行，指令链另记。；[12] | `get p:data/idioms/latency.md` `2` |
| <a id="v-9ff3316c3784"></a>data/idioms/latency.md | 以同指令的真实 loop-carried 依赖计周期，再独立研究发射率、管线、ILP 拐点与共发射。 | `get p:data/idioms/latency.md` `4` |
| <a id="v-7827b2b379dc"></a>data/idioms/latency.md | 这里列 PRO5000/sm120 的建议实现、反汇编、测量结果或报告坐标，未给 B300 实测。 | `get p:data/idioms/latency.md` `7` |
| <a id="v-4b8de19b0f3b"></a>data/idioms/latency.md | 这里列 PRO5000/sm120 的建议实现、反汇编、测量结果或报告坐标，未给 B300 实测。 | `get p:data/idioms/latency.md` `8` |
| <a id="v-93ebc8478745"></a>data/idioms/latency.md | 这里列 PRO5000/sm120 的建议实现、反汇编、测量结果或报告坐标，未给 B300 实测。 | `get p:data/idioms/latency.md` `9` |
| <a id="v-87c3313e4597"></a>data/idioms/latency.md | 这里列 PRO5000/sm120 的建议实现、反汇编、测量结果或报告坐标，未给 B300 实测。 | `get p:data/idioms/latency.md` `10` |
| <a id="v-2ad63250ee02"></a>data/idioms/latency.md | 拟测的高优先级指令链，所列名称见标识字段，本页没有相应 B300 数值。 | `get p:data/idioms/latency.md` `13` |
| <a id="v-a0f70c8a09b5"></a>data/idioms/latency.md | 拟测的高优先级指令链，所列名称见标识字段，本页没有相应 B300 数值。 | `get p:data/idioms/latency.md` `15` |
| <a id="v-52993f273c74"></a>data/idioms/latency.md | 拟测的高优先级指令链，所列名称见标识字段，本页没有相应 B300 数值。 | `get p:data/idioms/latency.md` `16` |
| <a id="v-b17068b92d61"></a>data/idioms/latency.md | 拟测的高优先级指令链，所列名称见标识字段，本页没有相应 B300 数值。 | `get p:data/idioms/latency.md` `17` |
| <a id="v-aae89dddabca"></a>data/idioms/latency.md | 拟测的高优先级指令链，所列名称见标识字段，本页没有相应 B300 数值。 | `get p:data/idioms/latency.md` `18` |
| <a id="v-14ded9bae21d"></a>data/idioms/latency.md | 拟测的高优先级指令链，所列名称见标识字段，本页没有相应 B300 数值。 | `get p:data/idioms/latency.md` `19` |
| <a id="v-befbe4838080"></a>data/idioms/latency.md | 拟测的高优先级指令链，所列名称见标识字段，本页没有相应 B300 数值。 | `get p:data/idioms/latency.md` `20` |
| <a id="v-4943b043f499"></a>data/idioms/latency.md | 拟测的高优先级指令链，所列名称见标识字段，本页没有相应 B300 数值。 | `get p:data/idioms/latency.md` `21` |
| <a id="v-e7983b8e0d3b"></a>data/idioms/latency.md | 以同指令的真实 loop-carried 依赖计周期，再独立研究发射率、管线、ILP 拐点与共发射。 | `get p:data/idioms/latency.md` `23` |

## mbarrier的方法与判读 · 测法及适用条件

| 测量主题 | 已知条件或失败原因 | 取得方法与原定位 |
| --- | --- | --- |
| <a id="v-c13c78f15893"></a>data/idioms/mbarrier.md | 本页原机为 NVIDIA B300，目标与环境参数见本行；FP4 专页的环境字段单独按原文。；[NVIDIA B300, sm_103a, CUDA 13.2]；[10.3, 148 SM, 228 KB, 13.2] | `get p:data/idioms/mbarrier.md` `3` |
| <a id="v-5b913a2db3a4"></a>data/idioms/mbarrier.md | 作者对族页赋予实测标签，单项区分编译、运行、推断或受阻。 | `get p:data/idioms/mbarrier.md` `4` |
| <a id="v-6fc5c88c5d21"></a>data/idioms/mbarrier.md | 核对到达数、事务字节、奇偶相位、TMA/MMA 完成、跨 CTA 到达。 来源中的参数与具名操作见同一行的条件字段。；[sm_103a, CUDA 13.2, ptxas 13.2.51, 2032 MHz, compute_103a]；[13.2, 13.2, ~2032 MHz, 1 clk, 0.492 ns] | `get p:data/idioms/mbarrier.md` `9` |
| <a id="v-ed9401881f34"></a>data/idioms/mbarrier.md | 原页此处自报本族范围内无另列缺项。 | `get p:data/idioms/mbarrier.md` `77` |
| <a id="v-ec2f34a773b2"></a>data/idioms/mbarrier.md | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法；具体取法遵各 finding。 | `get p:data/idioms/mbarrier.md` `81` |

## mma sync ldmatrix的方法与判读 · 测法及适用条件

| 测量主题 | 已知条件或失败原因 | 取得方法与原定位 |
| --- | --- | --- |
| <a id="v-7b1012de3ec0"></a>data/idioms/mma_sync_ldmatrix.md | 本族保留指令行为和 SASS；系统参数扫量另参 前期资料 B 的 smem_bank.jsonl, memory.md, cross_ref.md 对应 cells。；[12] | `get p:data/idioms/mma_sync_ldmatrix.md` `2` |
| <a id="v-c1dbc703e096"></a>data/idioms/mma_sync_ldmatrix.md | 本页原机为 NVIDIA B300，目标与环境参数见本行；FP4 专页的环境字段单独按原文。；[NVIDIA B300, sm_103a, CUDA 13.2]；[10.3, 148 SM, 228 KB, 13.2] | `get p:data/idioms/mma_sync_ldmatrix.md` `4` |
| <a id="v-e6e5133abd1a"></a>data/idioms/mma_sync_ldmatrix.md | 作者对族页赋予实测标签，单项区分编译、运行、推断或受阻。 | `get p:data/idioms/mma_sync_ldmatrix.md` `5` |
| <a id="v-a82f0d99ffd4"></a>data/idioms/mma_sync_ldmatrix.md | 区分 warp 矩阵片段、寄存器布局、转置搬运、独立累加器与小 tile/MoE 基线。 来源中的参数与具名操作见同一行的条件字段。；[sm_103a, CUDA 13.2, ncu 2026.1]；[148 SM, 126.50 MB, 267.69 GB, 232448 B, 233472 B, 13.2, 2026.1] | `get p:data/idioms/mma_sync_ldmatrix.md` `10` |
| <a id="v-889c5ae071b6"></a>data/idioms/mma_sync_ldmatrix.md | 区分 warp 矩阵片段、寄存器布局、转置搬运、独立累加器与小 tile/MoE 基线。 来源中的参数与具名操作见同一行的条件字段。；[sm_103a] | `get p:data/idioms/mma_sync_ldmatrix.md` `12` |
| <a id="v-9cf0f682d558"></a>data/idioms/mma_sync_ldmatrix.md | 4.9–17.4 倍来自逐 expert 的库调用基线；大 tile 的 TCGEN 对照用 cuBLAS 代理，TMEM 固定开销另测。；[4.9–17.4] | `get p:data/idioms/mma_sync_ldmatrix.md` `60` |
| <a id="v-6a7af40db4fc"></a>data/idioms/mma_sync_ldmatrix.md | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法；具体取法遵各 finding。 | `get p:data/idioms/mma_sync_ldmatrix.md` `64` |

## 半精度打包运算的方法与判读 · 测法及适用条件

| 测量主题 | 已知条件或失败原因 | 取得方法与原定位 |
| --- | --- | --- |
| <a id="v-bdcdae79c710"></a>data/idioms/packed_half_math.md | 本页原机为 NVIDIA B300，目标与环境参数见本行；FP4 专页的环境字段单独按原文。；[NVIDIA B300, sm_103a, CUDA 13.2]；[10.3, 148 SM, 228 KB, 13.2] | `get p:data/idioms/packed_half_math.md` `2` |
| <a id="v-7b2eaf9b0dec"></a>data/idioms/packed_half_math.md | 作者对族页赋予实测标签，单项区分编译、运行、推断或受阻。 | `get p:data/idioms/packed_half_math.md` `3` |
| <a id="v-d6c296e025c6"></a>data/idioms/packed_half_math.md | 成对半精度算术、逐 lane 舍入与修饰、TMEM 出口转换及融合尾声。 来源中的参数与具名操作见同一行的条件字段。；[CUDA 13.2, ncu 2026.1]；[13.2, 2026.1] | `get p:data/idioms/packed_half_math.md` `7` |
| <a id="v-40cbfbbbe368"></a>data/idioms/packed_half_math.md | sm_103a 用 13.0/13.2 验证，12.8/13.2 仅在 sm_90a 比 opcode；缺针对 sm_103a 的跨主版本对照。；[sm_103a, sm_90a, sm_53, sm_80]；[12, 13, 12.6, 12.8, 12.8, 13.0, 13.2, 12.8, 13.2] | `get p:data/idioms/packed_half_math.md` `54` |
| <a id="v-27702bf0a578"></a>data/idioms/packed_half_math.md | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法；具体取法遵各 finding。 | `get p:data/idioms/packed_half_math.md` `58` |

## persistent sched的方法与判读 · 测法及适用条件

| 测量主题 | 已知条件或失败原因 | 取得方法与原定位 |
| --- | --- | --- |
| <a id="v-d0ce1e69fa27"></a>data/idioms/persistent_sched.md | 本页原机为 NVIDIA B300，目标与环境参数见本行；FP4 专页的环境字段单独按原文。；[NVIDIA B300, sm_103a, CUDA 13.2]；[10.3, 148 SM, 228 KB, 13.2] | `get p:data/idioms/persistent_sched.md` `3` |
| <a id="v-aa73c790da33"></a>data/idioms/persistent_sched.md | 作者对族页赋予实测标签，单项区分编译、运行、推断或受阻。 | `get p:data/idioms/persistent_sched.md` `4` |
| <a id="v-6f5e75a1f01c"></a>data/idioms/persistent_sched.md | CLC 动态领任务、过度投放、组调度与 PDL 跨 launch 重叠。 来源中的参数与具名操作见同一行的条件字段。；[sm_103a, CUDA 13.2, ncu 2026.1, compute_103a]；[148 SM, 126.5 MB, 267.7 GB, 13.2, 2026.1, 0, 0] | `get p:data/idioms/persistent_sched.md` `9` |
| <a id="v-f473b76bddab"></a>data/idioms/persistent_sched.md | 省 PDL wait 的读写对照未可靠触发错误，不能据此删除接口要求的 wait。；[CUDA 13.2]；[13.2, 65536/262144, 0, 1] | `get p:data/idioms/persistent_sched.md` `42` |
| <a id="v-685ab28a061b"></a>data/idioms/persistent_sched.md | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法；具体取法遵各 finding。 | `get p:data/idioms/persistent_sched.md` `46` |

## setmaxnreg的方法与判读 · 测法及适用条件

| 测量主题 | 已知条件或失败原因 | 取得方法与原定位 |
| --- | --- | --- |
| <a id="v-4d54911c719f"></a>data/idioms/setmaxnreg.md | 本页原机为 NVIDIA B300，目标与环境参数见本行；FP4 专页的环境字段单独按原文。；[NVIDIA B300, sm_103a, CUDA 13.2]；[10.3, 148 SM, 228 KB, 13.2] | `get p:data/idioms/setmaxnreg.md` `3` |
| <a id="v-5fe1d5d26c92"></a>data/idioms/setmaxnreg.md | 作者对族页赋予实测标签，单项区分编译、运行、推断或受阻。 | `get p:data/idioms/setmaxnreg.md` `4` |
| <a id="v-a9ccfd2dfe75"></a>data/idioms/setmaxnreg.md | warpgroup 寄存器预算转移、CTA 池守恒与驻留、spill 和阻塞。 来源中的参数与具名操作见同一行的条件字段。；[sm_103a, CUDA 13.2.51, compute_103a]；[148 SM, 65536, 64, 32, 13.2] | `get p:data/idioms/setmaxnreg.md` `9` |
| <a id="v-e0748f5862a2"></a>data/idioms/setmaxnreg.md | 1→1.76 CTA/SM 和 spill 清除已测，大 tile TCGEN 整 GEMM 的两版本 TFLOP/s 尚缺。；[1→1.76 CTA/S] | `get p:data/idioms/setmaxnreg.md` `45` |
| <a id="v-1d150ae9ac10"></a>data/idioms/setmaxnreg.md | 此 kernel 的 NCU local 流量为零，300/480/0B 的 spill 来自静态 ptxas 资源报告。；[0, 300B, 480B, 0] | `get p:data/idioms/setmaxnreg.md` `46` |
| <a id="v-a8b814c77f17"></a>data/idioms/setmaxnreg.md | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法；具体取法遵各 finding。 | `get p:data/idioms/setmaxnreg.md` `50` |

## special registers的方法与判读 · 测法及适用条件

| 测量主题 | 已知条件或失败原因 | 取得方法与原定位 |
| --- | --- | --- |
| <a id="v-c28927482f81"></a>data/idioms/special_registers.md | 本页原机为 NVIDIA B300，目标与环境参数见本行；FP4 专页的环境字段单独按原文。；[NVIDIA B300, sm_103a, CUDA 13.2]；[10.3, 148 SM, 228 KB, 13.2] | `get p:data/idioms/special_registers.md` `3` |
| <a id="v-c8326b4104a4"></a>data/idioms/special_registers.md | 作者对族页赋予实测标签，单项区分编译、运行、推断或受阻。 | `get p:data/idioms/special_registers.md` `4` |
| <a id="v-b1ccecc1287f"></a>data/idioms/special_registers.md | 寄存器读法与开销，持久 tile/cluster 坐标和缓存局部性。 来源中的参数与具名操作见同一行的条件字段。；[sm_103a, CUDA 13.2, ncu 2026.1]；[10.3, 148 SM, 2048, 126 MB, 13.2, 2026.1] | `get p:data/idioms/special_registers.md` `9` |
| <a id="v-6a043122415b"></a>data/idioms/special_registers.md | 原页此处自报本族范围内无另列缺项。 | `get p:data/idioms/special_registers.md` `52` |
| <a id="v-35d5399ba20f"></a>data/idioms/special_registers.md | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法；具体取法遵各 finding。 | `get p:data/idioms/special_registers.md` `56` |

## tcgen05 alloc的方法与判读 · 测法及适用条件

| 测量主题 | 已知条件或失败原因 | 取得方法与原定位 |
| --- | --- | --- |
| <a id="v-2b039b6dbc7a"></a>data/idioms/tcgen05_alloc.md | 本页原机为 NVIDIA B300，目标与环境参数见本行；FP4 专页的环境字段单独按原文。；[NVIDIA B300, sm_103a, CUDA 13.2]；[10.3, 148 SM, 228 KB, 13.2] | `get p:data/idioms/tcgen05_alloc.md` `3` |
| <a id="v-536836d38797"></a>data/idioms/tcgen05_alloc.md | 作者对族页赋予实测标签，单项区分编译、运行、推断或受阻。 | `get p:data/idioms/tcgen05_alloc.md` `4` |
| <a id="v-6fa9cffdf14a"></a>data/idioms/tcgen05_alloc.md | TMEM 始址和列数、分配包装、池竞争、释放及作用域。 来源中的参数与具名操作见同一行的条件字段。；[NVIDIA B300, sm_103a, CUDA 13.2.51]；[13.2, 580.105, 148 SM, 8, 1, 12345, 99999, 3735928559, 42, 777, 7777, 424242, 512 columns, 128] | `get p:data/idioms/tcgen05_alloc.md` `9` |
| <a id="v-a3c888779341"></a>data/idioms/tcgen05_alloc.md | alloc 直接给列，128 个 datapath 来自形状/规格，256KB/SM 不是仅凭 alloc 测得。；[128, 256KB/S, 32., 128] | `get p:data/idioms/tcgen05_alloc.md` `84` |
| <a id="v-84585f9034f8"></a>data/idioms/tcgen05_alloc.md | 两 CTA 不同申请大小时的后续 MMA、跨侧 TMEM 和 alloc 与 MMA 的干扰在本实验未测。；[2, 2, 2, 2] | `get p:data/idioms/tcgen05_alloc.md` `85` |
| <a id="v-235ff7ba2200"></a>data/idioms/tcgen05_alloc.md | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法；具体取法遵各 finding。 | `get p:data/idioms/tcgen05_alloc.md` `89` |

## tcgen05 commit的方法与判读 · 测法及适用条件

| 测量主题 | 已知条件或失败原因 | 取得方法与原定位 |
| --- | --- | --- |
| <a id="v-4e43fe854c82"></a>data/idioms/tcgen05_commit.md | 本页原机为 NVIDIA B300，目标与环境参数见本行；FP4 专页的环境字段单独按原文。；[NVIDIA B300, sm_103a, CUDA 13.2]；[10.3, 148 SM, 228 KB, 13.2] | `get p:data/idioms/tcgen05_commit.md` `3` |
| <a id="v-9a274511eb28"></a>data/idioms/tcgen05_commit.md | 作者对族页赋予实测标签，单项区分编译、运行、推断或受阻。 | `get p:data/idioms/tcgen05_commit.md` `4` |
| <a id="v-656ee9e574e5"></a>data/idioms/tcgen05_commit.md | 通知粒度、MMA/copy 组完成、每 lane 到达与跨 CTA multicast。 来源中的参数与具名操作见同一行的条件字段。；[NVIDIA B300, sm_103a, CUDA 13.2.51, nvcc 13.2.51]；[13.2, 13.2, 580.105, 5%, 512 columns, 128] | `get p:data/idioms/tcgen05_commit.md` `9` |
| <a id="v-fca6990c9ec8"></a>data/idioms/tcgen05_commit.md | 跨 warp 与发起者专属的时序对照无区分力，CHAIN 50–800 时跨端约 351 cyc，线程归属还依靠模型。；[~160cyc, 351cyc, 50→800] | `get p:data/idioms/tcgen05_commit.md` `74` |
| <a id="v-e7c3bcf6f40b"></a>data/idioms/tcgen05_commit.md | 单 kernel 不能混 group1/2，因此 group2 commit 等待 group1 MMA 的组合无法编译。；[2, 1, 1, 2] | `get p:data/idioms/tcgen05_commit.md` `75` |
| <a id="v-b0c1149c6640"></a>data/idioms/tcgen05_commit.md | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法；具体取法遵各 finding。 | `get p:data/idioms/tcgen05_commit.md` `79` |

## tcgen05 dealloc的方法与判读 · 测法及适用条件

| 测量主题 | 已知条件或失败原因 | 取得方法与原定位 |
| --- | --- | --- |
| <a id="v-7a22cc5d9225"></a>data/idioms/tcgen05_dealloc.md | 本页原机为 NVIDIA B300，目标与环境参数见本行；FP4 专页的环境字段单独按原文。；[NVIDIA B300, sm_103a, CUDA 13.2]；[10.3, 148 SM, 228 KB, 13.2] | `get p:data/idioms/tcgen05_dealloc.md` `3` |
| <a id="v-ec644673ca49"></a>data/idioms/tcgen05_dealloc.md | 作者对族页赋予实测标签，单项区分编译、运行、推断或受阻。 | `get p:data/idioms/tcgen05_dealloc.md` `4` |
| <a id="v-5d844ca2af53"></a>data/idioms/tcgen05_dealloc.md | 列区成对释放、位图回收、在途运算与生命周期。 来源中的参数与具名操作见同一行的条件字段。；[NVIDIA B300, sm_103a, CUDA 13.2.51]；[13.2, 580.105, 148 SM, 512 columns, 128] | `get p:data/idioms/tcgen05_dealloc.md` `9` |
| <a id="v-dc3dae95d6bb"></a>data/idioms/tcgen05_dealloc.md | 释放只观察到列，128 行与 256KB/SM 的含义引用规格或其它形状试验。；[128, 256KB/S] | `get p:data/idioms/tcgen05_dealloc.md` `73` |
| <a id="v-b134d27cd491"></a>data/idioms/tcgen05_dealloc.md | 进程终止后的驱动上下文回收时延未计量，和 dealloc 单指令分开。 | `get p:data/idioms/tcgen05_dealloc.md` `74` |
| <a id="v-405599c6ae7a"></a>data/idioms/tcgen05_dealloc.md | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法；具体取法遵各 finding。 | `get p:data/idioms/tcgen05_dealloc.md` `78` |

## tcgen05 fence的方法与判读 · 测法及适用条件

| 测量主题 | 已知条件或失败原因 | 取得方法与原定位 |
| --- | --- | --- |
| <a id="v-8c435b202e2b"></a>data/idioms/tcgen05_fence.md | 本页原机为 NVIDIA B300，目标与环境参数见本行；FP4 专页的环境字段单独按原文。；[NVIDIA B300, sm_103a, CUDA 13.2]；[10.3, 148 SM, 228 KB, 13.2] | `get p:data/idioms/tcgen05_fence.md` `2` |
| <a id="v-ea2d88bb81dc"></a>data/idioms/tcgen05_fence.md | 作者对族页赋予实测标签，单项区分编译、运行、推断或受阻。 | `get p:data/idioms/tcgen05_fence.md` `3` |
| <a id="v-da7e2a5e6d05"></a>data/idioms/tcgen05_fence.md | TCGEN 与线程同步之间的排序、寄存器依赖和实际硬件编码。 来源中的参数与具名操作见同一行的条件字段。；[CUDA 13.2, nvcc 13.2.51]；[13.2, 13.2, 9.3, 9.7] | `get p:data/idioms/tcgen05_fence.md` `7` |
| <a id="v-c8c81d85e7f6"></a>data/idioms/tcgen05_fence.md | 单 CTA 下三类排序载体、三种种子均未使省 fence 的错误显现，不构成可移植性证据。；[3, 3, 900-3000, 0.] | `get p:data/idioms/tcgen05_fence.md` `43` |
| <a id="v-2936944c64ff"></a>data/idioms/tcgen05_fence.md | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法；具体取法遵各 finding。 | `get p:data/idioms/tcgen05_fence.md` `47` |

## tcgen05 MMA 操作数与发射的方法与判读 · 测法及适用条件

| 测量主题 | 已知条件或失败原因 | 取得方法与原定位 |
| --- | --- | --- |
| <a id="v-1deed6af09dc"></a>data/idioms/tcgen05_mma.md | 本页原机为 NVIDIA B300，目标与环境参数见本行；FP4 专页的环境字段单独按原文。；[NVIDIA B300, sm_103a, CUDA 13.2]；[10.3, 148 SM, 228 KB, 13.2] | `get p:data/idioms/tcgen05_mma.md` `3` |
| <a id="v-4d216eff0dd0"></a>data/idioms/tcgen05_mma.md | 作者对族页赋予实测标签，单项区分编译、运行、推断或受阻。 | `get p:data/idioms/tcgen05_mma.md` `4` |
| <a id="v-8db3636e408b"></a>data/idioms/tcgen05_mma.md | 四种 MMA、格式和操作数来源、描述符、输出布局、同步及计时。 来源中的参数与具名操作见同一行的条件字段。；[NVIDIA B300, sm_103a, CUDA 13.2, nvcc V13.2.51, compute_103a]；[4, 2, 4, 1, 2, 1, 2, 4, 148 SM, 10.3, 13.2] | `get p:data/idioms/tcgen05_mma.md` `8` |
| <a id="v-207c275b9c0e"></a>data/idioms/tcgen05_mma.md | 章节、表头或代码边界，请沿本页后续来源行读取。 标题中的实验参数在数值/目标字段保留。；[32, 0x04210490] | `get p:data/idioms/tcgen05_mma.md` `28` |
| <a id="v-2daf183a81fa"></a>data/idioms/tcgen05_mma.md | 章节、表头或代码边界，请沿本页后续来源行读取。 标题中的实验参数在数值/目标字段保留。；[64] | `get p:data/idioms/tcgen05_mma.md` `50` |
| <a id="v-f4fbd63d7a8e"></a>data/idioms/tcgen05_mma.md | 章节、表头或代码边界，请沿本页后续来源行读取。 标题中的实验参数在数值/目标字段保留。；[2 CTA] | `get p:data/idioms/tcgen05_mma.md` `147` |
| <a id="v-c85d1bceda59"></a>data/idioms/tcgen05_mma.md | 按 N 分每 CTA 只持一半累加列。在原先 full-N 用满 TMEM 的配置可由 1 到 2 blocks/SM，仍受其余资源限制。；[1, 2, 2, 2, 1 block/S, 2 blocks/S, 2] | `get p:data/idioms/tcgen05_mma.md` `154` |
| <a id="v-66b020a2b4b7"></a>data/idioms/tcgen05_mma.md | 收益需满足每侧 TMEM 容量、双 CTA cluster launch 和 multicast commit（两端 mask3），WS 不支持 group2。；[0x3, 2] | `get p:data/idioms/tcgen05_mma.md` `155` |
| <a id="v-d4c17728e5f4"></a>data/idioms/tcgen05_mma.md | 共享 L2 已合并请求时 multicast 不省 DRAM；大 dense 的约 1.2 倍与每 SM 的 L2 读压力约 0.755 及协作执行相关，适用配置另核。；[007, 2, 2, 007, ~1.2, 0.755, 007] | `get p:data/idioms/tcgen05_mma.md` `156` |
| <a id="v-40c0b6645b19"></a>data/idioms/tcgen05_mma.md | sm_103a 的 INT8 TCGEN 被 ptxas 拒，无法提供该形态的本机时延和吞吐。；[sm_103a, sm_120a] | `get p:data/idioms/tcgen05_mma.md` `208` |
| <a id="v-62961ef7b96e"></a>data/idioms/tcgen05_mma.md | collector 四种动作的跨 MMA 差异已有 M080–084，单次 MMA 不能区分状态生命周期。 | `get p:data/idioms/tcgen05_mma.md` `209` |
| <a id="v-49979ffccedf"></a>data/idioms/tcgen05_mma.md | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法；具体取法遵各 finding。 | `get p:data/idioms/tcgen05_mma.md` `213` |

## tcgen05 relinquish的方法与判读 · 测法及适用条件

| 测量主题 | 已知条件或失败原因 | 取得方法与原定位 |
| --- | --- | --- |
| <a id="v-244d8318e020"></a>data/idioms/tcgen05_relinquish.md | 本页原机为 NVIDIA B300，目标与环境参数见本行；FP4 专页的环境字段单独按原文。；[NVIDIA B300, sm_103a, CUDA 13.2]；[10.3, 148 SM, 228 KB, 13.2] | `get p:data/idioms/tcgen05_relinquish.md` `3` |
| <a id="v-2de97b1e0a7d"></a>data/idioms/tcgen05_relinquish.md | 作者对族页赋予实测标签，单项区分编译、运行、推断或受阻。 | `get p:data/idioms/tcgen05_relinquish.md` `4` |
| <a id="v-1e9a45feb6a8"></a>data/idioms/tcgen05_relinquish.md | 区分交还分配许可与释放已持有的列，核对 CTA 与双 CTA 合同。 来源中的参数与具名操作见同一行的条件字段。；[NVIDIA B300, sm_103a, sm_103, CUDA 13.2.51, compute_103a]；[148 SM, 13.2, 580.105, 512 columns, 128] | `get p:data/idioms/tcgen05_relinquish.md` `9` |
| <a id="v-43aa654d9a56"></a>data/idioms/tcgen05_relinquish.md | 0x80 在探针中保持固定；许可计数器位宽、量纲及到并发能力的硬件映射缺可读计数。；[0x80, 0x80, 1] | `get p:data/idioms/tcgen05_relinquish.md` `69` |
| <a id="v-29749b6237e9"></a>data/idioms/tcgen05_relinquish.md | 跨 B200/B300 的 TMEM 总容量和带宽需要各卡来源，交还指令只验证 B300 的 512 列上限。；[512] | `get p:data/idioms/tcgen05_relinquish.md` `70` |
| <a id="v-66ebd61d0444"></a>data/idioms/tcgen05_relinquish.md | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法；具体取法遵各 finding。 | `get p:data/idioms/tcgen05_relinquish.md` `74` |

## tcgen05 wait的方法与判读 · 测法及适用条件

| 测量主题 | 已知条件或失败原因 | 取得方法与原定位 |
| --- | --- | --- |
| <a id="v-1594f6b06dc8"></a>data/idioms/tcgen05_wait.md | 本页原机为 NVIDIA B300，目标与环境参数见本行；FP4 专页的环境字段单独按原文。；[NVIDIA B300, sm_103a, CUDA 13.2]；[10.3, 148 SM, 228 KB, 13.2] | `get p:data/idioms/tcgen05_wait.md` `2` |
| <a id="v-729205149b58"></a>data/idioms/tcgen05_wait.md | 作者对族页赋予实测标签，单项区分编译、运行、推断或受阻。 | `get p:data/idioms/tcgen05_wait.md` `3` |
| <a id="v-130c5b368abc"></a>data/idioms/tcgen05_wait.md | 分别检查 ld 与 st 的完成通道、scoreboard 和跨线程边界。 来源中的参数与具名操作见同一行的条件字段。；[CUDA 13.2]；[13.2, 580.105] | `get p:data/idioms/tcgen05_wait.md` `7` |
| <a id="v-feeee2bd1a34"></a>data/idioms/tcgen05_wait.md | 轻量读写未在本时序触发竞态，重 MMA 漏完成已有反例；不可证明普遍没有 hazard。 | `get p:data/idioms/tcgen05_wait.md` `47` |
| <a id="v-11153768bd3d"></a>data/idioms/tcgen05_wait.md | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法；具体取法遵各 finding。 | `get p:data/idioms/tcgen05_wait.md` `51` |

## INDEX的方法与判读 · 测法及适用条件

| 测量主题 | 已知条件或失败原因 | 取得方法与原定位 |
| --- | --- | --- |
| <a id="v-2fed2fec720f"></a>data/idioms/INDEX.md | 按具名操作查族页、按实际字段回查有条件的标量；原始负对照的故意错误不能当结论。；[NVIDIA B300, sm_103a, CUDA 13.2]；[10.3, 148 SM, 228 KB, 13.2] | `get p:data/idioms/INDEX.md` `3` |
| <a id="v-7d35e0b7ebc7"></a>data/idioms/INDEX.md | 按具名操作查族页、按实际字段回查有条件的标量；原始负对照的故意错误不能当结论。；[1.] | `get p:data/idioms/INDEX.md` `6` |
| <a id="v-bedb7010314d"></a>data/idioms/INDEX.md | 按具名操作查族页、按实际字段回查有条件的标量；原始负对照的故意错误不能当结论。；[2.] | `get p:data/idioms/INDEX.md` `7` |
| <a id="v-f4173c839613"></a>data/idioms/INDEX.md | 按具名操作查族页、按实际字段回查有条件的标量；原始负对照的故意错误不能当结论。；[3.] | `get p:data/idioms/INDEX.md` `8` |
| <a id="v-b3d845ff747c"></a>data/idioms/INDEX.md | 按具名操作查族页、按实际字段回查有条件的标量；原始负对照的故意错误不能当结论。 | `get p:data/idioms/INDEX.md` `9` |
| <a id="v-26a0243338b3"></a>data/idioms/INDEX.md | 这份历史清单聚焦 GEMM/MoE/attention，有列出的族未覆盖。 | `get p:data/idioms/INDEX.md` `47` |
| <a id="v-ef6b0a3e1a1d"></a>data/idioms/INDEX.md | 历史算术缺清单含标量、DP4A/DP2A 和 FP64 超越；其中 FP32 FMA 已有新实测，要逐键核对。 | `get p:data/idioms/INDEX.md` `48` |
| <a id="v-d65dca6a52c2"></a>data/idioms/INDEX.md | 位操作、谓词判断和 activemask 是作者列出的测量缺口。 | `get p:data/idioms/INDEX.md` `49` |
| <a id="v-19775c254bca"></a>data/idioms/INDEX.md | WGMMA/WMMA 是此层未覆盖的其它架构候选。 | `get p:data/idioms/INDEX.md` `50` |
| <a id="v-db28526cd16f"></a>data/idioms/INDEX.md | 多卡/跨空间地址操作和 tensormap 操作列为存在性线索。 | `get p:data/idioms/INDEX.md` `51` |
| <a id="v-29b98ad68908"></a>data/idioms/INDEX.md | 纹理、surface 和视频 SIMD 没有本层时序。 | `get p:data/idioms/INDEX.md` `52` |
| <a id="v-147c2057e5ab"></a>data/idioms/INDEX.md | 栈操作、nanosleep、pmevent 未列 B300 时序。 | `get p:data/idioms/INDEX.md` `53` |
| <a id="v-0cd9d5c8ce82"></a>data/idioms/INDEX.md | 该段来自 PTX 规格，只声称可能存在，性能须另查。 | `get p:data/idioms/INDEX.md` `54` |
| <a id="v-08936974e76d"></a>data/idioms/INDEX.md | 按具名操作查族页、按实际字段回查有条件的标量；原始负对照的故意错误不能当结论。 | `get p:data/idioms/INDEX.md` `57` |
| <a id="v-5707ba1fe78a"></a>data/idioms/INDEX.md | 按具名操作查族页、按实际字段回查有条件的标量；原始负对照的故意错误不能当结论。 | `get p:data/idioms/INDEX.md` `58` |
| <a id="v-4603bbeceee2"></a>data/idioms/INDEX.md | 历史统计是 31 族/1452 条，前期资料 精确 finding 账户实数为 32 族/1468 条。；[31, 1452] | `get p:data/idioms/INDEX.md` `59` |
| <a id="v-805da6b73572"></a>data/idioms/INDEX.md | 纯 CUDA 的布局/描述符、TMEM/稀疏放置或低位解包已有代码与逐元素验证索引，按本行正式文件和 M 号定位。；[sm_103a, CUDA 13.2]；[13.2] | `get p:data/idioms/INDEX.md` `200` |
| <a id="v-8672e89eb88a"></a>data/idioms/INDEX.md | 纯 CUDA 的布局/描述符、TMEM/稀疏放置或低位解包已有代码与逐元素验证索引，按本行正式文件和 M 号定位。 | `get p:data/idioms/INDEX.md` `202` |
| <a id="v-d9a3125c4b5e"></a>data/idioms/INDEX.md | 纯 CUDA 的布局/描述符、TMEM/稀疏放置或低位解包已有代码与逐元素验证索引，按本行正式文件和 M 号定位。；[8×8, 8×32] | `get p:data/idioms/INDEX.md` `204` |
| <a id="v-360eb5458cd7"></a>data/idioms/INDEX.md | 纯 CUDA 的布局/描述符、TMEM/稀疏放置或低位解包已有代码与逐元素验证索引，按本行正式文件和 M 号定位。；[2, 4] | `get p:data/idioms/INDEX.md` `205` |
| <a id="v-d2947374aec4"></a>data/idioms/INDEX.md | 纯 CUDA 的布局/描述符、TMEM/稀疏放置或低位解包已有代码与逐元素验证索引，按本行正式文件和 M 号定位。；[1.6] | `get p:data/idioms/INDEX.md` `206` |
| <a id="v-9e1a7f23973d"></a>data/idioms/INDEX.md | 纯 CUDA 的布局/描述符、TMEM/稀疏放置或低位解包已有代码与逐元素验证索引，按本行正式文件和 M 号定位。；[16384/16384, 0] | `get p:data/idioms/INDEX.md` `207` |
| <a id="v-3213ec2835ca"></a>data/idioms/INDEX.md | 纯 CUDA 的布局/描述符、TMEM/稀疏放置或低位解包已有代码与逐元素验证索引，按本行正式文件和 M 号定位。；[64/32, 8192/4096/2048, 0] | `get p:data/idioms/INDEX.md` `208` |
| <a id="v-639e98885797"></a>data/idioms/INDEX.md | 纯 CUDA 的布局/描述符、TMEM/稀疏放置或低位解包已有代码与逐元素验证索引，按本行正式文件和 M 号定位。；[16384/16384, 0] | `get p:data/idioms/INDEX.md` `209` |
| <a id="v-c360618b64a2"></a>data/idioms/INDEX.md | 纯 CUDA 的布局/描述符、TMEM/稀疏放置或低位解包已有代码与逐元素验证索引，按本行正式文件和 M 号定位。；[2, 4, 16384/16384, 0] | `get p:data/idioms/INDEX.md` `210` |

## platform的方法与判读 · 测法及适用条件

| 测量主题 | 已知条件或失败原因 | 取得方法与原定位 |
| --- | --- | --- |
| <a id="v-d6b6bb42737c"></a>data/arch/gb300_csv/README.md | 来源平台 NVIDIA B300 / sm_103a、CC10.3、148 SM、228KB SMEM/SM、CUDA13.2。；[NVIDIA B300, sm_103a, CUDA 13.2]；[10.3, 148 SM, 228 KB, 13.2] | `get p:data/arch/gb300_csv/README.md` `3` |
| <a id="v-0e10021b4063"></a>data/arch/gb300_csv/README.md | 三种实测 TCGEN SASS 与受目标限制的 INT8 要区分。；[sm_100a]；[5, 110] | `get p:data/arch/gb300_csv/README.md` `6` |
| <a id="v-fb3b192dbab4"></a>data/arch/gb300_csv/README.md | TMEM 每 SM 512 列×128 行，容量 256KB，读约 1.80 TB/s/SM；并行 MMA 的另一配置可达约 3.9。；[512, 128, 256 KB/S, ≈1.80 TB/s/S, ~3.9] | `get p:data/arch/gb300_csv/README.md` `7` |
| <a id="v-4ff0f2e09bf8"></a>data/arch/gb300_csv/README.md | 该卡有 cluster/DSMEM、TMA、事务 barrier 和 warpgroup 寄存器重分配。 | `get p:data/arch/gb300_csv/README.md` `8` |
| <a id="v-17e06474bdae"></a>data/arch/gb300_csv/README.md | 表索引按测量量、张量核心、存储或同步分工，详见 前期资料 的 csv_facts。 | `get p:data/arch/gb300_csv/README.md` `11` |
| <a id="v-298e6e8dbe18"></a>data/arch/gb300_csv/README.md | 表索引按测量量、张量核心、存储或同步分工，详见 前期资料 的 csv_facts。 | `get p:data/arch/gb300_csv/README.md` `13` |
| <a id="v-066a2b02ccf8"></a>data/arch/gb300_csv/README.md | 表索引按测量量、张量核心、存储或同步分工，详见 前期资料 的 csv_facts。 | `get p:data/arch/gb300_csv/README.md` `14` |
| <a id="v-82d9e5eb08b4"></a>data/arch/gb300_csv/README.md | 表索引按测量量、张量核心、存储或同步分工，详见 前期资料 的 csv_facts。 | `get p:data/arch/gb300_csv/README.md` `15` |
| <a id="v-23e7ff875412"></a>data/arch/gb300_csv/README.md | 表索引按测量量、张量核心、存储或同步分工，详见 前期资料 的 csv_facts。 | `get p:data/arch/gb300_csv/README.md` `16` |
| <a id="v-0d7552382334"></a>data/arch/gb300_csv/README.md | 源记录分设备实验与汇编工具链边界，原始实验目录仅作追溯坐标。；[sm_103a] | `get p:data/arch/gb300_csv/README.md` `19` |

## formats的方法与判读 · 测法及适用条件

| 测量主题 | 已知条件或失败原因 | 取得方法与原定位 |
| --- | --- | --- |
| <a id="v-26705e26e248"></a>mma_shape_ext/35988d47 | 45.53、46.51、45.50 是 R=1…4 小 burst 扫描的一阶差分，单位为新增一条 MMA 对应的周期。 | `get c:mma_shape_ext/35988d47` |
