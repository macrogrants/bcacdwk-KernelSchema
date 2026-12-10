"""Reopen the locked Apache and GPL sources, derive reader comparisons, and keep per-line provenance."""
import ast,csv,gzip,hashlib,io,itertools,json,os,re,subprocess
from collections import Counter,defaultdict
from decimal import Decimal
from pathlib import Path
from r03_b_source import POOL,g
D=Path(__file__).resolve().parent
W=D.parents[1]/'gpu_wiki'
FI='0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf'
LE='a7d8838dd18acc923a55d5584c1a3d69b3e8888a'
F='reference-projects/flashinfer'
L='reference-projects/LeetCUDA'
rev={F:FI,L:LE}
rights={F:'Apache-2.0',L:'GPL-3.0；自写释义与计量事实'}
remote={F:'flashinfer-ai/flashinfer',L:'xlite-dev/LeetCUDA'}
fixtures={}
ledger=[]
def source(repo,p):
    if (repo,p) not in fixtures:
        path=POOL/repo;blob=g(path,'rev-parse',rev[repo]+':'+p).decode().strip()
        data=g(path,'cat-file','blob',blob)
        assert hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==blob
        fixtures[repo,p]=(blob,data.decode().splitlines())
    return fixtures[repo,p]
def url(repo,p,start=0,end=0):
    return 'https://github.com/'+remote[repo]+'/blob/'+rev[repo]+'/'+p+(f'#L{start}'+(f'-L{end}' if end>start else '') if start else '')
def link(repo,p,start,end,label):return '['+label+']('+url(repo,p,start,end)+')'
def rows(p):
    with (gzip.open if p.endswith('.gz') else open)(D/p,'rt',newline='') as stream:yield from csv.DictReader(stream,delimiter='\t')
def out(p,header,items):
    with (gzip.open if p.endswith('.gz') else open)(D/p,'wt',newline='') as stream:
        w=csv.writer(stream,delimiter='\t',lineterminator='\n');w.writerow(header.split());w.writerows(items)
def newpage(rel,s):
    p=W/rel;p.parent.mkdir(parents=True,exist_ok=True)
    # This writer only owns the named supplemental publications.
    if p.exists() and not any(x in p.read_text()[:250] for x in ('FlashInfer','LeetCUDA')):raise ValueError(rel)
    p.write_text(s.strip()+'\n')
def inject(rel,text,marker):
    p=W/rel;s=p.read_text()
    if marker not in s:p.write_text(s.rstrip()+'\n\n'+text+'\n')
def values(d):return '，'.join(f'{k}={v}' for k,v in d.items())
def slug(s):return re.sub('[^a-z0-9]+','-',s.lower()).strip('-')
def add(table,i,repo,p,n,dst,cond,field):
    blob,lines=source(repo,p);ledger.append((table,str(i),repo,rev[repo],p,blob,str(n),hashlib.sha256(lines[n-1].encode()).hexdigest(),rights[repo],cond,field,dst))
