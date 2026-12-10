# E20106 存储发起、可见性与完成模型

LDGSTS 分支中，destination_count=0–1、transfer_bytes=0 的模型值为 32.984747023809526 cycles。该字段只适用于这个 guard；有效字节、目的数量、发起、释放和可见性各有分支。

**同一异步请求在 shared、LDGSTS 与 TMA 的哪些模型字段生效？**

<a id="storage-async-service-start"></a>

## storage.async.service.start

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| operation_class=LDGSTS/destination_count=0-1 | sm | enabled = 1 | configuration/classification |
| operation_class=STAS/destination_count=0-1，operation_class=UBLKCP/bulk_direction=store/destination_count=0-1，operation_class=UBLKCP/bulk_direction=load/destination_count=0-1，operation_class=UBLKRED/destination_count=0-1，operation_class=UTMAREDG/destination_count=0-1，operation_class=UTMASTG/tma_form=tile/destination_count=0-1，operation_class=UTMASTG/tma_form=scatter4/destination_count=0-1，operation_class=UTMASTG/tma_form=im2col/destination_count=0-1 | sm | enabled = 1 | 结构约定 |
| operation_class=UBLKCP/bulk_direction=load/destination_count=2-4294967295 | sm | enabled = 1 | configuration/classification |
| operation_class=UTMALDG/tma_form=tile/destination_count=0-1 | sm | enabled = 1 | configuration/classification |
| operation_class=UTMALDG/tma_form=gather4/destination_count=0-1，operation_class=UTMALDG/tma_form=im2col/destination_count=0-1 | sm | enabled = 1 | configuration/classification |
| operation_class=UTMALDG/tma_form=tile/destination_count=2-4294967295，operation_class=UTMALDG/tma_form=gather4/destination_count=2-4294967295，operation_class=UTMALDG/tma_form=im2col/destination_count=2-4294967295 | sm | enabled = 1 | configuration/classification |
| operation_class=LDGSTS/destination_count=0-1 | sm · transfer_bytes=0 | cycles = 32.984747023809526 cycles | 发布模型值，来源按字段登记 |

共同守卫：sm。

| 匹配的操作或分支 | 输入 → 模型量 | 坐标 → 值 | 字段性质 |
| --- | --- | --- | --- |
| operation_class=STAS/destination_count=0-1，operation_class=UBLKRED/destination_count=0-1，operation_class=UTMASTG/tma_form=scatter4/destination_count=0-1，operation_class=UTMASTG/tma_form=im2col/destination_count=0-1 | transfer_bytes → cycles (cycles) | 1→1.0，1048576→1.0 | 发布模型值，来源按字段登记 |
| operation_class=UBLKCP/bulk_direction=store/destination_count=0-1 | transfer_bytes → cycles (cycles) | 2048→71.0，8192→256.0，16384→512.0，32768→1024.0 | 发布模型值，来源按字段登记 |
| operation_class=UBLKCP/bulk_direction=load/destination_count=0-1 | transfer_bytes → cycles (cycles) | 1024→67.71，4096→68.93，16384→126.65，32768→260.76 | 发布模型值，来源按字段登记 |
| operation_class=UBLKCP/bulk_direction=load/destination_count=2-4294967295 | transfer_bytes → cycles (cycles) | 4096→67.02，16384→124.54 | 发布模型值，来源按字段登记 |
| operation_class=UTMALDG/tma_form=tile/destination_count=0-1 | transfer_bytes → cycles (cycles) | 4096→55.932203389830505，16384→132.30372748940678，32768→260.6920352224576 | 发布模型值，来源按字段登记 |
| operation_class=UTMALDG/tma_form=tile/destination_count=0-1，operation_class=UTMALDG/tma_form=tile/destination_count=2-4294967295 | cut_rows → cut_service_cycles (cycles) | 0→0，128→257.7，4096→8246 | 发布模型值，来源按字段登记 |
| operation_class=UTMALDG/tma_form=gather4/destination_count=0-1，operation_class=UTMALDG/tma_form=im2col/destination_count=0-1 | transfer_bytes → cycles (cycles) | 128→3.8036，256→4.8071，512→6.8139，1024→10.8275，2048→18.8547，4096→34.9092，8192→67.0181，16384→131.236，32768→259.6717，65536→516.5431，1048576→8222.6858 | 发布模型值，来源按字段登记 |
| operation_class=UTMALDG/tma_form=tile/destination_count=2-4294967295 | transfer_bytes → cycles (cycles) | 512→59.33310122282609，2048→56.78989470108696，8192→67.9105808423913，16384→136.42348845108697，32768→258.25195312500006 | 发布模型值，来源按字段登记 |
| operation_class=UTMALDG/tma_form=gather4/destination_count=2-4294967295，operation_class=UTMALDG/tma_form=im2col/destination_count=2-4294967295 | transfer_bytes → cycles (cycles) | 1→136.596435546875，1048576→136.596435546875 | 发布模型值，来源按字段登记 |
| operation_class=UTMAREDG/destination_count=0-1 | transfer_bytes → cycles (cycles) | 2048→80.0，8192→320.0，16384→640.0，32768→1280.0 | 发布模型值，来源按字段登记 |
| operation_class=UTMASTG/tma_form=tile/destination_count=0-1 | transfer_bytes → cycles (cycles) | 2048→64.0，8192→256.0，16384→511.8474576271187，32768→1024.0 | 发布模型值，来源按字段登记 |

