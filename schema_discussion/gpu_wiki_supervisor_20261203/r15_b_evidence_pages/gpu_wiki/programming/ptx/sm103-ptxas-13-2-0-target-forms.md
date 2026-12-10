# 13.2.0 · SM103 三种 target 的实际汇编结果

核对相同 probe 的具体寄存器和修饰。每项的三行按各自目标编译。对象散列绑定这一份输入和架构，静态成功后还需另验 kernel 的 launch 与数值。散列前缀用于匹配本次产物，命令和原件比较方法见例 89。

<a id="input-885ae3aed4fd"></a>

## `redux.sync.add.f32`

三个目标均在此版被拒。所测操作数为 `redux.sync.add.f32 r0,r1,0xffffffff;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'redux.f32' not supported on .target 'sm_103' | `58f08b0506ba1467` |
| `sm_103f` | 汇编拒绝。Incorrect type '.f32' for operation '.add' in instruction 'redux' | `0fbc12d5e3ad46b4` |
| `sm_103a` | 汇编拒绝。Incorrect type '.f32' for operation '.add' in instruction 'redux' | `747bc4d21254cd8f` |

<a id="input-243e56eae290"></a>

## `redux.sync.max.abs.f32`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `redux.sync.max.abs.f32 r0,r1,0xffffffff;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'redux.f32' not supported on .target 'sm_103' | `323958b623bafcfe` |
| `sm_103f` | 生成目标对象 `230a7709b9b52be9` | `52e1b600c45d4b06` |
| `sm_103a` | 生成目标对象 `7e817bb36834a73d` | `5d7e528e1e10e42f` |

<a id="input-3a96008ca625"></a>

## `redux.sync.max.f32`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `redux.sync.max.f32 r0,r1,0xffffffff;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'redux.f32' not supported on .target 'sm_103' | `7f1f32980a77fa41` |
| `sm_103f` | 生成目标对象 `1f435de59e0f8245` | `89eb37e787267745` |
| `sm_103a` | 生成目标对象 `ed937110b3305240` | `876f2e99c7d99ce1` |

<a id="input-1996cb7f8900"></a>

## `redux.sync.add.u32`

三个模式均生成对象。所测操作数为 `redux.sync.add.u32 r0,r1,0xffffffff;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `980d7de9d14ba9f7` | `28e1f14364554187` |
| `sm_103f` | 生成目标对象 `a8ada0ebd8ac0904` | `268034f93e93a436` |
| `sm_103a` | 生成目标对象 `72dfb3f63f06474c` | `9601018be6e8d41a` |

<a id="input-baf9a898a798"></a>

## `tcgen05.mma.ashift`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `mov.b32 r9, 136314896; tcgen05.mma.cta_group::1.kind::f16.ashift [r1],[r2],b,r9,p;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.mma' not supported on .target 'sm_103' | `15d7c0ba88cb26f6` |
| `sm_103f` | 生成目标对象 `b3d9b120974843a7` | `dfcf8cb9721d9916` |
| `sm_103a` | 生成目标对象 `03fc3c1fb2bfbd45` | `b06b55252c5dbda2` |

<a id="input-4194cfbd71b7"></a>

## `tcgen05.mma.cta_group::2`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `mov.b32 r9, 270532624; tcgen05.mma.cta_group::2.kind::f16 [r1],[r2],b,r9,p;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.mma' not supported on .target 'sm_103' | `b4b8f263f17b1034` |
| `sm_103f` | 生成目标对象 `02b665f3c551764c` | `37f2b1fc0aae980f` |
| `sm_103a` | 生成目标对象 `2c3fb67de6ceec8f` | `817db1e815bf3b4a` |

<a id="input-584c7c58bd39"></a>

## `mma-ts-control`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `mov.b32 r9, 136314896; tcgen05.mma.cta_group::1.kind::f16 [r1],[r2],b,r9,p;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.mma' not supported on .target 'sm_103' | `b9c9e2c5664a745b` |
| `sm_103f` | 生成目标对象 `015d52fea672461e` | `827f6dd8090e5d05` |
| `sm_103a` | 生成目标对象 `e56e5f2e8fbd6b96` | `ddade267aa9fb54a` |

<a id="input-3b4d5789a827"></a>

## `mma-ashift-2cta`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `mov.b32 r9, 270532624; tcgen05.mma.cta_group::2.kind::f16.ashift [r1],[r2],b,r9,p;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.mma' not supported on .target 'sm_103' | `118ed5014abb1600` |
| `sm_103f` | 生成目标对象 `42e822c956979d39` | `fd00be03958ca71c` |
| `sm_103a` | 生成目标对象 `86183d5f425d535b` | `bc2db2c7ec88b74e` |

<a id="input-cbd35d9e53f2"></a>

## `mma-ashift-fill`