def mdtable(cols):return ['| '+' | '.join(cols)+' |','| '+' | '.join('---' for _ in cols)+' |']
def flash():
    stem='benchmarks/samples/sample_testlist_output.'
    c,t=stem+'csv',stem+'txt';cf,cs=source(F,c);tf,ls=source(F,t)
    q={int(r['line_or_interval']):r for r in rows('r15_b_release_write_queue.tsv') if r['repo']==F}
    assert len(q)==87 and 'Apache License' in source(F,'LICENSE')[1][0]
    j=list(rows('r03_b_flashinfer_b200_join.tsv'));data=list(csv.DictReader(cs))
    assert len(j)==len(data)==111
    selected=[(i,z,r) for i,(z,r) in enumerate(zip(j,data),2) if i in q]
    groups=[(15,19,'FP8 矩阵乘如何按相同输入比较后端？','对同一个 B=64、M=4、N=1024、K=7168 的 FP8 BMM，cuDNN、cuBLAS、CUTLASS 的中位数分别是 0.084528、0.084641、0.086208 ms。后两种 groupwise 例程改了 M 和缩放方式，另作工况。'),(26,34,'专家路由和权重格式怎样改变 MoE 的计时窗口？','先对齐 token 数、专家数、top-k 与路由方式，再看精度、分片和量化位置。两组 TRT-LLM FP4 虽用相同的 case tag，实际专家数和路由都变了。'),(35,45,'RMSNorm、残差与 FP8 输出怎样对齐？','同一 BF16 宽度下，普通 RMSNorm、写量化输出和带残差加法是三条不同的读写路径。每行的参考开关只代表作者请求执行的校验，标准差仍按原 ms 读。'),(46,61,'FP4 归一化何时能直接比较布局或融合？','固定形状后再核 scale 格式、global scale、swizzle 与激活形状。两种 add_rmsnorm_fp4quant 表项即便同名，也可能另有输出 scale factor。原命令及形状逐行列证。'),(62,78,'量化和 scale 布局的代价在哪个输入量得？','将矩阵或 batched 输入形状与 scale 布局一起对齐。只有原图、PDL 选项、输入类型也一致的窗口才可用作复现实验的基线。'),(79,101,'采样时应按哪个原语与词表比较？','概率、logits、掩码、重归一化和取索引给出的结果不同。原脚本把多种访存主导的采样运算的 FLOP 分子设为零。同形状的时长和逻辑字节率仍可读。'),(102,112,'RoPE 与量化写 KV cache 的分子如何选？','普通旋转、按位置 ID 旋转、量化以及写入分页 KV 的路径涉及不同输出。对齐 head 数、rotary_dim、KV 布局与形状后使用相应行。')]
    pg='microbench/nvidia/B200/flashinfer-operator-windows.md'
    txt=['# B200 · FlashInfer 0.6.2 的算子计时窗口','', '每个 run 的日志均打印 NVIDIA_B200、FlashInfer 0.6.2，参数为 5 次 dry run、30 次迭代、种子 42。中位数和标准差单位为 ms；TFLOP/s 与 TB/s 使用作者为该例程定义的运算量和问题字节数。采集的 HBM 字节量需独立的设备计数。CSV 的 use_cupti=True 对应同窗日志初始 Namespace 的 False；固定源码在解析后默认启用 CUPTI。每行可查原命令、运行参数与打印精度。表中 0 是原值，打印成 0.000 的标准差保留 CSV 中的高精度值。', '',link(F,'benchmarks/flashinfer_benchmark.py',286,300,'计时后端默认值')+' · '+link(F,'benchmarks/routines/gemm.py',380,393,'GEMM 的问题规模与分母')+' · '+link(F,'benchmarks/routines/sampling.py',291,302,'采样计量')+' · '+link(F,'LICENSE',1,4,'FlashInfer Apache 2.0')+' · [B200 卡档](../../../hardware/nvidia/B200_hardware_datasheet.md) · [注意力计时、失败与回退](../../../programming/cuda-cpp/attention-measurement-windows.md#b200-rejected)','']
    skip={'routine','backend','median_time','std_time','tflops','tb_per_sec','repro_command','case_tag','generate_repro_command','random_seed','allow_output_mismatch','refcheck','no_cuda_graph','use_cupti'}
    used=set()
    for lo,hi,title,descr in groups:
        txt+=['## '+title,'',descr,'']
        records=[e for e in selected if lo<=e[0]<=hi]
        for routine,collection in itertools.groupby(records,lambda v:v[2]['routine']):
            block=list(collection);opts=[{k:v for k,v in r.items() if k not in skip and v not in ('','None')} for _,_,r in block]
            common={k:v for k,v in opts[0].items() if all(a.get(k)==v for a in opts)}
            txt+=['### '+routine,'','共同 CSV 参数为 '+values(common)+'。' if common else '参数按各行各自的输入读取。','',*mdtable(['后端与工况','同行变更／参考开关','中位 ms','标准差 ms','TFLOP/s','TB/s','原件'])]
            for (i,z,r),o in zip(block,opts):
                h=int(z['run_header_line']);n=int(z['stdout_perf_line']);a=int(z['argv_line']);state=ls[h-2]
                assert all(st in state for st in ('num_iters=30','dry_run_iters=5','random_seed=42','use_cupti=False')) and 'NVIDIA_B200' in ls[h+1] and '0.6.2' in ls[h]
                assert 'True'==r['use_cupti'] and ('--routine '+routine+' ') in ls[a-1] and cf==q[i]['blob']
                x=re.search(r'^\[PERF\]\s+(\S+)\s*:: median time ([\d.eE+-]+) ms; std ([\d.eE+-]+) ms; achieved tflops ([\d.eE+-]+) TFLOPs/sec; achieved tb_per_sec ([\d.eE+-]+) TB/sec',ls[n-1])
                keys=('median_time','std_time','tflops','tb_per_sec')
                assert x and r['backend'].startswith(x[1])
                for k,v in zip(keys,x.groups()[1:]):
                    v=Decimal(v);assert abs(Decimal(r[k])-v)<=Decimal('.5')*Decimal(10)**v.as_tuple().exponent
                tag='fi-row-'+str(i);cond={k:v for k,v in o.items() if k not in common}
                label=r['backend']+(' · '+r['case_tag'] if r['case_tag'] not in ('','None') else '')
                detail=(values(cond)+'；' if cond else '')+'refcheck='+r['refcheck']
                txt+=['| <a id="'+tag+'"></a>'+label+' | '+detail+' | '+' | '.join(format(Decimal(r[k]),'.9g') for k in keys)+' | '+link(F,c,i,i,'CSV')+' · '+link(F,t,h-1,n,'运行日志')+' |']
                add('r03_b_flashinfer_b200_join.tsv',i,F,c,i,pg+'#'+tag,values(o)+'；refcheck='+r['refcheck']+'；'+f'stdout {tf}:{h-1}-{n}；argv {a}',json.dumps({k:r[k] for k in keys}));used.add(i)
            txt+=['']
    assert used==set(q);newpage(pg,'\n'.join(txt))
    ref='[FlashInfer 0.6.2 的 FP8、MoE、归一化、采样及 RoPE 计时](../../microbench/nvidia/B200/flashinfer-operator-windows.md)'
    inject('hardware/nvidia/B200_hardware_datasheet.md',ref,'flashinfer-operator-windows.md')
    inject('microbench/nvidia/B200/instructions.md','同卡整算子可查 [FlashInfer 实测窗口](flashinfer-operator-windows.md)。','flashinfer-operator-windows.md')
