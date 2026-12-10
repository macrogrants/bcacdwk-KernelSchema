# 双卡 nvbandwidth：矩阵的读写方向和分母

CE 与 SM 发起的测试有独立路径。按原矩阵 [row][col] 和发起方定位方向；GB/s 的载荷测量与以 access 数计的依赖访问分开读。双端相同的 N/A 原样保留。 [返回主题](memory.md#p2p) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## 按 testcase 读端点，而不是对调矩阵

原件：[gpu004 完整矩阵](https://github.com/gpu004/napkin-math-gpu/blob/f2b4f8fbb8ac1316f339a34f75c254aac5bd7bd7/profiles/nvbandwidth/b300x2/nvbandwidth.json)

| 具名测试 | 原矩阵、数据或请求方向与结果 | 统计和工作量 |
| --- | --- | --- |
| <a id="testcase-e8a306dbb234"></a>`host_to_device_memcpy_ce` | [0][0] CPU0 -&gt; GPU0 = 55.7104 GB/s；发起方 GPU0；[0][1] CPU0 -&gt; GPU1 = 55.7654 GB/s；发起方 GPU1 | 7 copy samples, median；512 MiB memcpy request |
| <a id="testcase-9d46ddf0a8ab"></a>`device_to_host_memcpy_ce` | [0][0] GPU0 -&gt; CPU0 = 57.0513 GB/s；发起方 GPU0；[0][1] GPU1 -&gt; CPU0 = 57.0946 GB/s；发起方 GPU1 | 7 copy samples, median；512 MiB memcpy request |
| <a id="testcase-7aa398aa7058"></a>`host_to_device_memcpy_sm` | [0][0] CPU0 -&gt; GPU0 = 51.5624 GB/s；发起方 GPU0；[0][1] CPU0 -&gt; GPU1 = 51.5537 GB/s；发起方 GPU1 | 7 copy samples, median；512 MiB memcpy request |
| <a id="testcase-f47931c5edd0"></a>`device_to_host_memcpy_sm` | [0][0] GPU0 -&gt; CPU0 = 52.6193 GB/s；发起方 GPU0；[0][1] GPU1 -&gt; CPU0 = 52.547 GB/s；发起方 GPU1 | 7 copy samples, median；512 MiB memcpy request |
| <a id="testcase-d8a4b9655866"></a>`device_to_device_memcpy_read_ce` | [0][0] diagonal N/A = N/A；发起方 diagonal N/A；[0][1] GPU1 -&gt; GPU0 = 764.161 GB/s；发起方 GPU0；[1][0] GPU0 -&gt; GPU1 = 764.025 GB/s；发起方 GPU1；[1][1] diagonal N/A = N/A；发起方 diagonal N/A | 7 copy samples, median；512 MiB memcpy request |
| <a id="testcase-e8e2be930f77"></a>`device_to_device_memcpy_write_ce` | [0][0] diagonal N/A = N/A；发起方 diagonal N/A；[0][1] GPU0 -&gt; GPU1 = 774.426 GB/s；发起方 GPU0；[1][0] GPU1 -&gt; GPU0 = 774.426 GB/s；发起方 GPU1；[1][1] diagonal N/A = N/A；发起方 diagonal N/A | 7 copy samples, median；512 MiB memcpy request |
| <a id="testcase-6ec745cf0dc3"></a>`device_to_device_memcpy_read_sm` | [0][0] diagonal N/A = N/A；发起方 diagonal N/A；[0][1] GPU1 -&gt; GPU0 = 785.903 GB/s；发起方 GPU0；[1][0] GPU0 -&gt; GPU1 = 783.104 GB/s；发起方 GPU1；[1][1] diagonal N/A = N/A；发起方 diagonal N/A | 7 copy samples, median；512 MiB memcpy request |
| <a id="testcase-efeeba11be42"></a>`device_to_device_memcpy_write_sm` | [0][0] diagonal N/A = N/A；发起方 diagonal N/A；[0][1] GPU0 -&gt; GPU1 = 717.147 GB/s；发起方 GPU0；[1][0] GPU1 -&gt; GPU0 = 717.387 GB/s；发起方 GPU1；[1][1] diagonal N/A = N/A；发起方 diagonal N/A | 7 copy samples, median；512 MiB memcpy request |
| <a id="testcase-76f62cd1a4cc"></a>`host_device_latency_sm` | [0][0] load requester GPU0, target host buffer = 1364 ns/access；发起方 GPU0；[0][1] load requester GPU1, target host buffer = 1293.02 ns/access；发起方 GPU1 | per target block CUDA events; sum elapsed ns / 1,000,000 (no testSamples loop)；2 MiB fixed pointer array, 1,000,000 nominal accesses |
| <a id="testcase-7d6169d31fb1"></a>`device_to_device_latency_sm` | [0][0] diagonal N/A = N/A；发起方 diagonal N/A；[0][1] load requester GPU0, target GPU1 = 1614.82 ns/access；发起方 GPU0；[1][0] load requester GPU1, target GPU0 = 1610.43 ns/access；发起方 GPU1；[1][1] diagonal N/A = N/A；发起方 diagonal N/A | per target block CUDA events; sum elapsed ns / 1,000,000 (no testSamples loop)；2 MiB fixed pointer array, 1,000,000 nominal accesses |
