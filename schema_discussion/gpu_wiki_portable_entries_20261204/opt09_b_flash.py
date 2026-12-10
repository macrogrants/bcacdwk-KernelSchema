from pathlib import Path
import re,io,csv,tarfile
from opt09_b_trace_sources import H,D,W,P
F=H/'atrex-kernel-agent/reference-projects/flash-attention'
T='programming/cuda-cpp/E50031-flashattention-specializations.tsv'
with tarfile.open(D/'opt09_b_before.tar.gz') as t:
    old=list(csv.DictReader(io.StringIO(t.extractfile('./'+T).read().decode()),delimiter='\t'))
rows=[]
def add(phase,caller,entry,ops,compile,condition,file,line):
    rows.append([phase,caller,entry,ops,compile,condition,f'{file}:{line}'])
# Complete translation units identify split, dtype, shape, softcap, paged and pack variants.
for f in sorted((F/'hopper/instantiations').glob('*.cu')):
    guards=[];parent=None
    for line,txt in enumerate(f.read_text().splitlines(),1):
        txt=txt.strip()
        if txt.startswith('#ifndef '):guards.append('!defined('+txt.split()[1]+')')
        if txt.startswith('#endif'):guards.pop()
        m=re.search(r'(run_mha_(?:fwd_|bwd_|bwd_hdim\d+))<(.+)>\(',txt)
        if not m:continue
        en,ops=m.groups()
        if en in ('run_mha_bwd_','run_mha_fwd_'):
            add('显式特化' if en=='run_mha_bwd_' else '显式实例化','翻译单元 '+f.name,en,ops,' && '.join(guards) or '1','文件须入选 hopper/setup.py 的 sources',f.relative_to(F),line)
            parent=en+'<'+ops+'>'
        else:add('特化内调用',parent,en,ops,' && '.join(guards) or '1','上列具名特化被调用时',f.relative_to(F),line)
def guards(*terms):return ' && '.join('!defined(FLASHATTENTION_DISABLE_'+s+')' for s in terms)
f=F/'hopper/flash_api.cpp'
for line,txt in enumerate(f.read_text().splitlines(),1):
    m=re.search(r'\b(run_mha_(?:fwd_|bwd_|fwd_combine_|bwd_constexpr|fwd_constexpr))<(.+)>\(',txt)
    if not m or txt.strip().startswith('//'):continue
    en,ops=m.groups();o=ops.split(', ');caller='';cond='';cc='1'
    if 257<=line<=365 and en=='run_mha_fwd_':
        caller='hopper::run_mha_fwd_constexpr'; d,v=map(int,o[2:4]);fp8='e4m3' in o[1];half='half_t' in o[1]
        dtype='params.is_e4m3' if fp8 else ('!params.is_e4m3 && !params.is_bf16' if half else '!params.is_e4m3 && params.is_bf16')
        cc=guards(*(['FP8'] if fp8 else ['FP16'] if half else []),'HDIM'+str(d),*(['HDIMDIFF'+str(d)] if d!=v else []))
        cond=dtype+' && first_enabled_ge(params.d) == '+str(d)
        if d!=v:cond+=' && Arch == 90 && '+({(64,256):'64 < params.dv && params.dv <= 256',(64,512):'params.dv > 256',(192,128):'params.dv <= 128'}[d,v])
        if d==v==64 and not fp8:cond+=' && (defined(FLASHATTENTION_DISABLE_HDIMDIFF64) || Arch != 90 || params.dv <= 64)'
        if d==v==192:cond+=' && (defined(FLASHATTENTION_DISABLE_HDIMDIFF192) || Arch != 90 || params.dv > 128)'
    elif 387<=line<=411 and en=='run_mha_fwd_combine_':
        caller='hopper::run_mha_fwd_combine';cc=guards('SPLIT');cond=('params.is_fp32' if o[0]=='float' else '!params.is_fp32 && params.is_bf16' if 'bfloat' in o[0] else '!params.is_fp32 && !params.is_bf16')+' && '+('params.dv <= 64' if o[2]=='64' else 'params.dv > 64')
    elif 1207<=line<=1246 and en=='run_mha_bwd_':
        caller='hopper::run_mha_bwd_constexpr';half='half_t' in o[1];cc=guards('BACKWARD',*(['FP16'] if half else []),'HDIM'+o[2]);cond=('!' if half else '')+'params.is_bf16 && params.d_rounded == '+o[2]
    elif en in ('run_mha_fwd_constexpr','run_mha_bwd_constexpr'):
        b=en.startswith('run_mha_bwd');caller='hopper::run_mha_'+('bwd' if b else 'fwd');cc=guards('BACKWARD') if b else '1';cond='ARCH_SWITCH、SOFTCAP_SWITCH'+('' if b else '；num_splits >= 1；SPLIT/PAGEDKV/PACKGQA_SWITCH')
    else:continue
    add('派发分支',caller,en,ops,cc,cond,f.relative_to(F),line)
f=F/'hopper/flash_bwd_launch_template.h'
for i,txt in enumerate(f.read_text().splitlines(),1):
    if m:=re.match(r'void (run_mha_bwd_hdim\d+)\(',txt):caller=m[1]
    if not (310<=i<=387):continue
    if 'if constexpr (Arch >= 90)' in txt:cond='Arch >= 90';inner=None
    elif 'else if constexpr (Arch == 86' in txt:cond='Arch < 90 && (Arch == 86 || Arch == 89)';inner=None
    elif (m:=re.search(r'if constexpr \((Is_causal.+?)\) \{',txt)):inner=m[1]
    elif txt.strip()=='} else {':
        if inner:inner='!('+inner+')'
        else:cond='Arch < 90 && Arch != 86 && Arch != 89'
    elif m:=re.match(r'\s*run_mha_bwd_dispatch<(.+)>\(',txt):
        add('constexpr 分支',caller,'run_mha_bwd_dispatch',m[1],guards('BACKWARD'),cond+(' && ('+inner+')' if inner else ''),f.relative_to(F),i)
