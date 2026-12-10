from r16_b2_core import *
from r16_b2_sites import clean
from r16_b2_client_transport import source_block,first_native,visible_branch,fnleaf,native_syntax
def remainder(q,o,ss,n,b,s,k):
    rp,bl,p=q['repo'],q['blob'],q['path'];l=ss[n-1].strip();msg='';stat=READ;name=s;a=n;en=b;actual=first_native(ss,n,b);co=visible_branch(ss,n)
    if q.get('member')=='737080':
        return ('对称工作区的起始字节',s,l,'先对 getStateSymPtr() 按原状态对象类型加 1，跳过完整状态对象，然后转成 ncclSymPtr<char>，后续按字节引用缓冲。这个加 1 不是在字符指针上先加一个字节。',co,READ,n,b,())
    if q.get('member')=='739611':
        return ('RAS 版本报告',s,first_native(ss,n,b),'把 NCCL_MAJOR/MINOR/PATCH、可选后缀和编译时 CUDA_MAJOR/MINOR 字符串化并附到 RAS 输出。这不查询正在运行的 CUDA driver 或设备能力。',co,ROLE,n,b,())
    if k=='PTX spelling':
        if s.startswith('cvta.'):
            msg='cvta.to.shared 把适用的 generic 指针转为 shared 地址；cvta.shared/global 将指定状态空间地址转为 generic。这里是 64-bit 地址表示变换，没有复制数据。'
        elif s.startswith('atom.'):
            cas='.cas.' in s;msg=('原子比较并交换，仅当原值与 compare 位型相同才写新值，返回旧值。' if cas else '原子交换目标值并返回旧值。')+'按实际修饰保留 sys/CTA scope、global/shared::cta 空间及 relaxed/acquire/release 内存序。'
        elif '#define' in l and s.startswith(('ld.','st.')):
            msg='这是保存在 '+(l.split()[1] if len(l.split())>1 else '宏')+' 中的 PTX 拼写，调用者拼上实际 dtype/宽度后才形成指令。non-coherent/no_allocate/L2::256B load 与 volatile fallback 不同，store 的 no_allocate 也不同于缺省缓存提示。'
        else:return None
        if not s in l:return None
        if '#define' not in l:
            # Include the true surrounding asm and its operands, within this fixed local encoding.
            a=n
            while a>1 and n-a<7 and 'asm' not in ss[a-1]:a-=1
            en=n
            while en<len(ss) and en-n<7 and ');' not in ss[en-1]:en+=1
            actual=first_native(ss,a,en)
        return ('PTX 地址、原子或缓存形式',s,actual[:800],msg,co,stat,a,en,())
    if k=='运行前提' and 'np_dtype.name' in l:
        end=min(n+2,len(ss));return ('Python dtype 分支',s,l,'该分支比较 dtype.name 的确切字符串，E4M3FN 与 E5M2 的结果类型分别由紧随的真实分支给出。',first_native(ss,n+1,end),READ,n,end,())
    if k=='具名 API' and len(l.split('//'))>1 and s in l.split('//',1)[1] or k=='具名 API' and '/*' in l and s in l.split('/*',1)[1]:
        return ('注释引用的函数',s,l,'该函数名在源码注释中用作说明；没有这一次实际调用。','',ROLE,n,n,())
    if k in ('API','具名 API') and s in ('__syncthreads','cudaPeekAtLastError'):
        msg='等待同 CTA 合规参与线程并使相应共享写入可见。它不等待远端 rank 或所有 grid。' if s=='__syncthreads' else '读取宿主线程的 runtime error 且不清除，宏里随后另做 cudaDeviceSynchronize 以检查异步工作。'
    elif s=='CUTE_FOLD_OP':
        a,en,actual=source_block(ss,n);msg='define 通过 token 替换生成带二元运算的 fold 包装；undef 只在该点结束这个宏名的定义。';stat=ROLE if '#undef' in l else READ
    elif s.startswith('[&]'):
        actual=first_native(ss,n,b);msg='该捕获 lambda 判断 beta 是否为零。complex 例要求 real、imag 两部分均为零，其他类型直接与零比较；决定 axpby 是否需要读取已有 y。'
    elif s in ('tensor_out','tensor_in','tensor_in1','tensor_in2'):
        msg='在同一逻辑 i 读取一个源、传 UnaryOp，或分别读取两源传 BinaryOp，并把计算值写到 tensor_out(i)。本行的名字是 tensor 索引 operator()。'
    elif 'sleep_for' in s:msg='只让当前宿主线程按所列 chrono 时长暂停，采样/重试间隔依输入；这不是 GPU 或网络传输时间。'
    elif s.endswith('native_handle') or s=='GetCurrentThreadId':msg='取得当前/指定宿主线程的系统标识或 native handle，以供命名/追踪，不是 GPU device/rank。'
    elif s.endswith('.detach'):msg='解除 std::thread 的可 join 所有权，后台线程仍可运行。这一步没有等待它完成。'
    elif s.endswith('joinable'):msg='查询宿主 thread 是否和可 join 的执行关联；原代码按这个布尔条件决定是否启动、join 或收尾。'
    elif s.endswith('.join'):msg='宿主等待这个具名后台线程终止。它不等价于每个 CUDA stream 或远端请求均完成。'
    elif 'this_thread::yield' in s:msg='无进展/等待条件下将宿主执行机会让给调度器，不是 GPU/网络的完成通知。'
    elif 'reinterpret_cast<struct ncclComm*>' in s:msg='此 0x1 转成 ncclComm* 是侵入式 group/preconnect 链的哨兵，原语句赋给或比较相应 next；不得将其作为可解引用的真正 communicator。'
    elif s=='NCCL_VERSION':
        actual=q.get('source_hint','').partition(' ← ')[2] or l;msg='同一 ABI 记录中两个常数组合分别为 minVersion=2.29.5、maxVersion=2.29.7；要保留这一出现的实参，与相邻字段分开。'
    elif 'pfn_nvmlDeviceGetCudaComputeCapability' in s:msg='用 NVML 设备 handle 查询该卡 compute capability，将 major、minor 分别写入两个输出槽；它不是 kernel 运行。'
    elif 'notify_all' in s or 'notify_one' in s:msg='在对应的宿主 condition_variable 上唤醒全部/一个等待者。实际恢复还需对方重新检查锁保护的状态谓词。'
    elif 'compare_exchange_strong' in s:msg='比较原子活动标志与 expected，相等时写 true 并返回真；失败时更新 expected 并走原 if 的否定分支。'
    elif 'getCurrentCUDAStream().unwrap' in s:msg='PyTorch 当前 CUDA stream 被 unwrap 后对给定 event 安排 wait；返回宿主不等于 event 所有设备工作已执行完。'
    elif 'hardware_concurrency' in s:msg='GDS 后端默认线程数取 max(1u, hardware_concurrency()/2)。即便宿主报告未知的 0，也保留一个线程。'
    elif 'make_unique<nixlLibfabricCudaCtx' in s:msg='构造独占所有权的 libfabric CUDA context 对象并交给 cudaCtx_，后续通信与设备完成仍由其他调用发起。'
    elif 'progress_thread_delay_.count' in s:msg='读取 chrono duration 的 count 并以该源标注的微秒打印；这是轮询配置，不是 measured latency。'
    elif 'progress_thread_stop_.store' in s:msg='向后台进度线程的停止标志原子写 true，随后是否等待退出由配套 join 分支决定。'
    else:return None
    return ('明确的输入和消费者',s,actual[:1300],msg,co,stat,a,en,())
