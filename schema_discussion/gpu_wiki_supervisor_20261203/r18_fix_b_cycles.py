from r18_fix_b_base import *
from collections import defaultdict,Counter
import ast
def show(v):
 if isinstance(v,bool):return str(v).lower()
 if v is None:return 'null'
 if isinstance(v,(tuple,list)):return '×'.join(show(t) for t in v)
 if isinstance(v,dict):return ', '.join(k+'='+show(w) for k,w in v.items())
 return str(v)
def labels(names,values):
 assert len(names)==len(values),(names,values)
 return ', '.join(k+'='+str(v) for k,v in zip(names,values))
def opts(args):
 out={};i=0
 while i<len(args):
  arg=str(args[i]);assert arg.startswith('--'),args
  k,sep,v=arg[2:].partition('=')
  if not sep and i+1<len(args) and not str(args[i+1]).startswith('--'):i+=1;v=str(args[i])
  assert k not in out,(k,args);out[k]=v if v else True;i+=1
 return out
def runner_path(s):
 return 'suites/blackwell/runners/'+s+'/'+('cublaslt_case.cpp' if s=='cublas' else 'official/run.py' if s=='triton' else 'run.py')
def full_cutlass_func():
 tree=ast.parse(read(runner_path('cutlass')))
 names={'_set_cli_option','_cpp_equal_options','_full_mode_args'}
 module=ast.Module(body=[v for v in tree.body if isinstance(v,ast.FunctionDef) and v.name in names],type_ignores=[])
 gl={};exec(compile(module,'cutlass-full-mode','exec'),gl);return gl['_full_mode_args']
cut=full_cutlass_func()
META={'suite','mode','stratum','family','id','calls','candidate','probe_point','main_kernel','shape_tag','warmups','note','heldout','grid_formula','expected_grid_ctas','expected_cluster'}
semantic_extras={'cutlass':{'script','src','bin','bin_dir','runner','kernel','full_iterations','dtype','args','shape'},
 'cublas':{'runner','kind','dtype','layout','shape','batch','epilogue','beta','args'},
 'deepgemm':{'dense','dtype','edtype','einsum','einsum_dims','fn','grouped','kgroup','masked','mqa','num_splits','pmqa','pmqa_api','format','num_heads','head_dim','context_parallel'},
 'flashattention':{'shape','kind','dtype','cta_group','disable_2cta','hd','causal','pack_gqa','gqa','varlen','topk','paged','main','score_mod','softcap','deterministic','pure_qv','sink','blocksparse','descale','window_size','num_splits','page_size','clc','block_sparse'},
 'flashinfer':{'kind','cta_group','shape','dtype','entry_family','entry','cluster','sms','params','kernel'},
 'flashmla':{'shape','kind','dtype','seqlen_k','no_split','params'},
 'triton':{'kind','entry','dtype','shape','seed','params','autotune_config'}}
def checked_catalog(s,c):
 known=semantic_extras[s]|META
 extra=set(c)-known
 return sorted(extra)