<a id="storage-atomic-issue"></a>

## storage.atomic.issue

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| operation_class=ATOM，operation_class=ATOMG，operation_class=ATOMS，operation_class=RED，operation_class=REDG，operation_class=REDS | — | enabled = 1 | configuration/classification |

| 匹配的操作或分支 | 输入 → 模型量 | 坐标 → 值 | 字段性质 |
| --- | --- | --- | --- |
| operation_class=ATOM | cache_line_count → cycles (cycles) | 1→4.77，2→7.71，4→15.21，8→30.05，16→44.71，32→57.77 | 发布模型值，来源按字段登记 |
| operation_class=ATOMG | cache_line_count → cycles (cycles) | 1→4.67，2→7.55，4→14.88，8→29.68，16→43.38，32→55.67 | 发布模型值，来源按字段登记 |
| operation_class=ATOMS | atomic_same_address_lanes → cycles (cycles) | 1→0.99，2→1.88，4→3.78，8→7.57，16→15.15，32→30.32 | 发布模型值，来源按字段登记 |
| operation_class=RED，operation_class=REDG | cache_line_count → cycles (cycles) | 1→5.08，2→8.07，4→16.06，8→31.99，16→31.99，32→31.99 | 发布模型值，来源按字段登记 |
| operation_class=REDS | atomic_same_address_lanes → cycles (cycles) | 1→1.28，2→2.05，4→4.12，8→8.32，16→16.83，32→33.74 | 发布模型值，来源按字段登记 |

<a id="storage-global-store-issue"></a>

## storage.global.store.issue

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| storage.global.store_issue.root | smsp | enabled = 0 | configuration/classification |

| 匹配的操作或分支 | 共同守卫 | 输入 → 模型量 | 坐标 → 值 | 字段性质 |
| --- | --- | --- | --- | --- |
| storage.global.store_issue.root | smsp | width_bytes → cycles (cycles) | 2→3.0，4→3.0，8→6.0，16→23.0 | 发布模型值，来源按字段登记 |

<a id="storage-ldgsts-completion"></a>

## storage.ldgsts.completion

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| storage.ldgsts.completion.root | — | enabled = 1 | configuration/classification |

| 匹配的操作或分支 | 共同守卫 | 输入 → 模型量 | 坐标 → 值 | 字段性质 |
| --- | --- | --- | --- | --- |
| storage.ldgsts.completion.root | — | copies_per_group → cycles (cycles) | 0→309.0，3→376.9，7→572.9，15→851.7，31→1419.75 | 发布模型值，来源按字段登记 |

<a id="storage-shared-acceptance-sm"></a>

