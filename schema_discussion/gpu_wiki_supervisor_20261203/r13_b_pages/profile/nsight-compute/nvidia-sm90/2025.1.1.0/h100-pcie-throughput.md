# 既有 H100 PCIe 报告与其他工具的读法

H5 编排读稿。内部合同与 ATH 正式接口材料沿用原受众。

<a id="same-launch"></a>

## 一份 roofline set 是否保证有读写总字节

CuTeX 原件 txl_fa_profile.ncu-rep 的设备为 H100 PCIe / CC9.0，采集 2025.1.1.0，本机导入 2025.4.1.0。raw 逻辑第 1、2、3 行对应表头、单位和唯一 launch。其 SM、DRAM、memory composite 是三个具有各自 sustained 分母的指标。精确 DRAM 总/读/写 byte 和 achieved active warp 四个键在该表缺失。原件含主机信息，按原受众回源。

<a id="other-cards"></a>

## 已有旧卡的观察怎样复用

原 SM120 GDN 笔记用 global LSU load lookup_hit 与 lookup_miss 重算子集比率，分母有别于综合 L1 sector 命中率。现存 Jetson Orin / SM8.7 的 decode 文字即使在 B200 目录也归原板型；单 kernel 与框架累计开销分别读。保留真实原卡、版次和作者方法；只给方法的资料只作旁注。

<a id="other-tools"></a>

## 时间线和 dispatch counter 各能回答什么

Nsight Systems 的 GPU projected duration 可按 NVTX 步骤量 graph 重放的时间线；eager event 的起止位置另查。已有 ROCprofiler 原章只能在原 AMD dispatch、counter、单位与采集范围内解释。未取得独立原报告与采集版的旧方法不另建目录。

编辑原证索引。[r01_b.md](../../../../../r01_b.md) · [r11_b_已有工具.md](../../../../../r11_b_已有工具.md)
