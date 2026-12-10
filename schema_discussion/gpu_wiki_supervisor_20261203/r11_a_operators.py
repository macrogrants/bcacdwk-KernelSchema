"""固定 KernelSchema 算子包按包自带 SHA 验候选和参考；输出技术合同、文件坐标及身份强度。"""
from pathlib import Path
from collections import defaultdict,Counter
import ast,json,re,hashlib,subprocess
from r09_b_common import D,dump
from r11_a_source import spans
K=D.parent.parent
rev='448ab852500e244b07dff024418c27e6d097f320'
def hashit(b):return hashlib.sha256(b).hexdigest()
def load(p):return json.loads(p.read_text())
def relative(p):return str(p.relative_to(K))
trees={}
def fixed(p):
 bundle=p.relative_to(K).parts[1]; use_rev='2133621fafed7bc619c3a9a890e64ee40e673d4b' if bundle.endswith('20261019') else rev
 if bundle not in trees:
  data=subprocess.check_output(['git','-C',str(K),'ls-tree','-rz',use_rev,'--','kernel_wiki/'+bundle]); trees[bundle]={rec.split(b'\t',1)[1].decode():rec.split(b'\t',1)[0].split()[-1].decode() for rec in data.split(b'\0') if rec}
 oid=trees[bundle][relative(p)]
 contents=p.read_bytes();assert hashlib.sha1(b'blob '+str(len(contents)).encode()+b'\0'+contents).hexdigest()==oid
 return contents
spells={'einsum','repeat_interleave','softmax','logsumexp','where','gather','scatter_add_','index_add_','exp','sigmoid','silu','topk','normalize','exp2','amax','cumsum','copy_','bmm','tanh','softplus','masked_fill_'}
def parse(p):
 t=ast.parse(fixed(p));funcs={};ops=defaultdict(list);vec=set()
 for n in ast.walk(t):
  if isinstance(n,ast.FunctionDef):funcs[n.name]=(n.lineno,','.join(a.arg for a in n.args.args if a.arg!='self'))
  if isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute) and n.func.attr in spells:
   ops[n.func.attr].append(n.lineno)
   if n.func.attr=='repeat_interleave' and n.args and isinstance(n.args[0],ast.Constant):vec.add(str(n.args[0].value))
 models=[n for n in t.body if isinstance(n,ast.ClassDef) and n.name=='Model']
 if models:
  for n in models[-1].body:
   if isinstance(n,ast.FunctionDef) and n.name=='forward':funcs['forward']=(n.lineno,','.join(a.arg for a in n.args.args if a.arg!='self'))
 return funcs,ops,vec