ATT='kernels/flash-attn/README.md'
BLOC='programming/cuda-cpp/operator-timing-comparisons.md'
ATTP='programming/cuda-cpp/attention-measurement-windows.md'
def attention(positions):
    b,lines=source(L,ATT);assert 'Version 3' in source(L,'LICENSE')[1][1]
    ctx={'RTX-3080-Laptop':[(141,142,151),(158,159,168),(174,175,177)],'L20':[(183,184,192)]}
    for card,sections in ctx.items():
        page=f'microbench/nvidia/{card}/attention.md'
        name=card.replace('-',' ')
        desc=('D=64、H=8 时普通 split-Q 的一级和二级由 3.462291 变为 3.658915 ms，换成 Q/K/V 共用 shared memory 时则由 2.551699 变为 2.532172 ms。H=48 时，共用 Q/K/V 的二级反而从 17.338157 上升到 17.652464 ms。加深流水的收益取决于线程如何分工和复用。D=512 段的标题写 H=48，命令和打印配置都给 H=8。' if card.startswith('RTX') else '这段原件标的是 NVIDIA L20。标题把 N 与 D 写为 8192 和 16384，实际打印的形状为 H=48、N=16384、D=512。该段未附独立 argv。对 split-Q + tiling-QK 的 stage2，swizzle Q 得到 318.7205 ms，同时 swizzle Q/K 得到 321.8044 ms；换到 tiling-QKV 的 stage2 为 290.3107 ms。逐项改动时须保留 tiling 与 swizzle 的组合。')
        outp=['# '+name+' · LeetCUDA attention 的线程分工与流水级数','',desc,'','作者以 FP16 输入，热身一次后连续执行十次，用 GPU 同步包住主机 wall time，再除以迭代数。表中 TFLOP/s 是作者按 shape 和 wall 计算的工作量速率。默认分子包含 QKᵀ、缩放、safe softmax 和 PV；脚本另有只计两次矩阵乘的选项。显示的输出取开头两个元素和末元素，精度比较仍需指定参考与误差范围。', '', link(L,'kernels/flash-attn/flash_attn_mma.py',241,277,'工作量')+' · '+link(L,'kernels/flash-attn/flash_attn_mma.py',347,405,'计时、输出取样和提升比例')+' · '+link(L,'LICENSE',1,5,'LeetCUDA GPL 3')+' · [跨实现计时](../../../'+ATTP+'#laptop-stages) · [Wiki 入口](../../../README.md)','']
        if card=='L20':outp+=['[L20 卡档](../../../hardware/nvidia/L20_hardware_datasheet.md)','']
        for h,start,end in sections:
            cond=lines[h-1].strip('- ');outp+=['## '+cond.split(', Warmup')[0],'',*mdtable(['实现与 stage','平均 ms','TFLOP/s','作者输出'])]
            for n in range(start,end+1):
                s=lines[n-1];label,tm,rate=re.match(r'\s*([^:]+):.*?time:\s*([\d.]+)ms, TFLOPS:\s*([\d.]+)',s).groups()
                tag='attn-'+str(n);outp+=['| <a id="'+tag+'"></a>'+label.strip()+' | '+tm+' | '+rate+' | '+link(L,ATT,n,n,'原行')+' |']
                add('r03_b_leetcuda.tsv',positions[ATT,n],L,ATT,n,page+'#'+tag,name+'；'+cond,label.strip()+'；'+tm+' ms；'+rate+' TFLOP/s')
            outp+=['']
        newpage(page,'\n'.join(outp))
    for card,col in [('RTX-3080-Laptop',3),('L20',4),('RTX-4090',5)]:
        pg=f'microbench/nvidia/{card}/attention.md'
        text=['<a id="leet-attention-shapes"></a>','', '## 作者形状表中的三组吞吐','','下表保留作者按 GPU 栏给出的整数量级；只有形状与实现都相符时才可与同一作者的详细计时对照。',(link(L,ATT,17,25,'三卡汇总')+' · [计时窗口](../../../'+ATTP+'#laptop-stages)'),'',
              *mdtable(['形状 (B,H,N,D)','实现','TFLOP/s'])]
        for n in range(19,25):
            f=lines[n-1].split('|');op=f[1].strip();op='ffpa-attn-mma' if 'ffpa-' in op else op
            text+=['| '+f[2].strip()+' | '+op+' | '+f[col].strip().replace('**','').replace(' TFLOPS','')+' |']
        if card=='RTX-4090':
            newpage(pg,'# RTX 4090 · LeetCUDA attention 的作者速率\n\n[RTX 4090 卡档](../../../hardware/nvidia/RTX-4090_hardware_datasheet.md) · [Wiki 入口](../../../README.md)\n\n'+'\n'.join(text))
        else:inject(pg,'\n'.join(text),'leet-attention-shapes')
        if card in ('RTX-4090','L20'):inject(f'hardware/nvidia/{card}_hardware_datasheet.md','[同卡 attention 输入、实现及计时](../../'+pg+'#leet-attention-shapes)','leet-attention-shapes')
    return ctx
