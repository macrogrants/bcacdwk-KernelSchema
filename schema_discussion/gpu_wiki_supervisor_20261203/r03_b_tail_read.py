"""Last-source review of niche declarations, version-specific reader docs and imported Python APIs."""
import ast,collections,csv,gzip,re
from pathlib import Path
import r03_b_source as S
from r03_b_residual import compact
def read(p):
 with gzip.open(p,'rt') as f:yield from csv.DictReader(f,delimiter='\t')
# These are source-specific interpretations. Rows only attach when the symbol or file is present in the exact pinned source.
rules=[
 ('benchmarks/scripts/search.py','import cccl.bench','bench 搜索调用本身不记目标卡；文件将驱动、宿主编译器、GPU 时钟和 ECC 列为待补环境。'),
 ('sandbox_full_workflow.md','saved results','运行入口提示可复用完全匹配的历史结果；当前 case 的真实性仍回原报告。'),
 ('others/pytorch/distributed/README.md','test_all_to_all','分布式通信示例列出 all-to-all 等测试运行入口，设备拓扑与带宽须回实际测量。'),
 ('test/examples/CuTeDSL/','config.default_SMs','实际默认 target 取 config.default_SMs 的值，不能从测试目录名推断。'),
 ('jit/attention/variants.py','attention_sink_decl','fa2/fa3 选择不同 attention sink 源声明；同名入口不能认作同一实现。'),
 ('requirements.txt','apache-tvm-ffi','项目安装约束文档，以给定条件和排除版本为准；不能推设备物理特性。'),
 ('build_and_bisect_tools.rst','bisect','CCCL 的构建和二分工具用于定位变更，未报告 kernel 指令性能。'),
 ('device_kernel_visibility/main.cu','a();','可见性实验宿主入口依次调用 a 与 b，设备定义在其他单元。'),
 ('docs/cub/developer/thread_level.rst','single threaded','CUB 文档把单线程函数与 warp/block/device 集体算法分层，应依每次调用的线程参与范围判断同步。'),
 ('examples/README.md','ctest','工程示例给出 CMake 构建及 CTest 运行入口。'),
 ('examples/cudax/README.md','cudax','这个工程在基础例上启用 cudax 实验库，详细构建回 example_project。'),
 ('codegen/add_ptx_instruction.py','add_src(ptx_instr)','CCCL 的 PTX wrapper/测试/手册由代码生成流程联动；主证据回已解析的固定生成文档和头。'),
 ('codegen/cccl_paths.py','LIBCUDACXX_INCLUDE_DIR','源码、测试、文档根的生成工具路径映射，不定义指令语义。'),
 ('nccl/_version.py','__version__','本文件只标记 nccl4py 包版本，实际 NCCL 库/驱动版本另取证。'),
 ('backend/evt/passes/util.py','cc_map','该 EVT 实现用 cc_map 选择编译实现；下文按固定字典项核算。'),
 ('python/tvm/topi/cpp/cuda.py','init_ffi_api','注册 CUDA TOPI 的 Python/C++ FFI 命名空间，未给 GPU 指令或执行指标。'),
 ('test_runtime_device_api.py','CUDA_VISIBLE_DEVICES','子进程在 CUDA_VISIBLE_DEVICES 为空时查询 device.exist，原测试通过条件取进程结果而非卡数。'),
 ('algorithm/prefer.hpp','struct prefer','CuTe C++ prefer<N> 通过继承 prefer<N−1> 建立重载优先级，prefer<0> 为终点。'),
 ('detail/dependent_false.hpp','template <','依赖模板实参的布尔值支持让不受支持的 specialization 在实例化时触发断言。'),
 ('epilogue/thread/detail.hpp','struct NoOp','空的 NoOp 标记类型本身不描述可执行 epilogue。'),
 ('floating_point_nvrtc.h','FP_SUBNORMAL','NVRTC 路径的浮点分类按指数/尾数区分 NaN、无穷、次正规、零和普通值。'),
 ('sm120_common.inl','sm120_get_smem','SM120 shared-memory store/load 按元素字节数和连续 mode 选择 STSM/LDSM atom；逐分支见 r03_b_实取.md。'),
 ('gemm_universal_decl.h','class GemmUniversal','这里只前向声明 GemmUniversal；旧 API 与 3.x 的模板位置含义查注释，实例化回具体 kernel。'),
 ('gemm_universal_allreduce.hpp','class GemmARUniversal','all-reduce 的 GemmARUniversal 是前向声明；实际归约与注册条件回实现。'),
 ('extern_c.h','__cplusplus','条件宏给 C++ 入口使用 C 链接，属于宿主 ABI 支持。'),
 ('vectorAdd.cu','Vector addition','此固定单元只保存版权及 vector-add 说明；本文件里没有实际 kernel body。'),
 ('host_stub_visibility/main.cu','main','用于可见性/链接示例的宿主入口，调用/链接结果需对应其他编译单元。'),
 ('__cccl/os.h','_CCCL_OS','用预定义系统宏选择 CCCL 的主机目标，不能作为被测 GPU 识别。'),
 ('nasty_macros.h','NASTY_MACRO','测试通过预定义恶意同名宏检验标准头的宏名卫生，属于编译测试支持。'),
 ('template_cost_testing.h','REPEAT_','重复展开测试宏用于模板编译成本测试，未提供 GPU 指令耗时。'),
 ('check_predefined_macros.h','EXPECT_','用预处理条件/错误诊断检验 NVRTC 预定义宏与预期是否相符。'),
 ('inspector/version.h','VERSION','profiler 插件版本常量；实际采集版本按运行记录。'),
 ('plugin/tuner/tuner_v','getCollInfo','NCCL tuner 的 getCollInfo/destroy 回调合同按 v2/v3/v4 文件分别记录；这是通信库插件 API。'),
 ('include/tvm/s_tir/stmt.h','namespace','TIR 语句 IR 接口属于非获选 Programming 栈；独立硬件/测量证据另核。'),
 ('utils/layout.py','get_m_alignment_for_contiguous_layout','DeepGEMM 的 M/K 兼容别名都指 MK alignment；导入 TMA helper 的 try/except 与这些导出分开。'),
 ('tests/test_sanitizer.py','compute-sanitizer','真实工具是 compute-sanitizer，脚本在子进程设置 launch-blocking/禁 tensor 缓存等，使诊断条件与常规计时不同。'),
 ('named_barrier.py','enum.IntEnum','不同 kernel 类用具名枚举分配 barrier 槽；按本文件独立类及源码顺序读，不跨类拼号。'),
 ('type_hint.py','GemmOperation','Python 类型注解列出通用/分组 GEMM 以及可传张量表示；类型注解不能替代运行时 dtype/stride 检查。'),
 ('quack/trace.py','raise ImportError','此 QuACK 版本移除原 trace API，导入立即报错；同仓示例使用 NVIDIA IKET。'),
 ('jit/fp8_quantization.py','ENABLE_FP8','FP8 quantization JIT 明列 BF16/FP8/FP4 构建宏和 source/include 输入；硬件行为另凭编译及实测。'),
 ('resources/tools/extract_nvidia_asm.py','extract_nvidia_asm','资源目录入口转到 execution/profiling/nvidia 的同名实现，不是独立反汇编器。'),
 ('utils/named_barrier.py','enum.IntEnum','FFPA 的前向与后向具名 barrier 枚举不同；保留各类的实际取值顺序。'),
 ('extended_api/math/ipow.rst','ipow(23, -1)','libcu++ 的 constexpr 整数幂示例给定 0^0=1、整数 23 的 −1 次幂为 0；这改不了实际输入类型合同。'),
 ('extended_api/math/isqrt.rst','rounded down','整数平方根向下取整。'),
 ('numeric/overflow_result.rst','bool overflow','overflow_result 同时携带算术结果与 overflow 标记；二者不能都当作结果值。'),
 ('pipeline/destructor.rst','~pipeline','pipeline 析构函数的对象生命周期语义见本页。'),
 ('is_floating_point.rst','bool_constant','cuda::is_floating_point 包装对应的 is_floating_point_v<T>，具体实现类型范围回头文件。'),
 ('enable_smem_spilling.rst','PTX ISA 9.0','该 libcu++ 包装以 PTX ISA 9.0 说明 enable_smem_spilling pragma；是否发生溢出仍须编译/运行数据。'),
 ('media/docs/pythonDSL/functionality.rst','Supported MMA Operations','CuTe DSL 文档按 Ampere/Hopper/Blackwell 分列 MMA dtype，具体受限项另链 limitations。'),
 ('docs/api/ffpa_attn.md','CuTeDSLBackend','FFPA 的 API 文档按 fixed/varlen 调用与 backend 类型引用，CUDA/CuTe DSL 各回其定义。'),
 ('plugins/mixed/README.md','Net and Tuner','NCCL mixed 示例在单库中组合 Net 与 Tuner 插件接口。'),
 ('plugins/tuner/basic/README.md','placeholder','NCCL 基础 tuner 为接口占位样例；不给实测最佳策略。'),
 ('plugins/tuner/example/scripts/README.md','CSV','示例从性能 CSV 产生 tuner 配置；样例输入和实机观测需区分。'),
 ('ATTRIBUTIONS-CPP.md','SPDX-','第三方归属/许可清单；仅用于核权属。'),
 ('fla/ops/delta_rule/README.md','Delta','独立算法相关引用从原文回查；非目标前端的写法不入 Programming。'),
 ('docs_src/source/contribute.md','contribut','贡献流程与 bug/feature 报告入口，不是 GPU 编程知识。'),
 ('general/resources.rst','talks','会议/视频资源导航，需要到原讲稿逐段证实。'),
 ('docs/cli.rst','flashinfer','FlashInfer CLI 的模块/缓存/工件管理入口，工具管理与算子运行分开。'),
 ('src/aka/resources/prompts','profile','代理采集提示词，只登记请求与工件边界。'),
 ('docs/README.md','Quick','工程文档导航，不直接提供 SCM/GPU 实证。'),
]
langs=('需进一步核技术适用性的 C/C++ 单元','需进一步核技术适用性的 Python 实现','有文字线索，需按原章技术复核','结构化输入合同或数据，需生产器与来源授权','Python 语法环境待核')
bs=collections.defaultdict(list)
for r in read(S.BASE/'r03_b_open.tsv.gz'):
 if r['final_source_treatment'] in langs:bs[r['repo']].append(r)