def meaning(name,ops):
 if 'grouped_gemm_masked' in name: return '每个 expert 在独立输入平面只处理有效行，分别与该 expert 的 B 做 K 规约；检查无效行的合同和输出 buffer。'
 if 'grouped_gemm' in name:
  return ('由每组的边界定位该组行，空分段跳过；按该权重布局分别解码 A/B，再计算该组输出。' if name=='fp8_scaled_grouped_gemm' else '按 psum 边界或每行的 expert 映射找该组 A 行，和该组权重沿 K 相乘；各组行数可不同。')
 if 'gemm' in name:return {'bf16_gemm':'以 FP32 参考沿 K 规约；按合同可加 alpha/C，最后转回 D 并作原位写。','bf16_nvfp4_gemm':'解码 packed 权重的两个 nibble 并展开 block scale，正确解释 swizzled 分支后与 BF16 激活作矩阵积。','fp8_scaled_gemm':'A scale 沿 K 以 128 重复，B scale 在两维各以 128 扩展，再计算 FP32 矩阵积。','mxfp4_gemm':'A/B 每字节低 nibble 在前；E2M1 解码、每 32 个 K 元素乘一个 scale，沿 K 规约后按 alpha/C 和输出 dtype 处理。','fp8_mxfp4_gemm':'分别解码 FP8 激活与 packed FP4 权重的 scale，再按 mk,nk→mn 相乘，参考与候选独立。','mxfp8_gemm':'对 FP8 A/B 各自在 K 方向展开 scale，按 FP32 矩阵积计算，最后回到 D 的 dtype。'}[name]
 if name.startswith('fmha_'):
  if name=='fmha_mxfp8_qkv':return '按 Q/K/V 各自的 scale 排布解码 MXFP8，处理页式 KV、attention 输出及 LSE；P 量化路径由 reference 的 attention_p 决定。'
  if name=='fmha_nvfp4_qkpv':return '独立解包 E2M1，按 NVFP4 缩放。QK、概率转换与 PV 分开核精度，最终与 buffer 内容比较。'
  if name=='fmha_nvfp4_kv':return 'KV 按各自 scale 和 V 的布局解包 NVFP4，按请求重建 K/V；对 mask 后的 logits 归一，再累计 V。'
  return '按页表与 cu_seqlens_q 找当前请求的 K/V 和 Q，扩展相应 KV head，按 causal/window、可选 sinks 与 scale 求 softmax 和输出；同时核 LSE/原位输出合同。'
 if name.startswith('gdn_conv'):return '先更新卷积上下文并处理门控，再做逐 token recurrent state 更新；MTP 需比较输出与所有合同要求的状态写回。'
 if name.startswith('gdn_postconv'):return '使用已经过卷积的输入，展开 head 映射并做门控/衰减更新，比较输出和指定精度的持久 state。'
 if name.startswith('gdn_decode'):return '单步更新 FP32 recurrent state 并导出当前输出；门控、归一化和 state buffer 的别名须一起核。'
 if name.startswith('gdn_prefill'):return '沿每段 token 的递推作为 oracle，按序列边界和初始 state 比对每个 token 输出以及最终 state；存储精度依该题。'
 if name.startswith('kda'):return '从原始门控输入开始计算 KDA 的分段递推并写回最终状态，评测须含前处理和状态更新。'
 if name.startswith('mla_'):return ('处理分块 KV 的 partial output/LSE，解包 FP4 后按段归一并合并。' if name=='mla_nvfp4' else '按页表恢复 KV、映射 query heads 后规约 logits 并加权累积 V；absorbed/expanded 的输入表示从本题入口取。')
 if name.endswith('fused_moe'):return '给每个 expert 选路由行并用该组投影、activation 和第二次投影处理。按权重用 index_add_ 合并回原 token，比较最后 dtype。'
 if name.startswith('dual_cache'):return '按 sparse indices 在滑窗/压缩 KV cache 中选有效条目；score mask、可选 sink 与输出缩放一起核；top-k 的生成属于题外。'
 if name.startswith('paged_indexed'):return '用给定索引、页表与长度读取有效 KV，按 bmm1/bmm2 scale 与 softmax 生成输出，workspace/计数器按 ABI 处理。'
 if name.startswith('paged_latent'):return '从主/附加 cache 的索引读 KV，解包 MXFP8/NVFP4 行，按行的 softmax 和 sink 归一，再写输出。'
 raise KeyError(name)
