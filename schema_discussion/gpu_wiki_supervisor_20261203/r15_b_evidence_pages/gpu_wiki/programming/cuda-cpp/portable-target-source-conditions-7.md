# PORTABLE · 目标分支（7）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-3f8027d479a43"></a> `::operator++`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/bfloat16.h#L636)

<a id="rule-44f0929089fa5"></a> `::operator++`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/bfloat16.h#L611)

<a id="rule-56b3a359ca357"></a> `::operator++`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/bfloat16.h#L636)

<a id="rule-ee0d45363cd12"></a> `::operator+=`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/half.h#L821)

<a id="rule-704ac944108da"></a> `::operator+=`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/half.h#L822)

<a id="rule-92518304493a1"></a> `::operator+=`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/half.h#L822)

<a id="rule-ad179eb6c4f7b"></a> `::operator+=`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/half.h#L822)

<a id="rule-2e64673065041"></a> `::operator+=`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/half.h#L822)

<a id="rule-4287165c9bd55"></a> `::operator+=`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/bfloat16.h#L571)

<a id="rule-b4bc9f1ddecc5"></a> `::operator+=`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/bfloat16.h#L571)

<a id="rule-0dce28c1d3873"></a> `::operator+=`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/bfloat16.h#L571)

<a id="rule-2788c241402ee"></a> `::operator-`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/half.h#L785)

<a id="rule-c13a9a9c204e9"></a> `::operator-`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/half.h#L794)

<a id="rule-3af2d8e955854"></a> `::operator-`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/half.h#L786)

<a id="rule-2aeeabfe5261c"></a> `::operator-`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/half.h#L795)

<a id="rule-043855a642b1a"></a> `::operator-`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/half.h#L786)

<a id="rule-14349f0c6088e"></a> `::operator-`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/half.h#L795)

<a id="rule-e1c81c2b558cd"></a> `::operator-`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/half.h#L786)

<a id="rule-7cc7d83bdb3ab"></a> `::operator-`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/half.h#L795)

<a id="rule-6ee41bab47057"></a> `::operator-`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/half.h#L786)

<a id="rule-10ec42e727b3c"></a> `::operator-`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/half.h#L795)

<a id="rule-2a7ee4d99a895"></a> `::operator-`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/bfloat16.h#L535)

<a id="rule-ddca9d4c001cd"></a> `::operator-`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/bfloat16.h#L544)

<a id="rule-bb2f8487b5361"></a> `::operator-`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/bfloat16.h#L535)

<a id="rule-693673289b0c4"></a> `::operator-`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/bfloat16.h#L544)

<a id="rule-ea4d1bbe42fa0"></a> `::operator-`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/bfloat16.h#L535)

<a id="rule-3ad95e15ec766"></a> `::operator-`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/bfloat16.h#L544)

<a id="rule-44121d55213d6"></a> `::operator--`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/half.h#L873)

<a id="rule-d8591104af462"></a> `::operator--`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/half.h#L899)

<a id="rule-42c6d5a9deafa"></a> `::operator--`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/half.h#L874)

<a id="rule-6ab283a44775c"></a> `::operator--`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/half.h#L900)

<a id="rule-ed20aba70ec23"></a> `::operator--`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/half.h#L874)

<a id="rule-a421761972777"></a> `::operator--`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/half.h#L900)

<a id="rule-5a1bb4e22ecec"></a> `::operator--`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/half.h#L874)

<a id="rule-61fffd4a63782"></a> `::operator--`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/half.h#L900)

<a id="rule-f047ca2186df7"></a> `::operator--`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/half.h#L874)

<a id="rule-56d03b19adab9"></a> `::operator--`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/half.h#L900)

<a id="rule-47b36cf60e047"></a> `::operator--`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/bfloat16.h#L623)

<a id="rule-05c3fe73b4bb6"></a> `::operator--`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/bfloat16.h#L649)

<a id="rule-7779bfeb04ba1"></a> `::operator--`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/bfloat16.h#L623)

<a id="rule-b0ba725fe9d43"></a> `::operator--`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/bfloat16.h#L649)

<a id="rule-ece4f2c9f1bcb"></a> `::operator--`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/bfloat16.h#L623)

<a id="rule-2c8f594b76077"></a> `::operator--`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/bfloat16.h#L649)

<a id="rule-1e4665ffd36e3"></a> `::operator-=`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/half.h#L831)

<a id="rule-e4de87b3e7c81"></a> `::operator-=`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/half.h#L832)

<a id="rule-544fac967043b"></a> `::operator-=`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/half.h#L832)

<a id="rule-90d16b419a5cf"></a> `::operator-=`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/half.h#L832)

<a id="rule-0e9db2f42dd25"></a> `::operator-=`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/half.h#L832)

<a id="rule-30fa39bc4d3e1"></a> `::operator-=`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/bfloat16.h#L581)

