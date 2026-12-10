# PORTABLE · 算法实参和分发对象（49）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-3c6cc73ae095ab7"></a> `operator()`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_data.begin(), h_iter`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L216)

<a id="operand-d800cd13fea78bb"></a> `operator()`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_iter, h_data.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L217)

<a id="operand-8b4bbbf9e2333ea"></a> `operator()`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `d_data.begin(), d_iter`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L218)

<a id="operand-89781521d23e419"></a> `operator()`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `d_iter, d_data.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L219)

<a id="operand-fbdb3f1c59b8a9c"></a> `operator()`。按谓词划分输入范围。实参 `h_data.begin(), h_data.end(), h_stencil.begin(), is_even<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L250)

<a id="operand-79c1b58b36d7dd5"></a> `operator()`。按谓词划分输入范围。实参 `d_data.begin(), d_data.end(), d_stencil.begin(), is_even<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L252)

<a id="operand-09b597dec3513ce"></a> `operator()`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_data.begin(), h_iter`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L254)

<a id="operand-d8b2fc1e800e45e"></a> `operator()`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_iter, h_data.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L255)

<a id="operand-578202ac9835a92"></a> `operator()`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `d_data.begin(), d_iter`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L256)

<a id="operand-9714a92db660141"></a> `operator()`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `d_iter, d_data.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L257)

<a id="operand-c2863495c7d6f3c"></a> `operator()`。统计满足谓词的输入数。实参 `h_data.begin(), h_data.end(), is_even<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L274)

<a id="operand-ce8f3809884b043"></a> `operator()`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_true_results.begin(), h_true_results.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L294)

<a id="operand-68c1599d653c98e"></a> `operator()`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `d_true_results.begin(), d_true_results.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L295)

<a id="operand-6db4e5be01c3b31"></a> `operator()`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_false_results.begin(), h_false_results.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L301)

<a id="operand-d59fbe0e3fbebaa"></a> `operator()`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `d_false_results.begin(), d_false_results.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L302)

<a id="operand-8bc820ca8dbad69"></a> `operator()`。统计满足谓词的输入数。实参 `h_data.begin(), h_data.end(), is_even<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L319)

<a id="operand-6e40e6bd6366893"></a> `operator()`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_true_results.begin(), h_true_results.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L339)

<a id="operand-69201dfedce4473"></a> `operator()`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `d_true_results.begin(), d_true_results.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L340)

<a id="operand-4041354ab7914b6"></a> `operator()`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_false_results.begin(), h_false_results.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L346)

<a id="operand-ff3365db8a9cc7f"></a> `operator()`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `d_false_results.begin(), d_false_results.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L347)

<a id="operand-b1785873bf451fb"></a> `operator()`。统计满足谓词的输入数。实参 `h_stencil.begin(), h_stencil.end(), is_even<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L364)

<a id="operand-4d94f61a0067ed6"></a> `operator()`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_true_results.begin(), h_true_results.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L384)

<a id="operand-b5b891f61e6de6f"></a> `operator()`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `d_true_results.begin(), d_true_results.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L385)

<a id="operand-58a3aa239a777b1"></a> `operator()`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_false_results.begin(), h_false_results.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L391)

<a id="operand-c5d10373f89a3f4"></a> `operator()`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `d_false_results.begin(), d_false_results.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L392)

<a id="operand-1feb106c45a9737"></a> `operator()`。统计满足谓词的输入数。实参 `h_data.begin(), h_data.end(), is_even<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L407)

<a id="operand-634b654f603a186"></a> `operator()`。统计满足谓词的输入数。实参 `h_stencil.begin(), h_stencil.end(), is_even<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L481)

<a id="operand-927a7851c63830e"></a> `operator()`。统计满足谓词的输入数。实参 `h_data.begin(), h_data.end(), is_even<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L626)

<a id="operand-d7a976c8bfa7f4b"></a> `operator()`。统计满足谓词的输入数。实参 `h_data.begin(), h_data.end(), is_even<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L665)

