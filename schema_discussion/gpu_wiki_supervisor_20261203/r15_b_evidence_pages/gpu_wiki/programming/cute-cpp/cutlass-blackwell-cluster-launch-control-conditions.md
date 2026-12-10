# CUTLASS · blackwell_cluster_launch_control 的版本化配置

同名参数存在于多版手册。下面每项按该版的表头、配置、布局、数据类型或层级解释。相对 Hopper 的倍率限于作者原定义，不作为某个 B300 kernel 的实测速率。

<a id="row-ecfdba4df5b573"></a> `MMA`（Blackwell Warp-specialized Persistent Kernel），该角色由 warp 0 承担。 [固定手册第 111 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_cluster_launch_control.md#L111)

<a id="row-316f70f178b625"></a> `Scheduler`（Blackwell Warp-specialized Persistent Kernel），该角色由 warp 1 承担。 [固定手册第 112 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_cluster_launch_control.md#L112)

<a id="row-8cd6f5909ef8f4"></a> `Mainloop Load`（Blackwell Warp-specialized Persistent Kernel），该角色由 warp 2 承担。 [固定手册第 113 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_cluster_launch_control.md#L113)

<a id="row-883f463b5d75de"></a> `Epilogue Load`（Blackwell Warp-specialized Persistent Kernel），该角色由 warp 3 承担。 [固定手册第 114 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_cluster_launch_control.md#L114)

<a id="row-f3c8c2ad76fc8b"></a> `Epilogue`（Blackwell Warp-specialized Persistent Kernel），该角色由 warp 4, 5, 6, 7 承担。 [固定手册第 115 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_cluster_launch_control.md#L115)

[返回CUTLASS 专题](b300-blockscaled-gemm-layout.md#versioned-sources) · [GPU Wiki 目录](../../README.md)
