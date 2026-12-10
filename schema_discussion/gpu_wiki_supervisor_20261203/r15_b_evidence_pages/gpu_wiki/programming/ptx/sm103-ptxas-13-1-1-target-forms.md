# 13.1.1 (V13.1.115) · SM103 三种 target 的实际汇编结果

核对相同 probe 的具体寄存器和修饰。每项的三行按各自目标编译。对象散列绑定这一份输入和架构，静态成功后还需另验 kernel 的 launch 与数值。散列前缀用于匹配本次产物，命令和原件比较方法见例 89。

<a id="input-6c19fbee413c"></a>

## `atom.global.add.f32`

三个模式均生成对象。所测操作数为 `atom.global.add.f32 r0, [b], r1;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `a30a16498cd632b9` | `328502e023ac0b8e` |
| `sm_103f` | 生成目标对象 `bdeaaef3b0095ef0` | `aebc8963180e8917` |
| `sm_103a` | 生成目标对象 `e3abccab6e1a1dfc` | `44a7cb93dc7ab3f5` |

<a id="input-4c77acef3d62"></a>

## `atom.global.add.f64`

三个模式均生成对象。所测操作数为 `atom.global.add.f64 t, [b], c;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `7fde83eedbde9f45` | `e787c5c685c6ccb0` |
| `sm_103f` | 生成目标对象 `07d056ce3af2be0c` | `12630a90a5ef2d74` |
| `sm_103a` | 生成目标对象 `f497f7b541d3ec16` | `0240bb248506d8fb` |

<a id="input-3aac728c6170"></a>

## `atom.shared.add.f32`

三个模式均生成对象。所测操作数为 `atom.shared.add.f32 r0, [r1], r2;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `814052e650fb52e6` | `324974ce2b85fd3b` |
| `sm_103f` | 生成目标对象 `0a5483919361ce60` | `5a541fe8aba26c30` |
| `sm_103a` | 生成目标对象 `4a8358d3598cb669` | `bdb5f852c2d1045a` |

<a id="input-8ce6c907e9a1"></a>

## `atom.shared::cluster.add.u32`

三个模式均生成对象。所测操作数为 `atom.shared::cluster.add.u32 r0, [r1], r2;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `d49e1b5eb17ed7dd` | `6e2ab1e469506b24` |
| `sm_103f` | 生成目标对象 `340e3bbce6e2f12d` | `838fb9d76da99fa9` |
| `sm_103a` | 生成目标对象 `e0b3dcca825d642e` | `35c5b1be779c7096` |

<a id="input-f31880dab069"></a>

## `barrier.cluster.wait`

三个模式均生成对象。所测操作数为 `barrier.cluster.wait.acquire;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `53aa1e55e5bd78d8` | `c00db9588ca50a68` |
| `sm_103f` | 生成目标对象 `882ea8bca8827525` | `f4d7722eba0c819e` |
| `sm_103a` | 生成目标对象 `51e4de158e412c51` | `c241d03e648e6785` |

<a id="input-fafb10c05827"></a>

## `barrier.red.popc.u32`

三个模式均生成对象。所测操作数为 `bar.red.popc.u32 r0, 0, p;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `b7df401d04bf4605` | `2fcd7daa66930a62` |
| `sm_103f` | 生成目标对象 `0424da96f2baffe8` | `1b0e98ba11a22f30` |
| `sm_103a` | 生成目标对象 `35d82d6cf0256e04` | `ff0d9d0877384a2c` |

<a id="input-38a7941a8e12"></a>

## `clusterlaunchcontrol.query_cancel`

三个模式均生成对象。所测操作数为 `mov.b128 q, {r1,r2,r3,r4}; clusterlaunchcontrol.query_cancel.is_canceled.pred.b128 p, q; selp.u32 r0, 1, 0, p;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `099459db6e891f52` | `5e460bfe48ea3462` |
| `sm_103f` | 生成目标对象 `3c23869382cd82bf` | `a71295a7bd9fee13` |
| `sm_103a` | 生成目标对象 `28161ffaf5844608` | `6c4f163ca028c2d2` |

<a id="input-48cdf7f974fb"></a>

## `clusterlaunchcontrol.try_cancel.multicast`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `clusterlaunchcontrol.try_cancel.async.shared::cta.mbarrier::complete_tx::bytes.multicast::cluster::all.b128 [r1], [r2];`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Feature '.multicast::cluster::all' not supported on .target 'sm_103' | `75ae719759c5327e` |
| `sm_103f` | 生成目标对象 `b3fc58309febf071` | `7850f39b2a4f1aa9` |
| `sm_103a` | 生成目标对象 `a330a66193370071` | `401392db958c7738` |

<a id="input-558200006bc9"></a>

## `cp.reduce.async.bulk.add`

三个模式均生成对象。所测操作数为 `cp.reduce.async.bulk.global.shared::cta.bulk_group.add.u32 [b], [r1], 16;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `7d2fb92e87f2bdae` | `92d65c02253f2e8f` |
| `sm_103f` | 生成目标对象 `cd1d43ccdbba7e15` | `a900d517c543bc76` |
| `sm_103a` | 生成目标对象 `1af8a94139b16405` | `89ce9351ddc5580a` |