三个目标均在此版被拒。所测操作数为 `mov.b32 r9, 136314896; tcgen05.mma.cta_group::1.kind::f16.ashift.collector::a::fill [r1],[r2],b,r9,p;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.mma' not supported on .target 'sm_103' | `8d470d73711de381` |
| `sm_103f` | 汇编拒绝。Modifier '.collector::a::fill' cannot be combined with modifier '.ashift' | `1639ce58d3bd0149` |
| `sm_103a` | 汇编拒绝。Modifier '.collector::a::fill' cannot be combined with modifier '.ashift' | `84f836b09cb9b82e` |

<a id="input-3839bc7c187d"></a>

## `mma-ashift-lastuse`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `mov.b32 r9, 136314896; tcgen05.mma.cta_group::1.kind::f16.ashift.collector::a::lastuse [r1],[r2],b,r9,p;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.mma' not supported on .target 'sm_103' | `9080ad16ac03bae4` |
| `sm_103f` | 生成目标对象 `1c0d8c7b5efbf1c8` | `d4d2bd156136fd82` |
| `sm_103a` | 生成目标对象 `442891ba39696c25` | `714edabf051d59a1` |

<a id="input-3de3afe7dd76"></a>

## `mma-ashift-discard`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `mov.b32 r9, 136314896; tcgen05.mma.cta_group::1.kind::f16.ashift.collector::a::discard [r1],[r2],b,r9,p;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.mma' not supported on .target 'sm_103' | `28e894135b5cc043` |
| `sm_103f` | 生成目标对象 `b3d9b120974843a7` | `e075dc7dd6339278` |
| `sm_103a` | 生成目标对象 `03fc3c1fb2bfbd45` | `8f8fa4a07cb1c9e0` |

<a id="input-f82c5f01620f"></a>

## `mma-ashift-use-invalid`

三个目标均在此版被拒。所测操作数为 `mov.b32 r9, 136314896; tcgen05.mma.cta_group::1.kind::f16.ashift.collector::a::use [r1],[r2],b,r9,p;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.mma' not supported on .target 'sm_103' | `d8b9c673c3329616` |
| `sm_103f` | 汇编拒绝。Modifier '.collector::a::use' cannot be combined with modifier '.ashift' | `b56f8e8e15e30708` |
| `sm_103a` | 汇编拒绝。Modifier '.collector::a::use' cannot be combined with modifier '.ashift' | `13d35b74038f1e56` |

<a id="input-8b1e345c4bcd"></a>

## `mma-i8`

三个目标均在此版被拒。所测操作数为 `mov.b32 r9, 136314912; tcgen05.mma.cta_group::1.kind::i8 [r1],[r2],b,r9,p;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.mma' not supported on .target 'sm_103' | `e33ef52f7acb111c` |
| `sm_103f` | 汇编拒绝。Feature '.kind::i8' not supported on .target 'sm_103f' | `4c9bcb4129f12a19` |
| `sm_103a` | 汇编拒绝。Feature '.kind::i8' not supported on .target 'sm_103a' | `6ae4c46be8f2107a` |

<a id="input-d8f32153b38e"></a>

## `mma-ss-ashift-invalid`

三个目标均在此版被拒。所测操作数为 `mov.b32 r9, 136314896; tcgen05.mma.cta_group::1.kind::f16.ashift [r1],c,b,r9,p;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.mma' not supported on .target 'sm_103' | `168f1672fc5170f9` |
| `sm_103f` | 汇编拒绝。Illegal modifier '.ashift' for instruction 'tcgen05.mma' | `9619820f823c340b` |
| `sm_103a` | 汇编拒绝。Illegal modifier '.ashift' for instruction 'tcgen05.mma' | `8f9d3e4bdd2c76e5` |

<a id="input-04e815b83388"></a>

## `mma-ws-ashift-invalid`

三个目标均在此版被拒。所测操作数为 `mov.b32 r9, 136314896; tcgen05.mma.ws.cta_group::1.kind::f16.ashift [r1],[r2],b,r9,p;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.mma.ws' not supported on .target 'sm_103' | `55c9917f875a0240` |
| `sm_103f` | 汇编拒绝。Illegal modifier '.ashift' for instruction 'tcgen05.mma.ws' | `df329fe7f924dcb2` |
| `sm_103a` | 汇编拒绝。Illegal modifier '.ashift' for instruction 'tcgen05.mma.ws' | `a05b206cc0af3540` |

<a id="input-542bf7f18e2f"></a>

## `tma-load-linear-1k`

三个模式均生成对象。所测操作数为 `cp.async.bulk.shared::cluster.global.mbarrier::complete_tx::bytes [r1],[b],1024,[r2];`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `73b9850652c67f69` | `0066b5b36521e35f` |
| `sm_103f` | 生成目标对象 `4ef5c09556d57773` | `d3fb26ab781ad64c` |
| `sm_103a` | 生成目标对象 `e063b7d3c295568d` | `22bf3971fe8054fb` |

