# R3 首例 · L20D MXFP4 GEMM 的采集窗口

在授权工作区重新解析历史 case 0 的 CSV、证书与聚合 JSON。原行 6–10 均对应 CC 10.3 的 NVIDIA L20D 上同名 GEMM 的一次 launch。把各行 duration 从 ns 换为 µs 后，5/5 同时匹配该 capture 的 kernel 时长与样本总时长。三个报告 manifest 散列、三个候选文件、七个题目文件及原 fixed/domain 验收证书的候选树均核对通过。该窗口可回答计时边界。CSV 表头缺 DRAM 读、写字节和 SM sustained elapsed throughput，计算／带宽归因仍待同 case 有条件补采。原包的独立再发布条款未明，原值、输入尺寸、报告留在原位置。R3 无新设备或凭据通知，未重复启动。原始文件、版本、解析脚本和补采所需判断见 [R2 交接](r02_b.md)。
