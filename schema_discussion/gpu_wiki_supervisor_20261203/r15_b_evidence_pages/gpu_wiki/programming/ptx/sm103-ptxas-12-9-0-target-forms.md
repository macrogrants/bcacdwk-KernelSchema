# 12.9.0 · SM103 三种 target 的实际汇编结果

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
| `sm_103f` | 生成目标对象 `dc7b3e321f261f72` | `70b3c298cca8cba9` |
| `sm_103a` | 生成目标对象 `3ade0d16b8005f35` | `10e9527469ed7dc6` |

<a id="input-3a96008ca625"></a>

## `redux.sync.max.f32`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `redux.sync.max.f32 r0,r1,0xffffffff;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'redux.f32' not supported on .target 'sm_103' | `13e837bd14e04825` |
| `sm_103f` | 生成目标对象 `d7348463557efe7c` | `85bbfa9b8b2af235` |
| `sm_103a` | 生成目标对象 `5522e2150ae007f5` | `6783610cfd753758` |

<a id="input-1996cb7f8900"></a>

## `redux.sync.add.u32`

三个模式均生成对象。所测操作数为 `redux.sync.add.u32 r0,r1,0xffffffff;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `e9050e59d1904199` | `e13e9b87f9dfc94c` |
| `sm_103f` | 生成目标对象 `a439c56d5e287499` | `7a2bce0f58ca9f5d` |
| `sm_103a` | 生成目标对象 `8d5fa6792a2eb8ad` | `193381502abddfd9` |

<a id="input-baf9a898a798"></a>

## `tcgen05.mma.ashift`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `mov.b32 r9, 136314896; tcgen05.mma.cta_group::1.kind::f16.ashift [r1],[r2],b,r9,p;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.mma' not supported on .target 'sm_103' | `2b8acb62503ae3e6` |
| `sm_103f` | 生成目标对象 `15d8890f5b45c1f7` | `c976e56b0d5bf4ed` |
| `sm_103a` | 生成目标对象 `647bae2ce6d2aebb` | `a640a6f05864f29c` |

<a id="input-4194cfbd71b7"></a>

## `tcgen05.mma.cta_group::2`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `mov.b32 r9, 270532624; tcgen05.mma.cta_group::2.kind::f16 [r1],[r2],b,r9,p;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.mma' not supported on .target 'sm_103' | `ea93ef4b909c8740` |
| `sm_103f` | 生成目标对象 `2341cb0feb164141` | `76b7b72b8a140660` |
| `sm_103a` | 生成目标对象 `92897659e8263666` | `da5244ba9fb85c96` |

<a id="input-584c7c58bd39"></a>

## `mma-ts-control`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `mov.b32 r9, 136314896; tcgen05.mma.cta_group::1.kind::f16 [r1],[r2],b,r9,p;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.mma' not supported on .target 'sm_103' | `587c6ac1eda1cc84` |
| `sm_103f` | 生成目标对象 `8146237410f6ee33` | `522270aae65db33b` |
| `sm_103a` | 生成目标对象 `41f280a132e52e57` | `d31c31833ec54956` |

<a id="input-3b4d5789a827"></a>

## `mma-ashift-2cta`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `mov.b32 r9, 270532624; tcgen05.mma.cta_group::2.kind::f16.ashift [r1],[r2],b,r9,p;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.mma' not supported on .target 'sm_103' | `9996776c4c211fd5` |
| `sm_103f` | 生成目标对象 `8120a3bdbf57682f` | `c68d331507eb38bf` |
| `sm_103a` | 生成目标对象 `c0af6a53dd809b61` | `1b5c661614165b6a` |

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
| `sm_103f` | 生成目标对象 `4acddb39b57a66b2` | `6158e9d1ba8386f5` |
| `sm_103a` | 生成目标对象 `5d9cc32513646545` | `6e26005049d4df52` |

<a id="input-3de3afe7dd76"></a>

## `mma-ashift-discard`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `mov.b32 r9, 136314896; tcgen05.mma.cta_group::1.kind::f16.ashift.collector::a::discard [r1],[r2],b,r9,p;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.mma' not supported on .target 'sm_103' | `237c4577779b4af3` |
| `sm_103f` | 生成目标对象 `15d8890f5b45c1f7` | `73e1e66c4f746bd9` |
| `sm_103a` | 生成目标对象 `647bae2ce6d2aebb` | `dbf97d6a4fe81f12` |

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
| `sm_103` | 生成目标对象 `16399b27f077d9e0` | `8a673eeeea0a2975` |
| `sm_103f` | 生成目标对象 `c6e449711acd41f7` | `c5f1323eb461aee5` |
| `sm_103a` | 生成目标对象 `6160838a91772414` | `8ad181f5f563a0ef` |