<a id="input-dcb766743ccf"></a>

## `cvt.f32.bf16`

三个模式均生成对象。所测操作数为 `cvt.f32.bf16 r0, h1;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `c9d844e86e7e181a` | `049daf237bd52586` |
| `sm_103f` | 生成目标对象 `a3494e7bbc5cd8e1` | `58738563eab74a62` |
| `sm_103a` | 生成目标对象 `c49e00c289887f93` | `ed0f550414de441f` |

<a id="input-b194154903d5"></a>

## `cvt.rn.bf16.f32`

三个模式均生成对象。所测操作数为 `cvt.rn.bf16.f32 h0, r1;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `5a3f43711debb799` | `ddcf26be42e2b287` |
| `sm_103f` | 生成目标对象 `be03d194a89581b8` | `13cbfe53865a7937` |
| `sm_103a` | 生成目标对象 `dd372f5717dde0ed` | `04fdcac7715770d8` |

<a id="input-0dede83a81a2"></a>

## `cvt.rn.satfinite.e2m1x2.f32`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `cvt.rn.satfinite.e2m1x2.f32 u, r1, r2; mov.b16 h0, {u,u};`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Feature 'cvt.e2m1x2.f32' not supported on .target 'sm_103' | `29476e3f87602720` |
| `sm_103f` | 生成目标对象 `12f91c7dc4ff1ecc` | `3c99b3cd58646694` |
| `sm_103a` | 生成目标对象 `567875a5fd21c983` | `24de94c503ba2ed3` |

<a id="input-2f89db7c844f"></a>

## `cvt.rn.satfinite.e4m3x2.f32`

三个模式均生成对象。所测操作数为 `cvt.rn.satfinite.e4m3x2.f32 h0, r1, r2;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `f063d9a99bcc64b0` | `47b2dc9847f435fb` |
| `sm_103f` | 生成目标对象 `0140df42d34e97cf` | `5c9907c2e406567d` |
| `sm_103a` | 生成目标对象 `cbd63731115af3e3` | `5b42c32bfa1e5ca1` |

<a id="input-b699e391593d"></a>

## `cvt.rp.satfinite.ue8m0x2.f32`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `cvt.rp.satfinite.ue8m0x2.f32 h0, r1, r2;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'cvt with .ue8m0x2' not supported on .target 'sm_103' | `8b8055079e2c5491` |
| `sm_103f` | 生成目标对象 `09315c312fa0e11c` | `f08b2255d0c30226` |
| `sm_103a` | 生成目标对象 `77dd85e1bdba1031` | `06938f549c51ee2e` |

<a id="input-6bb439c576cc"></a>

## `cvt.rs.bf16x2.f32`

只在 sm_103a 生成对象，sm_103, sm_103f 被拒。所测操作数为 `cvt.rs.bf16x2.f32 r0, r1,r2,r3;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Feature '.rs' not supported on .target 'sm_103' | `bd0ef920c8599c58` |
| `sm_103f` | 汇编拒绝。Feature '.rs' not supported on .target 'sm_103f' | `f8586bff0129da85` |
| `sm_103a` | 生成目标对象 `c46866640ac7641b` | `1a5f48c15ffddf46` |

<a id="input-53e47d2fae8b"></a>

## `discard.global.L2`

三个模式均生成对象。所测操作数为 `discard.global.L2 [b], 128;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `fd6851b63b83b62d` | `79524e7603da7321` |
| `sm_103f` | 生成目标对象 `6316db39f51c4318` | `b55a83dcbea88dbb` |
| `sm_103a` | 生成目标对象 `f591d25c1ba87b01` | `3440b00f726d217b` |

<a id="input-15495369ef89"></a>

## `fence.mbarrier_init.release.cluster`

