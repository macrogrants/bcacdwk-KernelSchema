"""Index fixed trees and normalize selected, verifiable technical facts. Only metadata leaves Git.
Usage: python -B r03_b_source.py [parent-relative-path ...]. Per-commit gzip TSVs are independent."""
import ast
import bisect
import collections
import contextlib
import csv
import gzip
import hashlib
import io
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
import tempfile
import warnings
warnings.filterwarnings('ignore',category=SyntaxWarning)
warnings.filterwarnings('ignore',category=DeprecationWarning)
H=Path.home()
BASE=Path(__file__).resolve().parent
ROOT="e09aea9a1c888171d188559398e9d9ebe5b9eadf"
POOL=H/"gpu_wiki_collect_20261203/h1/aka"/ROOT
LIVE=H/"atrex-kernel-agent"
OUT=BASE/"r03_b_分片"
CXX={".c",".cc",".cu",".cuh",".cpp",".cxx",".h",".hpp",".inl",".inc",".hip",".hipcc"}
TEXT=CXX|{".py",".md",".rst",".ptx",".sass",".s",".cmake",".sh",".mlir",".ll",".td",".csv",".json",".ipynb",".txt"}
RELEVANT=re.compile(r'\b(?:cuTe|cutlass|cuda|PTX|SASS|GPU|cuDNN|warp|GEMM|device kernel|profil(?:e|ing|er)|bandwidth|microbench|Nsight|roofline|nccl|NVSHMEM|tensor core|tensor memory|TCGen05|async copy|rocprof|compute capability)\b|cuda[A-Z]|sm_?\d{2,3}[af]?\b|gfx\d{3}',re.I)
OTHER=re.compile(r'(^|/)(?:(?:openai-)?triton(?:-lang|[-_]kernels)?|tilelang|gluon|flydsl|ppu|sail|rocm|composable_kernel|hip|aiter|amd)(?:/|$)',re.I)
PTX=re.compile(r'(?<![\w.])(?:tcgen05|mma|wgmma|cp|ldmatrix|stmatrix|mbarrier|bar|shfl|redux|fence|movmatrix|elect|ld|st|atom|red|prefetch|prmt|lop3|vote|cvt|setmaxnreg|multimem|tensormap|clusterlaunchcontrol|mapa|match|isspacep|cvta|nanosleep|bfe|bfi|brev)\.[A-Za-z][A-Za-z0-9_.:]*')
CUTE=re.compile(r'\b(cute::)?(make_tiled_(?:copy|mma)[A-Za-z0-9_]*|make_(?:copy|mma)_atom|tile_to_shape|logical_divide|zipped_divide|local_tile|local_partition|partition_(?:S|D|A|B|C)|tma_partition|make_tma_atom|tma_store_wait|warpgroup_wait|cp_async_wait|make_smem_layout[A-Za-z0-9_]*|warpgroup_arrive)\s*(?:<[\w:, ]+>)?\s*\(')
TIME=re.compile(r'\b(cudaEvent(?:Record|Synchronize|ElapsedTime|Create(?:WithFlags)?)|cuda(?:Stream|Device)Synchronize|cudaFuncSetAttribute|cudaGetDeviceProperties|cudaOccupancyMaxActiveBlocksPerMultiprocessor|cudaLaunchCooperativeKernel|cudaLaunchKernelEx|cudaMem(?:cpy|set)(?:Async)?|cublasGemmEx|__syncthreads|__syncwarp|clock64|__shfl_(?:down|up|xor)_sync)\s*\(')
def safe_key(s):
    return re.sub(r'[^A-Za-z0-9_.-]+','-',s).strip('-')
def g(repo,*args):
    return subprocess.check_output(["git","-C",str(repo),*args],stderr=subprocess.DEVNULL)
def tsv(file, header):
    w=csv.writer(file,delimiter='\t',lineterminator='\n')
    w.writerow(header.split('|'))
    return w.writerow