def desc(s,c):
 fields={};opts_=dict(c.get('params',{}));kind=c.get('kind');shape=c.get('shape',[]);dt=c.get('dtype');row=''
 if s=='flashmla':
  if kind in {'dense_fwd','dense_bwd'}:
   B,S,Q,K,D=shape;row=labels(('B','SQ','SK','Hq','Hkv','D'),(B,S,c.get('seqlen_k') or S,Q,K,D))+'，BF16，causal='+show(opts_.get('causal',True))
  elif kind.startswith('sparse_decode'):
   row=labels(('B','Hq','Dqk','topk','KV长度'),shape)+'，FP8 KV，no_split='+show(c.get('no_split',False))
  elif kind.startswith('sparse_prefill'):
   row=labels(('SQ','Hq','Dqk','topk','KV长度'),shape)+'，BF16'
  else:row=labels(('SQ','Hq','Dqk','SK','topk'),shape)+'，BF16'
 elif s=='deepgemm':
  dims={'dense':('M','N','K'),'grouped':('groups','每组M','N','K'),'masked':('groups','预期M','N','K'),'kgroup':('groups','M','N','每组K'),'mqa':('SQ','SK'),'pmqa':('seq_len','seq_len_kv','block_kv')}
  axis=next(k for k in (*dims,'einsum_dims') if k in c)
  row=labels(dims[axis],c[axis]) if axis in dims else 'einsum_dims='+show(c[axis])
  for k in ('fn','dtype','edtype','einsum','num_splits','pmqa_api','format','num_heads','head_dim','context_parallel'):
   if k in c:fields[k]=c[k]
 elif s=='flashattention':
  vals=list(shape);klass=kind=='mla_bwd' or bool(c.get('topk') and kind=='mla')
  if klass:vals[3:5]=[128,1]
  row=labels(('B','SQ','SK','Hq','Hkv','Dq','Dv'),vals)+'，'+dt
  if vals!=shape:row+='（manifest Hq/Hkv='+str(shape[3])+'/'+str(shape[4])+'；topk MQA 改用 128/1）'
  for k,v in c.items():
   if k in semantic_extras[s]-{'shape','dtype','kind'}:fields[k]=v
 elif s=='flashinfer':
  kindnames={'fmha':('B','S','Hkv','每KV头的Q头数','D'),'fmha_bs':('B','S','Hkv','每KV头的Q头数','D'),'bmm':('batch','M','N','K'),'gemm_bs':('L','M','N','K'),'grouped_msk':('groups','M','N','K'),'tgv':('M','N','K'),'bsa':('B','SQ','H','D','块长'),'rmsnorm_q':('rows','hidden'),'gqa_dec':('B','Q长','Hq','Hkv','D','登记末轴'),'gqa_dec_paged':('B','Q长','Hq','Hkv','D','登记末轴')}
  names=kindnames.get(kind)
  if kind=='mla_decode':row='manifest shape='+show(shape)
  elif names and len(names)==len(shape):row=labels(names,shape)
  else:row='manifest shape='+show(shape)
  row+='，'+dt
  if kind in {'fmha','fmha_bs'}:row+=f'，SQ={opts_.get("seq_q",shape[1])}, SK={shape[1]}'
  if kind in {'gqa_dec','gqa_dec_paged'}:row+='，SK='+str(opts_.get('seq_k',512))
  if kind=='mla_decode':row+='，SQ=1, SK='+str(opts_['seq_k'])
  if kind=='bsa':row+='，SK='+str(opts_.get('skv_len',512))
  for k in ('cta_group','cluster','sms','entry_family'):
   if k in c:fields[k]=c[k]
  for k,v in opts_.items():fields['params.'+k]=v
 elif s=='triton':
  row=dt+'，shape='+show(shape)
  for k,v in opts_.items():fields['params.'+k]=v
  if 'autotune_config' in c:
   def cfg(k,v):
    kwargs=dict(v['kwargs']);s1=', '.join(kk+'='+str(vv) for kk,vv in kwargs.items())
    return k+'〔'+s1+'；'+', '.join(k2+'='+show(v2) for k2,v2 in v.items() if k2!='kwargs' and v2 is not None)+'〕'
   row+='；固定配置 '+ ' / '.join(cfg(k,v) for k,v in c['autotune_config'].items())
  fields['seed']=c['seed']
 elif s=='cutlass':
  qs=opts(cut(c));row=c['dtype'];ident=c.get('script') or c.get('bin') or c['kernel']
  fields['实现']=ident
  # Preserve positional identity of axes without repeating a Cartesian product.
  for k,v in qs.items():fields[k]=v
 elif s=='cublas':
  qs=opts(c['args']);assert [int(qs[k]) for k in ('m','n','k')]==shape
  assert all(str(qs[k])==str(c[k]) for k in ('dtype','layout','batch','epilogue','beta'))
  row=dt+' '+show(shape)
  for k in ('batch','layout','beta','epilogue'):fields[k]=c[k]
 return row,fields
def spans(data):
 ls=data.decode().splitlines();start=None;out={}
 indent=next(re.match(r'^(\s*)',l)[1]*2 for l in ls if re.search(r'^\s*"cases":\s*\[',l))
 for i,l in enumerate(ls,1):
  if l==indent+'{':assert start is None;start=i
  elif start is not None and l in {indent+'},',indent+'}'}:
   s='\n'.join(ls[start-1:i]);v=json.loads(s.rstrip(','));out[v['id']]=(start,i,sha(s.encode()));start=None
 return out
