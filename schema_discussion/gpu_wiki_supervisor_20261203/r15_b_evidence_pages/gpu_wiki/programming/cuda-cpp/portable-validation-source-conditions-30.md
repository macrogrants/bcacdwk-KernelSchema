# PORTABLE · 输入与测试条件（30）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-aeb4e55e868aa"></a> `Configuration.configure_deployment`。断言要求 `self.target_info.is_host_macosx()`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/test/config.py#L1699)

<a id="rule-68efeadaed49d"></a> `Configuration.configure_deployment`。断言要求 `self.use_deployment` 对象不同于 `None`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/test/config.py#L1688)

<a id="rule-90627d42cfa13"></a> `Configuration.configure_deployment`。断言要求 `self.use_target` 对象不同于 `None`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/test/config.py#L1689)

<a id="rule-903c7affa0ef6"></a> `Configuration.configure_deployment`。断言要求 以下条件不成立（`self.use_target`）。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/test/config.py#L1698)

<a id="rule-21846975429bc"></a> `Configuration.configure_filesystem_compile_flags`。断言要求 `os.path.isdir(static_env)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/test/config.py#L1178)

<a id="rule-4bf0ebb0ad431"></a> `Configuration.configure_filesystem_compile_flags`。断言要求 `os.path.isfile(dynamic_helper)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/test/config.py#L1200)

<a id="rule-f6fc8cc0a505b"></a> `Configuration.configure_substitutions`。断言要求 `type(link_str)` 对象是 `str`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/test/config.py#L1609)

<a id="rule-c696a96a05eae"></a> `Configuration.configure_use_system_cxx_lib`。分支 `非（self.use_system_cxx_lib == 'true'）；非（self.use_system_cxx_lib == 'false'）；self.use_system_cxx_lib`。断言要求 `os.path.isdir(self.use_system_cxx_lib)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/test/config.py#L567)

<a id="rule-a067cf60ed070"></a> `Configuration.get_lit_bool.check_value`。返回 `False` 的分支条件为 `value.lower()` 属于 `('', '0', 'false')`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/test/config.py#L108)

<a id="rule-5d55fd29adad0"></a> `Configuration.get_lit_bool.check_value`。返回 `True` 的分支条件为 `value.lower()` 属于 `('1', 'true')`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/test/config.py#L106)

<a id="rule-5c4871244aefa"></a> `Configuration.make_static_lib_name`。分支 `self.is_windows`。断言要求 `name` 等于 `'c++'`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/test/config.py#L271)

<a id="rule-d43f9bcc63aa1"></a> `Configuration.parse_config_site_and_add_features`。断言要求 `'_LIBCUDACXX_CONFIG_SITE'` 属于 `feature_macros`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/test/config.py#L1101)

<a id="rule-d80ee3dbf9a1b"></a> `Configuration.parse_config_site_and_add_features`。断言要求 `len(feature_macros)` 大于 `0`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/test/config.py#L1105)

<a id="rule-90fc45ac97b15"></a> `Configuration.parse_config_site_and_add_features`。断言要求 （`m.startswith('_LIBCUDACXX_HAS_')`） 或 （`m.startswith('_LIBCUDACXX_ABI_')`）。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/test/config.py#L1119)

<a id="rule-f6aae700a35d9"></a> `Conv2d.__init__`。断言要求 `elt_to_set` 对象不同于 `None`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/op/conv.py#L250)

<a id="rule-e8f773b16dfe6"></a> `Conv2d.__init__`。断言要求 `elt_to_set` 对象不同于 `None`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/op/conv.py#L250)

<a id="rule-f13335f146389"></a> `ConvOperation3x.__init__`。断言要求 `isinstance(layout, LayoutType)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L951)

<a id="rule-6d4a0c0aead9a"></a> `ConvOperation3x.__init__`。断言要求 `isinstance(layout, LayoutType)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L951)

<a id="rule-540371d520f3f"></a> `ConvOperation3x.__init__`。断言要求 `isinstance(layout, LayoutType)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L951)