<a id="operand-43a3b74b0406bfb"></a> `operator()`。统计满足谓词的输入数。实参 `h_stencil.begin(), h_stencil.end(), is_even<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L740)

<a id="operand-53a3a5a0d26b42c"></a> `operator()`。以当前初始值和运算归约输入范围。实参 `h_data.begin(), h_data.end(), init`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L78)

<a id="operand-76b03de40018458"></a> `operator()`。以当前初始值和运算归约输入范围。实参 `d_data.begin(), d_data.end(), init`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L79)

<a id="operand-7e6b44cf65996f4"></a> `operator()`。以当前初始值和运算归约输入范围。实参 `h_data.begin(), h_data.end(), init, plus_mod_10<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L121)

<a id="operand-0833c3cc40f45a9"></a> `operator()`。以当前初始值和运算归约输入范围。实参 `d_data.begin(), d_data.end(), init, plus_mod_10<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L122)

<a id="operand-3e6637bda8f8000"></a> `operator()`。将范围内元素按逆序排列。实参 `h_data.begin(), h_data.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reverse.cu#L124)

<a id="operand-c39c44072ff8666"></a> `operator()`。将范围内元素按逆序排列。实参 `d_data.begin(), d_data.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reverse.cu#L125)

<a id="operand-238d62cef7cc0be"></a> `operator()`。做包含当前位置元素的前缀扫描。实参 `h_input.begin(), h_input.end(), h_output.begin(), cuda::maximum<T>{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L287)

<a id="operand-830c27d2ebfbc2e"></a> `operator()`。做包含当前位置元素的前缀扫描。实参 `d_input.begin(), d_input.end(), d_output.begin(), cuda::maximum<T>{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L288)

<a id="operand-bdc8d34f668e53d"></a> `operator()`。输出当前位置之前元素的累积值，首项取显式或默认初值。实参 `h_input.begin(), h_input.end(), h_output.begin(), T(13), cuda::maximum<T>{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L291)

<a id="operand-65f16ac887521d3"></a> `operator()`。输出当前位置之前元素的累积值，首项取显式或默认初值。实参 `d_input.begin(), d_input.end(), d_output.begin(), T(13), cuda::maximum<T>{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L292)

<a id="operand-c46a994a796f28f"></a> `operator()`。做包含当前位置元素的前缀扫描。实参 `h_input.begin(), h_input.end(), thrust::make_discard_iterator(), cuda::maximum<T>{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L309)

<a id="operand-e09f02d99bfdd86"></a> `operator()`。做包含当前位置元素的前缀扫描。实参 `d_input.begin(), d_input.end(), thrust::make_discard_iterator(), cuda::maximum<T>{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L312)

<a id="operand-68a2f00b5a06c65"></a> `operator()`。输出当前位置之前元素的累积值，首项取显式或默认初值。实参 `h_input.begin(), h_input.end(), thrust::make_discard_iterator(), T(13), cuda::maximum<T>{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L317)

<a id="operand-be411fa0c60fdbc"></a> `operator()`。输出当前位置之前元素的累积值，首项取显式或默认初值。实参 `d_input.begin(), d_input.end(), thrust::make_discard_iterator(), T(13), cuda::maximum<T>{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L320)

<a id="operand-c2d4de8ca72ab13"></a> `operator()`。做包含当前位置元素的前缀扫描。实参 `h_input.begin(), h_input.end(), h_output.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L342)

<a id="operand-7a7bf060f88aa47"></a> `operator()`。做包含当前位置元素的前缀扫描。实参 `d_input.begin(), d_input.end(), d_output.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L343)

<a id="operand-ddb8b8fceaa9331"></a> `operator()`。输出当前位置之前元素的累积值，首项取显式或默认初值。实参 `h_input.begin(), h_input.end(), h_output.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L346)

