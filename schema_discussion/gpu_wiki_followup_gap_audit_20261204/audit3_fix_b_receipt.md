# R3B 冷读发现后的修订收据

起点为 R2 冻结树，path+SHA 清单摘要 7d18f08cf1b1b3f80f4e771e488cf21015844d97fdb6cca6f2c39ec2e7a2016a。R3B 初答先冻结，修订后重新运行 sha256sum -c audit3b_initial_blind.sha256 通过。本收据记录本岗修订，最终整树 SHA 由两岗合流时另取。

| 读者最初给出的信息 | 从目录选择的正式正文 | 独立核查 |
| --- | --- | --- |
| 2025.4.0.0、eligible 低、barrier stall，查是否有发射空泡 | 2025.4.0.0/README → E40006#scheduler 给 SMSP 度量的完整名、单位、分母；既有报告缺项、同一未来 launch 的采集/导入各自标明。 | 从原厂 Ubuntu 仓取 nsight-compute-2025.4.0_2025.4.0.12-1_amd64.deb，SHA-256 79b6372db63fd5f4224d3e6eabed150fdee0ea7d22afe6a8323f6fa7f94afda0。对应 collector 2025.4.0.0 build 36690805 的 GB110 suffix 输出和 SchedulerStatistics.section 对上两个名称。eligible 为 warp，issue 为 %。用该版本 Report Interface 重读 34 份原件，各只有 1 个 action，各自都缺两键。将真实样件用该 CLI 的 --page raw --csv --print-units base 成功导入。采新报告的一行是硬件模板，本轮未执行。 |
| 输入动态 M 尾块，想判读写、mask 与 zero-fill | cute-dsl/README → E70003#predicated-tail；原先容易误选的 E70002 及其 README 标签反向指到同锚。 | CUTLASS e8ecfad7 的 elementwise_add.py 取 identity 坐标、相同 tiler、当前线程的坐标分区、elem_less 和三个 predicated copy。执行正文 M130/N5 的标量小例，末 4×4 块只触及 (128,4)、(129,4)。QuACK 0735c7d4 的 hadamard.py 另核同步读前清零、行门、每向量包的列谓词、gcd 选宽、异步提交及等待。 |
| B300 单 warp shfl / shuffle 的寄存器蝶形交换与归约树 | B300 根和 arithmetic 叶 README → E20001#dependency-variants。单 SHFL、十条指令的五级树和 CREDUX 的独立发射率分别列分母。 | ATH 正式 query.sh get 的 f:warp_reduction/M030 确定同一批单 warp 1×32、clock64 依赖链、多次取最小，53/161 cyc；另一正式 quantity 只报 26.0 cyc，来自 2026-07-10 legacy ISA 单 warp bfly 链，缺完整循环体与重复统计。原 E20011 已列另一次量，现直链。仅保存回包摘要和已核字段，见 audit3_fix_b_shuffle.json。 |
| FLASH backward 稀疏 tile 不生效，只给了前向 mask | cute-dsl/README → E70008#sm103-backward-sparse。公共 block_sparse_tensors 与 block_sparse_tensors_bwd 的实参流，表中“稀疏”的调用条件及仅传前者走普通 dense backward。 | 固定 FlashAttention 6f644f9e 的原 flash_attn_func、FlashAttnFunc.forward/backward 函数体，在主机以记录器代替后端调用。传 (F,None) 后向实参为 None；传 (F,B) 后向收到 B。该 head_dim 下是否双 CTA 仍取决于目标及 FA_DISABLE_2CTA；这里不判断设备梯度数值。 |
| NVFP4 scale 给零，通过非 None 断言，launcher 收到什么 | cuda-cpp/README → E50032#nvfp4-output，查询具体数值落点。 | 固定 FlashInfer 0cb2bc9b 两个入口实际传入 run_func 的表达式都为 o_sf_scale or -1.0。分别在主机求得 2.0→2.0、0.0→−1.0；没有推断设备真实量化结果。 |

五次定向单跳入口及相同锚见 audit3_fix_b_routes.tsv；读者首次开过的无关正文见原审查的 audit3b_initial_blind.md。全部技术复核见 audit3_fix_b_verify.py/.out，原版字典见 audit3_fix_b_ncu_dictionary.tsv。核对本岗修改时全层 GFM 有 54 个 README 和 221 篇编号正文，全部文件从根可达；audit3_fix_b_gfm.out 里的链接计数对应检查当时的 W。修订前后摘要见 audit3_fix_b_changed.tsv；B300 根 README 也在另一岗工作范围，摘要显示截取时整文件。