## storage.shared.acceptance.sm

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| operation_class=LDS/remote_smem=0 | sm · shared_wavefronts=0 | cycles = {"slope":0.9749,"intercept":0.0} cycles | 发布模型值，来源按字段登记 |
| operation_class=LDS/remote_smem=0，operation_class=LDSM/remote_smem=0，operation_class=STS/remote_smem=0，operation_class=STSM/remote_smem=0 | sm | enabled = 1 | configuration/classification |
| operation_class=LDS/remote_smem=1，operation_class=LDSM/remote_smem=1，operation_class=STS/remote_smem=1，operation_class=STSM/remote_smem=1 | sm · shared_wavefronts=0 | cycles = {"slope":0.0,"intercept":12.0} cycles | 结构约定 |
| operation_class=LDS/remote_smem=1，operation_class=LDSM/remote_smem=1，operation_class=STS/remote_smem=1，operation_class=STSM/remote_smem=1 | sm | enabled = 1 | 结构约定 |
| operation_class=LDSM/remote_smem=0 | sm · shared_wavefronts=0 | cycles = {"slope":1.0481684874685984,"intercept":0.0} cycles | 发布模型值，来源按字段登记 |
| operation_class=STS/remote_smem=0 | sm · shared_wavefronts=0 | cycles = {"slope":1.0021,"intercept":0.0} cycles | 发布模型值，来源按字段登记 |
| operation_class=STSM/remote_smem=0 | sm · shared_wavefronts=0 | cycles = {"slope":1.0425016065899397,"intercept":0.0} cycles | 发布模型值，来源按字段登记 |
| operation_class=LD/remote_smem=0 | sm · shared_wavefronts=0 | cycles = {"slope":0.9749,"intercept":0.0} cycles | 发布模型值，来源按字段登记 |
| operation_class=LD/remote_smem=0，operation_class=ST/remote_smem=0 | sm | enabled = 1 | configuration/classification |
| operation_class=LD/remote_smem=1，operation_class=ST/remote_smem=1 | sm · shared_wavefronts=0 | cycles = {"slope":0.0,"intercept":12.0} cycles | 结构约定 |
| operation_class=LD/remote_smem=1，operation_class=ST/remote_smem=1 | sm | enabled = 1 | 结构约定 |
| operation_class=ST/remote_smem=0 | sm · shared_wavefronts=0 | cycles = {"slope":1.0021,"intercept":0.0} cycles | 发布模型值，来源按字段登记 |

<a id="storage-shared-acceptance-smsp"></a>

## storage.shared.acceptance.smsp

守卫和坐标：smsp。 模型字段与值：enabled = 1。

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 字段性质 |
| --- | --- |
| operation_class=STS/remote_smem=0/width_bytes=0-4，operation_class=STS/remote_smem=0/width_bytes=9-4294967295 | configuration/classification |
| operation_class=STS/remote_smem=0/width_bytes=5-8 | configuration/classification |
| operation_class=ST/remote_smem=0/width_bytes=0-4，operation_class=ST/remote_smem=0/width_bytes=9-4294967295 | configuration/classification |
| operation_class=ST/remote_smem=0/width_bytes=5-8 | configuration/classification |

共同守卫：smsp。 输入 → 模型量：shared_wavefronts → cycles (cycles)。

| 匹配的操作或分支 | 坐标 → 值 | 字段性质 |
| --- | --- | --- |
| operation_class=STS/remote_smem=0/width_bytes=0-4 | 1→4.388，2→4.388，3→6.0，4→8.0，8→15.99，16→31.98，32→63.95 | 发布模型值，来源按字段登记 |
| operation_class=STS/remote_smem=0/width_bytes=5-8 | 1→7.89，3→7.89，4→8.13，8→16.0，16→32.0，32→64.0 | 发布模型值，来源按字段登记 |
| operation_class=STS/remote_smem=0/width_bytes=9-4294967295 | 1→12.8，6→12.8，7→14.0，8→16.0，16→31.99，32→63.97 | 发布模型值，来源按字段登记 |
| operation_class=ST/remote_smem=0/width_bytes=0-4 | 1→4.388，2→4.388，3→6.0，4→8.0，8→15.99，16→31.98，32→63.95 | 发布模型值，来源按字段登记 |
| operation_class=ST/remote_smem=0/width_bytes=5-8 | 1→7.89，3→7.89，4→8.13，8→16.0，16→32.0，32→64.0 | 发布模型值，来源按字段登记 |
| operation_class=ST/remote_smem=0/width_bytes=9-4294967295 | 1→12.8，6→12.8，7→14.0，8→16.0，16→31.99，32→63.97 | 发布模型值，来源按字段登记 |

