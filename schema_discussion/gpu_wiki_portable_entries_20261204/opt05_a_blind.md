# R05 A 首轮盲读初答（只看候选页及两个样例目录）

1. H100 affine17 的 2 KiB 为 64/16、96/64、128/128；bit_reverse 尾组 128/128，warp_interleave 128/64。标量 shared 读 tile[0][0] 可广播，tile[lane][0] 在 32/33 pitch 分别 32 路/1 路。K_split 的 16/16/8，读 11.151 ms，有效 1589 GB/s；事务数未知。
2. gpu004 nvbandwidth 以行发起、列为目标，CE read [0][1] 764.161、反向 764.025。单窗口 512 MiB 七次逐格中位。latency 的 2 MiB、名义 1,000,000 访问用 events 逐 target block，与 memcpy 七次不同。对角有十格 N/A。
3. MUFU.RCP 普通约 20.04 来自 FFMA 差分，noFTZ (1351.0112-679.0112)/16=42，目标有32而静态回边228；M033 两次为 298–720，系统汇总的上端 791。独立按地址链另 532.7。E20110 第三方 DRAM 894.4 vs 旧模型 874.9，协议 1 GiB、当前实现 2 GiB，候选这段有缺失的 --warmup 值、文件行号残片，难以得出完整独立初答。
4. MI355X 288 GB HBM3e、8 TB/s、dense BF16 2500 TFLOPS/8 = 312.5 FLOP/B。卡页仍有 raw engine=cuda-core 等库标签和小节名偏题，PPU001 页“reference-projects”及无对象的 20 个 SM 不能独立使用。L20 的 119.5 TFLOPS 是作者 HGEMM 分母，L20D 单独识别。RTX5080 一格只有 unified，L2 65 的原印分母有疑。
5. 指针链是每次 4 B .cg 单 lane 依赖加载，分母 steps，预热一圈后七次的总周期取中位，固定工作集两窗相差 262144 步。SHFL 每 warp 4100/8196 个，8 warps 的分子是 32800/65568，四链依旧如此，5 次 CTA 周期取中位。无真机测量不能给实卡速率。
