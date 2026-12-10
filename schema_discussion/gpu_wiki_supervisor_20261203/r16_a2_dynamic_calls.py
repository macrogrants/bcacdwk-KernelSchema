"""Resolve concrete argument-bearing host calls and registrations to their actual source role.
Keep opaque plug-ins as interfaces instead of claiming a particular loaded implementation.
"""
from r16_a2_core import *
from r16_a2_db import DB
from r16_a2_cpp_symbols import SDB
from r16_a2_cpp_calls import findcall
from r16_b2_compact_bindings import trienode
import sqlite3,html
P='programming/cuda-cpp/launch-and-data-movement.md'
def ec(s):return '<code>'+html.escape(s).replace('|','&#124;')+'</code>'
def extra(group,sym):
    if sym=='NCCL_PARAM':return '环境键与实际缺省','源宏将 env 后缀加 NCCL_ 前缀，首次加载时以 INT64_MIN 表未初始化，不能与默认值相同。具体配置由当次进程环境选择。'
    if sym in ('ncclGetEnv','getenv','getIntEnv','getBoolEnv','getEnv','ncclParamLocalRegister','ncclParamNetPluginRefCount'):return '环境与参数','读取当前进程或库的配置值。区分环境未设置、原代码缺省、实际使用值与插件能否工作。'
    if sym.startswith(('pthread_','std::mutex','mutex_')):return '宿主同步','pthread 互斥/条件变量属于宿主线程，作用于给定对象。锁释放不是 CUDA stream 同步。'
    if sym.startswith(('nccl','NCCL','NIXL','nixl')):return '通信与插件','按原 communicator、rank、channel、peer 或 handle 参数定位操作。若通过插件函数指针调用，真正的实现取运行时选择；当前源码只能证明传给该接口的值以及错误如何流向上层。'
    if sym.startswith(('cuda','cuMem','cuDevice','cuModule','cuLaunch','nvrtc','cublas','nvml','CUDACHECK','DG_CUBLAS','C10_CUDA','CHECK_CUDA','CUDA_CHECK')):return 'CUDA/库调用','把设备、指针、工作区、stream、属性和返回状态分层读。此处记录宿主调用配置与分支；错误传播、设备完成和实际测量仍各有证据。'
    if sym in ('data_ptr','has_value','value','value_or','dtype','size','sizes','stride','strides','device','numel','is_cuda','is_contiguous','get_device','scalar_type','defined','dim','ndimension','getCurrentCUDAStream','getDefaultCUDAStream','get_device_capability','ptr','empty','empty_like','alloc_tensor','get_data'):return '张量/可选值','查询张量形状、步幅、类型、设备、可选状态或底层指针时，保留实际对象和维索引。has_value 只回答是否持值，data_ptr 提供地址而不改变布局或等待 GPU。'
    if re.search(r'DISPATCH|Runner|Gemm|gemm|attention|moe|Moe|MMA|Mma|quant|Quant|Scale|DLPACK|DLPack|Tiled|layout|Layout|Tile|ThreadMap',sym):return '类型与分派','原生入口向特化、runner 或格式选择器传入这些实参。张量类型、布局、量化/scale 模式以及编译分支共同决定后续动作。'
    if re.search('print|TRACE|DEBUG|LOG|warn|Warn|WARN|fprintf|printf',sym):return '诊断文本','该位置记录诊断输出或格式化值；只有与真实调用窗口与实际输入关联的输出才提供运行证据。'
    if sym in ('free','malloc','calloc','memcpy','memset','memmove','strlen','strcmp','strncmp','snprintf','strtoul','getpid','close','fclose','fopen','open','read','write','abort','exit','dlsym','dlopen','dlclose','dlerror','gettimeofday','clock_gettime','gethostname','syscall','mmap','munmap','closeSocket','closeFd','strdup','assert','gettid'):return '宿主支持','这是原宿主 ABI/内存或资源处理，传入的大小、源/目的、标志与返回值从同一表达式读；不会直接构成 GPU 性能结论。'
    return None