def other_leet(recs):
    explanations={'dot-product':'输出与累加类型会改变精度。将 f16 输入、f32 累加的实现与相同输出约定配对。','elementwise':'同形状可分别比较 f32 与 f32x4、f16 与 f16x2/x8，各自对照相同精度的 torch。','embedding':'同时固定词表、序列长度与 embedding 宽度。索引访存与输出写回都进入该窗口。','gelu':'此 README 先报告一次修改后出现数值差异的实验。相同 S、K 在后面的通用计时再次出现，按原段分别保留。','mat-transpose':'只对原文显示 validate True 的结果比较转置时间。out_original 保留输入排列，日志打印 False，表中专以“失败”标记。','reduce':'先按输入、累加格式和输出区分 f16f16、f16f32 等版本，再比较向量宽度。','softmax':'先匹配按行与全张量的归一化范围，再比较 safe、online、pack 的同形状结果。','hgemv':'两组命令按脚本的顺序分别用 K=128、16，输出的几个 FP16 元素可揭示不同规约次序的舍入差。','sgemv':'脚本分别运行 K=128、16，K=16 的结果只能在自己的输入内比较。','ws-hgemm':'脚本用全 1 的半精度矩阵做 4096³ 乘法。两个实现的三个打印值均为 4096；随机输入误差仍需另测。','nms':'保留的框数也由日志给出，timing 只有在输入框数及 keep 结果一致时才可直接对照。','sgemm':'作者在性能说明中具名 L20，展示命令指定 Ada，逐窗口没有单独的 device 查询。FP32 CUDA core 和 TF32 路径各有各自的 cuBLAS 对照。4096×4096×2048 时 FP32 双缓冲 1.877713 ms，FP32 cuBLAS 2.229022 ms；TF32 二级流水加动态 shared 与 swizzle 512 的窗口为 1.627850 ms，不能由这个整核差值单独推算某种指令延迟。','rms-norm':'相同输入精度下，先区分统计量的 f16 或 f32 累加，再看打包读取的收益。','layer-norm':'归一化宽度 K 改变规约规模，核对输出类型和累加类型后比较。','rope':'固定 M、N 比较同一个旋转操作的标量与 pack 数据通路。'}
    unknown=['# 原机型号未披露时如何比较 LeetCUDA 的算子计时','', '按算子、形状与输出合同查同一段日志。表内每格均为作者报告的单次调用平均 ms，固定提交的脚本用热身后的同步时间窗求平均；每组给出脚本入口和原始行段。各文档没有为这些输出具名 GPU，所以这些数值只作同一窗口的实现对照。完整误差核验以实际输入、参考和容差为准。','','[具名卡的 attention 实测](attention-measurement-windows.md#laptop-stages) · [算子优化](kernel-optimization.md) · '+link(L,'LICENSE',1,5,'LeetCUDA GPL 3')+' · [Wiki 入口](../../README.md)','']
    for p,collection in itertools.groupby(recs,lambda x:x[1]['readme']):
        pack=list(collection);op=p.split('/')[1]
        if p==ATT or op=='openai-triton':continue
        blob,ls=source(L,p);sfile={'reduce':'block_all_reduce','mat-transpose':'mat_transpose','dot-product':'dot_product'}.get(op,op.replace('-','_'))
        script=f'kernels/{op}/{sfile}.py';sl=source(L,script)[1];ranges=[i for i,s in enumerate(sl,1) if re.search(r'(?:start|end)\s*=\s*time.time|warmup:\s*int|iters:\s*int',s)]
        section=[f'<a id="timings-{op}"></a>','', '## '+op,'',explanations.get(op,'逐形状对照相同精度的标量、向量及 torch 实现。输出只显示少数元素，先复核完整结果与精度，再比较打包宽度。'),'']
        if op=='sgemm':page='microbench/nvidia/L20/sgemm-windows.md'
        else:page=BLOC
        if ranges:section += [link(L,script,min(ranges),max(ranges),'作者计时程序')+' · '+link(L,p,min(int(r['source_line']) for _,r in pack),max(int(r['source_line']) for _,r in pack),'各配置原输出'),'']
        else:section += [link(L,script,0,0,'作者计时程序')+' · '+link(L,p,0,0,'原输出'),'']
        shape=defaultdict(list);keys=defaultdict(list);shape_re=re.compile(r'^(?:(?:MaxV|SeqLen|EmbSize|S|K|M|H|N|nboxes)\s*=\s*\d+\s*(?:,\s*|$))+$',re.I)
        for physical,r in pack:
            n=int(r['source_line']);assert r['doc_blob']==blob
            lab,ms=re.match(r'\s*([^:]+):.*?time:\s*([\d.]+)ms',ls[n-1],re.I).groups();lab=lab.strip()
            hdr=next(((i+1,x.strip()) for i,x in reversed(list(enumerate(ls[:n-1]))) if shape_re.fullmatch(x.strip())),None)
            if not hdr:
                if op=='hgemv':hdr=(28 if n<=33 else 35,'M=1024,N=1,K='+('128' if n<=33 else '16')+'（脚本）')
                elif op=='sgemv':hdr=(24 if n<=26 else 28,'M=1024,N=1,K='+('128' if n<=26 else '16')+'（脚本）')
                elif op=='ws-hgemm':hdr=(20,'M=N=K=4096（脚本）')
                else:raise ValueError((p,n,ls[n-3:n+1]))
            if op=='gelu' and hdr[0]==28:hdr=(28,hdr[1]+'（首段调整精度）')
            valid=re.search(r'validate\s+(True|False)',ls[n-1]);keep=re.search(r'len of keep:\s*(\d+)',ls[n-1]);tf=re.search(r'TFLOPS:\s*([\d.]+)',ls[n-1]);swiz=re.search(r'swizzle:\s*(\w+)',ls[n-1])
            field=ms+(' ✓' if valid and valid[1]=='True' else ' 失败' if valid else '')+(('；keep='+keep[1]) if keep else '')+((' / '+tf[1]) if tf else '')+((' / '+swiz[1]) if swiz else '')
            shape[hdr].append((lab,n,field));keys[hdr].append(lab)
            add('r03_b_leetcuda.tsv',physical,L,p,n,page+'#leet-'+op+'-'+str(n),hdr[1],lab+'；'+field+'（时间为 ms）')
        if op=='sgemm':section+=['每格依次给平均 ms / 作者 TFLOP/s / swizzle 参数；NOOP 为该窗未使用 swizzle。','']
        blocksize=3
        sg=list(shape)
        for j in range(0,len(sg),blocksize):
            headers=sg[j:j+blocksize];vals={}
            for h in headers:
                assert len(set(keys[h]))==len(keys[h]),(p,h)
                vals[h]={k:(n,v) for k,n,v in shape[h]}
            sect='；'.join(h[1] for h in headers)
            section+=['<details>','<summary>'+sect+'</summary>','',*mdtable(['实现（ms）']+[h[1] for h in headers])]
            for lab in dict.fromkeys(k for h in headers for k in keys[h]):
                cells=[]
                for h in headers:
                    if lab not in vals[h]:cells.append('—');continue
                    n,v=vals[h][lab];cells.append('<a id="leet-'+op+'-'+str(n)+'"></a>'+v)
                section+=['| '+lab+' | '+' | '.join(cells)+' |']
            section+=['','</details>','']
        if op=='sgemm':
            newpage(page,'# L20 · LeetCUDA 的 SGEMM 形状、精度与流水配置\n\n[L20 卡档](../../../hardware/nvidia/L20_hardware_datasheet.md) · [Wiki 入口](../../../README.md) · '+link(L,p,32,33,'作者设备说明')+' · '+link(L,'LICENSE',1,5,'LeetCUDA GPL 3')+'\n\n'+'\n'.join(section))
            inject('hardware/nvidia/L20_hardware_datasheet.md','[同卡 SGEMM 的 FP32/TF32 与 swizzle 实测](../../'+page+'#timings-sgemm)','sgemm-windows.md')
        else:unknown+=section
    (D/'r16_a_unnamed-windows.md').write_text('\n'.join(unknown).strip()+'\n')
def main():
    flash()
    recs=[(i,r) for i,r in enumerate(rows('r03_b_leetcuda.tsv'),2) if '时间行' in r['kind']]
    positions={(r['readme'],int(r['source_line'])):i for i,r in recs}
    attention(positions);other_leet(recs)
    out('r16_a_measured_positions.tsv.gz','input_table physical repo revision path blob source_line line_sha256 rights real_conditions measure reader_primary',ledger)
    print(Counter(x[0] for x in ledger))
if __name__=='__main__':main()