三个模式均生成对象。所测操作数为 `fence.mbarrier_init.release.cluster;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `0a65f3c9267b91ce` | `15bcc578d6dface2` |
| `sm_103f` | 生成目标对象 `6be93978eda8a11f` | `017f058d02990532` |
| `sm_103a` | 生成目标对象 `9e3ff3c935440b16` | `baebcd286b875a7b` |

<a id="input-db5a6a4385ee"></a>

## `fence.sc.sys`

三个模式均生成对象。所测操作数为 `fence.sc.sys;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `0e7941bbf011f495` | `1e543eba8ee0a326` |
| `sm_103f` | 生成目标对象 `7fe1c470299d7d12` | `aa8ee65a3874ef0c` |
| `sm_103a` | 生成目标对象 `53875415ffdb59cc` | `f3d08fa7a1cf3697` |

<a id="input-0af2dacd7f11"></a>

## `ldmatrix.x2.trans`

三个模式均生成对象。所测操作数为 `ldmatrix.sync.aligned.m8n8.x2.trans.shared.b16 {r0,r5}, [r1];`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `34e3fc93116f484f` | `fa23020e2365efb2` |
| `sm_103f` | 生成目标对象 `d07af948028c887f` | `8641c1f7619e0f7c` |
| `sm_103a` | 生成目标对象 `f36a95e177f597f1` | `e37a09e5fd0171c4` |

<a id="input-62701c30709e"></a>

## `mbarrier.arrive.shared::cluster`

三个模式均生成对象。所测操作数为 `mbarrier.arrive.release.cluster.shared::cluster.b64 _, [r1];`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `e4d1b4e227056bb5` | `55edda0e0dda9584` |
| `sm_103f` | 生成目标对象 `1fe3572a044d3c51` | `ec20b24c5a66ec20` |
| `sm_103a` | 生成目标对象 `895a60947fbdcb92` | `407df6dc0e2674e7` |

<a id="input-2b58c23bb9f1"></a>

## `mma.sync.m16n8k16`

三个模式均生成对象。所测操作数为 `mma.sync.aligned.m16n8k16.row.col.f32.f16.f16.f32 {r5,r6,r7,r8},{r1,r2,r3,r4},{r1,r2},{r1,r2,r3,r4};`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `85226fece4e8d8e7` | `8a5dda183ac54a37` |
| `sm_103f` | 生成目标对象 `6ffd042c1ba724c5` | `26edaf4dfd99dd34` |
| `sm_103a` | 生成目标对象 `cb1c5176ed307be5` | `e44253f09ca38b43` |

<a id="input-390972bf28eb"></a>

## `mma.sync.m16n8k256.b1`

三个模式均生成对象。所测操作数为 `mma.sync.aligned.m16n8k256.row.col.s32.b1.b1.s32.xor.popc {r5,r6,r7,r8},{r1,r2,r3,r4},{r1,r2},{r1,r2,r3,r4};`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `42cd3fa7cc258e67` | `39e2faa23f985a05` |
| `sm_103f` | 生成目标对象 `844e54af226eb248` | `06168618386408e3` |
| `sm_103a` | 生成目标对象 `3ee2facc78138caa` | `1def57b1483a3910` |

<a id="input-e867f6c08732"></a>

## `mma.sync.m16n8k32.e4m3`

三个模式均生成对象。所测操作数为 `mma.sync.aligned.m16n8k32.row.col.f32.e4m3.e4m3.f32 {r5,r6,r7,r8},{r1,r2,r3,r4},{r1,r2},{r1,r2,r3,r4};`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `e5747cf8ffc8e300` | `349c5ea4ed9b6423` |
| `sm_103f` | 生成目标对象 `c1b1d0ddf40db152` | `4c308cea6179ee1e` |
| `sm_103a` | 生成目标对象 `ce12f046f8f5ce2e` | `a1d57fb5f18b086a` |

<a id="input-f9f4e4bd86b7"></a>

## `mma.sync.m16n8k32.s8`

三个模式均生成对象。所测操作数为 `mma.sync.aligned.m16n8k32.row.col.s32.s8.s8.s32 {r5,r6,r7,r8},{r1,r2,r3,r4},{r1,r2},{r1,r2,r3,r4};`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `bb8147f9f2927f23` | `2ae6c8198786df3e` |
| `sm_103f` | 生成目标对象 `c1b82b184bd89752` | `daefb4f96b1ec1ed` |
| `sm_103a` | 生成目标对象 `2a022e79f432413d` | `87cb72de6cc0f11c` |

