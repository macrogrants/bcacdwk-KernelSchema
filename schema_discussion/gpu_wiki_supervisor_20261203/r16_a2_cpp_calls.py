"""Resolve every accepted call's actual parentheses and call-site operands; separate error propagation, data movement and checks."""
import re,sqlite3,html
from r16_a2_core import *
from r16_a2_db import DB
from r16_b2_sites import clean
from r16_b2_compact_bindings import trienode
CPP='programming/cuda-cpp/launch-and-data-movement.md';T='programming/cute-cpp/layout-and-pipelines.md'
families={
 'return':('错误/控制','返回值属于哪个操作？','NCCLCHECK(call) 执行一次 call，ncclSuccess 与 ncclInProgress 按源码都继续，其他结果直接 return；NCCLCHECKGOTO 则写入给定 RES 后 goto 指定清理标签。相同错误码要区分是否经过该标签释放资源。普通 C/C++ assert 在 NDEBUG 下可以被移除，库自定义检查则应回其真实宏定义。'),
 'cuda':('运行/内存','复制、填充和 kernel launch 的源、目的与 stream 分别来自哪里？','cudaMemcpy/Async 以原 dst、src、字节数和 kind 确定方向；Async 的 stream 决定排序。cudaMemset 按字节填值。将 1 写入四字节不是浮点 1.0。cudaFuncSetAttribute 选择的具体 attribute 决定是动态 shared Opt-in 还是其他许可；cudaLaunchKernelEx 取传入的 launch config。主机调用返回成功与 kernel 完成独立。'),
 'shape':('布局/分区','怎么从调用追到 tile、lane 和实际分片？','local_tile 接收原 tensor、tiler、tile 坐标及可选投影，partition_S/D 指向 copy 的源/目的，partition_A/B/C 指向 MMA 的相应角色。tile_to_shape、zipped/logical divide 仅构造布局或分块视图。make_tiled_copy 与 make_tiled_mma 产生下游使用的操作或布局，不能据此推断已发射。'),
 'sync':('异步/同步','warpgroup、异步 copy 的到达和等待有什么区别？','warpgroup_arrive、warpgroup_commit_batch、warpgroup_wait 的 DOT/GEMM 参与者与 cp_async_wait、TMA store 的 group 分别核。等待模板常量 N 表示原 primitive 允许的未完成组条件；它不同于当前 stage 编号。CTA 级同步还需所有规定参与者到达，不能只靠地址相同。'),
 'predicate':('接口准入','哪一个输入会触发该原生接口的检查？','区分参数断言、错误状态 API 检查与测试断言。dtype、rank、连续性、对齐及设备各自判定；例如要求 dim()==2 时形状 (4,8) 与 (1,4,8) 的结果不同。源配置能否开启一个可编译出的宏及原函数是否执行需要独立核证。'),
 'warp':('warp 交换','shuffle 的 mask、lane 参数与 width 在此实例怎样配？','__shfl_xor_sync 的 lane 参数是 XOR 掩码，__shfl_down_sync 的 delta 是向较大 lane 的偏移；width 决定子组边界。两者都应保留实际参与 mask，目标 lane 未参与时无法据此得到可靠值。'),
 'memory-host':('运行时选择','设备号、内存大小和配置怎样传入 NCCL 或 CUDA？','ncclCalloc 的接口是元素个数，实际分配字节数与目标指针的元素类型有关；cudaMalloc 直接取字节数。cudaSetDevice 改变当前宿主线程的 CUDA 设备，不能由设备 ordinal 推出板型。cudaGetErrorString 仅解释已有错误码，不会清除错误。NCCL_PARAM 展开后其名称、环境键和缺省值须按父修订读取。')}
