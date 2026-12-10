# 12.9.1 · SM103 三种 target 的实际汇编结果

核对相同 probe 的具体寄存器和修饰。每项的三行按各自目标编译。对象散列绑定这一份输入和架构，静态成功后还需另验 kernel 的 launch 与数值。散列前缀用于匹配本次产物，命令和原件比较方法见例 89。

<a id="input-885ae3aed4fd"></a>

## `redux.sync.add.f32`

三个目标均在此版被拒。所测操作数为 `redux.sync.add.f32 r0,r1,0xffffffff;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'redux.f32' not supported on .target 'sm_103' | `1b699eb3b6c736af` |
| `sm_103f` | 汇编拒绝。Incorrect type '.f32' for operation '.add' in instruction 'redux' | `db8a08d877cf9bff` |
| `sm_103a` | 汇编拒绝。Incorrect type '.f32' for operation '.add' in instruction 'redux' | `cab05bebe8774adf` |

<a id="input-243e56eae290"></a>

## `redux.sync.max.abs.f32`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `redux.sync.max.abs.f32 r0,r1,0xffffffff;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'redux.f32' not supported on .target 'sm_103' | `612387b3e00b50a2` |
| `sm_103f` | 生成目标对象 `3d65faf2bcc9eeb6` | `70b3c298cca8cba9` |
| `sm_103a` | 生成目标对象 `c96322a638aed32e` | `10e9527469ed7dc6` |

<a id="input-3a96008ca625"></a>

## `redux.sync.max.f32`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `redux.sync.max.f32 r0,r1,0xffffffff;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'redux.f32' not supported on .target 'sm_103' | `13e837bd14e04825` |
| `sm_103f` | 生成目标对象 `4ae30699914826fd` | `85bbfa9b8b2af235` |
| `sm_103a` | 生成目标对象 `7a702b1364a4d07c` | `6783610cfd753758` |

<a id="input-1996cb7f8900"></a>

## `redux.sync.add.u32`

三个模式均生成对象。所测操作数为 `redux.sync.add.u32 r0,r1,0xffffffff;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `94a68585b10ee3cc` | `e13e9b87f9dfc94c` |
| `sm_103f` | 生成目标对象 `6ce86204b27b8f6e` | `7a2bce0f58ca9f5d` |
| `sm_103a` | 生成目标对象 `54ee8512ac3037e5` | `193381502abddfd9` |

<a id="input-baf9a898a798"></a>

## `tcgen05.mma.ashift`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `mov.b32 r9, 136314896; tcgen05.mma.cta_group::1.kind::f16.ashift [r1],[r2],b,r9,p;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.mma' not supported on .target 'sm_103' | `2b8acb62503ae3e6` |
| `sm_103f` | 生成目标对象 `dcf1bb21a82fb1cb` | `c976e56b0d5bf4ed` |
| `sm_103a` | 生成目标对象 `bf021714eb8fdcef` | `a640a6f05864f29c` |

<a id="input-4194cfbd71b7"></a>

## `tcgen05.mma.cta_group::2`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `mov.b32 r9, 270532624; tcgen05.mma.cta_group::2.kind::f16 [r1],[r2],b,r9,p;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.mma' not supported on .target 'sm_103' | `ea93ef4b909c8740` |
| `sm_103f` | 生成目标对象 `86d30bd4ed78d3b0` | `76b7b72b8a140660` |
| `sm_103a` | 生成目标对象 `623e98c8dfa66f07` | `da5244ba9fb85c96` |

<a id="input-584c7c58bd39"></a>

## `mma-ts-control`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `mov.b32 r9, 136314896; tcgen05.mma.cta_group::1.kind::f16 [r1],[r2],b,r9,p;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.mma' not supported on .target 'sm_103' | `587c6ac1eda1cc84` |
| `sm_103f` | 生成目标对象 `62d4f922a7c00bbd` | `522270aae65db33b` |
| `sm_103a` | 生成目标对象 `79ecd71b74b302e2` | `d31c31833ec54956` |

<a id="input-3b4d5789a827"></a>

## `mma-ashift-2cta`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `mov.b32 r9, 270532624; tcgen05.mma.cta_group::2.kind::f16.ashift [r1],[r2],b,r9,p;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.mma' not supported on .target 'sm_103' | `9996776c4c211fd5` |
| `sm_103f` | 生成目标对象 `d982751c16c25d10` | `c68d331507eb38bf` |
| `sm_103a` | 生成目标对象 `c0a2d2225b58db8f` | `1b5c661614165b6a` |

<a id="input-cbd35d9e53f2"></a>

## `mma-ashift-fill`

