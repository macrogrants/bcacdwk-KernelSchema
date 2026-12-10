"""将每个 R3 输入记录按实际动作/参数的技术含义分组，保留逐项回查键。"""
from collections import Counter,defaultdict
import csv,gzip,re,hashlib
from pathlib import Path
from r09_b_common import D,rows,dump,writer
from r11_a_source import NON,GEN,NONGIT,spans
from functools import lru_cache
schema=[
('scale',r'(?:ScaleFactor|BlockScale|SFVec|ElementSF|LayoutSF|block_scale|sfa_|sfb_|scaled_|_scale|Scale[A-D])','如何将 payload 与 scale 配对','分别核 scale 元素类型、分组长度、layout 和消费端；相同 payload 宽度不保证 ABI 相同。'),
('layout',r'(?:Layout|Stride|Major|stride|layout|cosize|partition|coalesce|swizzle|recast|make_tensor)','坐标怎样映到实际地址','核 shape、stride 与 mode，再确定 per-thread 分区或 backing store。'),
('tiling',r'(?:Tile|Cluster|WarpShape|Threadblock|Shape|kBlock|kHeadDim|kNumWarps|kThreads|AtomShape)','怎样选 tile、cluster 与 warp 几何','读真正绑定给 mainloop 的形状和 cluster；测试名只用作识别。'),
('datatype',r'(?:Element|Accumulator|DataType|Dtype|dtype|Numeric|float_e|half_t|bfloat16|OpClass|Precision)','输入、累加和回写各是什么类型','按 operand 与 epilogue 分列元素类型、累加器和输出类型；转换舍入另验。'),
('align',r'(?:[Aa]lign|[Dd]ivisib|sizeof_bits|can_implement|is_rmem|is_smem|is_gmem)','向量化或后端可接受哪些输入','将显式入口断言和模板条件应用到实际地址、逻辑尺寸、stride 或空间。'),
('compute',r'(?:[Mm]ma|[Gg]emm|[Cc]onv|[Mm]atmul|[Ss]oftmax|Epilogue|[Rr]educt|[Ss]can)','选的是什么计算/epilogue 路径','核算子、specialization、epilogue 及调用端约束；声明不能代替实际分发。'),
('synch',r'(?:[Bb]arrier|[Aa]rrive|[Ww]ait|[Ff]ence|[Pp]ipeline|[Ss]tage|[Ss]ync|[Cc]ommit|[Tt]mem)','生产、消费与生命周期怎样排序','区分发起、提交、完成、可见性和资源回收。先找参与主体以及匹配的消费者。'),
('copy',r'(?:[Cc]opy|[Ll]oad|[Ss]tore|[Tt][Mm][Aa]|transfer|Mem(?:cpy|set|Alloc)|[Tt]ransport)','实际读写经哪种指令/复制路径','核源目地址空间、拷贝粒度、异步 completion 和内存访问方向。'),
('target',r'(?:[Aa]rch|CUDA_ARCH|Sm\d|[Vv]ersion|[Ss]chedule|[Dd]ispatch|[Tt]actic|kernel_name)','哪个目标和 backend 真正可用','编译门禁、候选枚举与 runtime dispatch 分开查；需取选中的变体。'),
('reference',r'(?:[Aa]ssert|[Cc]heck|[Tt]est|[Ee]xpect|[Rr]eference|[Aa]llclose|[Tt]olerance|[Ee]qual|[Vv]erify|[Ee]rror)','如何判断输出和失败条件','区分静态断言、运行拒绝、测试数据、比较式与实际执行状态。'),
('resource',r'(?:[Oo]ccup|[Rr]egist|[Ss]mem|[Ss]hared|[Ww]orkspace|[Aa]lloc|[Mm]emsize)','资源怎样随实例变化','寄存器、buffer、共享内存和 workspace 各属于不同所有者、生命周期与作用域。'),
('schedule',r'(?:[Ll]aunch|[Ss]tream|[Dd]evice|[Gg]rid|[Rr]ank|[Gg]roup|[Bb]atch|[Tt]hread)','启动和任务分工怎样绑定','检查 launch 参数、batch/group、rank 和同步范围；再找实际 device 回显。')]
schema=[(n,re.compile(p),q,s) for n,p,q,s in schema]
SPECIAL={
'cccl_ptx':('cccl','按 r11_a_cccl.tsv 的家族和签名找文档目标/定义。'),
'cccl_ptx_tests':('cccl-test','同指令的函数指针实例化测试限定于列出的 guard。'),
'correctness_cache':('reference-cache','每个测试问题及 dtype 组合对应三份输入哈希和一个 D reference；只有缓存数据。'),
'manual_cells':('manual-cell','原配置表的行对象、列、版本和单位共同限定一个值；同 blob 五栈解释回定版章节。'),
'sm103_tests':('sm103-tests','tile 与 cluster 取实例化参数；区分 VS16/VS32、scheduler 及 TestSmall 的配置。'),
'flashinfer_dispatch':('flashinfer-backend','支持表按 CC/routine 读取可选后端；空格与已启用 tactic 分开。'),
'flashinfer_b200_join':('b200-bench','原 NVIDIA_B200 的版本、routine、backend 及 PERF 对齐 CSV；非 B300 launch。'),
'flashinfer_b200_runs':('b200-run','按原 argv、run 边界与结果查版本；不是独立的编译支持证据。'),
'leetcuda':('leet','原变体或作者计时回原 operator、原目标与计时窗口。'),
'cula_author_rows':('cula','原标签/算子/配置及 kernel-only 或 wrapper 定义适用于该作者表行。'),
'ncu_rules':('profile','NCU 工具判别谓词原样归 R11B 的版本化诊断说明。'),
'migration_origins':('history','回 r11_a_history.tsv 的 record、原章；生成器派生字段不充作实测。'),
'target_actions':('target-action','按实际预处理、tactic、构建输入、注释、原平台或权限判断目标证据层级。')}
def clean(s):return re.sub(r'\s+',' ',s.strip())
@lru_cache(maxsize=120000)
def semantic(k,s):
 if k in ('CUDA timing','NCU metric key','authored table'):return ('profile' if k!='authored table' else 'author-table','按原事件窗口、单位及设备判断；原表未标采集方法时保留原性质。')
 if k in ('test declaration','Python assertion','Python rejection','Python boolean gate','reference check','测试/运行检验片段','Python 测试谓词','compile assertion'):
  pref='门禁' if k!='test declaration' else '测试定义'
 else:pref=k
 for n,pat,_,note in schema:
  if pat.search(s):return n,note
 return 'glue','该行是源内'+pref+'；具体符号/类型/调用或语句不构成一个独立硬件结论。'
