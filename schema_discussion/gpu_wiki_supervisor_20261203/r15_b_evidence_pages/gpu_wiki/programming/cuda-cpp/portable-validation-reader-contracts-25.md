# PORTABLE · 调用与编译的必要条件（25）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-85991be9b090ed"></a> `year_month_day_last{year{2020}, month_day_last{month{6}}}.day() == day{30}`。该模板的必要谓词：`year_month_day_last{year{2020}, month_day_last{month{6}}}.day()` 必须等于 `day{30}`。 [day.pass.cpp 第 38 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymdlast/time.cal.ymdlast.members/day.pass.cpp#L38)

<a id="read-31747a2ce33bb5"></a> `year_month_day_last{year{2020}, month_day_last{month{7}}}.day() == day{31}`。该模板的必要谓词：`year_month_day_last{year{2020}, month_day_last{month{7}}}.day()` 必须等于 `day{31}`。 [day.pass.cpp 第 39 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymdlast/time.cal.ymdlast.members/day.pass.cpp#L39)

<a id="read-13117b50a8bcef"></a> `year_month_day_last{year{2020}, month_day_last{month{8}}}.day() == day{31}`。该模板的必要谓词：`year_month_day_last{year{2020}, month_day_last{month{8}}}.day()` 必须等于 `day{31}`。 [day.pass.cpp 第 40 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymdlast/time.cal.ymdlast.members/day.pass.cpp#L40)

<a id="read-c8b37eec0e6726"></a> `year_month_day_last{year{2020}, month_day_last{month{9}}}.day() == day{30}`。该模板的必要谓词：`year_month_day_last{year{2020}, month_day_last{month{9}}}.day()` 必须等于 `day{30}`。 [day.pass.cpp 第 41 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymdlast/time.cal.ymdlast.members/day.pass.cpp#L41)

<a id="read-698bacc95be73e"></a> `year_month_day{}.day() == day{}`。该模板的必要谓词：`year_month_day{}.day()` 必须等于 `day{}`。 [day.pass.cpp 第 31 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymd/time.cal.ymd.members/day.pass.cpp#L31)

<a id="read-15d2289d29c0cf"></a> `year_month_day{}.month() == month{}`。该模板的必要谓词：`year_month_day{}.month()` 必须等于 `month{}`。 [month.pass.cpp 第 31 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymd/time.cal.ymd.members/month.pass.cpp#L31)

<a id="read-95f65680e40729"></a> `year_month_day{}.year() == year{}`。该模板的必要谓词：`year_month_day{}.year()` 必须等于 `year{}`。 [year.pass.cpp 第 31 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymd/time.cal.ymd.members/year.pass.cpp#L31)

<a id="read-eb343499593411"></a> `year_month_weekday_last{year{}, month{}, weekday_last{weekday{}}}.month() == month{}`。该模板的必要谓词：`year_month_weekday_last{year{}, month{}, weekday_last{weekday{}}}.month()` 必须等于 `month{}`。 [month.pass.cpp 第 32 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwdlast/time.cal.ymwdlast.members/month.pass.cpp#L32)

<a id="read-bf9494118b63f8"></a> `year_month_weekday_last{year{}, month{}, weekday_last{weekday{}}}.weekday() == weekday{}`。该模板的必要谓词：`year_month_weekday_last{year{}, month{}, weekday_last{weekday{}}}.weekday()` 必须等于 `weekday{}`。 [weekday.pass.cpp 第 32 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwdlast/time.cal.ymwdlast.members/weekday.pass.cpp#L32)

<a id="read-cadf027175fb2c"></a> `year_month_weekday_last{year{}, month{}, weekday_last{weekday{}}}.year() == year{}`。该模板的必要谓词：`year_month_weekday_last{year{}, month{}, weekday_last{weekday{}}}.year()` 必须等于 `year{}`。 [year.pass.cpp 第 32 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwdlast/time.cal.ymwdlast.members/year.pass.cpp#L32)

<a id="read-72b49eabe6250a"></a> `year_month_weekday{sd} == ymwd`。该模板的必要谓词：`year_month_weekday{sd}` 必须等于 `ymwd`。 [op.sys_days.pass.cpp 第 46 行等 3 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwd/time.cal.ymwd.members/op.sys_days.pass.cpp#L46)

<a id="read-5aad7a80ae8550"></a> `year_month_weekday{sd} == ymwd`。该模板的必要谓词：`year_month_weekday{sd}` 必须等于 `ymwd`。 [op.local_days.pass.cpp 第 46 行等 3 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwd/time.cal.ymwd.members/op.local_days.pass.cpp#L46)

<a id="read-190458a0d173af"></a> `year_month_weekday{}.index() == 0`。该模板的必要谓词：`year_month_weekday{}.index()` 必须等于 `0`。 [index.pass.cpp 第 32 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwd/time.cal.ymwd.members/index.pass.cpp#L32)

<a id="read-b7c58f384a44d0"></a> `year_month_weekday{}.month() == month{}`。该模板的必要谓词：`year_month_weekday{}.month()` 必须等于 `month{}`。 [month.pass.cpp 第 31 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwd/time.cal.ymwd.members/month.pass.cpp#L31)

<a id="read-36f06b03f3c18a"></a> `year_month_weekday{}.weekday() == weekday{}`。该模板的必要谓词：`year_month_weekday{}.weekday()` 必须等于 `weekday{}`。 [weekday.pass.cpp 第 32 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwd/time.cal.ymwd.members/weekday.pass.cpp#L32)

<a id="read-6236a1cdb3a63d"></a> `year_month_weekday{}.weekday_indexed() == weekday_indexed{}`。该模板的必要谓词：`year_month_weekday{}.weekday_indexed()` 必须等于 `weekday_indexed{}`。 [weekday_indexed.pass.cpp 第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwd/time.cal.ymwd.members/weekday_indexed.pass.cpp#L33)

<a id="read-8f9e4a5dc30f6c"></a> `year_month_weekday{}.year() == year{}`。该模板的必要谓词：`year_month_weekday{}.year()` 必须等于 `year{}`。 [year.pass.cpp 第 31 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwd/time.cal.ymwd.members/year.pass.cpp#L31)

<a id="read-d4da285d8b35c0"></a> `year_month{}.month() == month{}`。该模板的必要谓词：`year_month{}.month()` 必须等于 `month{}`。 [month.pass.cpp 第 30 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ym/time.cal.ym.members/month.pass.cpp#L30)

<a id="read-ad1eacc4bed9b1"></a> `year_month{}.year() == year{}`。该模板的必要谓词：`year_month{}.year()` 必须等于 `year{}`。 [year.pass.cpp 第 30 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ym/time.cal.ym.members/year.pass.cpp#L30)

<a id="read-3bd487b6a69f28"></a> `ym0.day() == day{}`。该模板的必要谓词：`ym0.day()` 必须等于 `day{}`。 [ctor.pass.cpp 第 45 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymd/time.cal.ymd.members/ctor.pass.cpp#L45)

<a id="read-eb69e3cc1a986e"></a> `ym0.index() == 0`。该模板的必要谓词：`ym0.index()` 必须等于 `0`。 [ctor.pass.cpp 第 50 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwd/time.cal.ymwd.members/ctor.pass.cpp#L50)

<a id="read-8e54e17e1aa28e"></a> `ym0.month() == month{}`。该模板的必要谓词：`ym0.month()` 必须等于 `month{}`。 [ctor.pass.cpp 第 44 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymd/time.cal.ymd.members/ctor.pass.cpp#L44)

<a id="read-5f31b75d9c1774"></a> `ym0.month() == month{}`。该模板的必要谓词：`ym0.month()` 必须等于 `month{}`。 [ctor.pass.cpp 第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwd/time.cal.ymwd.members/ctor.pass.cpp#L48)

<a id="read-6b77774da597aa"></a> `ym0.month() == month{}`。该模板的必要谓词：`ym0.month()` 必须等于 `month{}`。 [ctor.pass.cpp 第 38 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ym/time.cal.ym.members/ctor.pass.cpp#L38)

<a id="read-b9a82b71835aa2"></a> `ym0.weekday() == weekday{}`。该模板的必要谓词：`ym0.weekday()` 必须等于 `weekday{}`。 [ctor.pass.cpp 第 49 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwd/time.cal.ymwd.members/ctor.pass.cpp#L49)

<a id="read-05c7c2a6206f77"></a> `ym0.weekday_indexed() == weekday_indexed{}`。该模板的必要谓词：`ym0.weekday_indexed()` 必须等于 `weekday_indexed{}`。 [ctor.pass.cpp 第 51 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwd/time.cal.ymwd.members/ctor.pass.cpp#L51)

<a id="read-b1a7b428bbbe93"></a> `ym0.year() == year{}`。该模板的必要谓词：`ym0.year()` 必须等于 `year{}`。 [ctor.pass.cpp 第 43 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymd/time.cal.ymd.members/ctor.pass.cpp#L43)

<a id="read-9b19e7b2d30a54"></a> `ym0.year() == year{}`。该模板的必要谓词：`ym0.year()` 必须等于 `year{}`。 [ctor.pass.cpp 第 47 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwd/time.cal.ymwd.members/ctor.pass.cpp#L47)

<a id="read-201ecc91b680eb"></a> `ym0.year() == year{}`。该模板的必要谓词：`ym0.year()` 必须等于 `year{}`。 [ctor.pass.cpp 第 37 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ym/time.cal.ym.members/ctor.pass.cpp#L37)

<a id="read-9050c8de30233c"></a> `ym1.day() == day{12}`。该模板的必要谓词：`ym1.day()` 必须等于 `day{12}`。 [ctor.pass.cpp 第 51 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymd/time.cal.ymd.members/ctor.pass.cpp#L51)

<a id="read-da234f705dc487"></a> `ym1.index() == 1`。该模板的必要谓词：`ym1.index()` 必须等于 `1`。 [ctor.pass.cpp 第 58 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwd/time.cal.ymwd.members/ctor.pass.cpp#L58)

<a id="read-c07aba4e85e713"></a> `ym1.month() == January`。该模板的必要谓词：`ym1.month()` 必须等于 `January`。 [ctor.pass.cpp 第 50 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymd/time.cal.ymd.members/ctor.pass.cpp#L50)

<a id="read-66d8714c6e601f"></a> `ym1.month() == January`。该模板的必要谓词：`ym1.month()` 必须等于 `January`。 [ctor.pass.cpp 第 45 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwdlast/time.cal.ymwdlast.members/ctor.pass.cpp#L45)

<a id="read-c725da097ae2e7"></a> `ym1.month() == January`。该模板的必要谓词：`ym1.month()` 必须等于 `January`。 [ctor.pass.cpp 第 56 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwd/time.cal.ymwd.members/ctor.pass.cpp#L56)

<a id="read-93407ea3e0140e"></a> `ym1.month() == cuda::std::chrono::January`。该模板的必要谓词：`ym1.month()` 必须等于 `cuda::std::chrono::January`。 [ctor.pass.cpp 第 43 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ym/time.cal.ym.members/ctor.pass.cpp#L43)

<a id="read-647bc0cc9666fb"></a> `ym1.weekday() == Tuesday`。该模板的必要谓词：`ym1.weekday()` 必须等于 `Tuesday`。 [ctor.pass.cpp 第 46 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwdlast/time.cal.ymwdlast.members/ctor.pass.cpp#L46)

<a id="read-be6e28b5f61e92"></a> `ym1.weekday() == Tuesday`。该模板的必要谓词：`ym1.weekday()` 必须等于 `Tuesday`。 [ctor.pass.cpp 第 57 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwd/time.cal.ymwd.members/ctor.pass.cpp#L57)

<a id="read-8c5c9e05faadcf"></a> `ym1.weekday_indexed() == weekday_indexed{Tuesday, 1}`。该模板的必要谓词：`ym1.weekday_indexed()` 必须等于 `weekday_indexed{Tuesday, 1}`。 [ctor.pass.cpp 第 59 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwd/time.cal.ymwd.members/ctor.pass.cpp#L59)

<a id="read-378a35e0222559"></a> `ym1.weekday_last() == weekday_last{Tuesday}`。该模板的必要谓词：`ym1.weekday_last()` 必须等于 `weekday_last{Tuesday}`。 [ctor.pass.cpp 第 47 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwdlast/time.cal.ymwdlast.members/ctor.pass.cpp#L47)

<a id="read-85224f670f5b10"></a> `ym1.year() == year{2018}`。该模板的必要谓词：`ym1.year()` 必须等于 `year{2018}`。 [ctor.pass.cpp 第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ym/time.cal.ym.members/ctor.pass.cpp#L42)

<a id="read-15d260f5f1e1df"></a> `ym1.year() == year{2019}`。该模板的必要谓词：`ym1.year()` 必须等于 `year{2019}`。 [ctor.pass.cpp 第 49 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymd/time.cal.ymd.members/ctor.pass.cpp#L49)

<a id="read-d1a693960439e3"></a> `ym1.year() == year{2019}`。该模板的必要谓词：`ym1.year()` 必须等于 `year{2019}`。 [ctor.pass.cpp 第 44 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwdlast/time.cal.ymwdlast.members/ctor.pass.cpp#L44)

<a id="read-a54ede1de0a242"></a> `ym1.year() == year{2019}`。该模板的必要谓词：`ym1.year()` 必须等于 `year{2019}`。 [ctor.pass.cpp 第 55 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwd/time.cal.ymwd.members/ctor.pass.cpp#L55)

<a id="read-33acbec1fc5c23"></a> `ym2.month() == month{}`。该模板的必要谓词：`ym2.month()` 必须等于 `month{}`。 [ctor.pass.cpp 第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ym/time.cal.ym.members/ctor.pass.cpp#L48)

<a id="read-a2636933b0bcd5"></a> `ym2.year() == year{2018}`。该模板的必要谓词：`ym2.year()` 必须等于 `year{2018}`。 [ctor.pass.cpp 第 47 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ym/time.cal.ym.members/ctor.pass.cpp#L47)

<a id="read-9be76fad584364"></a> `ymd.day() == day{1}`。该模板的必要谓词：`ymd.day()` 必须等于 `day{1}`。 [ctor.local_days.pass.cpp 第 53 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymd/time.cal.ymd.members/ctor.local_days.pass.cpp#L53)

<a id="read-24bd8fe70fdfcb"></a> `ymd.day() == day{1}`。该模板的必要谓词：`ymd.day()` 必须等于 `day{1}`。 [ctor.sys_days.pass.cpp 第 52 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymd/time.cal.ymd.members/ctor.sys_days.pass.cpp#L52)

<a id="read-b84f88c438a267"></a> `ymd.day() == day{29}`。该模板的必要谓词：`ymd.day()` 必须等于 `day{29}`。 [ctor.year_month_day_last.pass.cpp 第 65 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymd/time.cal.ymd.members/ctor.year_month_day_last.pass.cpp#L65)

<a id="read-f9fe360f9489aa"></a> `ymd.day() == day{2}`。该模板的必要谓词：`ymd.day()` 必须等于 `day{2}`。 [ctor.local_days.pass.cpp 第 65 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymd/time.cal.ymd.members/ctor.local_days.pass.cpp#L65)

<a id="read-c4fb321917f3a1"></a> `ymd.day() == day{2}`。该模板的必要谓词：`ymd.day()` 必须等于 `day{2}`。 [ctor.sys_days.pass.cpp 第 64 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymd/time.cal.ymd.members/ctor.sys_days.pass.cpp#L64)

<a id="read-486d8675268e4e"></a> `ymd.day() == day{30}`。该模板的必要谓词：`ymd.day()` 必须等于 `day{30}`。 [ctor.year_month_day_last.pass.cpp 第 55 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymd/time.cal.ymd.members/ctor.year_month_day_last.pass.cpp#L55)

<a id="read-974194d74933a9"></a> `ymd.day() == day{31}`。该模板的必要谓词：`ymd.day()` 必须等于 `day{31}`。 [ctor.year_month_day_last.pass.cpp 第 45 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymd/time.cal.ymd.members/ctor.year_month_day_last.pass.cpp#L45)

<a id="read-95896a15e313df"></a> `ymd.month() == February`。该模板的必要谓词：`ymd.month()` 必须等于 `February`。 [ctor.local_days.pass.cpp 第 64 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymd/time.cal.ymd.members/ctor.local_days.pass.cpp#L64)

<a id="read-43aee0b8374c41"></a> `ymd.month() == February`。该模板的必要谓词：`ymd.month()` 必须等于 `February`。 [ctor.sys_days.pass.cpp 第 63 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymd/time.cal.ymd.members/ctor.sys_days.pass.cpp#L63)

<a id="read-eeb32b29193f00"></a> `ymd.month() == January`。该模板的必要谓词：`ymd.month()` 必须等于 `January`。 [ctor.local_days.pass.cpp 第 52 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymd/time.cal.ymd.members/ctor.local_days.pass.cpp#L52)

<a id="read-e09694c4625229"></a> `ymd.month() == January`。该模板的必要谓词：`ymd.month()` 必须等于 `January`。 [ctor.sys_days.pass.cpp 第 51 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymd/time.cal.ymd.members/ctor.sys_days.pass.cpp#L51)

<a id="read-78b652d76ca08e"></a> `ymd.month() == month{1}`。该模板的必要谓词：`ymd.month()` 必须等于 `month{1}`。 [ctor.year_month_day_last.pass.cpp 第 44 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymd/time.cal.ymd.members/ctor.year_month_day_last.pass.cpp#L44)

<a id="read-2eedcdd3afba1a"></a> `ymd.month() == month{2}`。该模板的必要谓词：`ymd.month()` 必须等于 `month{2}`。 [ctor.year_month_day_last.pass.cpp 第 64 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymd/time.cal.ymd.members/ctor.year_month_day_last.pass.cpp#L64)

<a id="read-11566c4ee2f802"></a> `ymd.month() == month{4}`。该模板的必要谓词：`ymd.month()` 必须等于 `month{4}`。 [ctor.year_month_day_last.pass.cpp 第 54 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymd/time.cal.ymd.members/ctor.year_month_day_last.pass.cpp#L54)

<a id="read-c7bc986a906864"></a> `ymd.year() == year{1940}`。该模板的必要谓词：`ymd.year()` 必须等于 `year{1940}`。 [ctor.local_days.pass.cpp 第 75 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymd/time.cal.ymd.members/ctor.local_days.pass.cpp#L75)

<a id="read-48e25e88ec4033"></a> `ymd.year() == year{1940}`。该模板的必要谓词：`ymd.year()` 必须等于 `year{1940}`。 [ctor.sys_days.pass.cpp 第 74 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymd/time.cal.ymd.members/ctor.sys_days.pass.cpp#L74)

<a id="read-44e76043035d6a"></a> `ymd.year() == year{1970}`。该模板的必要谓词：`ymd.year()` 必须等于 `year{1970}`。 [ctor.year_month_day_last.pass.cpp 第 53 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymd/time.cal.ymd.members/ctor.year_month_day_last.pass.cpp#L53)

<a id="read-a3fc4aa31a9dad"></a> `ymd.year() == year{1970}`。该模板的必要谓词：`ymd.year()` 必须等于 `year{1970}`。 [ctor.local_days.pass.cpp 第 51 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymd/time.cal.ymd.members/ctor.local_days.pass.cpp#L51)

<a id="read-8c9fe7da86de46"></a> `ymd.year() == year{1970}`。该模板的必要谓词：`ymd.year()` 必须等于 `year{1970}`。 [ctor.sys_days.pass.cpp 第 50 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymd/time.cal.ymd.members/ctor.sys_days.pass.cpp#L50)

<a id="read-1096145527e172"></a> `ymd.year() == year{2000}`。该模板的必要谓词：`ymd.year()` 必须等于 `year{2000}`。 [ctor.year_month_day_last.pass.cpp 第 63 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymd/time.cal.ymd.members/ctor.year_month_day_last.pass.cpp#L63)

<a id="read-df76fb2f638ccd"></a> `ymd.year() == year{2000}`。该模板的必要谓词：`ymd.year()` 必须等于 `year{2000}`。 [ctor.local_days.pass.cpp 第 63 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymd/time.cal.ymd.members/ctor.local_days.pass.cpp#L63)

<a id="read-9fcdfc552dd28b"></a> `ymd.year() == year{2000}`。该模板的必要谓词：`ymd.year()` 必须等于 `year{2000}`。 [ctor.sys_days.pass.cpp 第 62 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymd/time.cal.ymd.members/ctor.sys_days.pass.cpp#L62)

<a id="read-c5c706e87cdd1c"></a> `ymd.year() == year{2019}`。该模板的必要谓词：`ymd.year()` 必须等于 `year{2019}`。 [ctor.year_month_day_last.pass.cpp 第 43 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymd/time.cal.ymd.members/ctor.year_month_day_last.pass.cpp#L43)

<a id="read-dc51706a8458a8"></a> `ymdl0.month() == month{}`。该模板的必要谓词：`ymdl0.month()` 必须等于 `month{}`。 [ctor.pass.cpp 第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymdlast/time.cal.ymdlast.members/ctor.pass.cpp#L42)

<a id="read-c931eef51c7573"></a> `ymdl0.month_day_last() == month_day_last{month{}}`。该模板的必要谓词：`ymdl0.month_day_last()` 必须等于 `month_day_last{month{}}`。 [ctor.pass.cpp 第 43 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymdlast/time.cal.ymdlast.members/ctor.pass.cpp#L43)

<a id="read-8a0e45c6f4d996"></a> `ymdl0.year() == year{}`。该模板的必要谓词：`ymdl0.year()` 必须等于 `year{}`。 [ctor.pass.cpp 第 41 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymdlast/time.cal.ymdlast.members/ctor.pass.cpp#L41)

<a id="read-64b8647b8bfba2"></a> `ymdl1.month() == January`。该模板的必要谓词：`ymdl1.month()` 必须等于 `January`。 [ctor.pass.cpp 第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymdlast/time.cal.ymdlast.members/ctor.pass.cpp#L48)

<a id="read-6be6cd3a7cf6e0"></a> `ymdl1.month_day_last() == month_day_last{January}`。该模板的必要谓词：`ymdl1.month_day_last()` 必须等于 `month_day_last{January}`。 [ctor.pass.cpp 第 49 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymdlast/time.cal.ymdlast.members/ctor.pass.cpp#L49)

<a id="read-9b13198b440e67"></a> `ymdl1.year() == year{2019}`。该模板的必要谓词：`ymdl1.year()` 必须等于 `year{2019}`。 [ctor.pass.cpp 第 47 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymdlast/time.cal.ymdlast.members/ctor.pass.cpp#L47)

<a id="read-157debf3ef953d"></a> `ymwd == year_month_weekday{local_days{ymwd}}`。该模板的必要谓词：`ymwd` 必须等于 `year_month_weekday{local_days{ymwd}}`。 [ctor.local_days.pass.cpp 第 57 行等 3 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwd/time.cal.ymwd.members/ctor.local_days.pass.cpp#L57)

<a id="read-3ded3cce17aa6a"></a> `ymwd == year_month_weekday{sys_days{ymwd}}`。该模板的必要谓词：`ymwd` 必须等于 `year_month_weekday{sys_days{ymwd}}`。 [ctor.sys_days.pass.cpp 第 55 行等 3 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwd/time.cal.ymwd.members/ctor.sys_days.pass.cpp#L55)

<a id="read-16db6ea70c5bdc"></a> `ymwd.index() == 1`。该模板的必要谓词：`ymwd.index()` 必须等于 `1`。 [ctor.sys_days.pass.cpp 第 53 行等 3 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwd/time.cal.ymwd.members/ctor.sys_days.pass.cpp#L53)

<a id="read-7c8092fd01c436"></a> `ymwd.index() == 1`。该模板的必要谓词：`ymwd.index()` 必须等于 `1`。 [ctor.local_days.pass.cpp 第 55 行等 3 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwd/time.cal.ymwd.members/ctor.local_days.pass.cpp#L55)

<a id="read-d556c6abe30acd"></a> `ymwd.month() == February`。该模板的必要谓词：`ymwd.month()` 必须等于 `February`。 [ctor.sys_days.pass.cpp 第 66 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwd/time.cal.ymwd.members/ctor.sys_days.pass.cpp#L66)

<a id="read-8bcb6546e4acf7"></a> `ymwd.month() == February`。该模板的必要谓词：`ymwd.month()` 必须等于 `February`。 [ctor.local_days.pass.cpp 第 69 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwd/time.cal.ymwd.members/ctor.local_days.pass.cpp#L69)

<a id="read-6a557e5fd0824f"></a> `ymwd.month() == January`。该模板的必要谓词：`ymwd.month()` 必须等于 `January`。 [ctor.sys_days.pass.cpp 第 51 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwd/time.cal.ymwd.members/ctor.sys_days.pass.cpp#L51)

<a id="read-6c2c8cb8f65b84"></a> `ymwd.month() == January`。该模板的必要谓词：`ymwd.month()` 必须等于 `January`。 [ctor.local_days.pass.cpp 第 53 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwd/time.cal.ymwd.members/ctor.local_days.pass.cpp#L53)

<a id="read-6f217e53ab94a6"></a> `ymwd.weekday() == Thursday`。该模板的必要谓词：`ymwd.weekday()` 必须等于 `Thursday`。 [ctor.sys_days.pass.cpp 第 52 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwd/time.cal.ymwd.members/ctor.sys_days.pass.cpp#L52)

<a id="read-bd89d31f8ec6fc"></a> `ymwd.weekday() == Thursday`。该模板的必要谓词：`ymwd.weekday()` 必须等于 `Thursday`。 [ctor.local_days.pass.cpp 第 54 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwd/time.cal.ymwd.members/ctor.local_days.pass.cpp#L54)

<a id="read-68ba0d06761a32"></a> `ymwd.weekday() == Tuesday`。该模板的必要谓词：`ymwd.weekday()` 必须等于 `Tuesday`。 [ctor.sys_days.pass.cpp 第 82 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwd/time.cal.ymwd.members/ctor.sys_days.pass.cpp#L82)

<a id="read-b073b8a499f307"></a> `ymwd.weekday() == Tuesday`。该模板的必要谓词：`ymwd.weekday()` 必须等于 `Tuesday`。 [ctor.local_days.pass.cpp 第 85 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwd/time.cal.ymwd.members/ctor.local_days.pass.cpp#L85)

<a id="read-d1495a008d4d3d"></a> `ymwd.weekday() == Wednesday`。该模板的必要谓词：`ymwd.weekday()` 必须等于 `Wednesday`。 [ctor.sys_days.pass.cpp 第 67 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwd/time.cal.ymwd.members/ctor.sys_days.pass.cpp#L67)

<a id="read-b3045528b12e65"></a> `ymwd.weekday() == Wednesday`。该模板的必要谓词：`ymwd.weekday()` 必须等于 `Wednesday`。 [ctor.local_days.pass.cpp 第 70 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwd/time.cal.ymwd.members/ctor.local_days.pass.cpp#L70)

<a id="read-c425d9e8733dc1"></a> `ymwd.weekday_indexed() == weekday_indexed{Thursday, 1}`。该模板的必要谓词：`ymwd.weekday_indexed()` 必须等于 `weekday_indexed{Thursday, 1}`。 [ctor.sys_days.pass.cpp 第 54 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwd/time.cal.ymwd.members/ctor.sys_days.pass.cpp#L54)

<a id="read-968f0cc6f5dee3"></a> `ymwd.weekday_indexed() == weekday_indexed{Thursday, 1}`。该模板的必要谓词：`ymwd.weekday_indexed()` 必须等于 `weekday_indexed{Thursday, 1}`。 [ctor.local_days.pass.cpp 第 56 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwd/time.cal.ymwd.members/ctor.local_days.pass.cpp#L56)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)