三个目标均在此版被拒。所测操作数为 `mov.b32 r9, 136314896; tcgen05.mma.cta_group::1.kind::f16.ashift.collector::a::fill [r1],[r2],b,r9,p;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.mma' not supported on .target 'sm_103' | `5d436bbc011fc7bf` |
| `sm_103f` | 汇编拒绝。Modifier '.collector::a::fill' cannot be combined with modifier '.ashift' | `90b0d7ab1a002885` |
| `sm_103a` | 汇编拒绝。Modifier '.collector::a::fill' cannot be combined with modifier '.ashift' | `c3d7aa9f0a41bd77` |

<a id="input-3839bc7c187d"></a>

## `mma-ashift-lastuse`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `mov.b32 r9, 136314896; tcgen05.mma.cta_group::1.kind::f16.ashift.collector::a::lastuse [r1],[r2],b,r9,p;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.mma' not supported on .target 'sm_103' | `b309cf350d2a4fa0` |
| `sm_103f` | 生成目标对象 `0d9a6ec43d89d679` | `6158e9d1ba8386f5` |
| `sm_103a` | 生成目标对象 `1d9d9fbdd4d23a71` | `6e26005049d4df52` |

<a id="input-3de3afe7dd76"></a>

## `mma-ashift-discard`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `mov.b32 r9, 136314896; tcgen05.mma.cta_group::1.kind::f16.ashift.collector::a::discard [r1],[r2],b,r9,p;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.mma' not supported on .target 'sm_103' | `237c4577779b4af3` |
| `sm_103f` | 生成目标对象 `dcf1bb21a82fb1cb` | `73e1e66c4f746bd9` |
| `sm_103a` | 生成目标对象 `bf021714eb8fdcef` | `dbf97d6a4fe81f12` |

<a id="input-f82c5f01620f"></a>

## `mma-ashift-use-invalid`

三个目标均在此版被拒。所测操作数为 `mov.b32 r9, 136314896; tcgen05.mma.cta_group::1.kind::f16.ashift.collector::a::use [r1],[r2],b,r9,p;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.mma' not supported on .target 'sm_103' | `bd491c8d18362369` |
| `sm_103f` | 汇编拒绝。Modifier '.collector::a::use' cannot be combined with modifier '.ashift' | `47408979f311238e` |
| `sm_103a` | 汇编拒绝。Modifier '.collector::a::use' cannot be combined with modifier '.ashift' | `ba7521f2ed9049f0` |

<a id="input-8b1e345c4bcd"></a>

## `mma-i8`

三个目标均在此版被拒。所测操作数为 `mov.b32 r9, 136314912; tcgen05.mma.cta_group::1.kind::i8 [r1],[r2],b,r9,p;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.mma' not supported on .target 'sm_103' | `65c32197e0f584d0` |
| `sm_103f` | 汇编拒绝。Feature '.kind::i8' not supported on .target 'sm_103f' | `f40c4a74e61d8c54` |
| `sm_103a` | 汇编拒绝。Feature '.kind::i8' not supported on .target 'sm_103a' | `c43fceee31ee1413` |

<a id="input-d8f32153b38e"></a>

## `mma-ss-ashift-invalid`

三个目标均在此版被拒。所测操作数为 `mov.b32 r9, 136314896; tcgen05.mma.cta_group::1.kind::f16.ashift [r1],c,b,r9,p;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.mma' not supported on .target 'sm_103' | `7f0a18316f4c5778` |
| `sm_103f` | 汇编拒绝。Illegal modifier '.ashift' for instruction 'tcgen05.mma' | `9cd6c8c24946b2c8` |
| `sm_103a` | 汇编拒绝。Illegal modifier '.ashift' for instruction 'tcgen05.mma' | `71e06b6f78333caf` |

<a id="input-04e815b83388"></a>

## `mma-ws-ashift-invalid`

三个目标均在此版被拒。所测操作数为 `mov.b32 r9, 136314896; tcgen05.mma.ws.cta_group::1.kind::f16.ashift [r1],[r2],b,r9,p;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.mma.ws' not supported on .target 'sm_103' | `5580d407bb6bdb7e` |
| `sm_103f` | 汇编拒绝。Illegal modifier '.ashift' for instruction 'tcgen05.mma.ws' | `4795dfa14f08cc38` |
| `sm_103a` | 汇编拒绝。Illegal modifier '.ashift' for instruction 'tcgen05.mma.ws' | `4a8d4e0232dba621` |

<a id="input-542bf7f18e2f"></a>

## `tma-load-linear-1k`

三个模式均生成对象。所测操作数为 `cp.async.bulk.shared::cluster.global.mbarrier::complete_tx::bytes [r1],[b],1024,[r2];`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `00b952a45ad68e5f` | `8a673eeeea0a2975` |
| `sm_103f` | 生成目标对象 `1ee144f63939525a` | `c5f1323eb461aee5` |
| `sm_103a` | 生成目标对象 `c4bf8b6557250cad` | `8ad181f5f563a0ef` |

