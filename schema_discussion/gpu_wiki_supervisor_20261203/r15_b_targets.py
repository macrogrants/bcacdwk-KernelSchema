from r15_b_common import *
from r15_b_assert import source,url,area
from r03_b_source import valid_license
from r13_b_routes import excluded
from collections import defaultdict
import ast
def run():
 files={(r['repo'],r['path']):r for _,r in rows('r11_a_source_files.tsv.gz')};targets={r['R3_target_row']:r for r in allrows('r11_a_targets.tsv.gz')};ccrules={(r['role'],r['source_line']):r['primary'] for r in allrows('r15_b_cccl.tsv.gz')}
 gr=defaultdict(dict);out=[];pub=[];tabs={}
 for j,r in rows('r03_b_target_actions.tsv.gz'):
  t=targets[str(j)];repo,p,bl,n=r['repo'],r['path'],r['blob'],int(r['hit_line']);meta=files.get((repo,p)) or {};tag=r['target'];role=t['source_role'];scope=t['condition_or_scope'];state=r['knowledge_status'];key=(str(j),repo,p,n);reason='';dest='';msg='';cls='target'
  if excluded(repo,p) or '/prs/' in p or not valid_license(meta.get('license','')):reason='排除或仅定位：该父仓/来源资产或文件许可不能作本编程事实的依据'
  elif (q:=r['canonical_evidence']).startswith(('r03_b_cccl_ptx.tsv.gz:','r03_b_cccl_ptx_tests.tsv.gz:')):
   tab,n0=q.split(':');dest=ccrules['definition' if 'tests' not in tab else 'compile-test',n0];reason='同一 CCCL 实例化、重载与目标 guard'
  elif state.startswith('仅定位') and ('migrated-record' in state or 'hardware-A' in state):
   reason='归并语法：此处只是迁移记录或硬件 schema 的目标名字；实际旧记录和硬件字段单列'
  else:
   line=source(repo,bl)[n-1].strip();ext=Path(p).suffix.lower()
   if (state in ('预处理条件的具体效果','预处理目标门禁') and '启用' in r['payload_or_next']):
    msg='条件 '+code(line.removesuffix('\\').strip())+' 的编译分支'+r['payload_or_next'].replace('此条件块','')+'。'
   elif role.startswith('预处理条件') or line.startswith(('#if','#elif')) and len(line)<145:
    msg='预处理判断 '+code(scope or line.split('//')[0])+' 决定源码是否进入该目标路径，具体设备运行另证。'
   elif state=='软件标识/换算待按本表使用':
    nums=re.findall(r'\b(?:\d{2,3}[af]?|Sm\d{2,3}[af]?)\b',line);msg='此库把目标名 '+code(tag)+' 与本地架构枚举/数值 '+code(', '.join(dict.fromkeys(nums)) or tag)+' 关联。该映射只用于代码选择。'
   elif 'schedule 枚举' in role or state in ('C++ 分发关系','tactic 枚举/候选') or '模板实参' in role:
    toks=re.findall(r'\b(?:Kernel[A-Z][\w]+|Sm\d{2,3}[af]?|CutlassTileConfig\w*|CtaShape\w*|ClusterShape\w*|OpClass\w+|_\d+SM_sm\d+|[A-Za-z]\w*(?:Sm|SM)103[\w]*)\b',line);specific=list(dict.fromkeys(x for x in toks if x.lower() not in [tag.lower(),'clusterShape'.lower()]))
    if specific:msg='该版在 '+code(tag)+' 的选择器/实例表中出现 '+', '.join(code(x) for x in specific)+'。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。'
    else:reason='归并语法：这处枚举或模板名只复现架构标签，未给不同调度的参数或选择规则'
   elif '清单' in role or '构建' in role and ext in ('.cmake','.txt','.py','.sh') or state in ('构建清单关系','命令或构建目标'):
    toks=re.findall(r'(?:[\w./-]+\.(?:cu|cuh)|cutlass_(?:test|example)[\w]*|(?:sm|compute)_\d+[af]?|--?gencode|CUTLASS_NVCC_ARCHS)',line)
    if toks:msg='构建把 '+', '.join(code(x) for x in dict.fromkeys(toks))+' 纳入 '+code(tag)+' 的候选。只有完成这一版编译/链接才取得可检验的模块。'
    else:reason='排除：构建或测试工程中的名字不足以说明任何额外编译条件'
   elif '运行或编译时判断' in role or state in ('可执行分支','预处理条件的具体效果'):
    if len(line)<200 and not any(w in line for w in ['https','"ERROR','Copyright','"Unsupported']):
     msg='此处分支对 '+code(tag)+' 使用 '+code(line.split('//')[0].strip().rstrip('{:'))+' 的判断；它仅在调用到该函数或选中相应模板时起作用。'
    else:reason='待核：目标出现在长分支表达式中，需核实选择效果'
   elif '目标的编译能力 guard' in role:
    gds=re.findall(r'(?:NV_[\w_]+(?:\([^)]{0,40}\))?|__CUDA_ARCH__[<>=!\s]+\d+)',line)
    if gds:msg='实例化受 '+', '.join(code(s) for s in dict.fromkeys(gds))+' 约束，目标标签为 '+code(tag)+'。'
    else:reason='待核：能力 guard 的宏定义和消费方需配对'
   elif role.startswith(('注释','作者文档','类型/模板','CCCL 对不支持','原权限','配置、映射')) or ('注释' in state or '名字' in role):
    reason='排除：此命中只证明注释、名称、候选枚举或已知缺支持的诊断中出现卡名；无独立可执行门禁'
   elif re.search(r'^\s*(?://|/\*|\*|# )',line) or line and re.search(r'^\s*(?:namespace|from|import|class|struct|#include)\b',line):reason='排除：声明或原文字样未独立绑定板型、执行结果或精确特化条件'
   else:reason='待核：原位置虽含架构字样，尚需核清传入对象与源码效果'
   if msg:
    arch=slug(tag.split(',')[0]);pr='sm103' if re.search(r'(?:sm|compute)_?103|B300|GB300',tag,re.I) else 'other-targets';sg=(p,bl,n,msg)
    gr[pr].setdefault(sg,[]).append((j,repo));continue
  out.append([j,reason,dest])
 for k,items in gr.items():
  parent=KERN+'#target-evidence'
  for j,batch in enumerate(chunks(sorted(items.items()),90),1):
   pg=KERN.replace('target-selection',k+'-target-selector-sites'+('-'+str(j) if len(items)>90 else ''));o=[]
   for (p,bl,n,msg),members in batch:
    a='target-'+sh(bl+p+str(n)+msg)[:13];o.append(region(pg,a)+' '+msg+' [具体源行]('+url(members[0][1],p,n)+')')
    for idx,ri in members:out.append([idx,'固定原件的编译/分发关系',pg+'#'+a])
   page(pg,'架构 '+k+' · 编译与分发条件'+('（'+str(j)+'）' if len(items)>90 else ''),'对照同一修订的条件宏、实例或构建项判断候选能否进入编译，这些证据不替代独立目标卡运行。','\n\n'.join(o),parent);sub(parent,link(parent,pg,'按精确目标看选择条件 '+k+('（'+str(j)+'）' if len(items)>90 else ''))+'。')
 dump('r15_b_target_evidence.tsv.gz','r03_line disposition primary',out)
if __name__=='__main__':run()
