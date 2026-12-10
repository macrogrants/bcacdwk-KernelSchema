初稿已读根索引、主 B300 E 号总索引、原 11 题条目及 E40008、E40015 等。以下系收到“只给一个目录”后新增盲题；未读新题落点的正文，尚未拆原件。只从题设目录 README 可见文字选，记录实际分叉。
D1. 目录 microbench/nvidia/b300。前端热循环的指令体越来越长、吞吐下滑；想区分测到的 code footprint 拐点和模拟器的每级 I-cache refill 代价，查哪两个数和条件？
D2. 同目录。日志有 peer cudaMemcpy、GPU0/1、two directions；64MiB 双向总数怎样与单方向复核，kernel 写与 copy engine 可以当一个数吗？
D3. 同目录。看见 BAR.SYNC.DEFER_BLOCKING 和 BSYNC，做分支重合与线程块 rendezvous 时，哪一个数字可放进事件模拟器？需要知道 guard 与放行条件。
D4. 同目录。进度表里写 0.5 的一次前向分相（FlashKDA）；phase 的单位与加总结果在什么设置下能算一次完整调用？
D5. 同目录。trace 突然出现 LDC，不想再算查表链。这里问的是 SASS 前端寄存器依赖/模拟器引用的 service 或 issue，能否直接用相同 opcode 的历史 measured latency？
D6. 对照目录 programming/cute-cpp。编译错误提到 tma alignment 和 16B，欲判 Hopper 平台的 row-major epilogue 是选 TMA 还是普通拷贝，哪条 typed guard 用哪个向量长度？
