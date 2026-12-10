"""Inspect every target-hit interval in its fixed source. Preserve exact secondary semantics and permit only licensed derived operands."""
import ast,bisect,collections,csv,gzip,re
from pathlib import Path
import r03_b_source as S
def read(p):
 with (gzip.open(p,'rt') if str(p).endswith('.gz') else open(p)) as f:yield from csv.DictReader(f,delimiter='\t')
by=collections.defaultdict(list)
for r in read(S.BASE/'r03_b_target_mentions.tsv.gz'):by[(r['repo'],r['path'],r['blob'])].append(r)
cc=collections.defaultdict(list)
for tab,name,field in (('r03_b_cccl_ptx.tsv.gz','source_doc','heading_line'),('r03_b_cccl_ptx_tests.tsv.gz','source_test','source_line')):
 for i,r in enumerate(read(S.BASE/tab),2):cc[r[name]].append((int(r[field]),tab+':'+str(i)))
def cpp_conditions(lines):
 out={};stack=[];i=0
 while i<len(lines):
  n=i+1;s=lines[i].strip()
  while s.endswith('\\') and i+1<len(lines):i+=1;s=s[:-1]+' '+lines[i].strip()
  if re.match(r'^#\s*(?:if|ifdef|ifndef)\b',s):stack.append(s[s.index('#')+1:].strip())
  elif re.match(r'^#\s*(?:elif|else)\b',s) and stack:stack[-1]='alternative('+stack[-1]+') '+s.lstrip('#').strip()
  elif re.match(r'^#\s*endif\b',s) and stack:stack.pop()
  if re.match(r'^#\s*define',s):out[n]=(' & '.join(stack),re.findall(r'^#\s*define\s+([\w]+)',s)[0] if re.findall(r'^#\s*define\s+([\w]+)',s) else '')
  i+=1
 return out
outputs={}
with gzip.open(S.BASE/'r03_b_target_actions.tsv.gz','wt',compresslevel=3) as f:
 w=S.tsv(f,'repo|path|blob|hit_line|target|knowledge_status|payload_or_next|canonical_evidence')
 for (rel,p,oid),R in by.items():
  repo=S.POOL/rel
  if rel not in outputs:outputs[rel]=S.Objects(repo)
  lines=outputs[rel].read(oid).splitlines()
  cpp=cpp_conditions(lines) if Path(p).suffix.lower() in S.CXX else {}
  cl=cc.get(p,[]) if 'cccl' in rel else []
  for r in R:
   n=int(r['line']);token=r['observed_target_spelling'];x=lines[n-1].strip();state=r['status'];claim='';canon=''
   if state.startswith('仅定位'):claim=state+'，原文留原库'
   elif cl:
    idx=bisect.bisect_right([a for a,b in cl],n)-1
    if idx>=0:canon=cl[idx][1];state='合并到该指令重载/测试门禁';claim='按原 ISA、目标列表及签名复核'
   elif rel=='.' and (p.startswith('gpu-wiki/schema/') or p.startswith('gpu-wiki/skills/') or p.startswith('gpu-wiki/tools/') or p in ('gpu-wiki/README.md','gpu-wiki/CLAUDE.md')):
    state='保留查询/命名边界';claim='工具、schema、检索样例或测检中的卡名；产品规格回 hardware_wiki 及 A 的溯源';canon='r03_a_hardware_records.tsv'
   elif rel=='.' and (p.startswith(('docs/quickstart','observability/','skills/atrex-aka-light')) or p.endswith('/sandbox.py')):
    state='作业入口的原标签';claim='用于请求/选择/报告实例；实际采集单位和性能回原报告';canon='r03_b_case.md'
   elif p.startswith('docs/libcudacxx/ptx/'):state='PTX 文档入口';claim='由 wrapper 表、具体 ISA 及实现论证';canon='r03_b_cccl_ptx.tsv.gz'
   elif r['derived_condition']:claim=r['derived_condition']
   elif cpp and re.match(r'^(?:#\s*(?:if|elif)|defined\(|\(?\s*defined\()',x):
    j=n
    while j<len(lines) and lines[j-1].strip().endswith('\\'):j+=1
    defs=[]
    while j<len(lines):
     j+=1
     if re.match(r'^\s*#\s*(?:endif|elif|else|if)\b',lines[j-1]):break
     if j in cpp:defs.append(cpp[j][1])
    if defs:state='预处理条件的具体效果';claim='此条件块启用 '+', '.join(defs)
   if not claim and x.startswith('#include'):
    state='分发头文件归并';claim='包含 '+x.partition('include')[2].strip().strip('<>"')
   if not claim and p.endswith('CMakeLists.txt'):
    refs=re.findall(r'[\w/.-]*sm_?103[\w./-]*',x,re.I)
    if refs:state='构建清单关系';claim='该构建登记 '+', '.join(refs)
   if not claim and re.search('arch_mappings|arch_traits|arch_id|arch.h$',p,re.I):
    state='软件标识/换算待按本表使用';claim='卡与编译目标的本地枚举映射，不作真机识别'
   if not claim and p.endswith('gemm_configs.h'):
    state='tactic 枚举/候选';claim='仅列可选择 tile/schedule；实际选中值须见同次 launch'
   if not claim and 'fp4_gemm_cutlass_template_sm103.h' in p:
    state='C++ 分发关系';claim='同函数按 tile 和 cluster 选 launcher，取本行类型，结合 switch';canon='r03_b_实取.md'
   if not claim and p=='csrc/api/kda_sm100.cu':
    state='已排除为单独支持证据';claim='pybind 模块 docstring 标签；实际实现需复核 dispatch 与真机'
   if not claim and state in ('注释/文档，需与可执行分支对比','声明/名称'):
    claim='声明/注释作版本索引；真实可执行性必须回到调用或编译分支'
   if not claim and p.endswith(('.md','.rst')):
    claim='根据原 section 查应用条件及外部来源；标文档出现，未证明测试'
   if not claim:claim='代码具有目标标识；精确控制流或对实物的适用性尚待核，保留原行'
   w([rel,p,oid,n,token,state,claim,canon])
for obj in outputs.values():obj.close()