<a id="storage-shared-fence"></a>

## storage.shared.fence

守卫和坐标：cta。

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 模型字段与值 | 字段性质 |
| --- | --- | --- |
| storage.shared.fence.root | cycles = 0.0 cycles | 发布模型值，来源按字段登记 |
| storage.shared.fence.root | enabled = 1 | configuration/classification |
| storage.shared.fence.root | service_interval_cycles = 1.0 cycles | 发布模型值，来源按字段登记 |

<a id="storage-shared-issue"></a>

## storage.shared.issue

守卫和坐标：smsp。

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 模型字段与值 | 字段性质 |
| --- | --- | --- |
| operation_class=LDS/remote_smem=0 | cycles = 1.91 cycles | 发布模型值，来源按字段登记 |
| operation_class=LDS/remote_smem=0，operation_class=STS/remote_smem=0，operation_class=STSM/remote_smem=0 | enabled = 1 | configuration/classification |
| operation_class=LDS/remote_smem=1，operation_class=STS/remote_smem=1，operation_class=STSM/remote_smem=1 | cycles = 16.0 cycles | 发布模型值，来源按字段登记 |
| operation_class=LDS/remote_smem=1，operation_class=STS/remote_smem=1，operation_class=STSM/remote_smem=1 | enabled = 1 | configuration/classification |
| operation_class=STS/remote_smem=0 | cycles = 4.388 cycles | 发布模型值，来源按字段登记 |
| operation_class=STSM/remote_smem=0 | cycles = 4.170006426359759 cycles | 发布模型值，来源按字段登记 |
| operation_class=LD/remote_smem=0 | cycles = 1.91 cycles | 发布模型值，来源按字段登记 |
| operation_class=LD/remote_smem=0，operation_class=ST/remote_smem=0 | enabled = 1 | configuration/classification |
| operation_class=LD/remote_smem=1，operation_class=ST/remote_smem=1 | cycles = 16.0 cycles | 发布模型值，来源按字段登记 |
| operation_class=LD/remote_smem=1，operation_class=ST/remote_smem=1 | enabled = 1 | configuration/classification |
| operation_class=ST/remote_smem=0 | cycles = 4.388 cycles | 发布模型值，来源按字段登记 |

<a id="storage-shared-visibility"></a>

## storage.shared.visibility

守卫和坐标：cta。

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 模型字段与值 | 字段性质 |
| --- | --- | --- |
| operation_class=LDS/remote_smem=0，operation_class=STS/remote_smem=0，operation_class=STSM/remote_smem=0 | cycles = 0.0 cycles | 发布模型值，来源按字段登记 |
| operation_class=LDS/remote_smem=0，operation_class=STS/remote_smem=0，operation_class=STSM/remote_smem=0 | enabled = 1 | configuration/classification |
| operation_class=LDS/remote_smem=1，operation_class=STS/remote_smem=1，operation_class=STSM/remote_smem=1 | cycles = 24.0 cycles | 结构约定 |
| operation_class=LDS/remote_smem=1，operation_class=STS/remote_smem=1，operation_class=STSM/remote_smem=1 | enabled = 1 | 结构约定 |
| operation_class=LD/remote_smem=0，operation_class=ST/remote_smem=0 | cycles = 0.0 cycles | 发布模型值，来源按字段登记 |
| operation_class=LD/remote_smem=0，operation_class=ST/remote_smem=0 | enabled = 1 | configuration/classification |
| operation_class=LD/remote_smem=1，operation_class=ST/remote_smem=1 | cycles = 24.0 cycles | 结构约定 |
| operation_class=LD/remote_smem=1，operation_class=ST/remote_smem=1 | enabled = 1 | 结构约定 |

<a id="storage-tma-completion"></a>

