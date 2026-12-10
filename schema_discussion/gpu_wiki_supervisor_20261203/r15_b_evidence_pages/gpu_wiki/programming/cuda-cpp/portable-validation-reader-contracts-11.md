# PORTABLE · 调用与编译的必要条件（11）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-a587f4e47a21c6"></a> `fp_conv_rank_order_v<__nv_fp8_e8m0, double> == fp_conv_rank_order::__less`。该模板的必要谓词：`fp_conv_rank_order_v<__nv_fp8_e8m0, double>` 必须等于 `fp_conv_rank_order::__less`。 [conversion_rank_order.pass.cpp 第 254 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/conversion_rank_order.pass.cpp#L254)

<a id="read-d6a23049c95e5a"></a> `fp_conv_rank_order_v<__nv_fp8_e8m0, float> == fp_conv_rank_order::__unordered`。该模板的必要谓词：`fp_conv_rank_order_v<__nv_fp8_e8m0, float>` 必须等于 `fp_conv_rank_order::__unordered`。 [conversion_rank_order.pass.cpp 第 253 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/conversion_rank_order.pass.cpp#L253)

<a id="read-1b0814b91038c4"></a> `fp_conv_rank_order_v<__nv_fp8_e8m0, long double> == fp_conv_rank_order::__less`。该模板的必要谓词：`fp_conv_rank_order_v<__nv_fp8_e8m0, long double>` 必须等于 `fp_conv_rank_order::__less`。 [conversion_rank_order.pass.cpp 第 256 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/conversion_rank_order.pass.cpp#L256)

<a id="read-ee9834551b8f38"></a> `fp_conv_rank_order_v<double, __half> == fp_conv_rank_order::__greater`。该模板的必要谓词：`fp_conv_rank_order_v<double, __half>` 必须等于 `fp_conv_rank_order::__greater`。 [conversion_rank_order.pass.cpp 第 68 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/conversion_rank_order.pass.cpp#L68)

<a id="read-0dc0505008938d"></a> `fp_conv_rank_order_v<double, __nv_bfloat16> == fp_conv_rank_order::__greater`。该模板的必要谓词：`fp_conv_rank_order_v<double, __nv_bfloat16>` 必须等于 `fp_conv_rank_order::__greater`。 [conversion_rank_order.pass.cpp 第 71 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/conversion_rank_order.pass.cpp#L71)

<a id="read-0d110d1bf76a9c"></a> `fp_conv_rank_order_v<double, __nv_fp4_e2m1> == fp_conv_rank_order::__greater`。该模板的必要谓词：`fp_conv_rank_order_v<double, __nv_fp4_e2m1>` 必须等于 `fp_conv_rank_order::__greater`。 [conversion_rank_order.pass.cpp 第 89 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/conversion_rank_order.pass.cpp#L89)

<a id="read-ad9669037b5fa7"></a> `fp_conv_rank_order_v<double, __nv_fp6_e2m3> == fp_conv_rank_order::__greater`。该模板的必要谓词：`fp_conv_rank_order_v<double, __nv_fp6_e2m3>` 必须等于 `fp_conv_rank_order::__greater`。 [conversion_rank_order.pass.cpp 第 83 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/conversion_rank_order.pass.cpp#L83)

<a id="read-76d609cb006d74"></a> `fp_conv_rank_order_v<double, __nv_fp6_e3m2> == fp_conv_rank_order::__greater`。该模板的必要谓词：`fp_conv_rank_order_v<double, __nv_fp6_e3m2>` 必须等于 `fp_conv_rank_order::__greater`。 [conversion_rank_order.pass.cpp 第 86 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/conversion_rank_order.pass.cpp#L86)

<a id="read-2476bdc24ad190"></a> `fp_conv_rank_order_v<double, __nv_fp8_e4m3> == fp_conv_rank_order::__greater`。该模板的必要谓词：`fp_conv_rank_order_v<double, __nv_fp8_e4m3>` 必须等于 `fp_conv_rank_order::__greater`。 [conversion_rank_order.pass.cpp 第 74 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/conversion_rank_order.pass.cpp#L74)

<a id="read-dcd887da8a9dd4"></a> `fp_conv_rank_order_v<double, __nv_fp8_e5m2> == fp_conv_rank_order::__greater`。该模板的必要谓词：`fp_conv_rank_order_v<double, __nv_fp8_e5m2>` 必须等于 `fp_conv_rank_order::__greater`。 [conversion_rank_order.pass.cpp 第 77 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/conversion_rank_order.pass.cpp#L77)

<a id="read-1f82d879e47946"></a> `fp_conv_rank_order_v<double, __nv_fp8_e8m0> == fp_conv_rank_order::__greater`。该模板的必要谓词：`fp_conv_rank_order_v<double, __nv_fp8_e8m0>` 必须等于 `fp_conv_rank_order::__greater`。 [conversion_rank_order.pass.cpp 第 80 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/conversion_rank_order.pass.cpp#L80)

<a id="read-8362bc42e845e3"></a> `fp_conv_rank_order_v<double, double> == fp_conv_rank_order::__equal`。该模板的必要谓词：`fp_conv_rank_order_v<double, double>` 必须等于 `fp_conv_rank_order::__equal`。 [conversion_rank_order.pass.cpp 第 63 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/conversion_rank_order.pass.cpp#L63)

<a id="read-0339fd9b073df4"></a> `fp_conv_rank_order_v<double, float> == fp_conv_rank_order::__greater`。该模板的必要谓词：`fp_conv_rank_order_v<double, float>` 必须等于 `fp_conv_rank_order::__greater`。 [conversion_rank_order.pass.cpp 第 62 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/conversion_rank_order.pass.cpp#L62)

<a id="read-c807140fdccfea"></a> `fp_conv_rank_order_v<double, long double> == fp_conv_rank_order::__less`。该模板的必要谓词：`fp_conv_rank_order_v<double, long double>` 必须等于 `fp_conv_rank_order::__less`。 [conversion_rank_order.pass.cpp 第 65 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/conversion_rank_order.pass.cpp#L65)

<a id="read-e43e3d66417ba8"></a> `fp_conv_rank_order_v<float, NotFloatingPoint> == fp_conv_rank_order::__invalid`。该模板的必要谓词：`fp_conv_rank_order_v<float, NotFloatingPoint>` 必须等于 `fp_conv_rank_order::__invalid`。 [conversion_rank_order.pass.cpp 第 385 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/conversion_rank_order.pass.cpp#L385)

<a id="read-70c0e52afd9f5c"></a> `fp_conv_rank_order_v<float, __half> == fp_conv_rank_order::__greater`。该模板的必要谓词：`fp_conv_rank_order_v<float, __half>` 必须等于 `fp_conv_rank_order::__greater`。 [conversion_rank_order.pass.cpp 第 38 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/conversion_rank_order.pass.cpp#L38)

<a id="read-f516c43dc0303e"></a> `fp_conv_rank_order_v<float, __nv_bfloat16> == fp_conv_rank_order::__greater`。该模板的必要谓词：`fp_conv_rank_order_v<float, __nv_bfloat16>` 必须等于 `fp_conv_rank_order::__greater`。 [conversion_rank_order.pass.cpp 第 41 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/conversion_rank_order.pass.cpp#L41)

<a id="read-f2ac92f2f1b7f1"></a> `fp_conv_rank_order_v<float, __nv_fp4_e2m1> == fp_conv_rank_order::__greater`。该模板的必要谓词：`fp_conv_rank_order_v<float, __nv_fp4_e2m1>` 必须等于 `fp_conv_rank_order::__greater`。 [conversion_rank_order.pass.cpp 第 59 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/conversion_rank_order.pass.cpp#L59)

<a id="read-27eb24725c1164"></a> `fp_conv_rank_order_v<float, __nv_fp6_e2m3> == fp_conv_rank_order::__greater`。该模板的必要谓词：`fp_conv_rank_order_v<float, __nv_fp6_e2m3>` 必须等于 `fp_conv_rank_order::__greater`。 [conversion_rank_order.pass.cpp 第 53 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/conversion_rank_order.pass.cpp#L53)

<a id="read-369a10d409f705"></a> `fp_conv_rank_order_v<float, __nv_fp6_e3m2> == fp_conv_rank_order::__greater`。该模板的必要谓词：`fp_conv_rank_order_v<float, __nv_fp6_e3m2>` 必须等于 `fp_conv_rank_order::__greater`。 [conversion_rank_order.pass.cpp 第 56 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/conversion_rank_order.pass.cpp#L56)

<a id="read-0ff3ed7fbc07f3"></a> `fp_conv_rank_order_v<float, __nv_fp8_e4m3> == fp_conv_rank_order::__greater`。该模板的必要谓词：`fp_conv_rank_order_v<float, __nv_fp8_e4m3>` 必须等于 `fp_conv_rank_order::__greater`。 [conversion_rank_order.pass.cpp 第 44 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/conversion_rank_order.pass.cpp#L44)

<a id="read-627efc25a2784e"></a> `fp_conv_rank_order_v<float, __nv_fp8_e5m2> == fp_conv_rank_order::__greater`。该模板的必要谓词：`fp_conv_rank_order_v<float, __nv_fp8_e5m2>` 必须等于 `fp_conv_rank_order::__greater`。 [conversion_rank_order.pass.cpp 第 47 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/conversion_rank_order.pass.cpp#L47)

<a id="read-5b745389248d27"></a> `fp_conv_rank_order_v<float, __nv_fp8_e8m0> == fp_conv_rank_order::__unordered`。该模板的必要谓词：`fp_conv_rank_order_v<float, __nv_fp8_e8m0>` 必须等于 `fp_conv_rank_order::__unordered`。 [conversion_rank_order.pass.cpp 第 50 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/conversion_rank_order.pass.cpp#L50)

<a id="read-d8f61301328a0e"></a> `fp_conv_rank_order_v<float, double> == fp_conv_rank_order::__less`。该模板的必要谓词：`fp_conv_rank_order_v<float, double>` 必须等于 `fp_conv_rank_order::__less`。 [conversion_rank_order.pass.cpp 第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/conversion_rank_order.pass.cpp#L33)

<a id="read-94822c88df3c88"></a> `fp_conv_rank_order_v<float, float> == fp_conv_rank_order::__equal`。该模板的必要谓词：`fp_conv_rank_order_v<float, float>` 必须等于 `fp_conv_rank_order::__equal`。 [conversion_rank_order.pass.cpp 第 32 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/conversion_rank_order.pass.cpp#L32)

<a id="read-355d4c6297aecc"></a> `fp_conv_rank_order_v<float, long double> == fp_conv_rank_order::__less`。该模板的必要谓词：`fp_conv_rank_order_v<float, long double>` 必须等于 `fp_conv_rank_order::__less`。 [conversion_rank_order.pass.cpp 第 35 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/conversion_rank_order.pass.cpp#L35)

<a id="read-bc63eadf2d0af4"></a> `fp_conv_rank_order_v<long double, __half> == fp_conv_rank_order::__greater`。该模板的必要谓词：`fp_conv_rank_order_v<long double, __half>` 必须等于 `fp_conv_rank_order::__greater`。 [conversion_rank_order.pass.cpp 第 99 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/conversion_rank_order.pass.cpp#L99)

<a id="read-3c9c6340f83332"></a> `fp_conv_rank_order_v<long double, __nv_bfloat16> == fp_conv_rank_order::__greater`。该模板的必要谓词：`fp_conv_rank_order_v<long double, __nv_bfloat16>` 必须等于 `fp_conv_rank_order::__greater`。 [conversion_rank_order.pass.cpp 第 102 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/conversion_rank_order.pass.cpp#L102)

<a id="read-91d7a1cfa7658c"></a> `fp_conv_rank_order_v<long double, __nv_fp4_e2m1> == fp_conv_rank_order::__greater`。该模板的必要谓词：`fp_conv_rank_order_v<long double, __nv_fp4_e2m1>` 必须等于 `fp_conv_rank_order::__greater`。 [conversion_rank_order.pass.cpp 第 120 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/conversion_rank_order.pass.cpp#L120)

<a id="read-19bb779a176cde"></a> `fp_conv_rank_order_v<long double, __nv_fp6_e2m3> == fp_conv_rank_order::__greater`。该模板的必要谓词：`fp_conv_rank_order_v<long double, __nv_fp6_e2m3>` 必须等于 `fp_conv_rank_order::__greater`。 [conversion_rank_order.pass.cpp 第 114 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/conversion_rank_order.pass.cpp#L114)

<a id="read-f69fbbf0dcb183"></a> `fp_conv_rank_order_v<long double, __nv_fp6_e3m2> == fp_conv_rank_order::__greater`。该模板的必要谓词：`fp_conv_rank_order_v<long double, __nv_fp6_e3m2>` 必须等于 `fp_conv_rank_order::__greater`。 [conversion_rank_order.pass.cpp 第 117 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/conversion_rank_order.pass.cpp#L117)

<a id="read-14306718cb3b40"></a> `fp_conv_rank_order_v<long double, __nv_fp8_e4m3> == fp_conv_rank_order::__greater`。该模板的必要谓词：`fp_conv_rank_order_v<long double, __nv_fp8_e4m3>` 必须等于 `fp_conv_rank_order::__greater`。 [conversion_rank_order.pass.cpp 第 105 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/conversion_rank_order.pass.cpp#L105)

<a id="read-7eb016e24694ab"></a> `fp_conv_rank_order_v<long double, __nv_fp8_e5m2> == fp_conv_rank_order::__greater`。该模板的必要谓词：`fp_conv_rank_order_v<long double, __nv_fp8_e5m2>` 必须等于 `fp_conv_rank_order::__greater`。 [conversion_rank_order.pass.cpp 第 108 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/conversion_rank_order.pass.cpp#L108)

<a id="read-c77c7afdbca6ab"></a> `fp_conv_rank_order_v<long double, __nv_fp8_e8m0> == fp_conv_rank_order::__greater`。该模板的必要谓词：`fp_conv_rank_order_v<long double, __nv_fp8_e8m0>` 必须等于 `fp_conv_rank_order::__greater`。 [conversion_rank_order.pass.cpp 第 111 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/conversion_rank_order.pass.cpp#L111)

<a id="read-c004a7f4a0b64d"></a> `fp_conv_rank_order_v<long double, double> == fp_conv_rank_order::__greater`。该模板的必要谓词：`fp_conv_rank_order_v<long double, double>` 必须等于 `fp_conv_rank_order::__greater`。 [conversion_rank_order.pass.cpp 第 94 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/conversion_rank_order.pass.cpp#L94)

<a id="read-f5139da0a02ebb"></a> `fp_conv_rank_order_v<long double, float> == fp_conv_rank_order::__greater`。该模板的必要谓词：`fp_conv_rank_order_v<long double, float>` 必须等于 `fp_conv_rank_order::__greater`。 [conversion_rank_order.pass.cpp 第 93 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/conversion_rank_order.pass.cpp#L93)

<a id="read-acd7548907b775"></a> `fp_conv_rank_order_v<long double, long double> == fp_conv_rank_order::__equal`。该模板的必要谓词：`fp_conv_rank_order_v<long double, long double>` 必须等于 `fp_conv_rank_order::__equal`。 [conversion_rank_order.pass.cpp 第 96 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/conversion_rank_order.pass.cpp#L96)

<a id="read-ec40c330109073"></a> `gamma.dtype != torch.float32`。当 `gamma.dtype` 不等于 `torch.float32` 成立时，拒绝或抛错。 [__init__.py 第 1140 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L1140)

<a id="read-f820d3789f4584"></a> `gamma.ndim != 1 or gamma.shape[0] != input.shape[2]`。当 （`gamma.ndim` 不等于 `1`） 或 （`gamma.shape[0]` 不等于 `input.shape[2]`） 成立时，拒绝或抛错。 [__init__.py 第 1136 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L1136)

<a id="read-a911a5c96e74b9"></a> `gamma.numel() != input.shape[1]`。当 `gamma.numel()` 不等于 `input.shape[1]` 成立时，拒绝或抛错。 [trtllm_mnnvl_ar.py 第 518 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_mnnvl_ar.py#L518)

<a id="read-115c3cda130e09"></a> `gamma.numel() != input.shape[1]`。当 `gamma.numel()` 不等于 `input.shape[1]` 成立时，拒绝或抛错。 [trtllm_mnnvl_ar.py 第 642 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_mnnvl_ar.py#L642)

<a id="read-9c0a4a1db81a99"></a> `gamma.numel() != shard_input.shape[1]`。当 `gamma.numel()` 不等于 `shard_input.shape[1]` 成立时，拒绝或抛错。 [trtllm_mnnvl_ar.py 第 986 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_mnnvl_ar.py#L986)

<a id="read-500f1f4183cd1c"></a> `get_arch_major() == 9`。当 `get_arch_major()` 等于 `9` 成立时，返回 False。 [generators.py 第 89 行](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/tests/generators.py#L89)

<a id="read-ff075971459808"></a> `get_compute_capability(torch.device(device='cuda'))[0] not in [12]`。当 `get_compute_capability(torch.device(device='cuda'))[0]` 不属于 `[12]` 成立时，拒绝或抛错。 [xqa.py 第 537 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/xqa.py#L537)

<a id="read-20135cbef81df4"></a> `get_compute_capability(torch.device(device='cuda'))[0] not in [9, 10, 12]`。当 `get_compute_capability(torch.device(device='cuda'))[0]` 不属于 `[9, 10, 12]` 成立时，拒绝或抛错。 [xqa.py 第 317 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/xqa.py#L317)

<a id="read-c0cd4aae2135dd"></a> `global_scaling_factor.device != device`。当 `global_scaling_factor.device` 不等于 `device` 成立时，拒绝或抛错。 [__init__.py 第 962 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L962)

<a id="read-720cea5616aa23"></a> `global_scaling_factor.dtype != torch.float32`。当 `global_scaling_factor.dtype` 不等于 `torch.float32` 成立时，拒绝或抛错。 [__init__.py 第 957 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L957)

<a id="read-b4275c0d6f08e8"></a> `global_scaling_factor.shape != (1,)`。当 `global_scaling_factor.shape` 不等于 `(1,)` 成立时，拒绝或抛错。 [__init__.py 第 952 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L952)

<a id="read-d92001929e288e"></a> `grad.shape != y.shape`。当 `grad.shape` 不等于 `y.shape` 成立时，拒绝或抛错。 [benchmark.py 第 51 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/utils/benchmark.py#L51)

<a id="read-57c17163170fa2"></a> `grad.shape != y.shape`。当 `grad.shape` 不等于 `y.shape` 成立时，拒绝或抛错。 [benchmark.py 第 93 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/utils/benchmark.py#L93)

<a id="read-3d3a42fc3ebfef"></a> `grouped`。当 `grouped` 成立时，转到局部返回分支。 [generator.py 第 8219 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L8219)

<a id="read-882511150aa3bb"></a> `grouped`。当 `grouped` 成立时，转到局部返回分支。 [generator.py 第 7101 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L7101)

<a id="read-d087d370b1a33c"></a> `grouped`。当 `grouped` 成立时，转到局部返回分支。 [generator.py 第 8525 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L8525)

<a id="read-a12e30a0457ead"></a> `grouped`。当 `grouped` 成立时，转到局部返回分支。 [generator.py 第 8708 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L8708)

<a id="read-1e07ec0ff0db69"></a> `grouped`。当 `grouped` 成立时，转到局部返回分支。 [generator.py 第 9357 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L9357)

<a id="read-06b29349d08016"></a> `grouped`。当 `grouped` 成立时，转到局部返回分支。 [generator.py 第 7090 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L7090)

<a id="read-f12ec766544538"></a> `grouped`。当 `grouped` 成立时，转到局部返回分支。 [generator.py 第 8477 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L8477)

<a id="read-fd758584c07887"></a> `grouped`。当 `grouped` 成立时，转到局部返回分支。 [generator.py 第 8660 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L8660)

<a id="read-0b552a109d9513"></a> `grouped`。当 `grouped` 成立时，转到局部返回分支。 [generator.py 第 9309 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L9309)

<a id="read-adb6cfda4dac01"></a> `grouped`。当 `grouped` 成立时，转到局部返回分支。 [generator.py 第 7090 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L7090)

<a id="read-d7ae6b4eaf48db"></a> `grouped`。当 `grouped` 成立时，转到局部返回分支。 [generator.py 第 8502 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L8502)

<a id="read-126c5fd9bd0891"></a> `grouped`。当 `grouped` 成立时，转到局部返回分支。 [generator.py 第 8685 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L8685)

<a id="read-b34ed5f6bd5284"></a> `grouped`。当 `grouped` 成立时，转到局部返回分支。 [generator.py 第 9334 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L9334)

<a id="read-a7dbebb7566c83"></a> `grouped`。当 `grouped` 成立时，转到局部返回分支。 [generator.py 第 7090 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L7090)

<a id="read-f57bf57914b798"></a> `grouped`。当 `grouped` 成立时，转到局部返回分支。 [generator.py 第 8477 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L8477)

<a id="read-509b04896ed779"></a> `grouped`。当 `grouped` 成立时，转到局部返回分支。 [generator.py 第 8660 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L8660)

<a id="read-b8d8491578e6db"></a> `grouped`。当 `grouped` 成立时，转到局部返回分支。 [generator.py 第 9309 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L9309)

<a id="read-8eee1399c9a22c"></a> `grouped`。当 `grouped` 成立时，转到局部返回分支。 [generator.py 第 7090 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L7090)

<a id="read-78c2bf82de7169"></a> `grouped`。当 `grouped` 成立时，转到局部返回分支。 [generator.py 第 8502 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L8502)

<a id="read-1264cf236102e8"></a> `grouped`。当 `grouped` 成立时，转到局部返回分支。 [generator.py 第 8685 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L8685)

<a id="read-772af9c8f9ed99"></a> `grouped`。当 `grouped` 成立时，转到局部返回分支。 [generator.py 第 9334 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L9334)

<a id="read-6a521918b6feba"></a> `grouped or is_pingpong(kernel_schedule)`。当 （`grouped`） 或 （`is_pingpong(kernel_schedule)`） 成立时，转到局部返回分支。 [generator.py 第 11246 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11246)

<a id="read-4273775e2eb432"></a> `grouped or is_pingpong(kernel_schedule)`。当 （`grouped`） 或 （`is_pingpong(kernel_schedule)`） 成立时，转到局部返回分支。 [generator.py 第 11402 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11402)

<a id="read-4ee60b614def9b"></a> `grouped or is_pingpong(kernel_schedule)`。当 （`grouped`） 或 （`is_pingpong(kernel_schedule)`） 成立时，转到局部返回分支。 [generator.py 第 11221 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11221)

<a id="read-cf4be3d89d729b"></a> `grouped or is_pingpong(kernel_schedule)`。当 （`grouped`） 或 （`is_pingpong(kernel_schedule)`） 成立时，转到局部返回分支。 [generator.py 第 11369 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11369)

<a id="read-38968973193b24"></a> `grouped or is_pingpong(kernel_schedule)`。当 （`grouped`） 或 （`is_pingpong(kernel_schedule)`） 成立时，转到局部返回分支。 [generator.py 第 11223 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11223)

<a id="read-4b99fb1e36eab1"></a> `grouped or is_pingpong(kernel_schedule)`。当 （`grouped`） 或 （`is_pingpong(kernel_schedule)`） 成立时，转到局部返回分支。 [generator.py 第 11379 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11379)

<a id="read-940138ea2c26e9"></a> `hasattr(req_checker, <literal>)`。当 `hasattr(req_checker, 'is_compute_capability_supported')` 成立时，转到局部返回分支。 [utils.py 第 1106 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L1106)

<a id="read-52887d3b2efe71"></a> `hasattr(torch, <literal>) and dtype == torch.float4_e2m1fn_x2`。当 （`hasattr(torch, 'float4_e2m1fn_x2')`） 且 （`dtype` 等于 `torch.float4_e2m1fn_x2`） 成立时，返回预设值。 [__init__.py 第 601 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L601)

<a id="read-d0b2e465745592"></a> `hasattr(torch, <literal>) and query.dtype == torch.float8_e4m3fn`。当 （`hasattr(torch, 'float8_e4m3fn')`） 且 （`query.dtype` 等于 `torch.float8_e4m3fn`） 成立时，拒绝或抛错。 [prefill.py 第 4677 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4677)

<a id="read-aff2ef86c99bee"></a> `head_dim != 512`。当 `head_dim` 不等于 `512` 成立时，拒绝或抛错。 [_core.py 第 875 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L875)

<a id="read-cf7458520768c7"></a> `head_dim != 512`。当 `head_dim` 不等于 `512` 成立时，拒绝或抛错。 [_core.py 第 1049 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1049)

<a id="read-bfb4a1774cf44e"></a> `head_dim % 16 != 0 or head_dim > 256 or head_dim < 16`。当 （`head_dim % 16` 不等于 `0`） 或 （`head_dim` 大于 `256`） 或 （`head_dim` 小于 `16`） 成立时，拒绝或抛错。 [xqa.py 第 68 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/xqa.py#L68)

<a id="read-4be598c9a24e7b"></a> `head_dim < 0`。当 `head_dim` 小于 `0` 成立时，拒绝或抛错。 [rope.py 第 1082 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/rope.py#L1082)

<a id="read-b7db865c23214d"></a> `head_dim <= 192`。当 `head_dim` 不超过 `192` 成立时，返回 64。 [flash_attn_interface.py 第 49 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/flash_attn_interface.py#L49)

<a id="read-b1473401ecc3af"></a> `head_dim <= 192`。当 `head_dim` 不超过 `192` 成立时，返回 64。 [flash_attn_interface.py 第 49 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/flash_attn_interface.py#L49)

<a id="read-1e167e116d615e"></a> `head_dim <= 224`。当 `head_dim` 不超过 `224` 成立时，返回 64。 [flash_attn_interface.py 第 51 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/flash_attn_interface.py#L51)

<a id="read-4005ffc009efd0"></a> `head_dim <= 224`。当 `head_dim` 不超过 `224` 成立时，返回 64。 [flash_attn_interface.py 第 51 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/flash_attn_interface.py#L51)

<a id="read-09909a1e501971"></a> `head_dim <= 256`。当 `head_dim` 不超过 `256` 成立时，返回 64。 [flash_attn_interface.py 第 53 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/flash_attn_interface.py#L53)

<a id="read-7c2f3199843b93"></a> `head_dim <= 256`。当 `head_dim` 不超过 `256` 成立时，返回 64。 [flash_attn_interface.py 第 53 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/flash_attn_interface.py#L53)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)