<a id="input-04eec158cf55"></a>

## `movmatrix.m8n8.trans.b16`

三个模式均生成对象。所测操作数为 `movmatrix.sync.aligned.m8n8.trans.b16 r0, r1;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `6958e5c893e19d7e` | `49a7b472997d2659` |
| `sm_103f` | 生成目标对象 `a2daeee50b338853` | `5631e20316b8eb22` |
| `sm_103a` | 生成目标对象 `3861abb2b190b7b8` | `35734ebcda7774ed` |

<a id="input-885ae3aed4fd"></a>

## `redux.sync.add.f32`

三个目标均在此版被拒。所测操作数为 `redux.sync.add.f32 r0,r1,0xffffffff;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'redux.f32' not supported on .target 'sm_103' | `335103bfb855a3d6` |
| `sm_103f` | 汇编拒绝。Incorrect type '.f32' for operation '.add' in instruction 'redux' | `bcab01a0c157eecf` |
| `sm_103a` | 汇编拒绝。Incorrect type '.f32' for operation '.add' in instruction 'redux' | `f08f9af018a25d48` |

<a id="input-243e56eae290"></a>

## `redux.sync.max.abs.f32`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `redux.sync.max.abs.f32 r0,r1,0xffffffff;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'redux.f32' not supported on .target 'sm_103' | `e26d0e70f632e927` |
| `sm_103f` | 生成目标对象 `65b580deb678a2dd` | `9e1571d564292a4b` |
| `sm_103a` | 生成目标对象 `d8edf5228f125925` | `44c0f5eddfc6d5d9` |

<a id="input-3a96008ca625"></a>

## `redux.sync.max.f32`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `redux.sync.max.f32 r0,r1,0xffffffff;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'redux.f32' not supported on .target 'sm_103' | `1145ed4d5b48df55` |
| `sm_103f` | 生成目标对象 `7460405b345c516a` | `24515c238b138a43` |
| `sm_103a` | 生成目标对象 `f911fc6cbbb8e6e0` | `433b28916475c648` |

<a id="input-1996cb7f8900"></a>

## `redux.sync.add.u32`

三个模式均生成对象。所测操作数为 `redux.sync.add.u32 r0,r1,0xffffffff;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `c4f902e1ee2f0a1f` | `473507093f9dd19e` |
| `sm_103f` | 生成目标对象 `9d872a748ccd36e8` | `d309e327e905bd36` |
| `sm_103a` | 生成目标对象 `3d6bb9b3a6dc9545` | `8ac20e113404cc28` |

<a id="input-78f0b335bac2"></a>

## `stmatrix.x4`

三个模式均生成对象。所测操作数为 `stmatrix.sync.aligned.m8n8.x4.shared.b16 [r1],{r1,r2,r3,r4};`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `433c5c582e9a9fec` | `6a96ae35f784d362` |
| `sm_103f` | 生成目标对象 `a1177678029fa22e` | `0acfe764c41b3ab4` |
| `sm_103a` | 生成目标对象 `cb504757c7ef429f` | `911558e2eb415fd7` |

<a id="input-d7ff2d272016"></a>

## `tcgen05.commit.cta_group::2.multicast`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `tcgen05.commit.cta_group::2.mbarrier::arrive::one.shared::cluster.multicast::cluster.b64 [r1],h1;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.commit' not supported on .target 'sm_103' | `ae29c4602662c68b` |
| `sm_103f` | 生成目标对象 `fea654bad37ddacd` | `533b7d567f7677d2` |
| `sm_103a` | 生成目标对象 `bed7e690e96df014` | `bbc707f09ecf667a` |

<a id="input-60b9cd8e7194"></a>

## `tcgen05.cp`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `tcgen05.cp.cta_group::1.128x256b [r1],b;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Feature '.128x256b' not supported on .target 'sm_103' | `d7e6e6442d3caaf4` |
| `sm_103f` | 生成目标对象 `f27729085525c723` | `e29e603d41e024e7` |
| `sm_103a` | 生成目标对象 `d03bf49c0a039798` | `28c9f54155eca244` |

<a id="input-9f67bb387ef6"></a>

## `tcgen05.fence`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `tcgen05.fence::before_thread_sync;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.fence' not supported on .target 'sm_103' | `6c8efdf6941d00e6` |
| `sm_103f` | 生成目标对象 `b61308a9d9a98bd2` | `79ccbb6abb6aa0e2` |
| `sm_103a` | 生成目标对象 `089a1bf03bfc7d5d` | `a4c02393d85d4c7f` |

