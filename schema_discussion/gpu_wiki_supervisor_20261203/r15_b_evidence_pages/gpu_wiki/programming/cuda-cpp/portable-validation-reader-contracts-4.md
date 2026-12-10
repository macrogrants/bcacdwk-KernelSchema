# PORTABLE · 调用与编译的必要条件（4）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-a23f1407976c85"></a> `(cuda::std::is_same<cuda::std::true_type::value_type, bool>::value)`。该模板的必要谓词：`cuda::std::true_type::value_type`、`bool` 必须满足“类型相同”。 [integral_constant.pass.cpp 第 35 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/meta/meta.help/integral_constant.pass.cpp#L35)

<a id="read-694ef9baab70c5"></a> `(cuda::std::is_same<uf::argument_type, int>::value)`。该模板的必要谓词：`uf::argument_type`、`int` 必须满足“类型相同”。 [unary_function.pass.cpp 第 23 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/function.objects/func.require/unary_function.pass.cpp#L23)

<a id="read-935425e014df68"></a> `(cuda::std::is_same<uf::result_type, bool>::value)`。该模板的必要谓词：`uf::result_type`、`bool` 必须满足“类型相同”。 [unary_function.pass.cpp 第 24 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/function.objects/func.require/unary_function.pass.cpp#L24)

<a id="read-5671ff2dc8732f"></a> `(cuda::std::tuple_size<P1>::value == 2)`。该模板的必要谓词：`cuda::std::tuple_size<P1>::value` 必须等于 `2`。 [tuple_size.pass.cpp 第 23 行等 4 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/utility/pairs/pair.astuple/tuple_size.pass.cpp#L23)

<a id="read-5f8147d2eab71c"></a> `(element is None or layout_tag is None or shape is None) and tensor is None`。当 （（`element` 对象是 `None`） 或 （`layout_tag` 对象是 `None`） 或 （`shape` 对象是 `None`）） 且 （`tensor` 对象是 `None`） 成立时，拒绝或抛错。 [tensor.py 第 61 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/ir/tensor.py#L61)

<a id="read-5535f5fe099eb0"></a> `(int) ROWS_PER_CTA <= (int) Base::THREADS_PER_WARP`。该模板的必要谓词：`(int) ROWS_PER_CTA` 最大为 `(int) Base::THREADS_PER_WARP`。 [ln_kernel_traits.h 第 55 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_kernel_traits.h#L55)

<a id="read-e3e8b2522e7c54"></a> `(k_cache.dtype == torch.uint8 or v_cache.dtype == torch.uint8) and kv_cache_sf is None`。当 （（`k_cache.dtype` 等于 `torch.uint8`） 或 （`v_cache.dtype` 等于 `torch.uint8`）） 且 （`kv_cache_sf` 对象是 `None`） 成立时，拒绝或抛错。 [prefill.py 第 2363 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L2363)

<a id="read-ddf9e119c68a50"></a> `(k_cache.dtype == torch.uint8 or v_cache.dtype == torch.uint8) and kv_cache_sf is None`。当 （（`k_cache.dtype` 等于 `torch.uint8`） 或 （`v_cache.dtype` 等于 `torch.uint8`）） 且 （`kv_cache_sf` 对象是 `None`） 成立时，拒绝或抛错。 [prefill.py 第 4265 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4265)

<a id="read-bd4d476a0841e8"></a> `(k_cache.dtype == torch.uint8 or v_cache.dtype == torch.uint8) and kv_cache_sf is None`。当 （（`k_cache.dtype` 等于 `torch.uint8`） 或 （`v_cache.dtype` 等于 `torch.uint8`）） 且 （`kv_cache_sf` 对象是 `None`） 成立时，拒绝或抛错。 [decode.py 第 1460 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L1460)

<a id="read-c9543161d84ed9"></a> `(k_cache.dtype == torch.uint8 or v_cache.dtype == torch.uint8) and kv_cache_sf is None`。当 （（`k_cache.dtype` 等于 `torch.uint8`） 或 （`v_cache.dtype` 等于 `torch.uint8`）） 且 （`kv_cache_sf` 对象是 `None`） 成立时，拒绝或抛错。 [decode.py 第 2697 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L2697)

<a id="read-a913bbc43b9779"></a> `(last / 2).month() == February`。该模板的必要谓词：`(last / 2).month()` 必须等于 `February`。 [month_day_last.pass.cpp 第 86 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/month_day_last.pass.cpp#L86)

<a id="read-23dca40c1a5a4e"></a> `(last / February).month() == February`。该模板的必要谓词：`(last / February).month()` 必须等于 `February`。 [month_day_last.pass.cpp 第 66 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/month_day_last.pass.cpp#L66)

<a id="read-1dddc958bf29ce"></a> `(month_day_last{February} / 2018).month() == February`。该模板的必要谓词：`(month_day_last{February} / 2018).month()` 必须等于 `February`。 [year_month_day_last.pass.cpp 第 108 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/year_month_day_last.pass.cpp#L108)

<a id="read-fd50113a74e079"></a> `(month_day_last{February} / 2018).year() == year{2018}`。该模板的必要谓词：`(month_day_last{February} / 2018).year()` 必须等于 `year{2018}`。 [year_month_day_last.pass.cpp 第 109 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/year_month_day_last.pass.cpp#L109)

<a id="read-6dcfcdffc175f1"></a> `(month_day_last{February} / year{2018}).month() == February`。该模板的必要谓词：`(month_day_last{February} / year{2018}).month()` 必须等于 `February`。 [year_month_day_last.pass.cpp 第 80 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/year_month_day_last.pass.cpp#L80)

<a id="read-fc0c67305bed1b"></a> `(month_day_last{February} / year{2018}).year() == year{2018}`。该模板的必要谓词：`(month_day_last{February} / year{2018}).year()` 必须等于 `year{2018}`。 [year_month_day_last.pass.cpp 第 81 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/year_month_day_last.pass.cpp#L81)

<a id="read-44596c12a159b4"></a> `(month_day{February, day{2}} / 2018).day() == day{2}`。该模板的必要谓词：`(month_day{February, day{2}} / 2018).day()` 必须等于 `day{2}`。 [year_month_day.pass.cpp 第 177 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/year_month_day.pass.cpp#L177)

<a id="read-cb64d5bd06e4fc"></a> `(month_day{February, day{2}} / 2018).month() == February`。该模板的必要谓词：`(month_day{February, day{2}} / 2018).month()` 必须等于 `February`。 [year_month_day.pass.cpp 第 176 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/year_month_day.pass.cpp#L176)

<a id="read-384eb0a009a096"></a> `(month_day{February, day{2}} / year{2018}).day() == day{2}`。该模板的必要谓词：`(month_day{February, day{2}} / year{2018}).day()` 必须等于 `day{2}`。 [year_month_day.pass.cpp 第 142 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/year_month_day.pass.cpp#L142)

<a id="read-ec5fff485669d5"></a> `(month_day{February, day{2}} / year{2018}).month() == February`。该模板的必要谓词：`(month_day{February, day{2}} / year{2018}).month()` 必须等于 `February`。 [year_month_day.pass.cpp 第 141 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/year_month_day.pass.cpp#L141)

<a id="read-78be0bdded95f7"></a> `(offsetof(struct ncclIbRecvComm, remCtsFifo) % 32) == 0`。该模板的必要谓词：`(offsetof(struct ncclIbRecvComm, remCtsFifo) % 32)` 必须等于 `0`。 [common.h 第 516 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/common.h#L516)

<a id="read-4f365dd7cd1e8e"></a> `(offsetof(struct ncclIbSendComm, ctsFifo) % 32) == 0`。该模板的必要谓词：`(offsetof(struct ncclIbSendComm, ctsFifo) % 32)` 必须等于 `0`。 [common.h 第 447 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/common.h#L447)

<a id="read-13cc9103a357e6"></a> `(offsetof(struct ncclIbSendComm, sges) % 32) == 0`。该模板的必要谓词：`(offsetof(struct ncclIbSendComm, sges) % 32)` 必须等于 `0`。 [common.h 第 449 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/common.h#L449)

<a id="read-a636e991f23991"></a> `(offsetof(struct ncclIbSendComm, wrs) % 32) == 0`。该模板的必要谓词：`(offsetof(struct ncclIbSendComm, wrs) % 32)` 必须等于 `0`。 [common.h 第 450 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/common.h#L450)

<a id="read-1d1450d4366d60"></a> `(p1 != p2)`。该模板的必要谓词：`p1` 必须不同于 `p2`。 [comparison.pass.cpp 第 89 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/utility/pairs/pairs.spec/comparison.pass.cpp#L89)

<a id="read-1a42f4e49b166b"></a> `(p1 >= p2)`。该模板的必要谓词：`p1` 最小为 `p2`。 [comparison.pass.cpp 第 93 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/utility/pairs/pairs.spec/comparison.pass.cpp#L93)

<a id="read-dbcec2ea334a4a"></a> `(sizeof(struct ncclIbNetCommBase) % 32) == 0`。该模板的必要谓词：`(struct ncclIbNetCommBase 的字节数 % 32)` 必须等于 `0`。 [common.h 第 446 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/common.h#L446)

<a id="read-7e72bbbcb86839"></a> `(sizeof(struct ncclIbSendFifo) % 32) == 0`。该模板的必要谓词：`(struct ncclIbSendFifo 的字节数 % 32)` 必须等于 `0`。 [common.h 第 448 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/common.h#L448)

<a id="read-38b0d8c0762609"></a> `(std::is_same<Up, AllowConstructT>::value)`。该模板的必要谓词：`Up`、`AllowConstructT` 必须满足“类型相同”。 [container_test_types.h 第 363 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/container_test_types.h#L363)

<a id="read-cb8f220678aa62"></a> `(t1 <= t2)`。该模板的必要谓词：`t1` 最大为 `t2`。 [lt.pass.cpp 第 218 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/tuple/tuple.tuple/tuple.rel/lt.pass.cpp#L218)

<a id="read-70db4a0a8d703e"></a> `(use_nvfp4 or use_mxfp8) and sm < 100`。当 （（`use_nvfp4`） 或 （`use_mxfp8`）） 且 （`sm` 小于 `100`） 成立时，拒绝或抛错。 [__init__.py 第 855 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L855)

<a id="read-2e473012309b36"></a> `(year{2018} / 2).month() == month{2}`。该模板的必要谓词：`(year{2018} / 2).month()` 必须等于 `month{2}`。 [year_month.pass.cpp 第 55 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/year_month.pass.cpp#L55)

<a id="read-180364f9fdc291"></a> `(year{2018} / 2).year() == year{2018}`。该模板的必要谓词：`(year{2018} / 2).year()` 必须等于 `year{2018}`。 [year_month.pass.cpp 第 54 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/year_month.pass.cpp#L54)

<a id="read-175c821421d7ee"></a> `(year{2018} / Feb1stTues).month() == February`。该模板的必要谓词：`(year{2018} / Feb1stTues).month()` 必须等于 `February`。 [year_month_weekday.pass.cpp 第 92 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/year_month_weekday.pass.cpp#L92)

<a id="read-4972af3d407fa1"></a> `(year{2018} / Feb1stTues).weekday() == Tuesday`。该模板的必要谓词：`(year{2018} / Feb1stTues).weekday()` 必须等于 `Tuesday`。 [year_month_weekday.pass.cpp 第 93 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/year_month_weekday.pass.cpp#L93)

<a id="read-c2d54f3ea8ccd0"></a> `(year{2018} / Feb1stTues).year() == year{2018}`。该模板的必要谓词：`(year{2018} / Feb1stTues).year()` 必须等于 `year{2018}`。 [year_month_weekday.pass.cpp 第 91 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/year_month_weekday.pass.cpp#L91)

<a id="read-9399a3567cf6d3"></a> `(year{2018} / FebLastTues).month() == February`。该模板的必要谓词：`(year{2018} / FebLastTues).month()` 必须等于 `February`。 [year_month_weekday_last.pass.cpp 第 89 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/year_month_weekday_last.pass.cpp#L89)

<a id="read-3972b02dba6502"></a> `(year{2018} / FebLastTues).weekday() == Tuesday`。该模板的必要谓词：`(year{2018} / FebLastTues).weekday()` 必须等于 `Tuesday`。 [year_month_weekday_last.pass.cpp 第 90 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/year_month_weekday_last.pass.cpp#L90)

<a id="read-0ce23c230091d6"></a> `(year{2018} / FebLastTues).year() == year{2018}`。该模板的必要谓词：`(year{2018} / FebLastTues).year()` 必须等于 `year{2018}`。 [year_month_weekday_last.pass.cpp 第 88 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/year_month_weekday_last.pass.cpp#L88)

<a id="read-bb5f4347ff4334"></a> `(year{2018} / February).month() == month{2}`。该模板的必要谓词：`(year{2018} / February).month()` 必须等于 `month{2}`。 [year_month.pass.cpp 第 38 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/year_month.pass.cpp#L38)

<a id="read-276aed887d7a41"></a> `(year{2018} / February).year() == year{2018}`。该模板的必要谓词：`(year{2018} / February).year()` 必须等于 `year{2018}`。 [year_month.pass.cpp 第 37 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/year_month.pass.cpp#L37)

<a id="read-a402b1a00dd37d"></a> `(year{2018} / month_day_last{February}).month() == February`。该模板的必要谓词：`(year{2018} / month_day_last{February}).month()` 必须等于 `February`。 [year_month_day_last.pass.cpp 第 78 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/year_month_day_last.pass.cpp#L78)

<a id="read-195c3c4ddcd7ff"></a> `(year{2018} / month_day_last{February}).year() == year{2018}`。该模板的必要谓词：`(year{2018} / month_day_last{February}).year()` 必须等于 `year{2018}`。 [year_month_day_last.pass.cpp 第 79 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/year_month_day_last.pass.cpp#L79)

<a id="read-a8ac6af6b639cd"></a> `(year{2018} / month_day{February, day{2}}).day() == day{2}`。该模板的必要谓词：`(year{2018} / month_day{February, day{2}}).day()` 必须等于 `day{2}`。 [year_month_day.pass.cpp 第 140 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/year_month_day.pass.cpp#L140)

<a id="read-b013f19ae73258"></a> `(year{2018} / month_day{February, day{2}}).month() == February`。该模板的必要谓词：`(year{2018} / month_day{February, day{2}}).month()` 必须等于 `February`。 [year_month_day.pass.cpp 第 139 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/year_month_day.pass.cpp#L139)

<a id="read-e0132292d18b70"></a> `*opt == int('a')`。该模板的必要谓词：`*opt` 必须等于 `int('a')`。 [make_optional_explicit.pass.cpp 第 32 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/optional/optional.specalg/make_optional_explicit.pass.cpp#L32)

<a id="read-997bf1f7aff01a"></a> `0 < sizeof...(_Types)`。该模板的必要谓词：`0` 必须小于 `sizeof...(_Types)`。 [variant.h 第 58 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__variant/variant.h#L58)

<a id="read-b54883f6fbaf53"></a> `0 <= _Ep`。该模板的必要谓词：`0` 最大为 `_Ep`。 [integer_sequence.h 第 225 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__utility/integer_sequence.h#L225)

<a id="read-955322728a0ab4"></a> `::cuda::std::is_same_v<iterator_traversal_t<RandomAccessIterator>, random_access_traversal_tag>`。该模板的必要谓词：`iterator_traversal_t<RandomAccessIterator>`、`random_access_traversal_tag` 必须满足“类型相同”。 [strided_iterator.h 第 74 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/iterator/strided_iterator.h#L74)

<a id="read-c55356112d4fce"></a> `<literal> in archs and len(archs) > 1`。当 （`'native'` 属于 `archs`） 且 （`len(archs)` 大于 `1`） 成立时，拒绝或抛错。 [setup.py 第 210 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/setup.py#L210)

<a id="read-f9e2bb179bb5c3"></a> `<literal> in archs and len(archs) > 1`。当 （`'native'` 属于 `archs`） 且 （`len(archs)` 大于 `1`） 成立时，拒绝或抛错。 [setup.py 第 209 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/setup.py#L209)

<a id="read-6a4845074ba0a2"></a> `<literal> in args.architectures`。当 `','` 属于 `args.architectures` 成立时，拒绝或抛错。 [manifest.py 第 520 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/manifest.py#L520)

<a id="read-b4976c19615c06"></a> `<literal> in args.architectures`。当 `','` 属于 `args.architectures` 成立时，拒绝或抛错。 [manifest.py 第 519 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/manifest.py#L519)

<a id="read-9ab83359b5ad74"></a> `<literal> in args.architectures`。当 `','` 属于 `args.architectures` 成立时，拒绝或抛错。 [manifest.py 第 520 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/manifest.py#L520)

<a id="read-6c1c357b72723d"></a> `<literal> not in (reference_content or {}) and (not ((reference_dir or workspace) / <literal>).is_file())`。当 （`'shapes.json'` 不属于 `reference_content or {}`） 且 （以下条件不成立（`((reference_dir or workspace) / 'shapes.json').is_file()`）） 成立时，拒绝或抛错。 [gateway_policy.py 第 16 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/gateway_policy.py#L16)

<a id="read-bc953bd3403e4f"></a> `<literal> not in content or <literal> not in content`。当 （`'shapes.json'` 不属于 `content`） 或 （`'metadata.json'` 不属于 `content`） 成立时，拒绝或抛错。 [gateway_command.py 第 229 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/gateway_command.py#L229)

<a id="read-2c6d193b134f84"></a> `<literal> not in os.environ`。当 `'FLASHINFER_CUDA_ARCH_LIST'` 不属于 `os.environ` 成立时，拒绝或抛错。 [aot.py 第 797 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/aot.py#L797)

<a id="read-a8e624858f452d"></a> `Base::THREADS_PER_CTA == ROWS_PER_CTA * Base::THREADS_PER_WARP`。该模板的必要谓词：`Base::THREADS_PER_CTA` 必须等于 `ROWS_PER_CTA * Base::THREADS_PER_WARP`。 [ln_kernel_traits.h 第 63 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_kernel_traits.h#L63)

<a id="read-14a288136a253c"></a> `Bits <= 8*sizeof(Storage)`。该模板的必要谓词：`Bits` 最大为 `8*Storage 的字节数`。 [integer_subbyte.h 第 54 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/integer_subbyte.h#L54)

<a id="read-1a9a186ffea7d2"></a> `Bits <= 8*sizeof(Storage)`。该模板的必要谓词：`Bits` 最大为 `8*Storage 的字节数`。 [integer_subbyte.h 第 54 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/integer_subbyte.h#L54)

<a id="read-c2d55c04fa4407"></a> `Bits <= 8*sizeof(Storage)`。该模板的必要谓词：`Bits` 最大为 `8*Storage 的字节数`。 [integer_subbyte.h 第 54 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/integer_subbyte.h#L54)

<a id="read-024a20f312e250"></a> `Bits <= 8*sizeof(Storage)`。该模板的必要谓词：`Bits` 最大为 `8*Storage 的字节数`。 [integer_subbyte.h 第 55 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/integer_subbyte.h#L55)

<a id="read-dbd4f3bb890f6c"></a> `BlockStripedReduce::kStripes % 2 == 0`。该模板的必要谓词：`BlockStripedReduce::kStripes` 可被 `2` 整除。 [block_striped.h 第 247 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/block_striped.h#L247)

<a id="read-f3d8bcddece389"></a> `BlockStripedReduce::kStripes % 2 == 0`。该模板的必要谓词：`BlockStripedReduce::kStripes` 可被 `2` 整除。 [block_striped.h 第 247 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/block_striped.h#L247)

<a id="read-a283d7535c2fab"></a> `BlockStripedReduce::kStripes % 2 == 0`。该模板的必要谓词：`BlockStripedReduce::kStripes` 可被 `2` 整除。 [block_striped.h 第 247 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/block_striped.h#L247)

<a id="read-6c00d9b2d86cc7"></a> `CCCL_MAJOR_VERSION == (CCCL_VERSION / 1000000)`。该模板的必要谓词：`CCCL_MAJOR_VERSION` 必须等于 `(CCCL_VERSION / 1000000)`。 [version.pass.cpp 第 13 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/version.pass.cpp#L13)

<a id="read-649f59d926670a"></a> `CCCL_MINOR_VERSION == (CCCL_VERSION / 1000 % 1000)`。该模板的必要谓词：`CCCL_MINOR_VERSION == (CCCL_VERSION / 1000` 可被 `1000` 整除。 [version.pass.cpp 第 14 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/version.pass.cpp#L14)

<a id="read-6a7874f74e8422"></a> `CCCL_PATCH_VERSION == (CCCL_VERSION % 1000)`。该模板的必要谓词：`CCCL_PATCH_VERSION == (CCCL_VERSION` 可被 `1000` 整除。 [version.pass.cpp 第 15 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/version.pass.cpp#L15)

<a id="read-917e266dd4ed7d"></a> `COLS % Base::THREADS_PER_WARP == 0`。该模板的必要谓词：`COLS` 可被 `Base::THREADS_PER_WARP` 整除。 [ln_kernel_traits.h 第 80 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_kernel_traits.h#L80)

<a id="read-fd268ef55e0d14"></a> `COLS * BYTES_PER_LDG == HIDDEN_SIZE_ * sizeof(compute_t_)`。该模板的必要谓词：`COLS * BYTES_PER_LDG` 必须等于 `HIDDEN_SIZE_ * compute_t_ 的字节数`。 [ln_kernel_traits.h 第 66 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_kernel_traits.h#L66)

<a id="read-57d952a1a24e39"></a> `DBL_DECIMAL_DIG == 17`。该模板的必要谓词：`DBL_DECIMAL_DIG` 必须等于 `17`。 [cfloat.pass.cpp 第 86 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cfloat/cfloat.syn/cfloat.pass.cpp#L86)

<a id="read-fe1dcf67ab5e61"></a> `DBL_DIG == 15`。该模板的必要谓词：`DBL_DIG` 必须等于 `15`。 [cfloat.pass.cpp 第 108 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cfloat/cfloat.syn/cfloat.pass.cpp#L108)

<a id="read-68872a4af167ef"></a> `DBL_EPSILON == 2.22044604925031308084726333618164062e-16`。该模板的必要谓词：`DBL_EPSILON` 必须等于 `2.22044604925031308084726333618164062e-16`。 [cfloat.pass.cpp 第 104 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cfloat/cfloat.syn/cfloat.pass.cpp#L104)

<a id="read-0f8045c1d57ce6"></a> `DBL_HAS_SUBNORM == 1`。该模板的必要谓词：`DBL_HAS_SUBNORM` 必须等于 `1`。 [cfloat.pass.cpp 第 127 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cfloat/cfloat.syn/cfloat.pass.cpp#L127)

<a id="read-7790ded66062bf"></a> `DBL_MANT_DIG == 53`。该模板的必要谓词：`DBL_MANT_DIG` 必须等于 `53`。 [cfloat.pass.cpp 第 111 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cfloat/cfloat.syn/cfloat.pass.cpp#L111)

<a id="read-aa85250100a495"></a> `DBL_MAX == 1.79769313486231570814527423731704357e+308`。该模板的必要谓词：`DBL_MAX` 必须等于 `1.79769313486231570814527423731704357e+308`。 [cfloat.pass.cpp 第 100 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cfloat/cfloat.syn/cfloat.pass.cpp#L100)

<a id="read-c64826bc5f1193"></a> `DBL_MAX_10_EXP == 308`。该模板的必要谓词：`DBL_MAX_10_EXP` 必须等于 `308`。 [cfloat.pass.cpp 第 123 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cfloat/cfloat.syn/cfloat.pass.cpp#L123)

<a id="read-7c8ea970e23577"></a> `DBL_MAX_EXP == 1024`。该模板的必要谓词：`DBL_MAX_EXP` 必须等于 `1024`。 [cfloat.pass.cpp 第 120 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cfloat/cfloat.syn/cfloat.pass.cpp#L120)

<a id="read-51fa7b508529c8"></a> `DBL_MIN == 2.22507385850720138309023271733240406e-308`。该模板的必要谓词：`DBL_MIN` 必须等于 `2.22507385850720138309023271733240406e-308`。 [cfloat.pass.cpp 第 90 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cfloat/cfloat.syn/cfloat.pass.cpp#L90)

<a id="read-ca57c90b8a7119"></a> `DBL_MIN_10_EXP == -307`。该模板的必要谓词：`DBL_MIN_10_EXP` 必须等于 `-307`。 [cfloat.pass.cpp 第 117 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cfloat/cfloat.syn/cfloat.pass.cpp#L117)

<a id="read-4d3517482bbcc3"></a> `DBL_MIN_EXP == -1021`。该模板的必要谓词：`DBL_MIN_EXP` 必须等于 `-1021`。 [cfloat.pass.cpp 第 114 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cfloat/cfloat.syn/cfloat.pass.cpp#L114)

<a id="read-f7a5bcecd2c847"></a> `DBL_TRUE_MIN == 4.94065645841246544176568792868221372e-324`。该模板的必要谓词：`DBL_TRUE_MIN` 必须等于 `4.94065645841246544176568792868221372e-324`。 [cfloat.pass.cpp 第 95 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/cfloat/cfloat.syn/cfloat.pass.cpp#L95)

<a id="read-9fccbdfaecba23"></a> `DilationShape::kRow >= 0 && DilationShape::kColumn >= 0`。该模板的必要谓词：同时满足：（`DilationShape::kRow` 最小为 `0`）；（`DilationShape::kColumn` 最小为 `0`）。 [default_depthwise_fprop.h 第 471 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_depthwise_fprop.h#L471)

<a id="read-ab860a7bfdf668"></a> `DilationShape::kRow >= 0 && DilationShape::kColumn >= 0`。该模板的必要谓词：同时满足：（`DilationShape::kRow` 最小为 `0`）；（`DilationShape::kColumn` 最小为 `0`）。 [default_depthwise_fprop.h 第 471 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_depthwise_fprop.h#L471)

<a id="read-50761baa0a0546"></a> `DilationShape::kRow >= 0 && DilationShape::kColumn >= 0`。该模板的必要谓词：同时满足：（`DilationShape::kRow` 最小为 `0`）；（`DilationShape::kColumn` 最小为 `0`）。 [default_depthwise_fprop.h 第 471 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_depthwise_fprop.h#L471)

<a id="read-13d0c2d7c3321b"></a> `EXP_BIAS == detail::exponent_bias_cxx17<NUM_EXPONENT_BITS, NUM_MANTISSA_BITS>()`。该模板的必要谓词：`EXP_BIAS` 必须等于 `detail::exponent_bias_cxx17<NUM_EXPONENT_BITS, NUM_MANTISSA_BITS>()`。 [exmy_base.h 第 449 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/exmy_base.h#L449)

<a id="read-4645addb8088d3"></a> `EXP_BIAS == detail::exponent_bias_cxx17<NUM_EXPONENT_BITS, NUM_MANTISSA_BITS>()`。该模板的必要谓词：`EXP_BIAS` 必须等于 `detail::exponent_bias_cxx17<NUM_EXPONENT_BITS, NUM_MANTISSA_BITS>()`。 [exmy_base.h 第 437 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/exmy_base.h#L437)

<a id="read-2a0a27832c47ad"></a> `EXP_BIAS == detail::exponent_bias_cxx17<NUM_EXPONENT_BITS, NUM_MANTISSA_BITS>()`。该模板的必要谓词：`EXP_BIAS` 必须等于 `detail::exponent_bias_cxx17<NUM_EXPONENT_BITS, NUM_MANTISSA_BITS>()`。 [exmy_base.h 第 449 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/exmy_base.h#L449)

<a id="read-11ab144b2c24bb"></a> `EXP_BIAS == detail::exponent_bias_cxx17<NUM_EXPONENT_BITS, NUM_MANTISSA_BITS>()`。该模板的必要谓词：`EXP_BIAS` 必须等于 `detail::exponent_bias_cxx17<NUM_EXPONENT_BITS, NUM_MANTISSA_BITS>()`。 [exmy_base.h 第 449 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/exmy_base.h#L449)

<a id="read-8f50aca0022a9b"></a> `FACT_NON_MECHANISM_RE.search(text) and (not FACT_MECHANISM_RE.search(text))`。当 （`FACT_NON_MECHANISM_RE.search(text)`） 且 （以下条件不成立（`FACT_MECHANISM_RE.search(text)`）） 成立时，返回预设值。 [partition.py 第 81 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/skills/session-trace-mining/scripts/partition.py#L81)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)