<a id="rule-afc194781c33f"></a> `ConvOperation3x.__init__`。断言要求 `isinstance(layout, LayoutType)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L951)

<a id="rule-6085911da421d"></a> `ConvOperation3x.__init__`。断言要求 `isinstance(layout, LayoutType)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L936)

<a id="rule-0eadd5dd2b361"></a> `ConvOperation3x.__init__`。断言要求 `isinstance(layout, LayoutType)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L951)

<a id="rule-820b322a17f98"></a> `ConvOperation3x.__init__`。断言要求 `isinstance(layout, LayoutType)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L951)

<a id="rule-17e080829b0fa"></a> `ConvOperation3x.__init__`。断言要求 `operation_kind` 对象不同于 `None`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L957)

<a id="rule-7a19c543de17c"></a> `ConvOperation3x.__init__`。断言要求 `operation_kind` 对象不同于 `None`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L957)

<a id="rule-21fec44a4b82d"></a> `ConvOperation3x.__init__`。断言要求 `operation_kind` 对象不同于 `None`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L957)

<a id="rule-7e8567a22be4c"></a> `ConvOperation3x.__init__`。断言要求 `operation_kind` 对象不同于 `None`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L957)

<a id="rule-b6f6d7f01d9fe"></a> `ConvOperation3x.__init__`。断言要求 `operation_kind` 对象不同于 `None`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L942)

<a id="rule-14ca0ebc9f8fe"></a> `ConvOperation3x.__init__`。断言要求 `operation_kind` 对象不同于 `None`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L957)

<a id="rule-c8833d5e8139e"></a> `ConvOperation3x.__init__`。断言要求 `operation_kind` 对象不同于 `None`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L957)

<a id="rule-458550da48bfd"></a> `ConvOperation3x.__init__`。分支 `非（operation_kind is None）`。断言要求 `operation_kind` 等于 `new_operation_kind`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L956)

<a id="rule-d3ac1843b00b6"></a> `ConvOperation3x.__init__`。分支 `非（operation_kind is None）`。断言要求 `operation_kind` 等于 `new_operation_kind`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L956)

<a id="rule-0eac043611bdf"></a> `ConvOperation3x.__init__`。分支 `非（operation_kind is None）`。断言要求 `operation_kind` 等于 `new_operation_kind`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L956)

<a id="rule-ea8a2339f28bb"></a> `ConvOperation3x.__init__`。分支 `非（operation_kind is None）`。断言要求 `operation_kind` 等于 `new_operation_kind`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L956)

<a id="rule-b32c98eaf2936"></a> `ConvOperation3x.__init__`。分支 `非（operation_kind is None）`。断言要求 `operation_kind` 等于 `new_operation_kind`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L941)

<a id="rule-8a3de9d4bebfd"></a> `ConvOperation3x.__init__`。分支 `非（operation_kind is None）`。断言要求 `operation_kind` 等于 `new_operation_kind`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L956)

<a id="rule-e3c1f1a4fb7db"></a> `ConvOperation3x.__init__`。分支 `非（operation_kind is None）`。断言要求 `operation_kind` 等于 `new_operation_kind`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L956)

<a id="rule-889fd48d7291b"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/testbed_conv.hpp#L608)

<a id="rule-7479ec0c665dc"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/testbed_conv.hpp#L608)

<a id="rule-28d84685401be"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/conv/device_3x/testbed_conv.hpp#L575)

<a id="rule-81452aa04a366"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/testbed_conv.hpp#L469)

<a id="rule-3c9f7a3f409df"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/testbed_conv.hpp#L469)

<a id="rule-e04dba3c4981f"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/conv/device_3x/testbed_conv.hpp#L442)

<a id="rule-7b79750e2bdd6"></a> 测试要求 `conv_op.can_implement(args)` 等于 `cutlass::Status::kSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/testbed_conv.hpp#L448)

<a id="rule-464915973bf57"></a> 测试要求 `conv_op.can_implement(args)` 等于 `cutlass::Status::kSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/testbed_conv.hpp#L448)