<a id="input-db9e8c1ae85f"></a>

## `tcgen05.fence::after_thread_sync`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `tcgen05.fence::after_thread_sync;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.fence' not supported on .target 'sm_103' | `725b0d8ba4c13574` |
| `sm_103f` | 生成目标对象 `085a23b7b671c683` | `61d291d0f956691a` |
| `sm_103a` | 生成目标对象 `b40dc5902316985b` | `b1512fc79946532e` |

<a id="input-baf9a898a798"></a>

## `tcgen05.mma.ashift`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `mov.b32 r9, 136314896; tcgen05.mma.cta_group::1.kind::f16.ashift [r1],[r2],b,r9,p;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.mma' not supported on .target 'sm_103' | `eb0a4fbc76154b18` |
| `sm_103f` | 生成目标对象 `09d01e46b83919e3` | `03693bed69a20d2d` |
| `sm_103a` | 生成目标对象 `ae9d6bcb2d0d118f` | `731db997ba3ac57d` |

<a id="input-4194cfbd71b7"></a>

## `tcgen05.mma.cta_group::2`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `mov.b32 r9, 270532624; tcgen05.mma.cta_group::2.kind::f16 [r1],[r2],b,r9,p;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.mma' not supported on .target 'sm_103' | `64b925cf9bee9afd` |
| `sm_103f` | 生成目标对象 `050bf13232528fd5` | `321e2d6fb6cd8411` |
| `sm_103a` | 生成目标对象 `96a3969a39e43cc1` | `71f6e8690b6fde5d` |

<a id="input-584c7c58bd39"></a>

## `mma-ts-control`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `mov.b32 r9, 136314896; tcgen05.mma.cta_group::1.kind::f16 [r1],[r2],b,r9,p;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.mma' not supported on .target 'sm_103' | `7baa9deb021d7142` |
| `sm_103f` | 生成目标对象 `82776c15a29fc8e9` | `1621f11f47b60a33` |
| `sm_103a` | 生成目标对象 `7f8c365111c90eef` | `26ca4cde4a666b66` |

<a id="input-3b4d5789a827"></a>

## `mma-ashift-2cta`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `mov.b32 r9, 270532624; tcgen05.mma.cta_group::2.kind::f16.ashift [r1],[r2],b,r9,p;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.mma' not supported on .target 'sm_103' | `df43fadab3f50b5d` |
| `sm_103f` | 生成目标对象 `f824d796f7ceaecc` | `1c1d381a1fbdbe6f` |
| `sm_103a` | 生成目标对象 `3db01701395f52b5` | `cda81bb7ee0a3579` |

<a id="input-cbd35d9e53f2"></a>

## `mma-ashift-fill`

三个目标均在此版被拒。所测操作数为 `mov.b32 r9, 136314896; tcgen05.mma.cta_group::1.kind::f16.ashift.collector::a::fill [r1],[r2],b,r9,p;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.mma' not supported on .target 'sm_103' | `7014bcb34e54309f` |
| `sm_103f` | 汇编拒绝。Modifier '.collector::a::fill' cannot be combined with modifier '.ashift' | `b3fda226e9d860cc` |
| `sm_103a` | 汇编拒绝。Modifier '.collector::a::fill' cannot be combined with modifier '.ashift' | `eabd681d2ee3b3c0` |

<a id="input-3839bc7c187d"></a>

## `mma-ashift-lastuse`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `mov.b32 r9, 136314896; tcgen05.mma.cta_group::1.kind::f16.ashift.collector::a::lastuse [r1],[r2],b,r9,p;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.mma' not supported on .target 'sm_103' | `c2615263b5a92d25` |
| `sm_103f` | 生成目标对象 `61f37d411e961074` | `9f86da78f18e566a` |
| `sm_103a` | 生成目标对象 `6eb44e4f4e83de33` | `33720851b8052a5e` |

<a id="input-3de3afe7dd76"></a>

## `mma-ashift-discard`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `mov.b32 r9, 136314896; tcgen05.mma.cta_group::1.kind::f16.ashift.collector::a::discard [r1],[r2],b,r9,p;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.mma' not supported on .target 'sm_103' | `7f4faba782c5ce62` |
| `sm_103f` | 生成目标对象 `09d01e46b83919e3` | `a045dfb124048ffd` |
| `sm_103a` | 生成目标对象 `ae9d6bcb2d0d118f` | `60c558e17c284594` |

