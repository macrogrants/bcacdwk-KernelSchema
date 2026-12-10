# PORTABLE · 读具名调用的输入（48）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-f211356c56dd34"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [merge_by_key.cu 第 102 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L102)

<a id="read-80f4326cecb5ec"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [merge_by_key.cu 第 103 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L103)

<a id="read-1495e361361d6e"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [min_element.cu 第 87 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/min_element.cu#L87)

<a id="read-08863f0098ae48"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [count.cu 第 102 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/count.cu#L102)

<a id="read-d70a37a63395e4"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [reduce.cu 第 62 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L62)

<a id="read-1570d59520a27a"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [find.cu 第 53 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/find.cu#L53)

<a id="read-908b66d5133d2a"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [find.cu 第 105 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/find.cu#L105)

<a id="read-e4872227927225"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [find.cu 第 157 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/find.cu#L157)

<a id="read-4e713bf625d515"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [remove.cu 第 76 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L76)

<a id="read-299f8abd473cf6"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [remove.cu 第 131 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L131)

<a id="read-5a97184f209112"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [remove.cu 第 183 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L183)

<a id="read-522539befdfbce"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [remove.cu 第 235 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L235)

<a id="read-5a2cf470a750e0"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [remove.cu 第 290 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L290)

<a id="read-05d980004dbe1e"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [remove.cu 第 346 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L346)

<a id="read-b82f8a47492e0d"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [remove.cu 第 347 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L347)

<a id="read-fe9efa7466549b"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [remove.cu 第 348 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L348)

<a id="read-932e81a35a8074"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [remove.cu 第 349 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L349)

<a id="read-1219a983928ec2"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [stable_sort_by_key.cu 第 35 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_by_key.cu#L35)

<a id="read-6f1ca702df94d6"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [set_difference.cu 第 41 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference.cu#L41)

<a id="read-8eb7a045681083"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [set_difference.cu 第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference.cu#L42)

<a id="read-8e823789469c62"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [set_difference.cu 第 43 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference.cu#L43)

<a id="read-64990615501cf6"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [set_difference.cu 第 44 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference.cu#L44)

<a id="read-a64c1300ddf11f"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [set_difference.cu 第 45 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference.cu#L45)

<a id="read-32aef31bf6526d"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [minmax_element.cu 第 95 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/minmax_element.cu#L95)

<a id="read-834c22eb270bb5"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [inner_product.cu 第 53 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/inner_product.cu#L53)

<a id="read-eb328d6ca4ae9f"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [binary_search_vector.cu 第 96 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector.cu#L96)

<a id="read-23e6bf457f4d82"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [binary_search_vector.cu 第 98 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector.cu#L98)

<a id="read-b9698805b1058c"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [binary_search_vector.cu 第 100 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector.cu#L100)

<a id="read-131aa082c1fd7d"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [binary_search_vector.cu 第 176 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector.cu#L176)

<a id="read-cb876e4d15a7e1"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [binary_search_vector.cu 第 178 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector.cu#L178)

<a id="read-fd0967f4e55e51"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [binary_search_vector.cu 第 180 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector.cu#L180)

<a id="read-80872f4fe32a60"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [binary_search_vector.cu 第 252 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector.cu#L252)

<a id="read-c731c44b2d529b"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [binary_search_vector.cu 第 254 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector.cu#L254)

<a id="read-9734ed49db7b86"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [binary_search_vector.cu 第 256 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector.cu#L256)

<a id="read-6af0a191af73ce"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [tabulate.cu 第 35 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tabulate.cu#L35)

<a id="read-1eadcc97ef8b56"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [generate.cu 第 71 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/generate.cu#L71)

<a id="read-6f3043a51fa8e7"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [generate.cu 第 156 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/generate.cu#L156)

<a id="read-aca911dc94429e"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [catch2_test_transform.cu 第 60 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L60)

<a id="read-6cbe1bbfd010d2"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [catch2_test_transform.cu 第 113 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L113)

<a id="read-b86e6611ad2ec7"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [catch2_test_transform.cu 第 114 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L114)

<a id="read-7d5033a199b569"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [catch2_test_transform.cu 第 115 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L115)

<a id="read-9be4045c28d01c"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [catch2_test_transform.cu 第 116 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L116)

<a id="read-7f5dc6b9521ca4"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [catch2_test_transform.cu 第 179 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L179)

<a id="read-812a7ac03ebaf0"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [catch2_test_transform.cu 第 235 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L235)

<a id="read-ef80eece13ad0d"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [catch2_test_transform.cu 第 236 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L236)

<a id="read-01c1505bde2695"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [catch2_test_transform.cu 第 237 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L237)

<a id="read-7df6323caa51c4"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [catch2_test_transform.cu 第 238 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L238)

<a id="read-1c92ec90c681f5"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [catch2_test_transform.cu 第 327 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L327)

<a id="read-f35ac905652398"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [catch2_test_transform.cu 第 328 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L328)

<a id="read-35ec8a5985a9b7"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [catch2_test_transform.cu 第 329 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L329)

<a id="read-b56e5fcef14060"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [catch2_test_transform.cu 第 330 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L330)

<a id="read-9cb9b48c8e3758"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [catch2_test_transform.cu 第 331 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L331)

<a id="read-357496b866912e"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [scan.cu 第 134 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L134)

<a id="read-8a2dbda4bd77aa"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [scan.cu 第 170 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L170)

<a id="read-0cc08bc1067a16"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [scan_by_key.inclusive.cu 第 71 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.inclusive.cu#L71)

<a id="read-008dbe23d1cf4c"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [scan_by_key.inclusive.cu 第 72 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.inclusive.cu#L72)

<a id="read-f9fb66ad2bcadc"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [scan_by_key.inclusive.cu 第 73 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.inclusive.cu#L73)

<a id="read-d14c5531242a54"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [scan_by_key.inclusive.cu 第 74 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.inclusive.cu#L74)

<a id="read-63a40b7a6f4e63"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [unique.cu 第 39 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unique.cu#L39)

<a id="read-7ad9d12cbe47fb"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [unique.cu 第 75 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unique.cu#L75)

<a id="read-dfe9544e981fb2"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [unique.cu 第 111 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unique.cu#L111)

<a id="read-ecc2c4fffcef03"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.end()`。模板选择 `my_tag`。 [gather.cu 第 67 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/gather.cu#L67)

<a id="read-33f88e028f74d4"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.end()`。模板选择 `my_tag`。 [gather.cu 第 204 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/gather.cu#L204)

<a id="read-221a9f97464a1c"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.end()`。模板选择 `my_tag`。 [binary_search_vector.cu 第 97 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector.cu#L97)

<a id="read-78c51fafa54a4d"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.end()`。模板选择 `my_tag`。 [binary_search_vector.cu 第 99 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector.cu#L99)

<a id="read-3ced901b2d4c5d"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.end()`。模板选择 `my_tag`。 [binary_search_vector.cu 第 177 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector.cu#L177)

<a id="read-8bcd74b01223ea"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.end()`。模板选择 `my_tag`。 [binary_search_vector.cu 第 179 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector.cu#L179)

<a id="read-44cd05ac97100b"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.end()`。模板选择 `my_tag`。 [binary_search_vector.cu 第 253 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector.cu#L253)

<a id="read-26b5e364622ce9"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.end()`。模板选择 `my_tag`。 [binary_search_vector.cu 第 255 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector.cu#L255)

<a id="read-696827a919cd92"></a> `thrust::scatter`。按索引把输入各项写入输出。实际传入 `c2h::device_policy, begin, end, indices.cbegin(), in_keys.begin()`。 [catch2_test_device_radix_sort_keys.cu 第 191 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_keys.cu#L191)

<a id="read-34e83845245cf1"></a> `thrust::scatter`。按索引把输入各项写入输出。实际传入 `c2h::device_policy, begin, end, indices.cbegin(), in_keys.begin()`。 [catch2_test_device_radix_sort_keys.cu 第 250 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_keys.cu#L250)

<a id="read-bfecf94382dc2b"></a> `thrust::scatter`。按索引把输入各项写入输出。实际传入 `device_result_it, device_result_it + static_cast<T>(total_length), device_result_it, unpermuted.begin()`。 [shuffle.cu 第 156 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/shuffle.cu#L156)

<a id="read-a0899e36fdb604"></a> `thrust::scatter`。按索引把输入各项写入输出。实际传入 `exec, first, first + n, thrust::make_transform_iterator(first, bucket_functor<RadixBits, KeyType>(bit_shift, histogram)), result`。 [stable_radix_sort.h 第 181 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/sequential/stable_radix_sort.h#L181)

<a id="read-c1d3b6703615c8"></a> `thrust::scatter`。按索引把输入各项写入输出。实际传入 `sizes.begin(), sizes.end(), map.begin(), offsets.begin()`。 [memcpy.cu 第 135 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/copy/memcpy.cu#L135)

<a id="read-8fc8a311a860bc"></a> `thrust::sequence`。从 init 按步长填充序列。实际传入 `A.begin(), A.end(), 1`。 [transform_input_output_iterator.cu 第 76 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/transform_input_output_iterator.cu#L76)

<a id="read-f82e08dcf4dce1"></a> `thrust::sequence`。从 init 按步长填充序列。实际传入 `B.begin(), B.end(), 5`。 [transform_input_output_iterator.cu 第 77 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/transform_input_output_iterator.cu#L77)

<a id="read-009bce38afc9f0"></a> `thrust::sequence`。从 init 按步长填充序列。实际传入 `c2h::device_policy, key_ranks.begin(), key_ranks.end()`。 [catch2_test_device_merge_sort.cu 第 189 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L189)

<a id="read-ac121b8647a1da"></a> `thrust::sequence`。从 init 按步长填充序列。实际传入 `d_input.begin(), d_input.end(), 0`。 [catch2_test_device_copy_mdspan.cu 第 39 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_mdspan.cu#L39)

<a id="read-76a91947bb54f8"></a> `thrust::sequence`。从 init 按步长填充序列。实际传入 `d_input.begin(), d_input.end(), 0`。 [catch2_test_device_copy_mdspan.cu 第 66 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_mdspan.cu#L66)

<a id="read-001d76a3103905"></a> `thrust::sequence`。从 init 按步长填充序列。实际传入 `d_input.begin(), d_input.end(), 0`。 [catch2_test_device_copy_mdspan.cu 第 94 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_mdspan.cu#L94)

<a id="read-18f04677bc8338"></a> `thrust::sequence`。从 init 按步长填充序列。实际传入 `d_input.begin(), d_input.end(), 0`。 [catch2_test_device_copy_mdspan.cu 第 128 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_mdspan.cu#L128)

<a id="read-864aeba7e54eeb"></a> `thrust::sequence`。从 init 按步长填充序列。实际传入 `data.begin(), data.end(), 0`。 [shuffle.cu 第 221 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/shuffle.cu#L221)

<a id="read-36db082880e36b"></a> `thrust::sequence`。从 init 按步长填充序列。实际传入 `device_result.begin(), device_result.end(), T{}`。 [shuffle.cu 第 115 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/shuffle.cu#L115)

<a id="read-befbd85125c34b"></a> `thrust::sequence`。从 init 按步长填充序列。实际传入 `host.begin(), host.end(), 0`。 [universal_memory.cu 第 125 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/universal_memory.cu#L125)

<a id="read-a6399875c31cf4"></a> `thrust::sequence`。从 init 按步长填充序列。实际传入 `host.begin(), host.end(), 0`。 [universal_memory.cu 第 143 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/universal_memory.cu#L143)

<a id="read-371b775702de20"></a> `thrust::sequence`。从 init 按步长填充序列。实际传入 `host_result.begin(), host_result.end(), T{}`。 [shuffle.cu 第 114 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/shuffle.cu#L114)

<a id="read-a06aaa948d0f0f"></a> `thrust::sequence`。从 init 按步长填充序列。实际传入 `levels.begin(), levels.end(), lower_level, step`。 [range.cu 第 59 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/histogram/range.cu#L59)

<a id="read-4ccb6e8eefd035"></a> `thrust::sequence`。从 init 按步长填充序列。实际传入 `levels_r.begin(), levels_r.end(), lower_level, step`。 [range.cu 第 61 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/histogram/multi/range.cu#L61)

<a id="read-7050cee19d2099"></a> `thrust::sequence`。从 init 按步长填充序列。实际传入 `map.begin(), map.end()`。 [memcpy.cu 第 131 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/copy/memcpy.cu#L131)

<a id="read-5bf4a20749190e"></a> `thrust::sequence`。从 init 按步长填充序列。实际传入 `sequence.begin(), sequence.end(), T(0)`。 [shuffle.cu 第 270 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/shuffle.cu#L270)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