def bucket(op):
    if op in ('NCCLCHECK','NCCLCHECKGOTO'):return 'return'
    if op in ('assert','TORCH_CHECK','DG_HOST_ASSERT','FLASHINFER_CHECK','CHECK_CUDA','C10_CUDA_CHECK','C10_CUDA_KERNEL_LAUNCH_CHECK','EXPECT_EQ','EXPECT_TRUE','ASSERT_TRUE'):return 'predicate'
    if op in ('cudaGetErrorString','cudaSetDevice','cudaMalloc','ncclCalloc','NCCL_PARAM','ncclTypeSize'):return 'memory-host'
    if op.startswith(('__shfl_xor_sync','__shfl_down_sync','__shfl_sync')):return 'warp'
    if op.startswith(('warpgroup_wait','warpgroup_arrive','warpgroup_commit','cp_async_wait','tma_store_wait','__syncthreads','__syncwarp','cudaDeviceSynchronize','cudaStreamSynchronize')):return 'sync'
    if op.startswith(('make_tiled_','partition_','tma_partition','tile_to_shape','local_tile','logical_divide','zipped_divide','flat_divide','tiled_divide')):return 'shape'
    if op in ('cudaLaunchKernelEx','cudaFuncSetAttribute','cudaMemcpy','cudaMemcpyAsync','cudaMemset','cudaMemsetAsync','cudaEventRecord','cudaEventElapsedTime','cudaEventSynchronize','cudaLaunchCooperativeKernel','cudaLaunchKernel','cudaOccupancyMaxActiveBlocksPerMultiprocessor'):return 'cuda'
    return None
def findcall(lines,n,op):
    # Start at the original line, keeping an actual closing parenthesis; no fabricated truncated parameter list.
    text='\n'.join(lines[n-1:min(n+65,len(lines))]);start=text.split('\n',1)[0]
    pat=rf'(?<![A-Za-z0-9_]){re.escape(op)}\s*(?:<([^;{{}}]{{0,260}}?)>)?\s*\('
    matches=list(re.finditer(pat,text))
    if not matches:return None
    m=matches[0]
    if m.start()>len(start)+3:return None
    if len([z for z in matches if z.start()<=len(start)])>1:return None
    dep=1;pos=m.end();quote=None;end=None
    while pos<len(text):
        ch=text[pos]
        if quote:
            if ch=='\\':pos+=1
            elif ch==quote:quote=None
        elif ch in ('"',"'"):quote=ch
        elif text.startswith('//',pos):
            e=text.find('\n',pos+2);pos=len(text) if e==-1 else e;continue
        elif text.startswith('/*',pos):
            e=text.find('*/',pos+2)
            if e==-1:return None
            pos=e+2;continue
        elif ch=='(':dep+=1
        elif ch==')':
            dep-=1
            if not dep:end=pos+1;break
        pos+=1
    if end is None:return None
    expr=' '.join(text[m.start():end].split()).replace('\\ ','');return expr.strip(),n+text.count('\n',0,end),m[1] or ''
