"""Reconcile fixed-tree entries against A and route all normalized source facts to proposed issue pages.
Speculative source and tool tags stay reviewable; only identical object, lines, kind and derived result merge."""
import collections,csv,gzip,hashlib,pathlib,re
import r03_b_source as S
def rows(path):
 opener=gzip.open if str(path).endswith('.gz') else open
 with opener(path,'rt') as f:yield from csv.DictReader(f,delimiter='\t')
def slug(s):return re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')
def route(p,kind,s,org):
 q=p.lower();t=(q+' '+kind+' '+s).lower()
 if kind.startswith('NCU') or 'ncu' in q and ('metric' in q or 'classif' in q):
  return 'profile/nsight-compute（平台及采集版由原报告确定）','读精确后缀、回原会话；首例可链 b300-mxfp4-gemm#launch'
 if kind=='authored table' or '文档量纲' in kind:
  return '原表与算子案例待核作者、工具、卡和计时边界','保留源行；完整值行见独立作者表'
 if 'sass opcode' in kind.lower():
  return 'programming/sass/machine-instructions.md#static-disassembly','同一 cubin、函数、PC 与动态实测分层'
 if kind=='PTX spelling':
  topic= 'mma' if re.search(r'mma\.|wgmma|tcgen05',s.lower()) else ('copy-and-synchronization' if re.search(r'cp\.async|barrier|mbarrier|fence|bar\.',s.lower()) else ('warp-collectives' if re.search('shfl|redux|vote|match',s.lower()) else 'data-movement'))
  return 'programming/ptx/'+topic+'.md#source-forms','源码拼写；实际 PTX 及规范适用版另核'
 if kind=='CUDA timing':
  return 'programming/cuda-cpp/timing.md#measurement-window','API 调用设置；卡与实际计时来自报告'
 ispy=q.endswith('.py')
 if ispy and re.search(r'cute|cutlass.*dsl|quack',q+' '+org.lower()+' '+s.lower()):
  stack='cute-dsl'
 elif ispy:stack='cuda-cpp'
 elif re.search(r'/cute/|/cutlass/|cute::|cutlass::|cutlass|/cute-',q+' '+s.lower()+' '+org.lower()):stack='cute-cpp'
 else:stack='cuda-cpp'
 if ('sm103' in q or 'sm_103' in q) and ('blockscaled' in t or 'fp4' in t or 'mxf4' in t):
  page={'cuda-cpp':'b300-mxfp4-gemm','cute-cpp':'b300-blockscaled-gemm-layout','cute-dsl':'b300-blockscaled-gemm'}[stack]
  anchor='source-constraints'
 elif re.search(r'warp|shfl|shuffle|reduc|ballot',q):
  page='warp-collectives';anchor='implementation'
 elif re.search('epilogue|activation|quantiz',q):page='epilogues-and-conversion';anchor='implementation'
 elif re.search('mma|gemm|matmul|conv|attention|fmha|fmha|mla',q):page='matrix-and-attention-kernels';anchor='implementation'
 elif re.search('copy|tma|barrier|pipel|smem|memory|load|store|async',q):page='memory-and-synchronization';anchor='implementation'
 elif re.search('layout|tile|tensor|swizzle|stride',q):page='tensor-layout';anchor='implementation'
 elif re.search('test|valid|numerical|reference',q):page='correctness';anchor='verification'
 elif re.search('arch|build|compile|jit|cmake|install',q):page='target-selection';anchor='build'
 elif re.search('scan|sort|merge|selection',q):page='scan-and-sort';anchor='implementation'
 else:page='kernel-configuration';anchor='source-constraints'
 return 'programming/'+stack+'/'+page+'.md#'+anchor,'待编排；限对应版本的源码/测试条件'
def run():
 root=S.BASE;all_locks=list(rows(root/'r03_a_locks.tsv'));verified={r['repository']:r for r in rows(root/'r03_a_verified_sources.tsv')}
 seen={};statuses=collections.Counter();classes=collections.Counter()
 with gzip.open(root/'r03_b_routes.tsv.gz','wt',compresslevel=3) as rr,open(root/'r03_b_coverage.tsv','w') as su:
  rout=S.tsv(rr,'source_table|row_1based_including_header|stable_source_fact_id|first_occurrence|proposed_primary|stage')
  out=S.tsv(su,'repo|sha|entries|blobs|gitlinks|classified|exact_denom_match|files_with_structured_facts|source_observations|partial_technical|rights_or_data_locator|non_target_frontend|per_status_counts')
  def record(table,ordinal,b,n,e,k,ctx,fact,org,p,L):
   id=hashlib.sha256('\0'.join([b,str(n),str(e),k,ctx,fact,L]).encode()).hexdigest()[:24]
   loc=table+':'+str(ordinal)
   dest,reason=route(p,k,fact,org)
   if id in seen:
    first,dest=seen[id];reason='相同 blob、原行、上下文、类型、归纳和许可；并入主行'
   else:first=loc;seen[id]=(loc,dest)
   rout([table,ordinal,id,first,dest,reason]);classes[k]+=1
  for lock in all_locks:
   rel=lock['path'];key='aka' if rel=='.' else S.safe_key(rel);rev=lock['sha']
   tab=key+'.'+rev[:12];F=S.OUT/(tab+'.files.tsv.gz');K=S.OUT/(tab+'.facts.tsv.gz')
   entries=list(rows(F));state=collections.Counter(r['disposition'] for r in entries);statuses.update(state)
   N=len(entries);expected=verified[rel];assert N==int(expected['total_entries'])
   data={r['path']:r for r in entries};nf=0
   for i,r in enumerate(rows(K),2):
    p=r['path'];record(K.name,i,r['blob'],r['line'],r['end'],r['kind'],r['context'],r['derived_fact'],rel,p,data[p]['license']);nf+=1
   assert nf==sum(int(r['fact_count']) for r in entries)
   out([rel,rev,N,int(expected['blobs']),state['recursive-lock'],N,True,state['partial-derived'],nf,state['pending-technical'],sum(state[k] for k in ('rights-location','eula-location','locator-only')),state['non-target-check'],' | '.join(k+'='+str(v) for k,v in sorted(state.items()))])
  tab='r03_b_contracts.tsv.gz'
  for i,r in enumerate(rows(root/tab),2):
   record(tab,i,r['blob'],r['line'],r['end'],r['kind'],r['scope']+'; '+r['conditions'],r['derived_value'],r['canonical_repo'],r['canonical_path'],r['license'])
 print('canonical normalized observations',len(seen),'before merge',sum(classes.values()),'status',dict(statuses))
if __name__=='__main__':run()