class Objects:
    def __init__(self,repo):
        self.p=subprocess.Popen(['git','-C',str(repo),'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
    def read(self,oid):
        self.p.stdin.write(oid.encode()+b'\n'); self.p.stdin.flush()
        head=self.p.stdout.readline().split()
        if len(head)!=3:raise OSError('object missing '+oid)
        n=int(head[2]);s=self.p.stdout.read(n);assert self.p.stdout.read(1)==b'\n'
        return s.decode('utf8',errors='replace')
    def close(self):
        self.p.stdin.close();self.p.wait()
def license_id(s):
    m=re.search(r'SPDX-License-Identifier:\s*([^\r\n*/]+)',s,re.I)
    if m:
        x=m[1].strip().removesuffix('-->').strip()
        recognized={'apache-2.0 with llvm-exception':'Apache-2.0 WITH LLVM-exception','bsd-3':'BSD-3 (source designation)','mit and apache-2.0':'MIT AND Apache-2.0','apache-2.0 and bsd-3':'Apache-2.0 AND BSD-3 (source designation)'}
        if x.lower() in recognized:return recognized[x.lower()]
        if x in ('GPL-3.0-only','GPL-3.0-or-later','BSD-2-Clause'):return x
        if re.fullmatch(r'(?:MIT|BSD-[23]-Clause|Apache-2\.0|BSL-1\.0|ISC)',x,re.I):return x
        return 'OTHER:'+x[:80]
    sl=s.lower()
    if 'gnu general public license' in sl[:200] and 'version 3' in sl[:200]:return 'GPL v3 (check source for later-version clause)'
    if 'end user license agreement' in sl[:1500] or 'nvidia confidential' in sl[:1500]:return 'restricted'
    if 'permission is hereby granted, free of charge' in sl and 'without restriction' in sl:return 'MIT'
    if 'apache license' in sl and ('version 2.0' in sl or 'apache.org/licenses/license-2.0' in sl):return 'Apache-2.0'
    if 'redistribution and use in source and binary forms' in sl:
        return 'BSD-3-Clause' if ('neither the name' in sl or 'names of its contributors' in sl or 'name of the author may not be used' in sl) else 'BSD family (verify clauses)'
    return ''
def valid_license(l):
    return l in ('MIT','Apache-2.0','BSD-3-Clause','BSD-2-Clause','BSL-1.0','ISC','Apache-2.0 WITH LLVM-exception','BSD-3 (source designation)','MIT AND Apache-2.0','Apache-2.0 AND BSD-3 (source designation)','GPL v3 (check source for later-version clause)','GPL-3.0-only','GPL-3.0-or-later')
def target(p,cat):
    if cat=='PTX spelling':return 'programming/ptx'
    if cat=='SASS opcode':return 'programming/sass'
    if cat=='CuTe partition/copy':return 'programming/cute-cpp'
    if cat=='CuTe DSL operation':return 'programming/cute-dsl'
    if cat.startswith('NCU'):return 'profile/nsight-compute'
    if cat=='authored table':return '原工具/卡/算子记录；以表头及方法定主题'
    if cat=='CUDA timing':return 'profile/（按原方法/目标/采集版）'
    if p.lower().endswith('.py'):return 'programming/cute-dsl' if 'cute' in p.lower() else 'programming/cuda-cpp（宿主/验证）'
    if '/cute/' in p or 'cutlass' in p or 'cute' in p.lower():return 'programming/cute-cpp'
    return 'programming/cuda-cpp'
def parent_levels(p):
    return [str(x) for x in (PurePosixPath(p).parent,*PurePosixPath(p).parents)]+['.']
def flat(s):
    return ' '.join(s.split()).strip()
def nearest(n,positions,values):
    i=bisect.bisect_right(positions,n)-1
    return values[i] if i>=0 else ''
def shortexpr(s,limit=190):
    # Expressions retained as evidence are short technical operands. String literal prose never leaves source.
    s=re.sub(r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'','<literal>',s)
    s=flat(s)
    return s if len(s)<=limit else '[complex expression; see original]'
def text_facts(path,src,extended,cpp,cute,python,doc,allow,origins):
    lines=src.splitlines()
    if not allow:return []
    facts=[]
    def emit(n,b,k,c,d):
        facts.append((n,b,k,c,d,target(path,k)))
    if cpp or path.endswith(('.ptx','.sass')):
        ctx='';conds=[];last=[]; testcode='test' in path.lower()
        for i,line in enumerate(lines):
            n=i+1;s=line.strip()
            if s.startswith('#if'):conds.append(shortexpr(s[1:]))
            elif s.startswith(('#else','#elif')) and conds:conds[-1]='alternate('+conds[-1]+') '+shortexpr(s[1:])
            elif s.startswith('#endif') and conds:conds.pop()
            if not s or s.startswith(('//','/*','*')):continue
            m=re.match(r'(?:struct|class)\s+([A-Za-z_]\w*)',s)
            if m:ctx=m[1]
            tm=re.match(r'(?:TEST(?:_F|_P)?|TYPED_TEST)\s*\(([^)]*)\)',s)
            if tm:ctx=flat(tm[1])
            scope=' / '.join(x for x in [ctx,' & '.join(conds)] if x)
            if cpp and (extended or cute):
                if tm and testcode:emit(n,n,'test declaration',scope,'测试实例 '+ctx+'；是否执行由运行结果另证')
                a=re.search(r'\b(?:static_assert|CUTE_STATIC_ASSERT_V)\s*\(',s)
                if a:
                    parts=[s[a.end():]]; j=i
                    while j+1<len(lines) and ');' not in parts[-1] and j-i<50:
                        j+=1;parts.append(lines[j].strip())
                    expr=shortexpr(' '.join(parts).split(');')[0].split(', "')[0])
                    emit(n,j+1,'compile assertion',scope,'该实例通过编译的必要断言 '+expr)
                launch=re.search(r'([\w:]+)(?:<[\w:<>, ]*>)?\s*<<<([^>]+)>>>',s)
                if launch:emit(n,n,'CUDA launch',scope,'kernel='+launch[1]+'; launch operands='+shortexpr(launch[2]))
                for m in TIME.finditer(s):
                    op=m[1];args=shortexpr(s[m.end():].split(');')[0].split('//')[0])
                    if ')' in args:args=args.rsplit(')',1)[0] if args.endswith(')') else args
                    k='CUDA timing' if op.startswith('cudaEvent') or op=='clock64' else 'CUDA operation'
                    emit(n,n,k,scope,'调用 '+op+'；参数原行 '+('（跨行见原调用）' if not args or len(args)>135 else args))
                if cute:
                    for m in CUTE.finditer(s):
                        args=s[m.end():].split(');')[0]
                        emit(n,n,'CuTe partition/copy',scope,m[2]+'；对象/形状参数 '+shortexpr(args))
            if path.lower().endswith('.sass'):
                m=re.search(r'/\*[a-fA-F0-9]+\*/\s+(?:@!?P\d+\s+)?([A-Z][A-Z0-9.]+)',s)
                if m:emit(n,n,'SASS opcode',scope,m[1]+'；静态反汇编，动态频次待核')
            if path.endswith('.ptx') or '"' in s:
                tokens=PTX.findall(s)
                for token in dict.fromkeys(tokens):
                    # String literals in source may be diagnostics or asm-adjacent; source kind stays explicit.
                    if path.endswith('.ptx') or re.search(r'(?:asm|")\s*(?:\w+\s+)*"?(?:[{@!%\w]+\s+)*'+re.escape(token),s) or '"'+token in s:
                        emit(n,n,'PTX spelling',scope,token+'；'+('PTX 源文件' if path.endswith('.ptx') else '源码字符串；结合上下文区分内联汇编和诊断文本'))
    if python and extended:
        try:tree=ast.parse(src)
        except (SyntaxError,ValueError,RecursionError):tree=None
        if tree:
            def expr(node):return shortexpr(ast.unparse(node)) if node is not None else ''
            def walk(node,scope='',conditions=()):
                if isinstance(node,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef)):
                    scope=(scope+'.'+node.name).strip('.')
                if isinstance(node,ast.If):
                    q=expr(node.test)
                    for item in node.body:walk(item,scope,conditions+(q,))
                    for item in node.orelse:walk(item,scope,conditions+('else('+q+')',))
                    return
                sc=scope+' / '+' & '.join(conditions)
                if isinstance(node,ast.Assert):emit(node.lineno,node.end_lineno,'Python assertion',sc,'运行断言 '+expr(node.test))
                if isinstance(node,ast.Raise) and conditions and ('can_implement' in scope or 'valid' in scope or cute):
                    typ=expr(node.exc.func) if isinstance(node.exc,ast.Call) else expr(node.exc)
                    emit(node.lineno,node.end_lineno,'Python rejection',sc,'拒绝该条件；异常 '+typ)
                if isinstance(node,ast.Return) and isinstance(node.value,ast.Constant) and type(node.value.value)==bool and conditions:
                    emit(node.lineno,node.end_lineno,'Python boolean gate',sc,'返回 '+str(node.value.value))
                if isinstance(node,ast.Call):
                    f=expr(node.func)
                    if cute and (f.startswith(('cute.','tcgen05.','cpasync.','pipeline.','cutlass.pipeline.')) or f.endswith(('.producer_acquire','.producer_commit','.consumer_release','.consumer_wait'))):
                        args=', '.join([expr(a) for a in node.args]+[str(k.arg)+'='+expr(k.value) for k in node.keywords])
                        emit(node.lineno,node.end_lineno,'CuTe DSL operation',sc,f+'；'+shortexpr(args))
                    elif re.search(r'^(?:torch\.testing\.assert_close|numpy\.testing\.assert_allclose|np\.testing\.assert_allclose|torch\.cuda\.(?:Event|synchronize))$',f):
                        k='CUDA timing' if 'cuda.' in f else 'reference check'
                        tolerances=', '.join(str(a.arg)+'='+expr(a.value) for a in node.keywords)
                        emit(node.lineno,node.end_lineno,k,sc,'验证/计时入口 '+f+'；显式关键字 '+tolerances)
                for child in ast.iter_child_nodes(node):walk(child,scope,conditions)
            try:walk(tree)
            except RecursionError:pass
    if 'ncu' in path.lower() or 'profil' in path.lower():
        for i,line in enumerate(lines):
            for metric in dict.fromkeys(re.findall(r'\b(?:smsp|sm|gpu|dram|lts|l1tex|launch|profiler|device|sys|gpc)__[A-Za-z_0-9]+(?:\.[A-Za-z_0-9]+)+',line)):
                emit(i+1,i+1,'NCU metric key','匹配源码或作者文档；实报/单位另核','读取或提及精确指标 '+metric)
    if doc:
        section='';header=[];in_code=False;in_table=False
        numeric=re.compile(r'(?<!\w)[+-]?[~≈<>]?\d[\d,.]*(?:\s*(?:%|ms|us|µs|ns|cycles?|TFLOP/s|TFLOPS|GB/s|TB/s|GiB/s|MHz|GHz|bytes?|MiB|GiB|KiB|KB|MB|GB|[×x]))?(?!\w)',re.I)
        for i,line in enumerate(lines):
            s=line.strip()
            if s.startswith(('```','~~~')):in_code=not in_code;continue
            if in_code:continue
            if s.startswith('#'):section=safe_key(s.lower())[:90]
            if not s.startswith('|'):in_table=False;continue
            cells=[flat(c) for c in s.strip('|').split('|')]
            if not in_table:header=cells;in_table=True;continue
            if all(re.fullmatch(r'[:\- ]*',c) for c in cells):continue
            if len(cells)!=len(header):continue
            if not re.search(r'\b(?:perf|runtime|time|speed|GB/s|TFLOPS|throughput|bandwidth|occupancy|cycles?|latency|bytes?|threads?|GPU|kernel|duration|tile|dtype|shape|instruction|%|regs|register)\b',' '.join(header)+' '+section,re.I):continue
            pairs=[safe_key(k)[:55]+'='+','.join(numeric.findall(c)) for k,c in zip(header,cells) if numeric.search(c) and len(c)<=100 and re.search(r'\d',c)]
            if pairs:emit(i+1,i+1,'authored table',section,'列/数值记号 '+', '.join(pairs)+'；单位、表行名与方法对照同表表头')
    return facts
def run(row):
    rel,rev=row['path'],row['sha']
    rep=next((r for r in (POOL/rel,LIVE/rel) if (r/'.git').exists() and subprocess.run(['git','-C',str(r),'cat-file','-e',rev+'^{tree}'],stderr=subprocess.DEVNULL).returncode==0),None)
    if not rep:return
    key='aka' if rel=='.' else safe_key(rel)
    outfiles=[OUT/(key+'.'+rev[:12]+'.'+s+'.tsv.gz') for s in ('files','facts')]
    if all(f.exists() for f in outfiles) and not os.getenv('R03_RESCAN'):return
    tmpfiles=[Path(str(f)+'.'+str(os.getpid())+'.tmp') for f in outfiles]
    records=[(m.split()[0].decode(),m.split()[-1].decode(),p.decode()) for e in g(rep,'ls-tree','-r','-z',rev).split(b'\0') if e for m,p in [e.split(b'\t',1)]]
    objects=Objects(rep)
    lic={}
    for mode,oid,p in records:
        if PurePosixPath(p).name.lower() in ('license','license.md','license.txt','copying','copyright','copying.txt'):
            s=objects.read(oid);lic[str(PurePosixPath(p).parent)]=(p,license_id(s))
    alternate=str(row['url']).lower()
    disabled_front=bool(re.search(r'/(?:triton(?:-for-sail)?|tilelang|flydsl|aiter|composable_kernel|actlize|hggc-samples|[^/]+-for-sail|sailify)(?:\.git)?$',alternate))
    with gzip.open(tmpfiles[0],'wt',compresslevel=3) as F,gzip.open(tmpfiles[1],'wt',compresslevel=3) as K:
        file=tsv(F,'path|blob|license_source|license|disposition|fact_count|next_or_reason')
        fact=tsv(K,'path|blob|line|end|kind|context|derived_fact|primary_branch')
        for mode,oid,p in records:
            q=p.lower();suf=PurePosixPath(q).suffix
            licpath,L=next((lic[d] for d in parent_levels(p) if d in lic),('','unresolved'))
            def finish(status,reason,rows=()):
                file([p,oid,licpath,L,status,len(rows),reason])
                for r in rows:fact([p,oid,*r])
            if mode=='160000':finish('recursive-lock','由 r03_a_locks.tsv 的直接父锁继续');continue
            if mode=='120000':finish('link','符号链接；目标内容由相应源文件处置');continue
            if q.startswith('gpu-wiki/kernel_wiki/records/'):finish('migrated-record','见 r03_b_records 与逐字段、旧页分片；索引 JSON 仅目录');continue
            if q.startswith('gpu-wiki/hardware_wiki/records/'):finish('hardware-A','卡/ISA JSON 由 A 逐项核对');continue
            if (re.search(r'(?:^|/)(?:docs|doc)/',q) and suf in ('.html','.js','.png','.md5','.map') and ('cutlass' in rel.lower() or 'cutlass' in q)):finish('derived-doc','Doxygen 生成展示/图片/检索资产；核源头对应头文件；无法反查者仍待核');continue
            if suf in ('.ncu-rep','.cubin','.fatbin','.nsys-rep','.qdrep','.csv','.npz','.npy','.xlsx','.parquet','.pdf','.ipynb','.png','.jpg','.svg','.jpg','.jpeg'):
                if suf in ('.svg','.png','.jpg','.jpeg') and not re.search(r'bench|profil|perf|latency|speedup|throughput|bw[_-]|metric|roofline|bandwidth',q):finish('asset','图形素材，单凭名称不足以判为可用实测；图内知识待核')
                else:finish('locator-only','原报告、数据、图表或含嵌入内容；文件授权与可迁移数据口径须单独确认')
                continue
            if not (suf in TEXT or 'cmakelists' in q):finish('other-format','格式/导航/附属资产；未作知识项结清');continue
            if 'python/cutedsl/' in q and ('cutlass' in rel.lower() or '/cutlass/' in q):finish('eula-location','CUTLASS Python 实现 EULA；仅目录/原路径，BSD 示例在 examples/python 单独取证');continue
            try:src=objects.read(oid)
            except OSError:finish('object-unavailable','Git blob 不可读');continue
            if '\0' in src[:9000]:finish('binary-location','二进制；定位待核');continue
            header=src[:3500];explicit=license_id(header)
            if explicit:L=explicit;licpath=p+':header'
            if q in ('license','notice') or PurePosixPath(p).name.lower().startswith(('license','copying')):finish('license','许可依据');continue
            restricted=bool(re.search(r'proprietary (?:information|and confidential)|nvidia confidential|all information contained herein is',header,re.I))
            if disabled_front or OTHER.search(p):
                nonprog=True
            else:nonprog=False
            doc=suf in ('.md','.rst','.txt');cpp=suf in CXX;py=suf=='.py'
            suite=(p+' '+src[:12000]).lower()
            cute=bool(re.search(r'\bcute(?:::|\.)|import cute|cutlass/(?:gemm|epilogue)|from cutlass import cute',src)) or '/cute/' in q or 'cutedsl' in q
            vendor_alt=bool(re.search(r'\b(?:using namespace ck|#include [<"]hip/|hipLaunchKernelGGL|__builtin_amdgcn_)',src))
            target_cuda=bool(re.search(r'\b(?:cuda_runtime|cuda_runtime_api|cuda[A-Z]\w*|__global__|CUTLASS_|__CUDA_ARCH__|__device__|ncu|nsight|nvcc)\b',src,re.I)) or cute or suf in ('.cu','.cuh','.ptx','.sass')
            technical=target_cuda or bool(RELEVANT.search(p+' '+src))
            if not technical:finish('no-technical-signal','已读文本，此解析器未识别四类技术信号；含义待目录反查');continue
            if not valid_license(L) or restricted or ('/third_party/' in '/'+q and not explicit and licpath in ('LICENSE','LICENSE.txt','LICENSE.md')) or ('/vendor/' in '/'+q and not explicit and '/vendor/' not in '/'+licpath.lower()):
                finish('rights-location','权源限制、第三方未核或无明确可用许可，原件/内容仅定位');continue
            if re.search(r'(^|/)(?:test|testdata|fixtures?)/',q) and ('exploit' in q or 'payload' in q) and not target_cuda:finish('unrelated','通用测试样本，无 GPU 部署事实');continue
            extended=(target_cuda or cute) and not nonprog and not vendor_alt
            # Non-target front ends can contribute independent measurements, versioned tool data and numeric tables.
            facts=text_facts(p,src,extended,cpp,cute,py,doc,True,None) if extended or doc or 'profil' in q or 'ncu' in q or suf=='.sass' else []
            if nonprog or vendor_alt:facts=[f for f in facts if f[2].startswith('NCU') or f[2] in ('CUDA timing','authored table')]
            if facts:finish('partial-derived','已提取列明的源事实；剩余文意、硬件实测、跨构建证据待核',facts)
            elif nonprog or vendor_alt:finish('non-target-check','不收该前端编程；独立卡/测量/工具证据按作者材料核，未在此提得')
            elif technical:finish('pending-technical','有四类线索，尚未解出可直接写入的独立事实；按固定段/符号继续')
    objects.close()
    for f,d in zip(tmpfiles,outfiles):os.replace(f,d)
if __name__=='__main__':
    with (BASE/'r03_a_locks.tsv').open() as f:rows=list(csv.DictReader(f,delimiter='\t'))
    requested=set(sys.argv[1:])
    for row in rows:
        if not requested or row['path'] in requested:run(row)