## storage.tma.completion

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| operation_class=UBLKCP/bulk_direction=store/destination_count=0-1，operation_class=UBLKCP/bulk_direction=load/destination_count=0-1 | sm | enabled = 1 | configuration/classification |
| operation_class=UBLKCP/bulk_direction=load/destination_count=2-4294967295 | sm | enabled = 1 | configuration/classification |
| operation_class=UBLKRED/destination_count=0-1 | sm | enabled = 1 | configuration/classification |
| operation_class=UTMALDG/tma_form=tile/destination_count=0-1 | sm | enabled = 1 | configuration/classification |
| operation_class=UTMALDG/tma_form=gather4/destination_count=0-1，operation_class=UTMALDG/tma_form=im2col/destination_count=0-1，operation_class=UTMASTG/tma_form=scatter4/destination_count=0-1，operation_class=UTMASTG/tma_form=im2col/destination_count=0-1 | sm | enabled = 1 | configuration/classification |
| operation_class=UTMALDG/tma_form=tile/destination_count=2-4294967295，operation_class=UTMALDG/tma_form=gather4/destination_count=2-4294967295，operation_class=UTMALDG/tma_form=im2col/destination_count=2-4294967295 | sm | enabled = 1 | configuration/classification |
| operation_class=UTMAREDG/destination_count=0-1 | sm | enabled = 1 | configuration/classification |
| operation_class=UTMASTG/tma_form=tile/destination_count=0-1 | sm | enabled = 1 | configuration/classification |
| operation_class=UTMALDG/tma_form=tile/destination_count=2-4294967295 | sm · transfer_bytes=16384 | cycles = 473.443359375 cycles | 发布模型值，来源按字段登记 |

共同守卫：sm。

| 匹配的操作或分支 | 输入 → 模型量 | 坐标 → 值 | 字段性质 |
| --- | --- | --- | --- |
| operation_class=UBLKCP/bulk_direction=store/destination_count=0-1 | transfer_bytes → cycles (cycles) | 512→53.0，2048→101.0，8192→293.0，16384→549.0，32768→1061.0 | 发布模型值，来源按字段登记 |
| operation_class=UBLKCP/bulk_direction=load/destination_count=0-1 | transfer_bytes → cycles (cycles) | 1024→408.04，4096→422.65，16384→515.56，32768→594.86 | 发布模型值，来源按字段登记 |
| operation_class=UBLKCP/bulk_direction=load/destination_count=2-4294967295 | transfer_bytes → cycles (cycles) | 4096→419.83，16384→564.15 | 发布模型值，来源按字段登记 |
| operation_class=UBLKRED/destination_count=0-1 | transfer_bytes → cycles (cycles) | 1024→121.0，4096→241.0，16384→721.0 | 发布模型值，来源按字段登记 |
| operation_class=UTMALDG/tma_form=tile/destination_count=0-1 | transfer_bytes → cycles (cycles) | 256→312.9，8192→387.4，16384→466.076171875 | 发布模型值，来源按字段登记 |
| operation_class=UTMALDG/tma_form=tile/destination_count=0-1 | transfer_bytes → cold_extra_cycles (cycles) | 128→605.774，256→310.023，512→332.676，1024→346.883，2048→359.368，4096→359.283，8192→494.966，16384→492.149，32768→497.72 | 发布模型值，来源按字段登记 |
| operation_class=UTMALDG/tma_form=tile/destination_count=0-1，operation_class=UTMALDG/tma_form=tile/destination_count=2-4294967295 | cut_rows → cut_extra_cycles (cycles) | 0→0，1→178，4096→178 | 发布模型值，来源按字段登记 |
| operation_class=UTMALDG/tma_form=gather4/destination_count=0-1，operation_class=UTMALDG/tma_form=im2col/destination_count=0-1，operation_class=UTMASTG/tma_form=scatter4/destination_count=0-1，operation_class=UTMASTG/tma_form=im2col/destination_count=0-1 | transfer_bytes → cycles (cycles) | 128→277.099，256→278.1769，512→280.3326，1024→284.6442，2048→293.2672，4096→310.5134，8192→345.0057，16384→413.9904，32768→551.9597，65536→827.8983，1048576→9106.057 | 发布模型值，来源按字段登记 |
| operation_class=UTMALDG/tma_form=gather4/destination_count=0-1，operation_class=UTMALDG/tma_form=im2col/destination_count=0-1，operation_class=UTMALDG/tma_form=tile/destination_count=2-4294967295，operation_class=UTMALDG/tma_form=gather4/destination_count=2-4294967295，operation_class=UTMALDG/tma_form=im2col/destination_count=2-4294967295 | transfer_bytes → cold_extra_cycles (cycles) | 128→605.774，256→310.023，512→332.676，1024→346.883，2048→359.368，4096→359.283，8192→494.966，16384→492.149，32768→497.72 | 发布模型值，来源按字段登记 |
| operation_class=UTMALDG/tma_form=gather4/destination_count=2-4294967295，operation_class=UTMALDG/tma_form=im2col/destination_count=2-4294967295 | transfer_bytes → cycles (cycles) | 1→464.02685546875，1048576→464.02685546875 | 发布模型值，来源按字段登记 |
| operation_class=UTMAREDG/destination_count=0-1 | transfer_bytes → cycles (cycles) | 2048→103.0，8192→343.0，16384→663.0，32768→1303.0 | 发布模型值，来源按字段登记 |
| operation_class=UTMASTG/tma_form=tile/destination_count=0-1 | transfer_bytes → cycles (cycles) | 2048→76.0，8192→275.0，16384→524.0，32768→1036.0 | 发布模型值，来源按字段登记 |