<a id="rule-71414ef0ea593"></a> 测试要求 `conv_op.can_implement(args)` 等于 `cutlass::Status::kSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/conv/device_3x/testbed_conv.hpp#L421)

<a id="rule-1541e006cc6e7"></a> `CreateConvOperator3x`。断言要求 `alignment` 大于 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L1143)

<a id="rule-27b8e01fa230c"></a> `CreateConvOperator3x`。断言要求 `alignment` 大于 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L1143)

<a id="rule-cf3cb515c368c"></a> `CreateConvOperator3x`。断言要求 `alignment` 大于 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L1143)

<a id="rule-e6eee58f9a19b"></a> `CreateConvOperator3x`。断言要求 `alignment` 大于 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L1143)

<a id="rule-ab01b3f59db5a"></a> `CreateConvOperator3x`。断言要求 `alignment` 大于 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L1150)

<a id="rule-3440ee366d0d4"></a> `CreateConvOperator3x`。断言要求 `alignment` 大于 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L1143)

<a id="rule-14f5b0390ee17"></a> `CreateConvOperator3x`。断言要求 `alignment` 大于 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L1143)

<a id="rule-7c7db3a01925c"></a> `CreateConvOperator3x`。断言要求 `len(entry)` 等于 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L1138)

<a id="rule-35a42916a2294"></a> `CreateConvOperator3x`。断言要求 `len(entry)` 等于 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L1138)

<a id="rule-69a4c3c6091e0"></a> `CreateConvOperator3x`。断言要求 `len(entry)` 等于 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L1138)

<a id="rule-6b28d955d05a7"></a> `CreateConvOperator3x`。断言要求 `len(entry)` 等于 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L1138)

<a id="rule-5562ddf574992"></a> `CreateConvOperator3x`。断言要求 `len(entry)` 等于 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L1145)

<a id="rule-2c6d6bb0e3f49"></a> `CreateConvOperator3x`。断言要求 `len(entry)` 等于 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L1138)

<a id="rule-82b08c19659ad"></a> `CreateConvOperator3x`。断言要求 `len(entry)` 等于 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L1138)

<a id="rule-6d0cca5b6af23"></a> `CreateConvOperator3x`。断言要求 `len(s)` 等于 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L1190)

<a id="rule-527742ea31e7c"></a> `CreateConvOperator3x`。断言要求 `len(s)` 等于 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L1190)

<a id="rule-c8d7e62733216"></a> `CreateConvOperator3x`。断言要求 `len(s)` 等于 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L1190)

<a id="rule-a496d5cac45a0"></a> `CreateConvOperator3x`。断言要求 `len(s)` 等于 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L1190)

<a id="rule-91cd18753f681"></a> `CreateConvOperator3x`。断言要求 `len(s)` 等于 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L1197)

<a id="rule-e4aafe8003eaf"></a> `CreateConvOperator3x`。断言要求 `len(s)` 等于 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L1190)

<a id="rule-4e4afcba39718"></a> `CreateConvOperator3x`。断言要求 `len(s)` 等于 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L1190)

<a id="rule-11795d64522e8"></a> `CreateConvOperator3x`。断言要求 `len(triple)` 等于 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L1133)

<a id="rule-19c5d41985f79"></a> `CreateConvOperator3x`。断言要求 `len(triple)` 等于 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L1133)

<a id="rule-349576cdceee8"></a> `CreateConvOperator3x`。断言要求 `len(triple)` 等于 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L1133)

<a id="rule-50737dda74660"></a> `CreateConvOperator3x`。断言要求 `len(triple)` 等于 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L1133)

<a id="rule-7f808f5532109"></a> `CreateConvOperator3x`。断言要求 `len(triple)` 等于 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L1140)

<a id="rule-3a4fddfa67514"></a> `CreateConvOperator3x`。断言要求 `len(triple)` 等于 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L1133)

<a id="rule-2ab3f8a59dd8e"></a> `CreateConvOperator3x`。断言要求 `len(triple)` 等于 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L1133)

<a id="rule-d29494b6a314d"></a> `CreateConvOperator3x`。断言要求 `type(alignment)` 对象是 `int`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L1142)

<a id="rule-fab3cfa9d8cf9"></a> `CreateConvOperator3x`。断言要求 `type(alignment)` 对象是 `int`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L1142)

<a id="rule-6c9f4d7f7b57d"></a> `CreateConvOperator3x`。断言要求 `type(alignment)` 对象是 `int`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L1142)

<a id="rule-393cf0de2c1b6"></a> `CreateConvOperator3x`。断言要求 `type(alignment)` 对象是 `int`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L1142)

<a id="rule-30f4120aeb12f"></a> `CreateConvOperator3x`。断言要求 `type(alignment)` 对象是 `int`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L1149)

<a id="rule-f70f322d23643"></a> `CreateConvOperator3x`。断言要求 `type(alignment)` 对象是 `int`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L1142)

<a id="rule-f23305d65ed25"></a> `CreateConvOperator3x`。断言要求 `type(alignment)` 对象是 `int`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L1142)

<a id="rule-8f64d41e7976a"></a> `CreateConvOperator3x`。断言要求 `type(dim)` 对象是 `int`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L1140)

<a id="rule-a3205e5125f44"></a> `CreateConvOperator3x`。断言要求 `type(dim)` 对象是 `int`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L1140)

<a id="rule-d486b780abfaf"></a> `CreateConvOperator3x`。断言要求 `type(dim)` 对象是 `int`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L1140)

<a id="rule-e7c4dad4cd943"></a> `CreateConvOperator3x`。断言要求 `type(dim)` 对象是 `int`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L1140)

<a id="rule-d49227b095c0a"></a> `CreateConvOperator3x`。断言要求 `type(dim)` 对象是 `int`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L1147)

<a id="rule-f6e9ad2eb2a42"></a> `CreateConvOperator3x`。断言要求 `type(dim)` 对象是 `int`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L1140)

<a id="rule-bcd7d46c8e566"></a> `CreateConvOperator3x`。断言要求 `type(dim)` 对象是 `int`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L1140)

<a id="rule-c2376928baf6b"></a> `CreateConvOperator3x`。断言要求 （`dim` 等于 `2`） 或 （`dim` 等于 `3`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L1141)

<a id="rule-4ba7192cbd47c"></a> `CreateConvOperator3x`。断言要求 （`dim` 等于 `2`） 或 （`dim` 等于 `3`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L1141)

<a id="rule-15f91881c9c1c"></a> `CreateConvOperator3x`。断言要求 （`dim` 等于 `2`） 或 （`dim` 等于 `3`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L1141)

<a id="rule-fe8acdffc27b1"></a> `CreateConvOperator3x`。断言要求 （`dim` 等于 `2`） 或 （`dim` 等于 `3`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L1141)

<a id="rule-7f019bffc65ef"></a> `CreateConvOperator3x`。断言要求 （`dim` 等于 `2`） 或 （`dim` 等于 `3`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L1148)

<a id="rule-6d3acab9aa1ba"></a> `CreateConvOperator3x`。断言要求 （`dim` 等于 `2`） 或 （`dim` 等于 `3`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L1141)

<a id="rule-25d22aa4c62f5"></a> `CreateConvOperator3x`。断言要求 （`dim` 等于 `2`） 或 （`dim` 等于 `3`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L1141)

<a id="rule-5517de5f9da83"></a> `CreateConvOperator3x`。断言要求 （`isinstance(triple, tuple)`） 或 （`isinstance(triple, list)`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L1132)

<a id="rule-8e0b57d002d6c"></a> `CreateConvOperator3x`。断言要求 （`isinstance(triple, tuple)`） 或 （`isinstance(triple, list)`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L1132)

<a id="rule-bcf2066a3611c"></a> `CreateConvOperator3x`。断言要求 （`isinstance(triple, tuple)`） 或 （`isinstance(triple, list)`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L1132)

<a id="rule-82a98eff5ef2e"></a> `CreateConvOperator3x`。断言要求 （`isinstance(triple, tuple)`） 或 （`isinstance(triple, list)`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L1132)

<a id="rule-42a9204ab7c74"></a> `CreateConvOperator3x`。断言要求 （`isinstance(triple, tuple)`） 或 （`isinstance(triple, list)`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L1139)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