<a id="rule-ef092c82aa3d6"></a> `::operator-=`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/bfloat16.h#L581)

<a id="rule-335000a96d498"></a> `::operator-=`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/bfloat16.h#L581)

<a id="rule-7fe29a406f967"></a> `::operator/`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/half.h#L812)

<a id="rule-4e91dc27804f8"></a> `::operator/`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/half.h#L813)

<a id="rule-a1f0754ae2fd1"></a> `::operator/`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/half.h#L813)

<a id="rule-cfa400bb2ba28"></a> `::operator/`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/half.h#L813)

<a id="rule-aa1dfe8145d16"></a> `::operator/`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/half.h#L813)

<a id="rule-4f1da0550e2c2"></a> `::operator/`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/bfloat16.h#L562)

<a id="rule-be88eb73288de"></a> `::operator/`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/bfloat16.h#L562)

<a id="rule-3a9190bd17ddd"></a> `::operator/`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/bfloat16.h#L562)

<a id="rule-f33cd47f74a6c"></a> `::operator/=`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/half.h#L851)

<a id="rule-4992f04edf640"></a> `::operator/=`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/half.h#L852)

<a id="rule-dba842700703e"></a> `::operator/=`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/half.h#L852)

<a id="rule-61195d58aecfd"></a> `::operator/=`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/half.h#L852)

<a id="rule-7c58436af10bf"></a> `::operator/=`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/half.h#L852)

<a id="rule-b733ef7f5b216"></a> `::operator/=`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/bfloat16.h#L601)

<a id="rule-6a75839c338f2"></a> `::operator/=`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/bfloat16.h#L601)

<a id="rule-4605b0c0568ce"></a> `::operator/=`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/bfloat16.h#L601)

<a id="rule-333bbe7a9ee3d"></a> `::operator<`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/half.h#L740)

<a id="rule-dcdeb2ad95de7"></a> `::operator<`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/half.h#L741)

<a id="rule-3f5563d2f5ada"></a> `::operator<`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/half.h#L741)

<a id="rule-6e8e0421303c3"></a> `::operator<`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/half.h#L741)

<a id="rule-572c1686cdb10"></a> `::operator<`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/half.h#L741)

<a id="rule-0af89737000a9"></a> `::operator<`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/bfloat16.h#L490)

<a id="rule-d79e34c09fcd6"></a> `::operator<`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/bfloat16.h#L490)

<a id="rule-372d85366c923"></a> `::operator<`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/bfloat16.h#L490)

<a id="rule-cead8c568d335"></a> `::operator<=`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/half.h#L749)

<a id="rule-289a76c9e9896"></a> `::operator<=`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/half.h#L750)

<a id="rule-2063bdd5775cf"></a> `::operator<=`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/half.h#L750)

<a id="rule-37cd16d966975"></a> `::operator<=`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/half.h#L750)

<a id="rule-8074694360a2a"></a> `::operator<=`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/half.h#L750)

<a id="rule-a7cb0f88a94f5"></a> `::operator<=`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/bfloat16.h#L499)

<a id="rule-1b41a8165bc52"></a> `::operator<=`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/bfloat16.h#L499)

<a id="rule-c7e446a097725"></a> `::operator<=`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/bfloat16.h#L499)

<a id="rule-7bde07c0149a5"></a> `::operator==`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/half.h#L722)

<a id="rule-b816144af72e3"></a> `::operator==`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/half.h#L723)

<a id="rule-e07562a3682ec"></a> `::operator==`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/half.h#L723)

<a id="rule-6eef8b82f91d9"></a> `::operator==`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/half.h#L723)

<a id="rule-370d180bbeb3e"></a> `::operator==`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/half.h#L723)

<a id="rule-b42d908eec1c1"></a> `::operator==`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/bfloat16.h#L472)

<a id="rule-0d944a0cdb85c"></a> `::operator==`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/bfloat16.h#L472)

<a id="rule-68a69e762785c"></a> `::operator==`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/bfloat16.h#L472)

<a id="rule-0d4c734bf13c2"></a> `::operator>`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/half.h#L758)

<a id="rule-53559f2c4865b"></a> `::operator>`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/half.h#L759)

<a id="rule-8df8dede035d1"></a> `::operator>`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/half.h#L759)

<a id="rule-466a7374ea503"></a> `::operator>`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/half.h#L759)

<a id="rule-5ddf34994efee"></a> `::operator>`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/half.h#L759)

<a id="rule-01b698a7ef614"></a> `::operator>`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/bfloat16.h#L508)

<a id="rule-638832875310a"></a> `::operator>`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/bfloat16.h#L508)

<a id="rule-7f4f2e687c3da"></a> `::operator>`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/bfloat16.h#L508)

<a id="rule-73f32f86fe8c9"></a> `::operator>=`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/half.h#L767)

[返回PORTABLE 专题](target-selection.md#target-evidence) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-target-evidence-guide.md#category-ad8ee0625)