def run():
    c=sqlite3.connect(DB);c.row_factory=sqlite3.Row;defs=sqlite3.connect(SDB);defs.row_factory=sqlite3.Row
    clear={int(r['member']) for r in rows('r16_a2_h1_signed.tsv.gz') if r['witness']!='r16_a2_dynamic_call_members.tsv.gz'};g=defaultdict(list);w=[];meta=[];cache={}
    for x in c.execute("select h.*,s.statement_type,s.before,s.lexical_guard,s.control,u.name owner,u.a as ua,u.b ub,u.bodyhash from h join sites s using(i) left join units u using(uid) where h.kind in ('C++ 调用的实参','CuTe partition/copy','reference check','测试/运行检验片段','CUDA operation','CUDA timing') order by h.repo,h.path,h.lo"):
        r=dict(x)
        if r['i'] in clear:continue
        term=r['phrase'].partition(' ← ')[0].partition('；')[0].removeprefix('调用 ').strip()
        simple=re.split(r'::|->|\.',term)[-1].strip();simple=re.sub(r'<[^<>]+>$','',simple)
        if not re.fullmatch(r'[A-Za-z_]\w*',simple) or r['path'].endswith('.py'):continue
        key=r['repo'],r['path'],r['blob']
        if key not in cache:cache[key]=c.execute('select raw from sources where repo=? and path=?',key[:2]).fetchone()[0].splitlines()
        ss=cache[key];hit=findcall(ss,r['lo'],simple)
        if not hit:continue
        expr,hi,mode=hit
        if len(expr)>1000:continue
        candidates=defs.execute('select * from symbols where repo=? and symbol=?',(r['repo'],simple)).fetchall()
        same=[c for c in candidates if c['path']==r['path']]
        if same:candidates=same
        unique={c['digest']:c for c in candidates}
        if simple=='NCCL_PARAM':
            if not r['repo'].endswith('/nccl') or not re.fullmatch(r'NCCL_PARAM\s*\(\s*\w+\s*,\s*"\w+"\s*,[^;{}]*\)',expr):continue
            defpath='src/include/param.h';bl,src=original(r['repo'],r['revision'],defpath);a=next(i for i,s in enumerate(src,1) if s.startswith('#define NCCL_PARAM('));b=a
            while b<len(src) and src[b-1].rstrip().endswith('\\'):b+=1
            assert any('INT64_MIN' in s for s in src[a-1:b]);unique={digest('\n'.join(src[a-1:b])):{'path':defpath,'a':a,'b':b,'signature':'NCCL_PARAM(name,env,deftVal)','alias_or_returns':'缺省值与 NCCL_ 环境名','category':'macro','blob':bl}}
        standard=extra(r['repo'],simple)
        if not standard and not unique:continue
        if not standard:standard=('父锁内定义','同一父修订内可核定义。保留原函数的形参、实际传入值和该位置是否位于赋值、返回或错误检查中；没有运行回执时不能读为该分支已执行。')
        resolved=None;kind=standard[0]
        if len(unique)==1:resolved=next(iter(unique.values()))
        # Ambiguous overloads do not earn inferred semantics. The operand-bearing call still has a bounded, literal contract under its caller.
        if len(unique)>1 and extra(r['repo'],simple) is None:continue
        if resolved and resolved['category']=='function' and resolved['path']==r['path'] and int(resolved['a'])<=r['lo']<=int(resolved['a'])+1 and re.search(r'\b(?:void|bool|int|ncclResult_t|Tensor)\s+'+re.escape(simple)+'\s*\(',ss[r['lo']-1]):continue
        control='；'.join(y for y in (r['lexical_guard'],r['control']) if y);owner=r['before'] or r['owner'] or ('顶层配置登记' if simple=='NCCL_PARAM' else r['scope'] or '原文件作用域')
        # C++ loader function pointers are explicit in the native receiver, so their target cannot leak across owners.
        context=ss[r['lo']-1];lhs=''
        if (m:=re.search(r'(\w+(?:(?:->|\.)\w+)*)\s*=\s*(?:\w+::)*'+re.escape(simple)+r'\s*\(',context)):lhs=m[1]
        elif re.search(r'\breturn\s+(?:\w+::)*'+re.escape(simple)+r'\s*\(',context):lhs='返回给调用者'
        elif re.search(r'CHECK\w*\s*\(',context):lhs='进入原错误检查'
        if len(control)>700:continue
        sid=('local',resolved['blob'],resolved['a'],resolved['b']) if resolved else ('interface',r['repo'],str(term))
        ky=standard[0],term,expr,control,lhs,sid
        g[ky].append((r,hi,owner,resolved,standard[1]))
    pages=defaultdict(list)
    for (kind,term,ex,cond,lhs,sid),ls in sorted(g.items(),key=lambda y:repr(y[0])):
        r,hi,owner,df,desc=ls[0];an='native-operand-'+digest(repr((kind,term,ex,cond,lhs,sid)))[:14];ad=P+'#'+an
        dom=defaultdict(set)
        for z,_,own,_,_ in ls:dom[z['repo'].split('/')[-1]+'@'+z['revision'][:8]].add(Path(z['path']).name+':'+str(z['lo']))
        ds='；'.join(html.escape(k)+' '+html.escape(trienode(v)) for k,v in dom.items())
        pair='['+Path(r['path']).name+']('+ref(r['repo'],r['revision'],r['path'],r['lo'],hi)+')'
        if df:pair+=' · [该父锁的定义]('+ref(r['repo'],r['revision'],df['path'],df['a'],df['b'])+')'
        ct=ec(cond) if cond else '原调用范围'
        if lhs:ct+=' → '+ec(lhs)
        if not df:ct+='；只确认调用端 ABI'
        pages[(kind,desc)].append('| <a id="'+an+'"></a>'+ec(term)+'：'+ec(ex)+' | '+ct+' | '+ds+' | '+pair+' |')
        for z,h,own,def0,_ in ls:
            st=ROLE if kind=='诊断文本' else READ
            why='同父锁或具名外部 ABI 的实际调用槽已按完整括号恢复；可解定义与仅接口分开。'+('该调试位置只产生文字。' if kind=='诊断文本' else '')
            w.append((z['i'],st,ad,why,z['repo'],z['revision'],z['path'],z['blob'],z['lo'],h,digest(ex)))
            meta.append((z['i'],ad,own,z['ua'],z['ub'],z['bodyhash'],cond,term,ex,lhs,def0['path'] if def0 else '',def0['blob'] if def0 else '',def0['signature'] if def0 else '',sid))
    body='用实际被调用对象、实参及返回去向辨别配置。跨进程插件接口可因运行时加载的 provider 改变实现，静态源码只对具名调用和本地分支负责。返回状态、字节大小、stream 与对象拥有者分别读取。'
    for (kind,desc),ls in sorted(pages.items()):
        body+='\n\n<details>\n<summary>'+kind+' · '+str(len(ls))+' 个已核配置</summary>\n\n'+desc+'\n\n| 具名调用与实参 | 条件与结果去向 | 原范围 | 定版出处 |\n|---|---|---|---|\n'+'\n'.join(ls)+'\n\n</details>'
    wiki_section(P,'native-client-interfaces','怎样核对通信、分派、内存和宿主包装器真正传给下层的值？',body)
    save('r16_a2_dynamic_call_members.tsv.gz','member status primary reason repo revision path blob lo hi expression_sha256',w)
    save('r16_a2_dynamic_call_evidence.tsv.gz','member primary scope start end scope_sha256 branch callee expression result_target definition_path definition_blob signature scope_id',meta);print(len(w))
if __name__=='__main__':run()