<a id="storage-tma-descriptor-refetch"></a>

## storage.tma.descriptor.refetch

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| storage.tma.descriptor_refetch.root | — | cycles = 612.9 cycles | 发布模型值，来源按字段登记 |
| storage.tma.descriptor_refetch.root | — | enabled = 1 | configuration/classification |

<a id="storage-tma-reduce"></a>

## storage.tma.reduce

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| storage.tma.reduce.root | sm | enabled = 1 | configuration/classification |
| storage.tma.reduce.root | sm | sector_cost_ratio = 1.25 | 发布模型值，来源按字段登记 |

<a id="field-status"></a>

## 字段等级与未测项

| 模型分支与量 | 证据能支持的判断 |
| --- | --- |
| storage.atomic.issue：cycles, enabled | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| storage.async.service_start：cycles，storage.tma.completion：cycles，synchronization.cluster.release：cycles | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| storage.async.service_start：cycles, enabled | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| storage.tma.completion：enabled | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| storage.tma.completion：cycles, enabled | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| storage.shared.acceptance_sm：cycles，storage.shared.issue：cycles | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| storage.shared.acceptance_smsp：cycles, enabled | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| storage.tma.completion：cold_extra_cycles | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| storage.async.service_start：cycles，storage.tma.completion：cycles | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| storage.async.service_start：cut_service_cycles，storage.tma.completion：cut_extra_cycles | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| storage.atomic.issue：cycles | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| storage.shared.issue：cycles, enabled | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| storage.tma.descriptor_refetch：cycles, enabled | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| storage.global.store_issue：cycles, enabled | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| storage.tma.completion：enabled | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| storage.async.service_start：enabled | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| storage.tma.completion：cycles, enabled | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| storage.shared.acceptance_sm：enabled，storage.shared.issue：enabled，storage.shared.visibility：enabled | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| storage.shared.acceptance_sm：cycles，storage.shared.issue：cycles，storage.shared.visibility：cycles | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| storage.shared.acceptance_smsp：cycles, enabled | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| storage.async.service_start：cycles，storage.tma.completion：cycles | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| storage.async.service_start：cycles, enabled，storage.ldgsts.completion：cycles, enabled，storage.tma.completion：cycles | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| storage.async.service_start：cycles, enabled，storage.tma.completion：cycles, enabled | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| storage.tma.reduce：enabled, sector_cost_ratio | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| storage.ldgsts.completion：cycles，storage.tma.completion：cycles | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |

**发布模型的守卫、字段与适用范围**

| 模型字段 | 字段性质 |
| --- | --- |
| storage.shared.acceptance_sm：cycles, enabled，storage.shared.acceptance_smsp：cycles, enabled，storage.shared.issue：cycles, enabled，storage.shared.visibility：cycles, enabled | 模型结构约定 |
| storage.async.service_start：cycles, enabled | 模型结构约定 |
| storage.shared.acceptance_sm：cycles, enabled，storage.shared.visibility：cycles, enabled | 模型结构约定 |

## 相关实验与规格

[B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md)
