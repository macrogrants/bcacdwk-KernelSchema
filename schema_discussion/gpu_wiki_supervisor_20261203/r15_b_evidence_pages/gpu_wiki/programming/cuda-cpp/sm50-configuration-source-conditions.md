# SM50 · 内核配置如何取值

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-0d8184ca91ab7"></a> `simt_sm50`。几何形状 `warpShapeEdges` 取 `[8, 16, 32, 64, 128, 256]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sm50.py#L47)

<a id="rule-d1f7aae04a848"></a> `simt_sm50`。几何形状 `warpShapeEdges` 取 `[8, 16, 32, 64, 128, 256]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sm50.py#L47)

<a id="rule-7d14285c25712"></a> `simt_sm50`。几何形状 `warpShapeMax` 取 `64 * 64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sm50.py#L49)

<a id="rule-e283baf2bff8c"></a> `simt_sm50`。几何形状 `warpShapeMax` 取 `64 * 64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sm50.py#L49)

<a id="rule-ff369867382e3"></a> `simt_sm50`。几何形状 `warpShapeMin` 取 `8 * 8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sm50.py#L50)

<a id="rule-307979587ec72"></a> `simt_sm50`。几何形状 `warpShapeMin` 取 `8 * 8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sm50.py#L50)

<a id="rule-c56a24ca335c8"></a> `simt_sm50`。几何形状 `warpShapeRatio` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sm50.py#L48)

<a id="rule-a2cdd335f6efc"></a> `simt_sm50`。几何形状 `warpShapeRatio` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sm50.py#L48)

<a id="rule-71dc2b14775f6"></a> `simt_sm50`。几何形状 `warpShapes` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sm50.py#L89)

<a id="rule-467b5366ddeed"></a> `simt_sm50`。几何形状 `warpShapes` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sm50.py#L89)

<a id="rule-5cf63c19f95b4"></a> `simt_sm50`。线程布局 `foundThreadblockTilesL0` 取 `{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sm50.py#L183)

<a id="rule-6c6663dd1c1b5"></a> `simt_sm50`。线程布局 `foundThreadblockTilesL0` 取 `{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sm50.py#L183)

<a id="rule-9d690cc7b3ecc"></a> `simt_sm50`。线程布局 `foundThreadblockTilesL1` 取 `{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sm50.py#L184)

<a id="rule-441a22841f2af"></a> `simt_sm50`。线程布局 `foundThreadblockTilesL1` 取 `{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sm50.py#L184)

<a id="rule-50eed9ba0f2c7"></a> `simt_sm50`。线程布局 `threadTileM` 取 `warpShape[0] / warpThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sm50.py#L230)

<a id="rule-6de1673460a7d"></a> `simt_sm50`。线程布局 `threadTileM` 取 `warpShape[0] / warpThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sm50.py#L230)

<a id="rule-70d60e71e5fb7"></a> `simt_sm50`。线程布局 `threadTileN` 取 `warpShape[1] / warpThreadsN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sm50.py#L231)

<a id="rule-e3b4563eaad8d"></a> `simt_sm50`。线程布局 `threadTileN` 取 `warpShape[1] / warpThreadsN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sm50.py#L231)

<a id="rule-5a8e522a7b096"></a> `simt_sm50`。线程布局 `threadblockEdgeMax` 取 `256`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sm50.py#L52)

<a id="rule-9a1e02cf2cd26"></a> `simt_sm50`。线程布局 `threadblockEdgeMax` 取 `256`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sm50.py#L52)

<a id="rule-250dee422498d"></a> `simt_sm50`。线程布局 `threadblockTile` 取 `[warpShape[0] * warpsPerThreadblock[0], warpShape[1] * warpsPerThreadblock[1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sm50.py#L216)

<a id="rule-5c897d59ed2d8"></a> `simt_sm50`。线程布局 `threadblockTile` 取 `[warpShape[0] * warpsPerThreadblock[0], warpShape[1] * warpsPerThreadblock[1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sm50.py#L216)

<a id="rule-2aab0978535c1"></a> `simt_sm50`。线程布局 `warpsPerThreadblockEdge` 取 `[1, 2, 4, 8, 16]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sm50.py#L42)

<a id="rule-16d588b5b085e"></a> `simt_sm50`。线程布局 `warpsPerThreadblockEdge` 取 `[1, 2, 4, 8, 16]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sm50.py#L42)

<a id="rule-5cc2e36447fd2"></a> `simt_sm50`。线程布局 `warpsPerThreadblockMax` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sm50.py#L44)

<a id="rule-dba4f4163eea2"></a> `simt_sm50`。线程布局 `warpsPerThreadblockMax` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sm50.py#L44)

<a id="rule-b48c57943b672"></a> `simt_sm50`。线程布局 `warpsPerThreadblockRatio` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sm50.py#L43)

<a id="rule-b77e11a4c3349"></a> `simt_sm50`。线程布局 `warpsPerThreadblockRatio` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sm50.py#L43)

<a id="rule-162955261b8a8"></a> `simt_sm50`。线程布局 `warpsPerThreadblocks` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sm50.py#L77)

<a id="rule-8e7658c255d19"></a> `simt_sm50`。线程布局 `warpsPerThreadblocks` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sm50.py#L77)

<a id="rule-90a9803d542d5"></a> `simt_sm50`。线程数 `totalThreads` 取 `warpNumThreads * warpsPerThreadblock[0] * warpsPerThreadblock[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sm50.py#L221)

<a id="rule-2c4a1fb3bf365"></a> `simt_sm50`。线程数 `totalThreads` 取 `warpNumThreads * warpsPerThreadblock[0] * warpsPerThreadblock[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sm50.py#L221)

<a id="rule-ddd6cc1821ce4"></a> `simt_sm50`。线程数 `warpNumThreads` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sm50.py#L88)

<a id="rule-b207a7d9bfb86"></a> `simt_sm50`。线程数 `warpNumThreads` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sm50.py#L88)

<a id="rule-37791d6b79a42"></a> `simt_sm50`。线程数 `warpThreadsM` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sm50.py#L191)

<a id="rule-a6b5c68802cdb"></a> `simt_sm50`。线程数 `warpThreadsM` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sm50.py#L191)

<a id="rule-c3572c526eb38"></a> `simt_sm50`。线程数 `warpThreadsN` 取 `warpNumThreads / warpThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sm50.py#L196)

<a id="rule-a4a95cfe630f2"></a> `simt_sm50`。线程数 `warpThreadsN` 取 `warpNumThreads / warpThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sm50.py#L196)

<a id="rule-d8fbebe5ad263"></a> `simt_sm50`。分支 `tbTile[0] == threadblockTile[0] and tbTile[1] == threadblockTile[1]；tuple(tbTile) not in foundThreadblockTilesL0`。线程布局 `foundThreadblockTilesL0[tuple(tbTile)]` 取 `True`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sm50.py#L252)

<a id="rule-1fba2681d77c6"></a> `simt_sm50`。分支 `tbTile[0] == threadblockTile[0] and tbTile[1] == threadblockTile[1]；tuple(tbTile) not in foundThreadblockTilesL0`。线程布局 `foundThreadblockTilesL0[tuple(tbTile)]` 取 `True`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sm50.py#L252)

<a id="rule-76b241e7a2ae2"></a> `simt_sm50`。分支 `testLevel < 0`。线程布局 `threadblockTileAlreadyUsed` 取 `False`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sm50.py#L256)

<a id="rule-7c6bf127f6015"></a> `simt_sm50`。分支 `testLevel < 0`。线程布局 `threadblockTileAlreadyUsed` 取 `False`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sm50.py#L256)

<a id="rule-0e69a64296244"></a> `simt_sm50`。分支 `testLevel < 0；tuple(threadblockTile) not in foundThreadblockTilesL1`。线程布局 `foundThreadblockTilesL1[tuple(threadblockTile)]` 取 `True`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sm50.py#L260)

<a id="rule-f546eca22692e"></a> `simt_sm50`。分支 `testLevel < 0；tuple(threadblockTile) not in foundThreadblockTilesL1`。线程布局 `foundThreadblockTilesL1[tuple(threadblockTile)]` 取 `True`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sm50.py#L260)

<a id="rule-1b0bad8ec6ab0"></a> `simt_sm50`。分支 `warpShape[0] > warpShape[1]`。线程数 `warpThreadsM` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sm50.py#L193)

<a id="rule-8f83ad1a13b0a"></a> `simt_sm50`。分支 `warpShape[0] > warpShape[1]`。线程数 `warpThreadsM` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sm50.py#L193)

<a id="rule-92337c4960f06"></a> `simt_sm50`。分支 `非（warpShape[0] > warpShape[1]）`。线程数 `warpThreadsM` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sm50.py#L195)

<a id="rule-7a519210d8258"></a> `simt_sm50`。分支 `非（warpShape[0] > warpShape[1]）`。线程数 `warpThreadsM` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sm50.py#L195)

[返回SM50 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ba699996b)