def main():
 base=K/'kernel_wiki/aka-cuda-operators-20261030';manifest=json.loads(fixed(base/'MANIFEST.json'));entries=[];loc=[]
 for r in manifest['operators']:
  name=r['operator'];p=base/r['directory'];rec=p/'performance';s=json.loads(fixed(rec/'SUMMARY.json'));e=rec/'ncu/result.json';j=json.loads(fixed(e)) if e.is_file() else {};cert=rec/('CERTIFIED_BEST.json' if j else 'ACCEPTANCE.json');z=json.loads(fixed(cert));env=j.get('environment',{})
  ref=p/'problem/reference.py';funcs,ops,vec=parse(ref);inputf,_,_=parse(p/'problem/input.py')
  files=Counter()
  for sub,k in [('candidate','candidate_files'),('problem','problem_files')]:
   for path,digest in r[k].items():
    file=p/sub/path;b=fixed(file);assert hashit(b)==digest,(name,path);files[sub]+=1
    if sub=='candidate' and file.suffix in ('.cu','.cuh','.cpp','.py','.h'):
     lines=b.decode().splitlines();matches=defaultdict(list)
     for n,ln in enumerate(lines,1):
      if ln.strip().startswith(('//','# ','*')):continue
      for tag,pat in [('目标编译项',r'(?:sm_|compute_|TORCH_CUDA_ARCH_LIST|__CUDA_ARCH__|__CUDACC_VER_)'),('实际调用/启动边界',r'(?:<<<|cudaLaunchKernel|cuLaunchKernel|\.run\(|run_kernel\(|load_inline\(|load_library\()'),('正确性/输入门禁',r'(?:TORCH_CHECK\(|\bassert\s|raise ValueError|raise RuntimeError)'),('tensor op 源内指令',r'["\s](?:tcgen05\.mma|mma\.sync|wgmma\.mma|ldmatrix|stmatrix|cp\.async)'),('DSL 入口',r'@cute\.(?:kernel|jit)|cute\.compile\(')]:
       if re.search(pat,ln):matches[tag].append(n)
     for tag,ns in matches.items():loc.append([name,relative(file),digest,tag,spans(ns),'仅核原件语法位置；编译/运行态按本题 validation 或 NCU 联查'])
  if j:
   selection=json.loads(fixed(rec/'SELECTION.json'))
   assert j['formal_candidate_tree']==z['tree']==selection['candidate_tree']
   cs='fixed='+str(z['fixed']['full_pass'])+'；domain='+str(z['domain']['full_pass'])+'；三方候选树相同'
   identity=env['name'];target=env['build_target'];nc=next((l.removeprefix('Version ') for l in env['ncu'].splitlines() if l.startswith('Version ')),env['ncu'].strip());profile='r11_b_private.tsv / '+name
  else:
   f=z.get('fixed',{});g=z.get('domain',{});cs='fixed、domain 与豁免范围按 '+cert.name+' 的对应字段；'+s['acceptance_status'];txt=json.dumps(z).lower()
   identity='jobs/environment 主机标签含 l20d；不等于设备自报' if 'agate-l20d' in txt else '验收材料使用 SM103 目标/样本限定；无本包独立 NCU 设备字段'
   target='以候选实际构建条件为准';nc='';profile=r['directory']+'/performance/SUMMARY.json#measurements'
  fn=funcs['forward'];ol=', '.join(f'{key}@{spans(vals)}' for key,vals in sorted(ops.items()))
  entries.append(['20261030',name,relative(p),identity,target,nc,meaning(name,ops),fn[1],f'reference.py:{fn[0]}',ol,'、'.join(sorted(vec)),r['entrypoint'],','.join(sorted(r['dependencies'].get('toolchain',[]))),files['candidate'],files['problem'],r['solution_origin'],s['acceptance_status'],cs,s['primary_measurement'],profile,'仅授权内自写/定位。输入、具体时长与报告不复制。'])
 base=K/'kernel_wiki/aka-four-problems-20261019';m=json.loads(fixed(base/'MANIFEST.json'))
 for f in m['files']:
  p=base/f['path'];assert hashit(fixed(p))==f['sha256']
 for name,r in m['problems'].items():
  funcs,ops,vec=parse(base/r['reference']);fn=funcs['forward']
  notes={'fa4_prefill':'完整 causal prefill：按页表和行的 query 起点构造因果 mask；按头 softmax 后乘 V。HND 与 query/KV 头整除是本题门禁。','fa4_decode':'页式 causal decode 依 seq_lens 和 head 映射限定可见 KV，使用原 bmm1/bmm2 scale；NCU production adapter 与归档 seed 路径独立。','qsa_prefill':'按稀疏索引读取候选 KV，先屏蔽无效项再 softmax；验收是 BF16 FIT v3 的 eager 版本。graph replay 另需处理 ticket/tbase 生命周期。','gdn_prefill':'M64 kernel 在完整 64-token 块数为奇数时仍可能需要中性 padding；旧修复把 static_tma_full_chunks 的判据限定 T 可被 128 整除，以保持 final_state。'}
  entries.append(['20261019',name,relative(base/name),m['target_gpu'],'包声明 SM103','','' +notes[name],fn[1],r['reference']+':'+str(fn[0]),', '.join(k+'@'+spans(v) for k,v in sorted(ops.items())), '',r['aka_entry'],'见对应 requirements',sum(f['path'].startswith(name+'/aka_solution/')for f in m['files']),'',r['aka_version'],'原包 validation', 'validation-20261021 与各原题；原始/选用/production 三种入口角色分别核', 'paired Production NCU kernel sum',r['ncu_baseline_entry'],'原包目标，具体采集身份按单报告；同名 FA4/GDN 不跨批合并。'])
 dump('r11_a_operators.tsv','batch operator root original_device_strength target collector execution_contract forward_operands reference_line reference_operations_lines repeat_interleave_literal candidate_entry toolchain checked_candidate_files checked_contract_files origin acceptance verification primary_measurement profile_join_or_original rights',entries)
 dump('r11_a_operator_sites.tsv.gz','operator fixed_path sha256 role physical_lines boundary',loc)
 print(len(entries),len(loc))
if __name__=='__main__':main()