def classify(name,r,repo):
 stem=name.split('/')[-1].removeprefix('r03_b_').split('.tsv')[0]
 kind=r.get('kind') or r.get('evidence') or r.get('type') or r.get('knowledge_status') or stem
 p=r.get('path',r.get('canonical_path',r.get('source',r.get('source_path',''))))
 comp=repo.split('/')[-1];v=r.get('derived_fact') or r.get('derived_value') or r.get('value') or r.get('technical_operands') or r.get('payload_or_next') or ''
 if stem in SPECIAL:
  family,note=SPECIAL[stem]
  sym=r.get('wrapper_symbol') or r.get('wrapper') or r.get('routine') or r.get('operation') or r.get('mainloop_schedule') or r.get('section','').split('/')[-1].strip() or r.get('operator_and_regime') or r.get('kind') or r.get('knowledge_status',kind)
  return family,sym[:110],note
 if comp in NON or comp.startswith('actlize_') or NONGIT.search(p):return 'non-target',kind,'父组件或具体路径为其他编译器/平台，仅独立测量、文献和工具另核。'
 if comp in GEN:return 'general-dependency',kind,'此记录是通用库/工具依赖，不作为专门 GPU 编程接口。'
 family,note=semantic(kind,v[:230])
 # Collapse by actual operation or role. Generic template/type symbols group by semantic role instead of source line syntax.
 if kind=='PTX spelling':sym=v.split('；')[0].split()[0]
 elif kind in ('CuTe DSL operation','CuTe partition/copy','CUDA operation','CUDA timing'):sym=v.split('；')[0].removeprefix('调用 ').strip()[:85]
 elif kind in ('C++ 调用的实参','Python 工具/测试调用','模板选取/显式参数'):
  root=re.match(r'[\w:.]+',v);sym=(root[0].split('::')[-1] if root else kind)[:85]
 else:sym=kind
 return family,sym,note
def main():
 locks=list(rows('r09_b_h1_locks.tsv'));names={Path(r['relation_shard']).name:r['repo'] for _,r in locks}
 groups={};stats=defaultdict(Counter);index=defaultdict(dict);outputs=[]
 def plate(name,rel):
  p='r03_b_分片/'+name if name in names else name
  for i,(physical,r) in enumerate(rows(p),2):
   repo=r.get('repo',r.get('canonical_repo',rel));f,s,n=classify(name,r,repo)
   key=(f,s,n);g=groups.setdefault(key,len(groups)+1);index[name][i]=g,physical;stats[g][p]+=1
 for n,rel in names.items():plate(n,rel)
 plate('r03_b_contracts.tsv.gz','')
 tabs=set(r['table'] for _,r in rows('r03_b_supplement_routes.tsv.gz'))
 for name in sorted(tabs):plate(name,'')
 with gzip.open(D/'r11_a_relation_members.tsv.gz','wt',compresslevel=4) as o:
  w=writer(o,'upstream R3_logical_record physical_source_table_and_start group decision')
  for manifest,cols in [('r03_b_routes.tsv.gz',('source_table','row_1based_including_header')),('r03_b_supplement_routes.tsv.gz',('table','source_row'))]:
   for i,r in rows(manifest):
    n=r[cols[0]];j=int(r[cols[1]]);g,physical=index[n][j];first=r.get('first_occurrence','');stat='同 R3 内容/许可键归并到 '+first if first and first!=f'{n}:{j}' else '按源关系归组'
    w.writerow([('R3:'+str(i) if manifest=='r03_b_routes.tsv.gz' else 'S3:'+str(i)),n+':'+str(j),('r03_b_分片/' if n in names else '')+n+':'+str(physical),g,stat])
 for (f,s,n),g in groups.items():
  sources=stats[g];outputs.append([g,f,s,n,sum(sources.values()),len(sources),','.join(sorted(sources))])
 dump('r11_a_relation_groups.tsv.gz','group semantic_family operation_or_relation meaning_in_scope input_records input_tables table_names',outputs)
 print('groups',len(groups), 'members',sum(sum(x.values())for x in stats.values()))
if __name__=='__main__':main()