<a id="input-4325f85d3887"></a>

## `tma-load-2d`

三个模式均生成对象。所测操作数为 `cp.async.bulk.tensor.2d.shared::cluster.global.mbarrier::complete_tx::bytes [r1],[b,{r2,r3}],[r4];`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `2893ea66fb06d5d4` | `087a50a495b4aee8` |
| `sm_103f` | 生成目标对象 `ede92c785b9a9896` | `251c842050a32567` |
| `sm_103a` | 生成目标对象 `7c0c42b49bbdf89b` | `38bf7d61a80dbf56` |

<a id="input-c593de623541"></a>

## `tma-multicast`

三个模式均生成对象。所测操作数为 `cp.async.bulk.shared::cluster.global.mbarrier::complete_tx::bytes.multicast::cluster [r1],[b],4096,[r2],h1;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `d07eafb42ab93c6c` | `9d43d2c4f1f7ad11` |
| `sm_103f` | 生成目标对象 `32acdfd4cb2c8bfc` | `506a35a2551b7531` |
| `sm_103a` | 生成目标对象 `7273d1d0234b24a7` | `0329aca0e67c0404` |

<a id="input-15845f5a7adf"></a>

## `tma-store-bulk-group`

三个模式均生成对象。所测操作数为 `cp.async.bulk.global.shared::cta.bulk_group [b],[r1],1024; cp.async.bulk.commit_group; cp.async.bulk.wait_group.read 0;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `d9be1a1b0f331ad8` | `28bde5b90dd91f66` |
| `sm_103f` | 生成目标对象 `ed792bf773c7518c` | `6d2be1389c45e02b` |
| `sm_103a` | 生成目标对象 `351f88f53ee580cf` | `6b71a00b772ed799` |

<a id="input-ed8e47b9ec61"></a>

## `tcgen05.shift.cta_group::1.down`

只在 sm_103a 生成对象，sm_103, sm_103f 被拒。所测操作数为 `tcgen05.shift.cta_group::1.down [r2];`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.shift' not supported on .target 'sm_103' | `81f4315ad684eb85` |
| `sm_103f` | 汇编拒绝。Instruction 'tcgen05.shift' not supported on .target 'sm_103f' | `1f3a2e17dd4479e4` |
| `sm_103a` | 生成目标对象 `573f4bb025e1df57` | `6238d91ea0dad748` |

<a id="input-cb14f25eda6b"></a>

## `mma-plus-separate-shift`

只在 sm_103a 生成对象，sm_103, sm_103f 被拒。所测操作数为 `mov.b32 r9, 0x08200010; tcgen05.mma.cta_group::1.kind::f16 [r1],[r2],b,r9,p; tcgen05.shift.cta_group::1.down [r2];`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.mma' not supported on .target 'sm_103' | `a48187515ca7d8eb` |
| `sm_103f` | 汇编拒绝。Instruction 'tcgen05.shift' not supported on .target 'sm_103f' | `b2b95bc3e3e15e39` |
| `sm_103a` | 生成目标对象 `963caa6f40423e77` | `4d4a9d1469a66dc7` |

<a id="input-e63de5826d47"></a>

## `mma-f8f6f4-D-f16`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `mov.b32 r9, 136314880; tcgen05.mma.cta_group::1.kind::f8f6f4 [r1],c,b,r9,p;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.mma' not supported on .target 'sm_103' | `c3d5ef3e142e6fe8` |
| `sm_103f` | 生成目标对象 `5c2f1a4990f0f2ea` | `58b08fc1a3940577` |
| `sm_103a` | 生成目标对象 `68efd4859dd11c51` | `1a9a0ce20b201d7c` |

<a id="input-b03af9660cd2"></a>

## `mma-f8f6f4-D-f32`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `mov.b32 r9, 136314896; tcgen05.mma.cta_group::1.kind::f8f6f4 [r1],c,b,r9,p;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.mma' not supported on .target 'sm_103' | `eff811ea83711d37` |
| `sm_103f` | 生成目标对象 `f3a1e2fa2d2b3ade` | `b027d3459a6419a1` |
| `sm_103a` | 生成目标对象 `9ec2b7e334baed2f` | `b761c60be197d9ad` |

<a id="input-6a657c5d0f61"></a>

## `add.f32x2`