<a id="input-4325f85d3887"></a>

## `tma-load-2d`

三个模式均生成对象。所测操作数为 `cp.async.bulk.tensor.2d.shared::cluster.global.mbarrier::complete_tx::bytes [r1],[b,{r2,r3}],[r4];`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `0a63468b2ce32953` | `087a50a495b4aee8` |
| `sm_103f` | 生成目标对象 `51cbcaec485574f7` | `251c842050a32567` |
| `sm_103a` | 生成目标对象 `19cb8012471c212e` | `38bf7d61a80dbf56` |

<a id="input-c593de623541"></a>

## `tma-multicast`

三个模式均生成对象。所测操作数为 `cp.async.bulk.shared::cluster.global.mbarrier::complete_tx::bytes.multicast::cluster [r1],[b],4096,[r2],h1;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `2c933fd910510550` | `9d43d2c4f1f7ad11` |
| `sm_103f` | 生成目标对象 `47a757e1252ff5b0` | `506a35a2551b7531` |
| `sm_103a` | 生成目标对象 `7c873d4250df0a61` | `0329aca0e67c0404` |

<a id="input-15845f5a7adf"></a>

## `tma-store-bulk-group`

三个模式均生成对象。所测操作数为 `cp.async.bulk.global.shared::cta.bulk_group [b],[r1],1024; cp.async.bulk.commit_group; cp.async.bulk.wait_group.read 0;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `014dd3fbcc4a4f94` | `28bde5b90dd91f66` |
| `sm_103f` | 生成目标对象 `68809826a4e711a6` | `6d2be1389c45e02b` |
| `sm_103a` | 生成目标对象 `9bc00b0e29fd89e4` | `6b71a00b772ed799` |

<a id="input-ed8e47b9ec61"></a>

## `tcgen05.shift.cta_group::1.down`

只在 sm_103a 生成对象，sm_103, sm_103f 被拒。所测操作数为 `tcgen05.shift.cta_group::1.down [r2];`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.shift' not supported on .target 'sm_103' | `81f4315ad684eb85` |
| `sm_103f` | 汇编拒绝。Instruction 'tcgen05.shift' not supported on .target 'sm_103f' | `1f3a2e17dd4479e4` |
| `sm_103a` | 生成目标对象 `dc5cba9738ec8ab7` | `6238d91ea0dad748` |

<a id="input-cb14f25eda6b"></a>

## `mma-plus-separate-shift`

只在 sm_103a 生成对象，sm_103, sm_103f 被拒。所测操作数为 `mov.b32 r9, 0x08200010; tcgen05.mma.cta_group::1.kind::f16 [r1],[r2],b,r9,p; tcgen05.shift.cta_group::1.down [r2];`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.mma' not supported on .target 'sm_103' | `a48187515ca7d8eb` |
| `sm_103f` | 汇编拒绝。Instruction 'tcgen05.shift' not supported on .target 'sm_103f' | `b2b95bc3e3e15e39` |
| `sm_103a` | 生成目标对象 `e3a95ae3f58a6e1a` | `4d4a9d1469a66dc7` |

<a id="input-e63de5826d47"></a>

## `mma-f8f6f4-D-f16`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `mov.b32 r9, 136314880; tcgen05.mma.cta_group::1.kind::f8f6f4 [r1],c,b,r9,p;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.mma' not supported on .target 'sm_103' | `c3d5ef3e142e6fe8` |
| `sm_103f` | 生成目标对象 `236ef4a69a235f8e` | `58b08fc1a3940577` |
| `sm_103a` | 生成目标对象 `91668dd6e2f5f42d` | `1a9a0ce20b201d7c` |

<a id="input-b03af9660cd2"></a>

