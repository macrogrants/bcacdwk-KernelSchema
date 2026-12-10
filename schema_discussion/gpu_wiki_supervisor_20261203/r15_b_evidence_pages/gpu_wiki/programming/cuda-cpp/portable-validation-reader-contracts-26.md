# PORTABLE · 调用与编译的必要条件（26）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-dd8c7c77eb780c"></a> `ymwd.weekday_indexed() == weekday_indexed{Tuesday, 1}`。该模板的必要谓词：`ymwd.weekday_indexed()` 必须等于 `weekday_indexed{Tuesday, 1}`。 [ctor.sys_days.pass.cpp 第 84 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwd/time.cal.ymwd.members/ctor.sys_days.pass.cpp#L84)

<a id="read-678929c757b5de"></a> `ymwd.weekday_indexed() == weekday_indexed{Tuesday, 1}`。该模板的必要谓词：`ymwd.weekday_indexed()` 必须等于 `weekday_indexed{Tuesday, 1}`。 [ctor.local_days.pass.cpp 第 87 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwd/time.cal.ymwd.members/ctor.local_days.pass.cpp#L87)

<a id="read-79d5a743d34902"></a> `ymwd.weekday_indexed() == weekday_indexed{Wednesday, 1}`。该模板的必要谓词：`ymwd.weekday_indexed()` 必须等于 `weekday_indexed{Wednesday, 1}`。 [ctor.sys_days.pass.cpp 第 69 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwd/time.cal.ymwd.members/ctor.sys_days.pass.cpp#L69)

<a id="read-9cff92726ead92"></a> `ymwd.weekday_indexed() == weekday_indexed{Wednesday, 1}`。该模板的必要谓词：`ymwd.weekday_indexed()` 必须等于 `weekday_indexed{Wednesday, 1}`。 [ctor.local_days.pass.cpp 第 72 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwd/time.cal.ymwd.members/ctor.local_days.pass.cpp#L72)

<a id="read-f4e47f544a988d"></a> `ymwd.year() == year{1940}`。该模板的必要谓词：`ymwd.year()` 必须等于 `year{1940}`。 [ctor.sys_days.pass.cpp 第 80 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwd/time.cal.ymwd.members/ctor.sys_days.pass.cpp#L80)

<a id="read-96057ba94b2931"></a> `ymwd.year() == year{1940}`。该模板的必要谓词：`ymwd.year()` 必须等于 `year{1940}`。 [ctor.local_days.pass.cpp 第 83 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwd/time.cal.ymwd.members/ctor.local_days.pass.cpp#L83)

<a id="read-b8cf51c142caf5"></a> `ymwd.year() == year{1970}`。该模板的必要谓词：`ymwd.year()` 必须等于 `year{1970}`。 [ctor.sys_days.pass.cpp 第 50 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwd/time.cal.ymwd.members/ctor.sys_days.pass.cpp#L50)

<a id="read-92fcac76c52699"></a> `ymwd.year() == year{1970}`。该模板的必要谓词：`ymwd.year()` 必须等于 `year{1970}`。 [ctor.local_days.pass.cpp 第 52 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwd/time.cal.ymwd.members/ctor.local_days.pass.cpp#L52)

<a id="read-0a2be4df734464"></a> `ymwd.year() == year{2000}`。该模板的必要谓词：`ymwd.year()` 必须等于 `year{2000}`。 [ctor.sys_days.pass.cpp 第 65 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwd/time.cal.ymwd.members/ctor.sys_days.pass.cpp#L65)

<a id="read-1889cb7ba848e6"></a> `ymwd.year() == year{2000}`。该模板的必要谓词：`ymwd.year()` 必须等于 `year{2000}`。 [ctor.local_days.pass.cpp 第 68 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwd/time.cal.ymwd.members/ctor.local_days.pass.cpp#L68)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)