<a id="operand-9316c444aa295dd"></a> `operator()`。输出当前位置之前元素的累积值，首项取显式或默认初值。实参 `d_input.begin(), d_input.end(), d_output.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L347)

<a id="operand-015f4deea435767"></a> `operator()`。输出当前位置之前元素的累积值，首项取显式或默认初值。实参 `h_input.begin(), h_input.end(), h_output.begin(), (T) 11`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L350)

<a id="operand-917d13119bd68f8"></a> `operator()`。输出当前位置之前元素的累积值，首项取显式或默认初值。实参 `d_input.begin(), d_input.end(), d_output.begin(), (T) 11`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L351)

<a id="operand-bc4a54f2f0a5260"></a> `operator()`。做包含当前位置元素的前缀扫描。实参 `h_output.begin(), h_output.end(), h_output.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L357)

<a id="operand-cb36a14efc2877d"></a> `operator()`。做包含当前位置元素的前缀扫描。实参 `d_output.begin(), d_output.end(), d_output.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L358)

<a id="operand-c83f29d5faff8d0"></a> `operator()`。输出当前位置之前元素的累积值，首项取显式或默认初值。实参 `h_output.begin(), h_output.end(), h_output.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L363)

<a id="operand-c9a954724646722"></a> `operator()`。输出当前位置之前元素的累积值，首项取显式或默认初值。实参 `d_output.begin(), d_output.end(), d_output.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L364)

<a id="operand-474b08f8fe5e0a7"></a> `operator()`。做包含当前位置元素的前缀扫描。实参 `h_input.begin(), h_input.end(), thrust::make_discard_iterator()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L379)

<a id="operand-0222476c126f5f9"></a> `operator()`。做包含当前位置元素的前缀扫描。实参 `d_input.begin(), d_input.end(), thrust::make_discard_iterator()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L382)

<a id="operand-7a3d3a7f0e858ae"></a> `operator()`。输出当前位置之前元素的累积值，首项取显式或默认初值。实参 `h_input.begin(), h_input.end(), thrust::make_discard_iterator(), (T) 11`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L389)

<a id="operand-8e6090aebb2fa60"></a> `operator()`。输出当前位置之前元素的累积值，首项取显式或默认初值。实参 `d_input.begin(), d_input.end(), thrust::make_discard_iterator(), (T) 11`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L391)

<a id="operand-b7a4687d7f02323"></a> `operator()`。按 key 重排并同步移动配对 value。实参 `h_keys.begin(), h_keys.end(), h_values.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_by_key_variable_bits.cu#L35)

<a id="operand-ddca0d486789aae"></a> `operator()`。按 key 重排并同步移动配对 value。实参 `d_keys.begin(), d_keys.end(), d_values.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_by_key_variable_bits.cu#L36)

<a id="operand-dc8ca8733d36960"></a> `operator()`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_keys.begin(), h_keys.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_variable_bits.cu#L32)

<a id="operand-f861f61e1c0a734"></a> `operator()`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `d_keys.begin(), d_keys.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_variable_bits.cu#L33)

<a id="operand-307ecd1dfff96d2"></a> `operator()`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `h_data.begin(), h_data.end(), less_div_10<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort.cu#L83)

<a id="operand-da577ef6892dd79"></a> `operator()`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `d_data.begin(), d_data.end(), less_div_10<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort.cu#L84)

<a id="operand-3cc232fc62f914f"></a> `operator()`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `h_data.begin(), h_data.end(), less_div_10<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort.cu#L99)

<a id="operand-65500442278ba80"></a> `operator()`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `d_data.begin(), d_data.end(), less_div_10<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort.cu#L100)

<a id="operand-661486b6e7de48b"></a> `operator()`。保持等价 key 原序并同步重排 value。实参 `h_keys.begin(), h_keys.end(), h_values.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_by_key.cu#L93)

<a id="operand-571bc91a472251e"></a> `operator()`。保持等价 key 原序并同步重排 value。实参 `d_keys.begin(), d_keys.end(), d_values.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_by_key.cu#L94)

<a id="operand-384e6872f0e1e95"></a> `operator()`。保持等价 key 原序并同步重排 value。实参 `h_keys.begin(), h_keys.end(), h_values.begin(), less_div_10<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_by_key.cu#L113)

<a id="operand-f436d6633a7eddc"></a> `operator()`。保持等价 key 原序并同步重排 value。实参 `d_keys.begin(), d_keys.end(), d_values.begin(), less_div_10<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_by_key.cu#L114)

