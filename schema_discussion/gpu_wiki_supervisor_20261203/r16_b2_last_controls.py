from r16_b2_core import *
from r16_b2_guard import htmlcode
from r16_b2_progress import settled
pg='programming/cuda-cpp/stream-event-and-validation.md'
def run():
    prior={x['member']:x for x in records('r16_b2_last_inventory.tsv.gz')};out=[];docs=defaultdict(list)
    defs={
    'graph-owner':('谁释放 STF 的 graph executable，DOT 输出会不会启动它','STF 在缺少可复用的 executable 时为 cudaGraphExec_t 建 shared_ptr，并在相应 deleter 中用 cudaGraphExecDestroy(*p) 销毁实际 CUDA handle。另一处 cudaGraphDebugDotPrint 只把 graph 的结构写到构造的文件。静态输出计数器在原代码中明示线程安全限制。','同一 executable 的共享所有者与打印一次 DOT 是不同事件，均不能作为一次 kernel 时长。'),
    'enable-peer':('同一对 peer 重复 enable 时怎样解释返回状态','只有 can_access_peer 为真才从当前设备调用 cudaDeviceEnablePeerAccess(peer_d,0)，源码接受 cudaSuccess 和 cudaErrorPeerAccessAlreadyEnabled，后者走独立提示。','启用 d→peer_d 不能自动证明反向可访问，也不能给出链路带宽。'),
    'host-registration':('STF 注册既有 host 缓冲区时长度和 ownership 怎样计算','原函数以 n*sizeof(T) 字节和 cudaHostRegisterPortable 注册 caller 的已有地址，去掉指针的 const 是为了匹配 API，不表示写入了缓冲内容。释放注册时先处理前序错误，再区分 cudaErrorHostMemoryNotRegistered。','n=3、sizeof(T)=4 时注册 12 字节；unregister 不是 cudaFreeHost，不应把 caller 原分配一并释放。'),
    'swizzle-log':('当前 CTA 的 tile offset 是从哪里来的','固定 GemmPipelined 先令 swizzle_log_tile=ThreadblockSwizzle().get_log_tile(grid_tiled_shape)，再将它传给 threadblock_swizzle.get_tile_offset；核映射还要保留实际 swizzle 类型与 grid_tiled_shape。','改变 grid 的 tiled shape 后复用另一次的 log_tile，不能据旧 caller 证明当前 CTA 仍对应同一 M/N tile。'),
    'waiting-streams':('stream.wait()/sync() 的测试用了什么完成标记','源测试用 host callback 延迟后设置 atomic_flag。wait()/sync() 前后的检查分开。另一份 smoke 用例用不同的 waiter、waitee 和 atomic_ref 控制推进：在释放阻塞前原子值仍不同于 42，waiter 也未完成，随后宿主 store(80) 使测试继续。','回调中的 1,000 ms 是人为延迟；不能把它直接解释为 GPU kernel 的耗时。'),
    'rt-driver-handle':('runtime 创建的 stream 怎么与 Driver 包装配对','固定用例以 cudaStreamCreate 得到 handle，再分别用 Runtime 销毁或通过 driver::__streamDestroyNoThrow 包装销毁；成功/失败以各自 API 状态核。ensure_current_context 用 Runtime 取得 ordinal，又以 Driver 检查活动 context 与栈，证明所测调用前后的上下文条件。','stream handle、device ordinal 与 CUcontext 并非同一个身份。两个不同 ordinal 或另一线程的 context stack 需各自检查。'),
    'hierarchy-level':('任意两个层级都能作为原生可达的上、下层吗','固定 trait 以 FromLevel、ToLevel 的有序对计算。该测试明示 thread→thread 与 thread→warp 为假，thread→block 与 thread→cluster 为真。对其他方向按各自原断言核。','反转一对层级会改变方向；不要由“同属某 CTA”推导该 trait 对所有层级均为真。'),
    'pipeline-cta':('producer/consumer 测试怎样确定 group 和共享状态','源测试用 PipelineScope/Stages 构造 shared pipeline state，然后取 cooperative_groups::this_thread_block()，由 thread_rank()==0 分配并初始化源，再按实际生产/消费角色同步。','this_thread_block() 标识当前 CTA，单个 lane 完成初始化不自动建立跨 CTA 的可见性。')}
    for r in records('r16_b2_left_small.tsv'):
        p=r['path'];line=r['actual_source'];name=Path(p).name
        if name=='algorithm.cuh' and ('cudaGraphExecDestroy' in line or 'cudaGraphDebugDotPrint' in line or 'cudaGraphExecDeleter' in line):key='graph-owner'
        elif 'cudaDeviceEnablePeerAccess' in line:key='enable-peer'
        elif re.search(r'cudaHost(?:Register|Unregister)',line):key='host-registration'
        elif 'get_log_tile(grid_tiled_shape)' in line:key='swizzle-log'
        elif ('stream_smoke' in name and 'atomic_i.' in line) or ('stream_ref.' in name and 'sleep_for' in line):key='waiting-streams'
        elif name in ('driver_api.c2h.cu','ensure_current_context.c2h.cu') and re.search('cudaStream|streamDestroy|cudaGetDevice',line):key='rt-driver-handle'
        elif '__is_natively_reachable_hierarchy_level_v' in line:key='hierarchy-level'
        elif 'cooperative_groups::this_thread_block()' in line:key='pipeline-cta'
        else:raise ValueError(r)
        z=prior[r['member']];a=int(z['first']);b=int(z['last']);ss=lines(z['repo'],z['blob']);assert flat(ss[a-1]) in flat(line) or flat(line) in flat(' '.join(ss[a-1:b]))
        st=ROLE if 'DebugDotPrint' in line or 'sleep_for' in line or '::__is_natively_reachable_hierarchy_level_v' in line else READ
        dest=pg+'#r16-'+key;docs[key].append((z['repo'],z['revision'],p,a,b,line))
        out.append((r['member'],st,dest,z['repo'],z['revision'],p,z['blob'],a,b,z['source_owner'],line,z['native_control'],defs[key][1]))
    for key,vs in docs.items():
        title,a,b=defs[key];entries=defaultdict(list)
        for rp,rv,p,lo,hi,line in vs:entries[rp,rv,p].append((lo,hi))
        src=[]
        for (rp,rv,p),ns in entries.items():
            if len({v.split('/')[0] for v in [p]})==1:
                vals=sorted(ns);x,y=vals[0];src.append('['+Path(p).name+' L'+str(x)+']('+url(rp,rv,p,max(1,x-3),min(len(lines(rp,next(v['blob'] for v in prior.values() if v['repo']==rp and v['path']==p))),y+6))+')')
        patch(pg,[('r16-'+key,'### '+title+'\n\n'+a+' '+b+' '+' · '.join(dict.fromkeys(src)))])
    dump('r16_b2_last25_members.tsv.gz','member status primary repo revision path blob first last actual_scope statement source_control reason',out);print(len(out),len(docs))
def flat(s):return ' '.join(s.split())
if __name__=='__main__':run()
