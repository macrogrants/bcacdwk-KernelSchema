# 三个完整节点

| 文件与改动 | 旧 SHA-256 | 新 SHA-256 |
| --- | --- | --- |
| dense 的 simt_warp_row，版本 2→3，第 138 行 Replay binding Reason | `49a3f867e2153bf07a6564aab9341704a27a5a84c2d4f537e4494c6e021105c6` | `dc86f4f0995c896a3d7fb35df90193a77ac43f297484100811c68870137e1fa9` |
| grouped 的 root，版本 5→6，第 8、323 行导航 | `a1402afda08375799ad5721cec10e3175e684022921ad9972ee1ab37f6e4639f` | `24ae3098ff667d4e9bdf9e001e03091b58aee42bdffc04d00f002c3ee07c2724` |
| grouped 的 wide，版本 2→3，第 9、254 行导航 | `0cf0396f752ef8e3675175c5bcb179cd49a44fcc6c1cc5a93db64a8749bfce53` | `293de2ecdc0878c121b3c53ad812b5e804aea09b9492929d7e84a0e8cb8dd0d8` |

grouped 的四处导航仅改文件名。10 个 NCU CSV 各有 5 条记录，50 次发射的设备都有 148 个 SM。三种动态共享内存字节 232448、230400、214016 分别出现 20、10、20 次，所有记录的 launch__occupancy_limit_shared_mem 均为 1。这个资源上限是每 SM 至多一个 CTA，同期实际常驻数没有测量。dense 改正的 Reason 区分捕获仅记录、重放成功提交一次、结束捕获或实例化失败在调用流普通提交一次，以及 cudaGraphLaunch 失败抛错。[CPU 复算](R6_wiki/check_samples.py) · [授权精确位置](R3_approval.md)
