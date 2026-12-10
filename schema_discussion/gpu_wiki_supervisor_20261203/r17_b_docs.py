"""Distinguish a manual's enforceable condition from headings, distribution boilerplate and code listings."""
import re
def qualify(r,z):
    if r.family!='source' or 'documented-constraints-and-use-cases' not in r.page:return z
    title,body=r.cs[:2];s=body.lower()
    if ('(msvc)' in s or 'if(msvc)' in s) and 'skipping example build-and-test ctests' in s:
        return ('row','manual','MSVC 的示例 CTest','CMake 在 MSVC 分支提前 return，跳过示例 build-and-test CTests；该配置未执行这些测试。','')
    if re.search(r'copyright|licens(?:e|ing)|terms of use|disclaimer|limitations under',title,re.I):
        if not re.search(r'\b(?:cuda|sm[_ ]?\d+|kernel|allocat|align|device|stream|constexpr|dtype|mma|tensor)\b',s):
            return ('source','手册原位为许可证/署名或许可措辞；没有增加 GPU 使用条件')
        title='项目手册的实现条件'
    if re.search(r'\b(?:wheel|docker[_ -]?image|pull request|sphinx|linkcheck|linting|clang-format|code review|codecov|contributing|maintainer)\b',s) and not re.search(r'(?:sm[_ ]?\d+|compute capability|__cuda_arch__|cudart|nvrtc|nvcc|libcuda\.|CUDA_ARCHITECTURES|std=c\+\+|cuda toolkit)',body,re.I):
        return ('source','文档讨论开发流程、文档站或分发工件；原位没有 kernel、目标工具链、数值或设备边界')
    if re.fullmatch(r'(?:using|typedef)\s+[\w:\s<>,*&.=()+-]+;',body,re.I) and not re.search(r'\b\d+\b|sm\d+|mma|iterator|layout|stride|device|host|barrier|warp|atomic|scope|align',body,re.I):
        return ('source','示例中单行别名只复述局部类型，无独立 GPU 配置或预期结果')
    if not z or z[0]!='row':return z
    return ('row','manual',title,body,'')
