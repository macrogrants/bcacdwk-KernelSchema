"""逐目标字样，分清预处理、配置/声明、注释和实际表达式。"""
from r09_b_common import D,rows,dump
from r03_b_source import POOL,Objects
from r11_a_source import NON,GEN,NONGIT,ARCH
from collections import defaultdict,Counter
from pathlib import Path
import re
def main():
 meta={(r['repo'],r['path']):(r['R3_stage'],r['license']) for _,r in rows('r11_a_source_files.tsv.gz')}
 ob={};cache={};rc=[];outs=[];locks={r['repo']:r['rev'] for _,r in rows('r09_b_h1_locks.tsv')}
 for i,r in rows('r03_b_target_actions.tsv.gz'):
  repo,p,oid=r['repo'],r['path'],r['blob'];state,lic=meta[repo,p];n=int(r['hit_line']);base=Path(p).suffix.lower()
  if repo not in ob:ob[repo]=Objects(POOL/repo)
  if oid not in cache:cache[oid]=ob[repo].read(oid).splitlines()
  lines=cache[oid];s=lines[n-1].strip();target=r['target'];cond='';tokens=','.join(dict.fromkeys(ARCH.findall(s)))
  if repo.split('/')[-1] in NON or any(x in state for x in ('non-target','rights','eula','locator-only','hardware-A','migrated-record')):act='原权限/非指定目标/已有专表；仅回源，不作编程支持';cond=state
  elif base in {'.md','.rst','.html','.txt'} and Path(p).name!='CMakeLists.txt':act='作者文档/导航/支持表，限定在对应版本；无 executable dispatch 证据'
  elif s.startswith(('//','/*','*','"""',"'''")) or base=='.py' and s.startswith('#'):act='注释或文档文字；与实现和版本分别核'
  elif re.search(r'^#\s*(?:if|elif|ifdef|ifndef)\b',s):act='预处理条件决定编译分支';cond=re.sub(r'\s+',' ',s.split('//')[0])[:160]
  elif re.search(r'^#\s*(?:define|include|undef)',s):act='分发头/宏定义，仅在包含方和预处理条件成立时生效'
  elif 'NV_IF_TARGET' in s or 'NV_HAS_FEATURE' in s or 'NV_PROVIDES' in s:act='具体目标的编译能力 guard，核目标列表与包版本'
  elif re.search(r'\b(?:if|elif|case|return|assert|raise|switch)\b',s):act='运行或编译时判断/返回式；只有调用该入口才走此分支';cond='涉及本行的 '+', '.join(dict.fromkeys(re.findall(r'\b(?:if|elif|case|return|assert|raise|switch|is_same_v|isinstance|defined)\b',s)))
  elif re.search(r'\.cu["\']|gencode|[-]arch|CMAKE_|CUDA_ARCH|/sm103/|source_files|cutlass_example|cmake|add_(?:subdirectory|library|executable)',s,re.I):act='源文件/构建目标或编译选项登记；实际实例化和最终模块另核'
  elif base=='.json' or re.search(r'(?:^|[: =])(\{|\[)|ARCH_MAP|_ARCHS|SUPPORTED_ARCH',s,re.I):act='配置、映射或候选枚举；上层选择与运行状态需要调用端'
  elif re.search(r'\b(?:class|struct|using|typename|template|namespace|extern|def|import|from)\b|[A-Za-z]\w*<[^>]*[Ss][Mm]103',s):act='类型/模板、导入或接口声明，实际选中须看对应调用/构建'
  elif 'is_only_supported_on_' in s:act='CCCL 对不支持分支的具名链接诊断；不代表本次构建已触发';cond='回同一 wrapper 的预处理 guard 与 overload'
  elif 'KernelScheduleType.' in s or 'enum_auto(' in s or re.search(r'Kernel(?:PtrArray)?TmaWarpSpecialized|KernelPrefetchType',s):
   act='schedule 枚举、查表或模板实参；实际实例由调用方选择'; cond=', '.join(dict.fromkeys(re.findall(r'(?:1Sm|2Sm|1SM|2SM|Vs(?:16|32)|PtrArray|DisablePrefetch|TmaPrefetch|PrefetchType|Sm103)',s,re.I)))
  elif re.search(r'cutlass::arch::Sm103|OpClassBlockScaledTensorOp|_[12]SM_sm103|Sm103\s*[,>]',s,re.I):
   act='将 SM103 架构或 blockscaled 类作为模板实参；所见 specialization 要在对应实例中才生效';cond='TEST 定义另核该行上下文' if 'test/' in p else '参数/特化定义'
  elif Path(p).name=='CMakeLists.txt' or re.search(r'(?:sm103|SM103)[\w.-]*\.(?:cu|inl|hpp|py)',s):act='编译清单、示例或测试文件的登记；目标工件待编译验证'
  elif re.search(r'^[\x22\x27][^:]+[\x22\x27]\s*:',s) or re.search(r'_sm103[\w]*\s*=',s,re.I):act='字典标签、命名别名或变量赋值；仅证明这份代码带该映射'
  elif re.search(r'(?:SM_103|SM103|sm103)[A-Za-z_0-9]*::|[\w]+Sm103[\w]*(?:,|>|\))',s):act='定版符号或类型限定，原行实例参数需与具体入口组合判断'
  else:act='目标字样位于源表达式/名称；范围限此标识，没有单独建立设备支持断言'
  outs.append([i,repo,locks[repo],p,n,target,tokens,act,cond,r['canonical_evidence'],lic])
 for o in ob.values():o.close()
 dump('r11_a_targets.tsv.gz','R3_target_row repo rev path line original_key target_spellings source_role condition_or_scope prior_specialized_evidence rights',outs)
 for i,r in rows('r11_a_cross_r10.tsv'):
  subj=r['subject'];p=r['coordinate'];match=re.match(r'[0-9a-f]{40}:(.+):(\d+)$',p);route=r['anchor'];state='主段按原 R10 字段、适用性和置信级别'
  if match:
   names=sorted((x for x in locks if match[1].startswith(x+'/')),key=len,reverse=True);rp=names[0] if names else '.';sub=match[1][len(rp)+1:] if names else match[1]
   if rp.split('/')[-1] in NON or rp.split('/')[-1].startswith('actlize_') or NONGIT.search(sub):
    state='排除非目标语言/平台；原设备属性/工具观测仍留 R10';route='R10 '+r['R10_primary']
   elif '硬件' in r['action'] or '计数' in r['action']:route='原 Profile / '+r['R10_primary']
   elif not route:route='programming/cuda-cpp/target-selection.md#kernel-resources'
  if not route:route='programming/ptx/b300-blockscaled-mma.md#build-target' if 'R11/R12' in r['action'] else 'programming/cuda-cpp/target-selection.md#kernel-resources'
  rc.append([i,r['id'],r['R10_primary'],r['subject'],r['source_fact'],r['coordinate'],route,state,r['action']])
 dump('r11_a_r10_resolution.tsv','r11_cross_row id primary subject actual_field source proposed_resolution disposition R10_action',rc)
if __name__=='__main__':main()