f=F/'csrc/flash_attn/flash_api.cpp'
for line,txt in enumerate(f.read_text().splitlines(),1):
    if 243<=line<=253 and (m:=re.search(r'(run_mha_fwd_|run_mha_fwd_splitkv_dispatch)<(.+)>\(',txt)):
        en,ops=m.groups();add('派发分支','csrc/flash_attn::run_mha_fwd',en,ops,'1','params.num_splits <= 1 && !force_split_kernel' if en=='run_mha_fwd_' else 'params.num_splits > 1 || force_split_kernel',f.relative_to(F),line)
f=H/'atrex-kernel-agent/reference-projects/flashinfer/csrc/nvfp4_attention_sm120/nvfp4_attention_sm120_binding.cu'
for i,line in enumerate(f.read_text().splitlines(),1):
    if m:=re.search(r'nvfp4_attention::(run_mha_fwd_)<(cutlass::nv_float4_t<cutlass::float_e2m1_t>, (64|128), OType)>',line):
        add('派发分支','FlashInfer SM120::run_mha_fwd_dispatch_dtype',m[1],m[2],'1','params.d == '+m[3]+'；OType 由 out.dtype 的 BF16 或 FP16 选择','FlashInfer 0cb2bc9b csrc/nvfp4_attention_sm120/'+f.name,i)

from collections import defaultdict
index=defaultdict(list)
for i,r in enumerate(rows,2):index[r[2],r[3]].append(str(i))
with (D/'opt09_b_flash_coverage.tsv').open('w') as out:
    w=csv.writer(out,delimiter='\t',lineterminator='\n');w.writerow('old_row entry operands new_rows_or_disposition'.split())
    for i,r in enumerate(old,2):
        k=(r['entry'],r['template_operands_in_order']);v=index[k]
        if not v:assert 'nv_float4_t' in k[1],k
        w.writerow([i,*k,','.join(v) or '移出此表；不属于所列 6f644f9e 发布源码'])
assert len(set(tuple(r) for r in rows))==len(rows)
for root in (W,P):
    with (root/T).open('w') as out:
        w=csv.writer(out,delimiter='\t',lineterminator='\n');w.writerow('kind caller entry template_operands_in_order preprocessor_guard selection source_at_declared_revision'.split());w.writerows(rows)
    p=next((root/T).parent.glob('E50031-*.md'));s=p.read_text()
    a=s.index('\n\n',s.index('## 可编译的形状与宏组合'))+2;b=s.index('\n## 相关条目',a)
    p.write_text(s[:a]+'''FlashAttention 6f644f9e 的 Hopper 前向先由 `ARCH_SWITCH` 映射架构。默认 86/89 映至 86，其余低于 90 映至 80，其余取 90。禁用 SM8x 时固定 90。Split 来自 num_splits>1，PagedKVNonTMA 来自 page_table 存在且 !pagedkv_tma，Has_softcap 来自 softcap>0。禁用对应特性的宏会把开关固定为假。最终 PackGQA = PackGQA_ || Arch<90 || PagedKVNonTMA || Split。外层 constexpr 的最后两项为 PackGQA、Has_softcap，内层 run_mha_fwd_ 依次为 Has_softcap、PackGQA。

矩阵的 first_enabled_ge(d) 表示沿编译时保留的 HDIM64、96、128、192、256 顺序取第一个不小于 d 的值。较小分支已 return 后不再往下试。只对已通过上游调用参数检查的输入使用分支表。若 QK 选 64、Arch=90、差维特化启用且为 FP16/BF16，V≤64 选 64，64<V≤256 选 256，V>256 选 512。FP8 的 64 分支固定 V 特化 64。QK 选 192 且 Arch=90 时，差维开关启用且 V≤128 才选 192/128。

合并核先试 is_fp32，再试 is_bf16，其余用 half。每种 dtype 的 dv≤64 选 64，dv>64 选 128。例如两旗均假、dv=96 发出 `run_mha_fwd_combine_<cutlass::half_t,float,128>`。反向以 is_bf16 和 d_rounded 等值匹配。BF16、d_rounded=128 进入 BF16 的 128 特化。传统 csrc/flash_attn 前向只有 num_splits≤1 且 force_split_kernel=false 才用一般核，强制开关为真即走 split-KV。

[逐分支、逐翻译单元的模板实参](E50031-flashattention-specializations.tsv) 区分特化定义、显式实例化、特化内部调用和控制流。局部预处理守卫描述源文件，实际构建还要由 hopper/setup.py 选择该 dtype、目标和功能的翻译单元。源码中的实例不能证明某个 wheel 已链接它，实际 launch 还须运行时命中。该修订按 PyTorch 版本分源，2.9.0.dev20250830 起选择 flash_api_stable.cpp；上述前向、combine 与反向条件顺序在两个源文件一致。另列两条 FlashInfer 0cb2bc9b 的 SM120 NVFP4 派发，其 d 必须等于 64 或 128，OType 由 out.dtype 选择。

'''+s[b:].lstrip('\n'))
    p=(root/T).parent/'README.md';s=p.read_text();s=re.sub(r'(?m)^(\| \[E50031 表[^\n]+?\) \| )[^\n]+',lambda m:m[1]+f'{len(rows)} 行。从固定源码的调用者、宏、分支和实参区分实例与派发；另列 FlashInfer SM120 NVFP4。 |',s);p.write_text(s)
print(len(rows),'rows; old',len(old))
