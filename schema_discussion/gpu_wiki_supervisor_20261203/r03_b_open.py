"""Give every final non-normalized source an auditable concrete scope; never equate navigation with new knowledge."""
import ast,collections,csv,gzip,json,posixpath,re
from pathlib import Path
import r03_b_source as S
def read(p):
 with (gzip.open(p,'rt') if str(p).endswith('.gz') else open(p)) as f:yield from csv.DictReader(f,delimiter='\t')
leet={r['readme'] for r in read(S.BASE/'r03_b_leetcuda.tsv')}
special=collections.defaultdict(set)
for t in ('r03_b_cccl_ptx.tsv.gz','r03_b_cccl_ptx_tests.tsv.gz'):
 for r in read(S.BASE/t):
  for field in ('source_doc','header_path','source_test','test_path'):
   if r.get(field):special[r[field]].add(t)
def expose(r,s,paths):
 p=r['path'];q=p.lower();suffix=Path(p).suffix.lower();lines=s.splitlines()
 if re.search(r'(?:^|/)cached_results[^/]*\.txt$',p,re.I):return '正确性参考缓存逐行已取','r03_b_correctness_cache.tsv.gz','3 个输入哈希和参考 D 输出哈希；兼看相应版本读取实现'
 if p in ('benchmark/fused_moe/README.md','benchmark/sampler/README.md') and r['repo'].endswith('/hpc-ops'):return '两种 benchmark 采集窗口已核','r03_b_实取.md','NVTX step GPU projected duration 与 eager CUDA event 窗口分别解释'
 if p=='src/aka/resources/tools/profile_nvidia.sh' and r['repo']=='.':return '已归并实际 NCU 解析入口','r03_b_实取.md','脚本通过 exec python 调用 ncu_profile.py'
 if p=='benchmarks/scripts/submit_benchmark_job.sh' and r['repo'].endswith('/cccl'):return '作业调度模板','r03_b_实取.md','B200 节点选择模板，无实测输出'
 if p.endswith(('plugins/profiler/inspector/exporter/example/requirements.txt','benchmark/nixlbench/meson_options.txt')):return '工具依赖或构建选项','r03_b_实取.md','仅构成对应工具依赖/配置'
 if p.endswith('hexagon/profiler/lwp_handler.S'):return '非目标的处理器运行时','','Hexagon DSP 跟踪，不给所收 GPU 的独立事实'
 if p in special and 'cccl' in r['repo']:return '已合并 CCCL 具体指令/类型/测试表',' | '.join(sorted(special[p])),'同版本原件'
 if p in leet and r['repo'].endswith('/LeetCUDA'):return '已单独核 LeetCUDA 作者资料','r03_b_leetcuda.tsv','原 README 勾选项、对应源码或显示计时行'
 if not s.strip():return '空文件','', '固定 blob 字节数为零或只含空白'
 if r['repo']=='.' and p.startswith(('gpu-wiki/schema','gpu-wiki/skills','plugins/gpu-wiki','gpu-wiki/tools','gpu-wiki/CLAUDE','gpu-wiki/README')):return '知识查询/入库工具边界','r03_b_records.tsv；r03_a_hardware_records.tsv','schema、提示或校验；原 GPU 知识回主记录'
 if p in ('docs/quickstart.md','observability/USAGE.md') and r['repo']=='.':return '工程使用/可观测性入口','r03_b_target_actions.tsv.gz','卡名用作任务/显示示例，未从中提单卡实测'
 if p.endswith('sm103_kernel_type.hpp') or p.endswith('library/arch_mappings.h') or p=='examples/77_blackwell_fmha/README.md':return 'SM103 源事实已核','r03_b_实取.md','枚举、工具范围或支持版本按原页分别呈现'
 if p in ('docs/installation.rst','scripts/task_test_jit_cache_package_build_import.sh') and r['repo'].endswith('/flashinfer'):return 'SM103 缓存编译入口已核','r03_b_实取.md','构建列表及编译版本条件'
 if q.endswith(('.rst','.rst.txt')):
  incl=[];toc=False
  for i,l in enumerate(lines):
   m=re.search(r'^\s*\.\.\s+(\w+)::\s*(.*)',l)
   if m:
    if m[1] in ('autoclass','automodule','autofunction','doxygenfunction','doxygenclass','doxygennamespace','doxygengroup','doxygenfile','autosummary','toctree','include','literalinclude'):
     toc=True;incl.append(str(i+1)+' '+m[1]+' '+m[2].strip())
  if toc:return '文档构建所列 API 或导航',' | '.join(incl),'按原显式 directive 回对应模块/标题；EULA 实现仅定位'
 if re.search(r'(^|/)(?:\.ci|\.gitlab|\.github|docker|jenkins|nightly|packaging|ci)/',q) or re.search(r'(^|/)(?:develop\.sh|setup(?:_[\w]+)?\.py|contributing\.rst)$',q):
  return '工程环境、打包或 CI','', '所在脚本/清单维护部署或 CI；涉及 CUDA 版本的显式条件已在全源和 target 表筛查'
 if suffix=='.json':
  try:j=json.loads(s)
  except ValueError:return 'JSON 格式需格式/生产者核对','','文本无法按标准 JSON 解码'
  ks=list(j.keys()) if isinstance(j,dict) else []
  hints=[k for k in ks if re.search(r'gpu|arch|hardware|peak|bandwidth|latency|shape|correct|metric|latency|kernel|dtype',k,re.I)]
  short=', '.join(k for k in ks if len(k)<=60)[:240]
  if hints:return '结构化输入合同或数据，需生产器与来源授权','/'+', /'.join(hints),'有技术字段；公开实测值回原报告，未自行填值'
  return '工程配置/数据结构；无已确认设备读数','顶层键 '+short, '单独文件未给可归属的 GPU 测量或实现合同'
 if suffix=='.py':
  try:t=ast.parse(s)
  except (SyntaxError,ValueError):return 'Python 语法环境待核','','需相应版本解释器；保留固定源码'
  uses=[]
  for n in ast.walk(t):
   if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef)):
    uses.append(str(n.lineno)+' '+n.name)
  if q.endswith('/__init__.py') and not uses:return '包空间入口','', '无函数/类实现；继续对应子模块'
  if 'test' in q and p.endswith(('run_all_tests.py','__main__.py')):return '测试驱动入口',' | '.join(uses),'实际算子测试属性回各被调用测试'
  return '需进一步核技术适用性的 Python 实现',' | '.join(uses),'已读函数/类边界；所见结构不足以独立推出 GPU 规律'
 if suffix in S.CXX:
  refs=[str(i+1)+' '+m[1] for i,l in enumerate(lines) for m in [re.search(r'^\s*#\s*include\s*[<"]([^>"]+)',l)] if m]
  if refs:return '声明或转发单元；应用条件待回所属实现',' | '.join(refs),'以实际 include 路径继续；模板语义/数据限制仍待核'
  return '需进一步核技术适用性的 C/C++ 单元','', '固定文本未给当前提取类别可单列的调用/断言，保留该版本'
 if p.endswith('CMakeLists.txt') or suffix=='.cmake':
  cmds=[str(i+1)+' '+m[1] for i,l in enumerate(lines) for m in [re.search(r'^\s*([\w]+)\s*\(',l)] if m]
  return '构建配方的命令或项目宏',' | '.join(cmds), '入口及位置可重查；展开后的 CUDA 目标依赖实际配置'
 if re.search(r'profil|ncu|bench|tuning|perf|trace|cached_result',q):return '算子、诊断或数据原件待核条件','', '有性能/工具线索；输入、计时口径、原机或许可尚待逐条对照'
 if suffix in ('.md','.rst','.txt'):
  heads=[str(i+1)+' '+l.lstrip('# ')[:120] for i,l in enumerate(lines) if l.startswith('#')]
  return '有文字线索，需按原章技术复核',' | '.join(heads),'章节、操作说明或说明表仍需判断是否有独立 GPU 事实'
 return '其他格式需按本工具入口复核','','阐释须依赖文件的消费工具或授权'
obj={};cache={}
with gzip.open(S.BASE/'r03_b_open.tsv.gz','wt',compresslevel=3) as f:
 w=S.tsv(f,'repo|path|blob|final_source_treatment|links_symbols_or_section|reason_and_remaining_work')
 for r in read(S.BASE/'r03_b_final_units_review.tsv.gz'):
  if r['state']=='已取有条件关系/接口或显式导航':continue
  oid=r['blob'];rel=r['repo'];key=(oid,r['path'],rel)
  if rel not in obj:obj[rel]=S.Objects(S.POOL/rel)
  if oid not in cache:cache[oid]=obj[rel].read(oid)
  a,b,c=expose(r,cache[oid],None);w([rel,r['path'],oid,a,b,c])
for o in obj.values():o.close()