def format_fields(v):return '，'.join(k.removeprefix('params.')+'='+show(x) for k,x in v.items())
HEAD={
'flashmla':('稠密前向和反向的 shape 按 (B,SQ,Hq,Hkv,D) 读取；KV 长度取独立的 seqlen_k，缺省或为零才回落到 SQ。Q、dout 与 cu_q 用 SQ，K/V 与 cu_k 用 SK。公开 manifest 有 33 个 dense_fwd（11 种 SK）和 27 个 dense_bwd（12 种 SK），其中只有 8 与 2 个分别进入这份周期参考。两个实测反向行 B=1、SQ=731、Hq=Hkv=16、D=128，但 SK 分别为 1536、3584。固定 shape_tag 会掩盖这个工作量差异。','145-L179'),
'deepgemm':('按实际入口解读形状。paged MQA 的 (seq_len,seq_len_kv,block_kv) 分别为查询条目数、每条 KV 长度和 KV 块长；Q 张量的前两轴为 (seq_len,1)。pmqa_api 另选相应的 FP8/FP4 接口。非分页 MQA 只有前两项。K-grouped 的每组 K 与 M-grouped 的每组 M 含义不同。','1197-L1213'),
'flashattention':('形状按 (B,SQ,SK,Hq,Hkv,Dq,Dv) 消费；topk MLA 会将 manifest 的 Q/KV 头数覆盖为 128/1。下表在发生覆盖时同时给出原头数。其他标记按 manifest 原名记录，尤其 blocksparse 仅是登记拼写，所引前向构造函数检查的键是 block_sparse。','324-L363'),
'flashinfer':('形状的轴随入口改变；在 FMHA 中有效 Q 头数为 Hkv×每 KV 头的 Q 头数，mma_tiler、mask、ex2_emulation、skip_correction、tma_store 是独立的构造选项。GQA 的 SK 单取 seq_k，缺省 512；full 模式若未指定 single_cluster，实际 kv_splits 取 None，表内 params 的数字表示登记请求。','88-L125'),
'cutlass':('表内参数取 full 模式最终送给可执行文件或脚本的值。C++ 用 full_iterations 或 calls−1；DSL 的 warmup_iterations 为 max(calls−2,0)，iterations 为 1。卷积输入轴、attention 的 Q/KV 长度、分组问题、指令与 cluster 选择均按各自参数名保留。','340-L355'),
'triton':('这里的配置用于配对作者的测量。22 个有参考结果的 case 显式登记了 autotune_config；原测量器优先使用该固定配置，含 BLOCK_SIZE、num_warps 和 num_stages。固定项中设为 null 的 maxnreg 和 pre_hook 沿用未单设状态。其余 case 的形状与参数仍按自己的 manifest；从同族另一行复制配置会改变比较条件。','928-L947'),
'cublas':('这 50 个参考 case 都给出 M/N/K、batch、layout、dtype、beta 和 epilogue，每行的 case 链接给原参考周期，输入链接给同一 ID 的 manifest。命令行与表中这些字段逐项一致。另有共同的 --default，取启发式返回的第一项。','165-L173')}
def run(baseline):
 ref = {r['case']:r for r in csv.DictReader((ROOT/FRONT/'reference.tsv').open(),delimiter='\t')}
 verified=list(entries(D/'r09_a_reference_sources.tsv'));fixed={r['pinned_url'].split('/')[-1]:r for r in verified}
 t=json.loads((TMP/'tree.json').read_bytes());tree={x['path']:x['sha'] for x in t['tree']};assert not t['truncated']
 changed={};allcases=[];checked=[];summary=[];identities=[];all_visible=set()
 for su in SUITES:
  mf=FRONT+'cases_'+su+'.json';rf=runner_path(su);raw=read(mf);code=read(rf);frozen=fixed[mf.split('/')[-1]];assert sha(raw)==frozen['sha256'];bids=spans(raw);cs=json.loads(raw)['cases'];assert len(cs)==len(bids)
  for p,data in ((mf,raw),(rf,code)):
   blob=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest();assert tree[p]==blob;identities.append((su,p,REV,blob,sha(data)))
  pg=PROF+'2026.1.1.0/b300-'+su+'-active-cycles.md';ls=baseline[pg].splitlines();by={};grp=defaultdict(list);extras=Counter()
  for c in cs:
   cid=c['id'];lo,hi,sh=bids[cid];unknown=checked_catalog(su,c);extras.update(unknown)
   recorded={k:v for k,v in c.items() if k not in META}
   allcases.append((su,cid,c.get('kind',c.get('fn',c.get('runner',''))),mf,lo,hi,sh,int(cid in ref),json.dumps(recorded,ensure_ascii=False,separators=(',',':')),','.join(unknown)))
   if cid not in ref:continue
   assert not unknown,(su,cid,unknown)
   prefix,fs=desc(su,c);group=c.get('stratum',c['family'])
   by[cid]=(c,prefix,fs);grp[group].append(cid);all_visible.add(cid)
  out=[];updates=0
  for no,l in enumerate(ls,1):
   m=re.match(r'^\| <a id="[^"]+"></a> \[([^\]]+)\]',l)
   out.append(l)
   if not m:continue
   cid=m[1];c,prefix,fs=by[cid];allids=grp[c.get('stratum',c['family'])]
   if su=='cublas':
    assert opts(c['args'])['default'] is True;new=l
   else:
    # Put differing input axes on each row. Invariant tuning options are stated once per group.
    always={'pmqa_api','num_splits','einsum','edtype','seqlen_k','params.causal'}
    # Keep small complete constructor tuples in FlashInfer rows for cross-suite comparisons by direct fragment.
    if su=='flashinfer':always.update(k for k in fs if k.startswith('params.'))
    if su=='cutlass':always.update(k for k in fs if k in {'M','N','m','n','k','l','mnkl','problem_sizes_mnkl','seq_len_q','seq_len_k','q_shape','k_shape','b','c','d','h','w','t','r','s','p','q','groups','num_groups','batch_size'})
    varying={k:v for k,v in fs.items() if k in always or len(allids)==1 or any(k not in by[i][2] or by[i][2][k]!=v for i in allids)}
    allpairs=out[-1].split(' | ');assert len(allpairs)==5,cid
    body=prefix+('，'+format_fields(varying) if varying else '');allpairs[1]=body.replace('|','&#124;')
    new=' | '.join(allpairs);out[-1]=new
   updates+=new.split(' | ')[1]!=l.split(' | ')[1]
   cells=new.split(' | ');lo,hi,_=bids[cid]
   cells[0]+=' · [输入]('+BASE+mf+'#L'+str(lo)+'-L'+str(hi)+')'
   new=' | '.join(cells);out[-1]=new
   checked.append((su,cid,pg+'#'+cid.lower(),bids[cid][0],bids[cid][1],json.dumps(c.get('shape')),json.dumps(c.get('seqlen_k')),htext(l),htext(new),json.dumps(fs,ensure_ascii=False,separators=(',',':'))))
  assert len(by)==sum(1 for l in ls if re.match(r'^\| <a id="[^"]+"></a> \[',l))
  for g,ids in grp.items():
   if su=='cublas' or len(ids)==1:continue
   x=by[ids[0]][2];common={k:v for k,v in x.items() if all(k in by[i][2] and by[i][2][k]==v for i in ids)}
   always={'pmqa_api','num_splits','einsum','edtype','seqlen_k','params.causal'}
   if su=='flashinfer':always.update(k for k in x if k.startswith('params.'))
   if su=='cutlass':always.update({'M','N','m','n','k','l','mnkl','problem_sizes_mnkl','seq_len_q','seq_len_k','q_shape','k_shape','b','c','d','h','w','t','r','s','p','q','groups','num_groups','batch_size'})
   common={k:v for k,v in common.items() if k not in always}
   if common:
    title='## '+g.replace('_','\\_')
    idx=next(i for i,l in enumerate(out) if l==title or l=='## '+g)
    out[idx+1:idx+1]=['','这一组共同取 '+format_fields(common)+'。']
  shared,ra=HEAD[su]
  idx=next(i for i,l in enumerate(out) if l.startswith('## '))
  out[idx:idx]=[shared+' [固定测量器]('+BASE+rf+'#L'+ra+')','']
  if su=='flashmla':
   idx=out.index('## dense_fwd');out[idx+1:idx+1]=['','C10 的 SQ=3898、SK=512，B=4。Q 与 K 分别形成 15,592 和 2,048 个 token；shape_tag 中的 S4096 是族名。[C10 原工况]('+BASE+mf+'#L4870-L4889)']
  changed[pg]='\n'.join(out)+'\n';summary.append((su,len(cs),len(by),updates,','.join(sorted(extras))))
 assert len(all_visible)==len(ref)==500
 write('suite_originals.tsv','suite file revision git_blob sha256',identities)
 write('manifest_inputs.tsv.gz','suite case kind path first last original_sha256 has_reference input_fields other_keys',allcases)
 write('reference_inputs.tsv.gz','suite case final_primary manifest_first manifest_last registered_shape independent_SK old_row_sha256 final_row_sha256 other_fields',checked)
 write('suite_balance.tsv','suite original_candidates original_reference_cases changed_input_rows non_reference_other_fields',summary)
 return changed
def htext(s):return sha(s.encode())
if __name__=='__main__':print('pages',len(run(archive())))