<a id="input-f82c5f01620f"></a>

## `mma-ashift-use-invalid`

三个目标均在此版被拒。所测操作数为 `mov.b32 r9, 136314896; tcgen05.mma.cta_group::1.kind::f16.ashift.collector::a::use [r1],[r2],b,r9,p;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.mma' not supported on .target 'sm_103' | `1dc215bfe43ecfe6` |
| `sm_103f` | 汇编拒绝。Modifier '.collector::a::use' cannot be combined with modifier '.ashift' | `904bcff06f644e35` |
| `sm_103a` | 汇编拒绝。Modifier '.collector::a::use' cannot be combined with modifier '.ashift' | `34284ce2cbe7f15a` |

<a id="input-8b1e345c4bcd"></a>

## `mma-i8`

三个目标均在此版被拒。所测操作数为 `mov.b32 r9, 136314912; tcgen05.mma.cta_group::1.kind::i8 [r1],[r2],b,r9,p;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.mma' not supported on .target 'sm_103' | `f153ba539f7bb2a3` |
| `sm_103f` | 汇编拒绝。Feature '.kind::i8' not supported on .target 'sm_103f' | `6a15a71def475abd` |
| `sm_103a` | 汇编拒绝。Feature '.kind::i8' not supported on .target 'sm_103a' | `ca10bd73545a70a2` |

<a id="input-d8f32153b38e"></a>

## `mma-ss-ashift-invalid`

三个目标均在此版被拒。所测操作数为 `mov.b32 r9, 136314896; tcgen05.mma.cta_group::1.kind::f16.ashift [r1],c,b,r9,p;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.mma' not supported on .target 'sm_103' | `0c02f3863faff2b2` |
| `sm_103f` | 汇编拒绝。Illegal modifier '.ashift' for instruction 'tcgen05.mma' | `218c9b410342e512` |
| `sm_103a` | 汇编拒绝。Illegal modifier '.ashift' for instruction 'tcgen05.mma' | `2f845db22fb0e6dd` |

<a id="input-04e815b83388"></a>

## `mma-ws-ashift-invalid`

三个目标均在此版被拒。所测操作数为 `mov.b32 r9, 136314896; tcgen05.mma.ws.cta_group::1.kind::f16.ashift [r1],[r2],b,r9,p;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.mma.ws' not supported on .target 'sm_103' | `c089768672d63817` |
| `sm_103f` | 汇编拒绝。Illegal modifier '.ashift' for instruction 'tcgen05.mma.ws' | `7e01a9e174b0f91e` |
| `sm_103a` | 汇编拒绝。Illegal modifier '.ashift' for instruction 'tcgen05.mma.ws' | `d83e1d780c224f56` |

<a id="input-542bf7f18e2f"></a>

## `tma-load-linear-1k`

三个模式均生成对象。所测操作数为 `cp.async.bulk.shared::cluster.global.mbarrier::complete_tx::bytes [r1],[b],1024,[r2];`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `786e7f4f360e8cc6` | `bbfdea39286adb49` |
| `sm_103f` | 生成目标对象 `9d4b4e3a48f56882` | `86de9a26ffd52ff9` |
| `sm_103a` | 生成目标对象 `6a57f444add7ba53` | `01dab8f2be61526a` |

<a id="input-4325f85d3887"></a>

## `tma-load-2d`

三个模式均生成对象。所测操作数为 `cp.async.bulk.tensor.2d.shared::cluster.global.mbarrier::complete_tx::bytes [r1],[b,{r2,r3}],[r4];`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `343c7b94e3add067` | `e7c005357a009748` |
| `sm_103f` | 生成目标对象 `7c626b99b065d304` | `1f8598355298e48c` |
| `sm_103a` | 生成目标对象 `0d063e0db9d756b3` | `020cd7af37444855` |

<a id="input-c593de623541"></a>

## `tma-multicast`