<a id="operand-9e52770632f3708"></a> `operator()`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_keys.begin(), h_keys.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/transform_output_iterator_reduce_by_key.cu#L20)

<a id="operand-6baba0945374f2c"></a> `operator()`。将连续相等 key 的 value 分段归约并写出结果 key/value。实参 `thrust::host, h_keys.begin(), h_keys.end(), thrust::make_transform_iterator(h_values.begin(), ::cuda::std::negate<T>()), thrust::discard_iterator<T>{}, h_result.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/transform_output_iterator_reduce_by_key.cu#L30)

<a id="operand-dadff77dd05f231"></a> `operator()`。接收并丢弃输出值，算法本身仍可返回计数。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/transform_output_iterator_reduce_by_key.cu#L35)

<a id="operand-6f37b0403f3743e"></a> `operator()`。将连续相等 key 的 value 分段归约并写出结果 key/value。实参 `thrust::device, d_keys.begin(), d_keys.end(), d_values.begin(), thrust::discard_iterator<T>{}, thrust::make_transform_output_iterator(d_result.begin(), ::cuda::std::negate<T>())`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/transform_output_iterator_reduce_by_key.cu#L38)

<a id="operand-09cfff1bce76254"></a> `operator()`。接收并丢弃输出值，算法本身仍可返回计数。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/transform_output_iterator_reduce_by_key.cu#L43)

<a id="operand-3a61009855355d3"></a> `operator()`。按给定生成器填入输出范围。实参 `h_result.begin(), h_result.end(), TestTupleTieFunctor<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L450)

<a id="operand-82a848f390473f7"></a> `operator()`。按给定生成器填入输出范围。实参 `d_result.begin(), d_result.end(), TestTupleTieFunctor<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L453)

<a id="operand-5851728486d2868"></a> `operator()`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `h_t1.begin(), h_t1.end(), h_t2.begin(), h_tuples.begin(), MakeTupleFunctor()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple_reduce.cu#L40)

<a id="operand-8a58155bc23d507"></a> `operator()`。以当前初始值和运算归约输入范围。实参 `h_tuples.begin(), h_tuples.end(), zero, SumTupleFunctor()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple_reduce.cu#L48)

<a id="operand-e81de5889c57eff"></a> `operator()`。以当前初始值和运算归约输入范围。实参 `d_tuples.begin(), d_tuples.end(), zero, SumTupleFunctor()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple_reduce.cu#L51)

<a id="operand-fcb4580585d6702"></a> `operator()`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `h_t1.begin(), h_t1.end(), h_t2.begin(), h_input.begin(), MakeTupleFunctor()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple_scan.cu#L43)

<a id="operand-1e2e386c7b3efae"></a> `operator()`。做包含当前位置元素的前缀扫描。实参 `h_input.begin(), h_input.end(), h_output.begin(), SumTupleFunctor()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple_scan.cu#L52)

<a id="operand-78efdd25ba2752c"></a> `operator()`。做包含当前位置元素的前缀扫描。实参 `d_input.begin(), d_input.end(), d_output.begin(), SumTupleFunctor()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple_scan.cu#L53)

<a id="operand-f750b77bf3ab4ba"></a> `operator()`。输出当前位置之前元素的累积值，首项取显式或默认初值。实参 `h_input.begin(), h_input.end(), h_output.begin(), init, SumTupleFunctor()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple_scan.cu#L58)

<a id="operand-83e2a4d52c974e5"></a> `operator()`。输出当前位置之前元素的累积值，首项取显式或默认初值。实参 `d_input.begin(), d_input.end(), d_output.begin(), init, SumTupleFunctor()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple_scan.cu#L59)

<a id="operand-be2232881072f86"></a> `operator()`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `h_keys.begin(), h_keys.end(), h_values.begin(), h_tuples.begin(), MakeTupleFunctor()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple_sort.cu#L39)