def code(s):return '<code>'+html.escape(s).replace('|','&#124;')+'</code>'
def run():
    c=sqlite3.connect(DB);c.row_factory=sqlite3.Row;native=defaultdict(list);allmeta={};reg={}
    sql="select h.*,s.statement_type,s.before,s.control,s.lexical_guard,s.test,u.a first,u.b last,u.name owner,u.bodyhash,u.kind ownerkind from h join sites s using(i) join units u using(uid) where h.kind in ('C++ 调用的实参','CuTe partition/copy','CUDA operation','测试/运行检验片段','CUDA timing') order by repo,path,lo"
    for r0 in c.execute(sql):
        r=dict(r0);ph=r['phrase'];op=ph.split(' ← ')[0].split('；')[0].removeprefix('调用 ').strip()
        cat=bucket(op)
        if not cat:continue
        if len(r['control'])>670 or len(r['lexical_guard'])>650:continue
        addr=(r['repo'],r['path'],r['blob'])
        if addr not in reg:
            raw=c.execute('select raw from sources where repo=? and path=? and blob=?',addr).fetchone()[0];reg[addr]=raw.splitlines()
        ss=reg[addr];hit=findcall(ss,r['lo'],op)
        if not hit:continue
        expr,hi,templ=hit
        if len(expr)>1000 or any(x in expr for x in ('/home/','PRIVATE KEY','https://')):continue
        if op.startswith(('NCCLCHECK','ncclCalloc','NCCL_PARAM')) and not r['repo'].endswith('/nccl'):continue
        if r['statement_type'].startswith('preproc_') and '#define' in ss[r['lo']-1]:continue
        origin=r['test'] or r['before'] or r['owner'] or r['scope']
        if not origin:continue
        semantic=('测试条件' if r['test'] or op.startswith(('EXPECT_','ASSERT_')) else '源接口')
        # Retain changes to compile/template and environment combinations; a branch on the same symbol is not a universal hardware constraint.
        key=(cat,op,expr,r['control'],r['lexical_guard'],semantic);native[key].append((r,hi,origin))
    pages=defaultdict(lambda:defaultdict(list));allrows=[];evidence=[]
    for key,group in sorted(native.items(),key=lambda z:repr(z[0])):
        cat,op,expr,guard,mac,sem=key;qa=families[cat]
        page=T if cat=='shape' or (cat=='sync' and op.startswith('warpgroup')) else CPP
        gl={};
        for r,hi,scope in group:gl.setdefault((r['repo'],r['revision']),set()).add(Path(r['path']).name+':'+str(r['lo'])+' '+scope.rsplit(' / ',1)[-1][:160])
        dom='；'.join(html.escape(repo.split('/')[-1]+'@'+rv[:8])+' '+html.escape(trienode(scopes)) for (repo,rv),scopes in sorted(gl.items()))
        anc='client-native-call-'+digest(repr(key))[:14];ad=page+'#'+anc;r,hi,ow=group[0]
        path=ref(r['repo'],r['revision'],r['path'],r['lo'],hi);ct='、'.join(v for v in (mac,guard) if v) or '原函数路径'
        pages[page][(cat,op)].append('| <a id="'+anc+'"></a>'+code(expr)+' | '+code(ct)+' | '+dom+' | [原行]('+path+') |')
        for r,hi,ow in group:
            why='真实完成括号的原生 '+op+' 调用，保留操作数、分支与作用域；只登记该接口语义与必要条件。'
            allrows.append((r['i'],READ,ad,why,r['repo'],r['revision'],r['path'],r['blob'],r['lo'],hi,r['bodyhash']))
            evidence.append((r['i'],ad,expr,r['lexical_guard'],r['control'],ow,r['first'],r['last'],r['bodyhash'],sem))
    for pg,parts in pages.items():
        desc='先按动作辨别内存方向、失败处理与完成协议，再在实际表达式的调用者和条件内代入输入。静态见证不会把这段路径变成已采集的 GPU 运行。'
        for (cat,op),lines in sorted(parts.items()):
            title,qu,why=families[cat]
            desc+='\n\n<details>\n<summary>'+op+' · '+qu+'</summary>\n\n'+why
            if op in ('NCCLCHECK','NCCLCHECKGOTO','NCCL_PARAM'): 
                rp='reference-projects/flashinfer/3rdparty/nccl';hd='src/include/'+('param.h' if op=='NCCL_PARAM' else 'checks.h')
                desc+=' [该版宏定义]('+ref(rp,locks[rp]['rev'],hd,20 if op=='NCCL_PARAM' else 141,43 if op=='NCCL_PARAM' else 159)+')'
            desc+='\n\n| 实际调用 | 条件 | 原生作用域 | 证据 |\n|---|---|---|---|\n'+'\n'.join(lines)+'\n\n</details>'
        wiki_section(pg,'client-native-call-protocol','具体调用在什么条件下复制、同步、选择分片或传播错误？',desc)
    save('r16_a2_cuda_assert_members.tsv.gz','member status primary reason repo revision path blob first last owner_sha256',allrows)
    save('r16_a2_native_call_evidence.tsv.gz','member primary expression macro_guard branch native_scope first last owner_sha256 scope_kind',evidence)
    print('native call positions',len(allrows),Counter(k[0] for k in native))
if __name__=='__main__':run()