三个模式均生成对象。所测操作数为 `add.rn.f32x2 t,b,c;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `45c427617d8bdd92` | `08844364b76ce21b` |
| `sm_103f` | 生成目标对象 `fe4b1214db2d9167` | `d0bf97f252846c22` |
| `sm_103a` | 生成目标对象 `e1c197263ad70305` | `9fda93ea9af3c9e4` |

<a id="input-d0696c838a39"></a>

## `sub.f32x2`

三个模式均生成对象。所测操作数为 `sub.rn.f32x2 t,b,c;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `b06ed60b67754da9` | `b3dd016f95e0cd45` |
| `sm_103f` | 生成目标对象 `a162915695309669` | `a9d8671eb01ff8da` |
| `sm_103a` | 生成目标对象 `23f25f1e493e6789` | `e92505496be19064` |

<a id="input-5f0c7c25e99e"></a>

## `mul.f32x2`

三个模式均生成对象。所测操作数为 `mul.rn.f32x2 t,b,c;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `ed64c59cb2a54913` | `ef3e8c669f86cbb5` |
| `sm_103f` | 生成目标对象 `a5fc1b7a0c46c93a` | `0b85ad97d945de9d` |
| `sm_103a` | 生成目标对象 `6bd8b5d0539b9935` | `233207d15445c7ce` |

<a id="input-4269855b6e5d"></a>

## `fma.f32x2`

三个模式均生成对象。所测操作数为 `fma.rn.f32x2 t,b,c,d;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `387377553b34d327` | `b5bcb62b9a641358` |
| `sm_103f` | 生成目标对象 `6101fc1f0400595f` | `76c5854b6b7acf3e` |
| `sm_103a` | 生成目标对象 `6923e6760bb2f939` | `f20892daa32f3e3f` |

<a id="input-42b7e24b3539"></a>

## `max.f32x2`

三个目标均在此版被拒。所测操作数为 `max.f32x2 t,b,c;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Unexpected instruction types specified for 'max' | `9d5417f0163cc6f5` |
| `sm_103f` | 汇编拒绝。Unexpected instruction types specified for 'max' | `bbaa62335a07c1de` |
| `sm_103a` | 汇编拒绝。Unexpected instruction types specified for 'max' | `1ab48255b0aa2a99` |

<a id="input-418bd3063eb6"></a>

## `alloc-protocol-1`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `tcgen05.alloc.cta_group::1.sync.aligned.shared::cta.b32 [r1], 32; tcgen05.relinquish_alloc_permit.cta_group::1.sync.aligned; ld.shared.b32 r0,[r1]; tcgen05.dealloc.cta_group::1.sync.aligned.b32 r0,32;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.alloc' not supported on .target 'sm_103' | `827830f272e8b353` |
| `sm_103f` | 生成目标对象 `55701b505674de55` | `3bdd449d87e63b36` |
| `sm_103a` | 生成目标对象 `5b514579c592a4be` | `7dee89b9a2e91f40` |

<a id="input-96dd676533b9"></a>

## `alloc-protocol-2`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `tcgen05.alloc.cta_group::2.sync.aligned.shared::cta.b32 [r1], 32; tcgen05.relinquish_alloc_permit.cta_group::2.sync.aligned; ld.shared.b32 r0,[r1]; tcgen05.dealloc.cta_group::2.sync.aligned.b32 r0,32;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.alloc' not supported on .target 'sm_103' | `b3a82a7f3231b96f` |
| `sm_103f` | 生成目标对象 `3beb6d14e60bba14` | `1ce174f8fb4500db` |
| `sm_103a` | 生成目标对象 `838082ad6adbdb40` | `e812b46ef426de27` |

<a id="input-64194b2bf9c6"></a>

## `tmem-load-plain`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `tcgen05.ld.sync.aligned.32x32b.x1.b32 {r0}, [r1]; tcgen05.wait::ld.sync.aligned;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Feature '.32x32b' not supported on .target 'sm_103' | `e4e7ac31776a10ae` |
| `sm_103f` | 生成目标对象 `3ef55502128b6e1d` | `bb0d8de54fb9e9e9` |
| `sm_103a` | 生成目标对象 `afebaa3da366a63f` | `2dc551b7e29f60b1` |

<a id="input-c7d6665515b3"></a>

## `tmem-load-pack`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `tcgen05.ld.sync.aligned.32x32b.x1.pack::16b.b32 {r0}, [r1]; tcgen05.wait::ld.sync.aligned;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Feature '.32x32b' not supported on .target 'sm_103' | `1852ba174cd276aa` |
| `sm_103f` | 生成目标对象 `a2b88f92511e5097` | `a122afba2965e35e` |
| `sm_103a` | 生成目标对象 `d9fb5dfc22d49234` | `ebd7286be1f42d70` |

[返回12.9.1 专题](b300-blockscaled-mma.md#build-target) · [GPU Wiki 目录](../../README.md)