with gzip.open(S.BASE/'r03_b_tail_review.tsv.gz','wt',compresslevel=3) as f,gzip.open(S.BASE/'r03_b_tail_evidence.tsv.gz','wt',compresslevel=3) as g:
 wr=S.tsv(f,'repo|path|blob|status|derived_rows|intent_and_boundary')
 put=S.tsv(g,'repo|path|blob|source_line|kind|subject|value')
 for rel,files in bs.items():
  o=S.Objects(S.POOL/rel)
  for r in files:
   p=r['path'];oid=r['blob'];src=o.read(oid);lines=src.splitlines();rows=[];status=''
   for needle,e,claim in rules:
    if needle.lower() in p.lower() and e.lower() in src.lower():
     n=next(i for i,l in enumerate(lines,1) if e.lower() in l.lower());rows.append((n,'逐原件核过的含义',needle,claim));status='源语义已核'
   if p.endswith('.py'):
    try:
     t=ast.parse(src.lstrip('\ufeff'))
     for b in ast.walk(t):
      if isinstance(b,ast.ClassDef) and any('Enum' in ast.unparse(z) or 'Flag' in ast.unparse(z) for z in b.bases):
       i=None
       for mem in b.body:
        if not isinstance(mem,ast.Assign) or not isinstance(mem.targets[0],ast.Name):continue
        val=ast.unparse(mem.value)
        if val in ('enum.auto()','auto()'):i=(i+1 if i is not None else 1);val=str(i)+'（enum.auto）'
        elif isinstance(mem.value,ast.Constant) and type(mem.value.value)==int:i=mem.value.value
        else:i=None
        rows.append((mem.lineno,'具名枚举的声明值',b.name+'.'+mem.targets[0].id,val))
      elif isinstance(b,ast.ImportFrom) and b.module and (r['repo']!='.' or 'extract_' in p):rows.append((b.lineno,'固定版本导入关系',b.module,', '.join(a.name for a in b.names)))
      elif isinstance(b,ast.Call) and (('conftest.py' in p or 'verify_gpu_code.py' in p or 'ffi_api' in p) and not isinstance(b.func,ast.Lambda)):
       val=ast.unparse(b)
       if len(val)<360:rows.append((b.lineno,'测试/FFI 入口',ast.unparse(b.func),compact(', '.join(ast.unparse(a) for a in b.args))))
      elif isinstance(b,ast.Assign) and len(b.targets)==1:
       key=ast.unparse(b.targets[0])
       if 'default_SMs' in key and isinstance(b.value,ast.Constant):rows.append((b.lineno,'此 fixture 实际默认编译目标',key,str(b.value.value)));status='源语义已核'
       if key=='cc_map' and isinstance(b.value,ast.Dict):
        for kk,vv in zip(b.value.keys,b.value.values):rows.append((b.lineno,'此 EVT 的 CC 映射',ast.unparse(kk),ast.unparse(vv)))
    except SyntaxError as e:rows.append((e.lineno,'真实语法异常','',e.msg))
    if not status and rel=='.':status='编排、任务合同或包注册';rows.append((1,'工程归属','AKA 主仓','项目侧业务/注册，硬件性能知识回实际采集或实现。'))
    elif not status and '/docs' in p and p.endswith('conf.py'):status='文档生成配置'
    elif not status and rows:status='实际函数、引用或配置关系已定位'
   if p.lower().endswith(('.rst','.md','.txt')):
    for i,l in enumerate(lines,1):
     if l.strip().startswith(':::') or re.search(r'\btypeof\b|<cuda/std/|std::|\bPTX ISA\s*\d|See the documentation of the standard header',l):
      names=re.findall(r'(?:[\w.]+Backend|ffpa_attn\.\w+|<cuda/std/[\w/]+>|std::\w+|PTX ISA\s*\d+(?:\.\d+)?)',l)
      if names:rows.append((i,'原手册明确引用的对象','API/规范',', '.join(names)))
    if 'standard_api/' in p:status='标准 API 与 cuda/std 对应的原文入口'
   if '/tuner/tuner_v' in p:
    for i,l in enumerate(lines,1):
     if '(*' in l:
      block=' '.join(lines[i-1:i+4]).split(';')[0]
      rows.append((i,'版本化通信 tuner ABI','callback',compact(block,280)))
   if p.endswith('.json'):
    import json
    z=json.loads(src);ks=list(z) if isinstance(z,dict) else []
    rows.append((1,'schema/配置入口','有名字段',', '.join(ks)))
    if 'vector-add' in p:status='原生 vector-add 示例的合同或模型；核含义回测试和输入生成器'
    else:status='查询/文件管辖/工件 schema；不作单卡知识'
   for a in rows:put([rel,p,oid,*a])
   wr([rel,p,oid,status or ('已处理可定位的声明，应用性仍待核' if rows else '未从此文件独立核得 GPU 技术结论'),len(rows),r['reason_and_remaining_work']])
  o.close()