三个模式均生成对象。所测操作数为 `cp.async.bulk.shared::cluster.global.mbarrier::complete_tx::bytes.multicast::cluster [r1],[b],4096,[r2],h1;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `20c9cd02d64a8ad8` | `809fb9c94f35b051` |
| `sm_103f` | 生成目标对象 `bf76d4f846a9745c` | `c811e14b95ade1e0` |
| `sm_103a` | 生成目标对象 `1d9743816a558d1c` | `dead27145c53d90f` |

<a id="input-15845f5a7adf"></a>

## `tma-store-bulk-group`

三个模式均生成对象。所测操作数为 `cp.async.bulk.global.shared::cta.bulk_group [b],[r1],1024; cp.async.bulk.commit_group; cp.async.bulk.wait_group.read 0;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `32ffbf4354430f3c` | `14738b2d2c442a9c` |
| `sm_103f` | 生成目标对象 `8f8c4d8552a65a05` | `93a53cba355b84ed` |
| `sm_103a` | 生成目标对象 `75a3c1f05e2dc0ff` | `b9f111212a21510d` |

<a id="input-c3d27a1b3ffd"></a>

## `weak-cluster-store`

三个模式均生成对象。所测操作数为 `st.async.weak.shared::cluster.mbarrier::complete_tx::bytes.u32 [r1], r3,[r2];`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `8cb590392881cbe7` | `e83ee8524219c092` |
| `sm_103f` | 生成目标对象 `d3366a67946c212c` | `21758d4859b8168f` |
| `sm_103a` | 生成目标对象 `a2a9ecd3e4a86384` | `031921e9846cc1d7` |

<a id="input-ed8e47b9ec61"></a>

## `tcgen05.shift.cta_group::1.down`

只在 sm_103a 生成对象，sm_103, sm_103f 被拒。所测操作数为 `tcgen05.shift.cta_group::1.down [r2];`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.shift' not supported on .target 'sm_103' | `36dce9001c73e6eb` |
| `sm_103f` | 汇编拒绝。Instruction 'tcgen05.shift' not supported on .target 'sm_103f' | `a9fa003f7bddb255` |
| `sm_103a` | 生成目标对象 `05d6a0a8b0b84f36` | `7d4244bfc7cf8baa` |

<a id="input-cb14f25eda6b"></a>

## `mma-plus-separate-shift`

只在 sm_103a 生成对象，sm_103, sm_103f 被拒。所测操作数为 `mov.b32 r9, 0x08200010; tcgen05.mma.cta_group::1.kind::f16 [r1],[r2],b,r9,p; tcgen05.shift.cta_group::1.down [r2];`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.mma' not supported on .target 'sm_103' | `3aca8ce2642ff9ca` |
| `sm_103f` | 汇编拒绝。Instruction 'tcgen05.shift' not supported on .target 'sm_103f' | `d384bd79b87adb0f` |
| `sm_103a` | 生成目标对象 `fdd778d107ca601e` | `e449bb51968f3a94` |

<a id="input-e63de5826d47"></a>

## `mma-f8f6f4-D-f16`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `mov.b32 r9, 136314880; tcgen05.mma.cta_group::1.kind::f8f6f4 [r1],c,b,r9,p;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.mma' not supported on .target 'sm_103' | `b4b2fed4eb13b6a9` |
| `sm_103f` | 生成目标对象 `e71a5314ff487460` | `c21cad8024b6d292` |
| `sm_103a` | 生成目标对象 `c4ec39b6784e2fe3` | `778f8c563f369bbb` |

<a id="input-b03af9660cd2"></a>

## `mma-f8f6f4-D-f32`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `mov.b32 r9, 136314896; tcgen05.mma.cta_group::1.kind::f8f6f4 [r1],c,b,r9,p;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.mma' not supported on .target 'sm_103' | `9a169c44ab57e9a8` |
| `sm_103f` | 生成目标对象 `9f2b78a489a2331b` | `cd0eb7bed15a9056` |
| `sm_103a` | 生成目标对象 `687bf4fefce03e04` | `5e944fcb144bb2f9` |

<a id="input-6a657c5d0f61"></a>

## `add.f32x2`

三个模式均生成对象。所测操作数为 `add.rn.f32x2 t,b,c;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `a4245efe3b538bf2` | `86c08d49b3750157` |
| `sm_103f` | 生成目标对象 `59fa47afe2359fe3` | `717f6a35962bf06a` |
| `sm_103a` | 生成目标对象 `2989a54eee4ad099` | `0de698723f3a1529` |

<a id="input-d0696c838a39"></a>

## `sub.f32x2`

三个模式均生成对象。所测操作数为 `sub.rn.f32x2 t,b,c;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `0e29a486814f8d6d` | `bc2586c178198b4b` |
| `sm_103f` | 生成目标对象 `67b14a8301fb1578` | `99a666aab2118711` |
| `sm_103a` | 生成目标对象 `e402861b9edd9786` | `f325e1695ecf7588` |