<a id="input-4325f85d3887"></a>

## `tma-load-2d`

三个模式均生成对象。所测操作数为 `cp.async.bulk.tensor.2d.shared::cluster.global.mbarrier::complete_tx::bytes [r1],[b,{r2,r3}],[r4];`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `eb8a354b2cde9e8e` | `8b6dc0e3105ad88f` |
| `sm_103f` | 生成目标对象 `07f375f3026d1d91` | `d596ca510fe4ddac` |
| `sm_103a` | 生成目标对象 `1381c72adb54d9a9` | `d0f84a20809ab45c` |

<a id="input-c593de623541"></a>

## `tma-multicast`

三个模式均生成对象。所测操作数为 `cp.async.bulk.shared::cluster.global.mbarrier::complete_tx::bytes.multicast::cluster [r1],[b],4096,[r2],h1;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `1122b3fde2fb0c13` | `ac9a58e4c7e4cfcb` |
| `sm_103f` | 生成目标对象 `3106b6b4647acbff` | `0523de9eb2ef35d0` |
| `sm_103a` | 生成目标对象 `efeb861a5a8bada9` | `c933424aec46041e` |

<a id="input-15845f5a7adf"></a>

## `tma-store-bulk-group`

三个模式均生成对象。所测操作数为 `cp.async.bulk.global.shared::cta.bulk_group [b],[r1],1024; cp.async.bulk.commit_group; cp.async.bulk.wait_group.read 0;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `923d429ed4a131b5` | `c4f4f37ece6c21a7` |
| `sm_103f` | 生成目标对象 `6f2e86644e4e29ea` | `8f989151846dca5e` |
| `sm_103a` | 生成目标对象 `f3ca7ade0d3c5752` | `0be24d6d8fb0ba4f` |

<a id="input-ed8e47b9ec61"></a>

## `tcgen05.shift.cta_group::1.down`

只在 sm_103a 生成对象，sm_103, sm_103f 被拒。所测操作数为 `tcgen05.shift.cta_group::1.down [r2];`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.shift' not supported on .target 'sm_103' | `73cd47c6c4dbafe9` |
| `sm_103f` | 汇编拒绝。Instruction 'tcgen05.shift' not supported on .target 'sm_103f' | `333fa4cba5de89db` |
| `sm_103a` | 生成目标对象 `6c4dbb504a272641` | `a16885e11bb278c7` |

<a id="input-cb14f25eda6b"></a>

## `mma-plus-separate-shift`

只在 sm_103a 生成对象，sm_103, sm_103f 被拒。所测操作数为 `mov.b32 r9, 0x08200010; tcgen05.mma.cta_group::1.kind::f16 [r1],[r2],b,r9,p; tcgen05.shift.cta_group::1.down [r2];`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.mma' not supported on .target 'sm_103' | `16196368ca4e6fda` |
| `sm_103f` | 汇编拒绝。Instruction 'tcgen05.shift' not supported on .target 'sm_103f' | `95c8d19ebc23fc5e` |
| `sm_103a` | 生成目标对象 `586fd916596d05d2` | `c655a28b826f1dfc` |

<a id="input-e63de5826d47"></a>

## `mma-f8f6f4-D-f16`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `mov.b32 r9, 136314880; tcgen05.mma.cta_group::1.kind::f8f6f4 [r1],c,b,r9,p;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.mma' not supported on .target 'sm_103' | `c585606fb0a2c9a1` |
| `sm_103f` | 生成目标对象 `ddaf75162faa0b61` | `3cd080ad9f5f0ad1` |
| `sm_103a` | 生成目标对象 `ed0c76bae0c37e12` | `47a1ad6233bb8186` |

<a id="input-b03af9660cd2"></a>

## `mma-f8f6f4-D-f32`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `mov.b32 r9, 136314896; tcgen05.mma.cta_group::1.kind::f8f6f4 [r1],c,b,r9,p;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.mma' not supported on .target 'sm_103' | `5ec02618e11b0599` |
| `sm_103f` | 生成目标对象 `c043cfee4f854b1d` | `9476c3f5da5bd041` |
| `sm_103a` | 生成目标对象 `40623c4fda8a3d60` | `a037ef552e2abaff` |

<a id="input-6a657c5d0f61"></a>

## `add.f32x2`