<a id="operand-bb4e71273ecdeec"></a> `operator()`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `h_tuples.begin(), h_tuples.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple_sort.cu#L45)

<a id="operand-148a5032f077aaf"></a> `operator()`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `d_tuples.begin(), d_tuples.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple_sort.cu#L48)

<a id="operand-55da54dd7195dc9"></a> `operator()`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `h_tuples.begin(), h_tuples.end(), h_keys.begin(), GetFunctor<0>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple_sort.cu#L53)

<a id="operand-20c66ed2151abe9"></a> `operator()`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `d_tuples.begin(), d_tuples.end(), d_keys.begin(), GetFunctor<0>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple_sort.cu#L56)

<a id="operand-fdf91f048e6f43d"></a> `operator()`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `h_tuples.begin(), h_tuples.end(), h_values.begin(), GetFunctor<1>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple_sort.cu#L59)

<a id="operand-10abef8a86405ec"></a> `operator()`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `d_tuples.begin(), d_tuples.end(), d_values.begin(), GetFunctor<1>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple_sort.cu#L62)

<a id="operand-d86335165a67938"></a> `operator()`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `h_t1.begin(), h_t1.end(), h_t2.begin(), h_tuples.begin(), MakeTupleFunctor()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple_transform.cu#L38)

<a id="operand-c526d0caf4aac17"></a> `operator()`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `d_tuples.begin(), d_tuples.end(), d_t1.begin(), GetFunctor<0>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple_transform.cu#L46)

<a id="operand-2d8171b5ce915a4"></a> `operator()`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `d_tuples.begin(), d_tuples.end(), d_t2.begin(), GetFunctor<1>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple_transform.cu#L49)

<a id="operand-48408b2dd542a86"></a> `operator()`。将相邻相等的元素压缩成一项。实参 `h_data.begin(), h_data.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unique.cu#L163)

<a id="operand-1def68799f82acf"></a> `operator()`。将相邻相等的元素压缩成一项。实参 `d_data.begin(), d_data.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unique.cu#L164)

<a id="operand-d6ceb697a8f82bf"></a> `operator()`。将相邻相等的元素压缩成一项。实参 `h_unique.begin(), h_unique.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unique.cu#L239)

<a id="operand-c34cd76037dd2a4"></a> `operator()`。将相邻相等的元素压缩成一项。实参 `v.begin(), v.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unique.cu#L299)

<a id="operand-47f0ce32e530711"></a> `operator()`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/assertions.h#L378)

<a id="operand-a62a1b5adcaf328"></a> `operator()`。从 init 按步长填充序列。实参 `v1.begin(), v1.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L12)

<a id="operand-3d1ba51fdde08a0"></a> `operator()`。从 init 按步长填充序列。实参 `v2.begin(), v2.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L19)

<a id="operand-e0e3d4ab68a69b2"></a> `operator()`。从 init 按步长填充序列。实参 `v3.begin(), v3.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L41)

<a id="operand-0da444cbe24a5a3"></a> `operator()`。从 init 按步长填充序列。实参 `v4.begin(), v4.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L62)

<a id="operand-a6faa79af5aadb4"></a> `operator()`。从 init 按步长填充序列。实参 `v5.begin(), v5.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L81)

<a id="operand-b3117c2356af22d"></a> `operator()`。从 init 按步长填充序列。实参 `v1.begin(), v1.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L144)

<a id="operand-92dde7b91a8096b"></a> `operator()`。从 init 按步长填充序列。实参 `v2.begin(), v2.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L166)

<a id="operand-9dd83f5a4749c4c"></a> `operator()`。从 init 按步长填充序列。实参 `v3.begin(), v3.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L188)

<a id="operand-d7c45abf4e3bc20"></a> `operator()`。从 init 按步长填充序列。实参 `v4.begin(), v4.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L207)

<a id="operand-738f159be3ee08c"></a> `operator()`。保留不满足去除谓词的元素，返回新的逻辑尾部。实参 `inputKeyItBegin, inputKeyItBegin + vecA.size(), thrust::make_zip_function(RemovePred{})`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_function.cu#L100)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-48e870b2a)