## `mma-f8f6f4-D-f32`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `mov.b32 r9, 136314896; tcgen05.mma.cta_group::1.kind::f8f6f4 [r1],c,b,r9,p;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.mma' not supported on .target 'sm_103' | `eff811ea83711d37` |
| `sm_103f` | 生成目标对象 `e126da065d8e9bb3` | `b027d3459a6419a1` |
| `sm_103a` | 生成目标对象 `03cb299e2acfe1f5` | `b761c60be197d9ad` |

<a id="input-6a657c5d0f61"></a>

## `add.f32x2`

三个模式均生成对象。所测操作数为 `add.rn.f32x2 t,b,c;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `a57f7403fa70e1f0` | `08844364b76ce21b` |
| `sm_103f` | 生成目标对象 `bc089ff14015c00d` | `d0bf97f252846c22` |
| `sm_103a` | 生成目标对象 `df589fd5bce960e0` | `9fda93ea9af3c9e4` |

<a id="input-d0696c838a39"></a>

## `sub.f32x2`

三个模式均生成对象。所测操作数为 `sub.rn.f32x2 t,b,c;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `3d350456cd4a95fa` | `b3dd016f95e0cd45` |
| `sm_103f` | 生成目标对象 `76a1162af8100cbd` | `a9d8671eb01ff8da` |
| `sm_103a` | 生成目标对象 `6c451093f0184b3d` | `e92505496be19064` |

<a id="input-5f0c7c25e99e"></a>

## `mul.f32x2`

三个模式均生成对象。所测操作数为 `mul.rn.f32x2 t,b,c;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `7509ef13d6ff5f0f` | `ef3e8c669f86cbb5` |
| `sm_103f` | 生成目标对象 `0681fd4097e23198` | `0b85ad97d945de9d` |
| `sm_103a` | 生成目标对象 `292010bd2022f51b` | `233207d15445c7ce` |

<a id="input-4269855b6e5d"></a>

## `fma.f32x2`

三个模式均生成对象。所测操作数为 `fma.rn.f32x2 t,b,c,d;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `4b9054c567821bef` | `b5bcb62b9a641358` |
| `sm_103f` | 生成目标对象 `4e8b9e0c37a0ef0b` | `76c5854b6b7acf3e` |
| `sm_103a` | 生成目标对象 `b50fb8f6fd40b3c3` | `f20892daa32f3e3f` |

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
| `sm_103f` | 生成目标对象 `aaf0ad3bdb8afb9d` | `3bdd449d87e63b36` |
| `sm_103a` | 生成目标对象 `0bf62b31974a9f2e` | `7dee89b9a2e91f40` |

<a id="input-96dd676533b9"></a>

## `alloc-protocol-2`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `tcgen05.alloc.cta_group::2.sync.aligned.shared::cta.b32 [r1], 32; tcgen05.relinquish_alloc_permit.cta_group::2.sync.aligned; ld.shared.b32 r0,[r1]; tcgen05.dealloc.cta_group::2.sync.aligned.b32 r0,32;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.alloc' not supported on .target 'sm_103' | `b3a82a7f3231b96f` |
| `sm_103f` | 生成目标对象 `dcef2db492ec545f` | `1ce174f8fb4500db` |
| `sm_103a` | 生成目标对象 `cf5800e6ca6b7781` | `e812b46ef426de27` |

<a id="input-64194b2bf9c6"></a>

## `tmem-load-plain`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `tcgen05.ld.sync.aligned.32x32b.x1.b32 {r0}, [r1]; tcgen05.wait::ld.sync.aligned;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Feature '.32x32b' not supported on .target 'sm_103' | `e4e7ac31776a10ae` |
| `sm_103f` | 生成目标对象 `6d09f6239c2af683` | `bb0d8de54fb9e9e9` |
| `sm_103a` | 生成目标对象 `81bf4cb1ec77f1b2` | `2dc551b7e29f60b1` |

<a id="input-c7d6665515b3"></a>

## `tmem-load-pack`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `tcgen05.ld.sync.aligned.32x32b.x1.pack::16b.b32 {r0}, [r1]; tcgen05.wait::ld.sync.aligned;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Feature '.32x32b' not supported on .target 'sm_103' | `1852ba174cd276aa` |
| `sm_103f` | 生成目标对象 `934864c257e0b938` | `a122afba2965e35e` |
| `sm_103a` | 生成目标对象 `22de287f033af31c` | `ebd7286be1f42d70` |

[返回12.9.0 专题](b300-blockscaled-mma.md#build-target) · [GPU Wiki 目录](../../README.md)