三个模式均生成对象。所测操作数为 `add.rn.f32x2 t,b,c;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `d56c8ee36514adbc` | `3115a48383d4abe3` |
| `sm_103f` | 生成目标对象 `ec25efc7bab0f63c` | `8d6d5d7303920642` |
| `sm_103a` | 生成目标对象 `ca66ccb0c6490008` | `6924c849f4f9bb4c` |

<a id="input-d0696c838a39"></a>

## `sub.f32x2`

三个模式均生成对象。所测操作数为 `sub.rn.f32x2 t,b,c;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `7dda44569156d861` | `b5c7b2e6f6aa3ea4` |
| `sm_103f` | 生成目标对象 `ba0428473cda3847` | `a3db983bde0b3db6` |
| `sm_103a` | 生成目标对象 `04c4cfd74306192e` | `64a35ce672078eac` |

<a id="input-5f0c7c25e99e"></a>

## `mul.f32x2`

三个模式均生成对象。所测操作数为 `mul.rn.f32x2 t,b,c;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `a28c03b06a0f9002` | `cbe1a47f710bdf96` |
| `sm_103f` | 生成目标对象 `e77799e01382e69d` | `e36e6ca1577e6d83` |
| `sm_103a` | 生成目标对象 `dbd6ec087e370936` | `155db0ffaa823466` |

<a id="input-4269855b6e5d"></a>

## `fma.f32x2`

三个模式均生成对象。所测操作数为 `fma.rn.f32x2 t,b,c,d;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 生成目标对象 `609983eb330699b9` | `11df8aae6eebe315` |
| `sm_103f` | 生成目标对象 `606862f161fd70a7` | `eaacfd781eb83b65` |
| `sm_103a` | 生成目标对象 `b9e54e80a303ab3c` | `ba62f0d1efd2aa3c` |

<a id="input-42b7e24b3539"></a>

## `max.f32x2`

三个目标均在此版被拒。所测操作数为 `max.f32x2 t,b,c;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Unexpected instruction types specified for 'max' | `eef151c03d3cd4fb` |
| `sm_103f` | 汇编拒绝。Unexpected instruction types specified for 'max' | `d0f82508060189dd` |
| `sm_103a` | 汇编拒绝。Unexpected instruction types specified for 'max' | `5af152f169816943` |

<a id="input-418bd3063eb6"></a>

## `alloc-protocol-1`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `tcgen05.alloc.cta_group::1.sync.aligned.shared::cta.b32 [r1], 32; tcgen05.relinquish_alloc_permit.cta_group::1.sync.aligned; ld.shared.b32 r0,[r1]; tcgen05.dealloc.cta_group::1.sync.aligned.b32 r0,32;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.alloc' not supported on .target 'sm_103' | `a3763a6c701db24e` |
| `sm_103f` | 生成目标对象 `862ac4a9fdb395f8` | `91ed31c1332e80e8` |
| `sm_103a` | 生成目标对象 `a551871028cf833a` | `38287167cd1a0fd9` |

<a id="input-96dd676533b9"></a>

## `alloc-protocol-2`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `tcgen05.alloc.cta_group::2.sync.aligned.shared::cta.b32 [r1], 32; tcgen05.relinquish_alloc_permit.cta_group::2.sync.aligned; ld.shared.b32 r0,[r1]; tcgen05.dealloc.cta_group::2.sync.aligned.b32 r0,32;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Instruction 'tcgen05.alloc' not supported on .target 'sm_103' | `63239f8c7cf0b459` |
| `sm_103f` | 生成目标对象 `f3e3fd44ef24011f` | `c3a7555b21d3700d` |
| `sm_103a` | 生成目标对象 `1dd3642e546ea7fa` | `310f76b8ce51644d` |

<a id="input-64194b2bf9c6"></a>

## `tmem-load-plain`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `tcgen05.ld.sync.aligned.32x32b.x1.b32 {r0}, [r1]; tcgen05.wait::ld.sync.aligned;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Feature '.32x32b' not supported on .target 'sm_103' | `9aa4e0dd86efe066` |
| `sm_103f` | 生成目标对象 `ad7e2cf591db6f65` | `6d43cac6a37785b8` |
| `sm_103a` | 生成目标对象 `2385d2cce5466c05` | `e1af2885e3aeb36a` |

<a id="input-c7d6665515b3"></a>

## `tmem-load-pack`

只在 sm_103f, sm_103a 生成对象，sm_103 被拒。所测操作数为 `tcgen05.ld.sync.aligned.32x32b.x1.pack::16b.b32 {r0}, [r1]; tcgen05.wait::ld.sync.aligned;`。

| 目标 | 构建结果 | 输入 PTX SHA-256 前缀 |
|---|---|---|
| `sm_103` | 汇编拒绝。Feature '.32x32b' not supported on .target 'sm_103' | `856068bb5679d840` |
| `sm_103f` | 生成目标对象 `157ea33f9e717951` | `6ec64968d20120c5` |
| `sm_103a` | 生成目标对象 `8df7f974e095520b` | `61c2c934bcac2974` |

[返回13.2.0 专题](b300-blockscaled-mma.md#build-target) · [GPU Wiki 目录](../../README.md)