<a id="input-5f0c7c25e99e"></a>

## `mul.f32x2`

三个模式均生成对象。所测操作数为 `mul.rn.f32x2 t,b,c;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `993bd5235ef809e8` | `5e57f01161fbf107` |
| `sm_103f` | 生成目标对象 `66a97c85ee867b4f` | `40cd642e5019004a` |
| `sm_103a` | 生成目标对象 `630d109ffada21a0` | `aac50fea787342fb` |

<a id="input-4269855b6e5d"></a>

## `fma.f32x2`

三个模式均生成对象。所测操作数为 `fma.rn.f32x2 t,b,c,d;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `46336b2b2e04cfa6` | `395617869ad807b5` |
| `sm_103f` | 生成目标对象 `a61f8981affa271c` | `08265205de0abc6e` |
| `sm_103a` | 生成目标对象 `2ab29030755ba5e0` | `2bf7f9cb7b844e59` |

<a id="input-42b7e24b3539"></a>

## `max.f32x2`

三个目标均在此版被拒。所测操作数为 `max.f32x2 t,b,c;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Unexpected instruction types specified for 'max' | `8535cd81bd0aae2e` |
| `sm_103f` | 汇编拒绝。Unexpected instruction types specified for 'max' | `3a35ef725d0eead7` |
| `sm_103a` | 汇编拒绝。Unexpected instruction types specified for 'max' | `ce36a8458b7573f8` |

<a id="input-418bd3063eb6"></a>

## `alloc-protocol-1`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `tcgen05.alloc.cta_group::1.sync.aligned.shared::cta.b32 [r1], 32; tcgen05.relinquish_alloc_permit.cta_group::1.sync.aligned; ld.shared.b32 r0,[r1]; tcgen05.dealloc.cta_group::1.sync.aligned.b32 r0,32;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.alloc' not supported on .target 'sm_103' | `bd1d4e4436fa4d33` |
| `sm_103f` | 生成目标对象 `f134d9fddcb8528f` | `e0de5d0a86761a08` |
| `sm_103a` | 生成目标对象 `5665993778a46e36` | `b87c2ef3b2d73fc5` |

<a id="input-96dd676533b9"></a>

## `alloc-protocol-2`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `tcgen05.alloc.cta_group::2.sync.aligned.shared::cta.b32 [r1], 32; tcgen05.relinquish_alloc_permit.cta_group::2.sync.aligned; ld.shared.b32 r0,[r1]; tcgen05.dealloc.cta_group::2.sync.aligned.b32 r0,32;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.alloc' not supported on .target 'sm_103' | `578154a481dc9f90` |
| `sm_103f` | 生成目标对象 `2dafd215aacb14da` | `3b5d041600539c46` |
| `sm_103a` | 生成目标对象 `8a1aab820738bdcc` | `f82c992a9a86e4df` |

<a id="input-96f9590f4429"></a>

## `tcgen05.wait`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `tcgen05.wait::ld.sync.aligned;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.wait' not supported on .target 'sm_103' | `039790618c4adb24` |
| `sm_103f` | 生成目标对象 `838db8c829efa0c2` | `2868effde3a9a539` |
| `sm_103a` | 生成目标对象 `5904e32e98078881` | `21cd191c9fe927cc` |

<a id="input-64194b2bf9c6"></a>

## `tmem-load-plain`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `tcgen05.ld.sync.aligned.32x32b.x1.b32 {r0}, [r1]; tcgen05.wait::ld.sync.aligned;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Feature '.32x32b' not supported on .target 'sm_103' | `a44c0f0674a65889` |
| `sm_103f` | 生成目标对象 `1fa76b7f7ae52a0a` | `2e60b0f9205d525e` |
| `sm_103a` | 生成目标对象 `28f240a255175f09` | `53b05a9c02127059` |

<a id="input-c7d6665515b3"></a>

## `tmem-load-pack`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `tcgen05.ld.sync.aligned.32x32b.x1.pack::16b.b32 {r0}, [r1]; tcgen05.wait::ld.sync.aligned;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Feature '.32x32b' not supported on .target 'sm_103' | `7ec70a78592bda98` |
| `sm_103f` | 生成目标对象 `f64917cbffd16434` | `08729c70a62e2812` |
| `sm_103a` | 生成目标对象 `e6271c4b700ec267` | `7423add1e84b41ef` |

[返回13.1.1 (V13.1.115) 专题](b300-blockscaled-mma.md#build-target) · [GPU Wiki 目录](../../README.md)
