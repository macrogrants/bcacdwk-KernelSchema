from r16_b2_core import *
from r13_b_catalog import unpack
spec={
'dependent_':('dependent_false','何时才能触发依赖类型的断言','旧名被截到 dependent_。完整的 inline constexpr bool dependent_false 是 dependent_bool_value<false, Args...>。在以模板参数为条件的 static_assert 中，拒绝点是所选实例的实例化。','catalog'),
'cudaGraphExecDestroy':('graph-exec-owner','缓存更新失败后，谁销毁新 executable graph','两条缓存路径先尝试更新已有的 executable graph。找不到可用对象才创建 shared_ptr<cudaGraphExec_t> 并安装 deleter，最后一份共享所有权释放时，deleter 向 cudaGraphExecDestroy 传入 *p 或 *pGraphExec。随后实例化、入队与复用各有自己的调用点。','read'),
'cudaGraphDebugDotPrint':('graph-dot','导出的是哪种图，如何命名','诊断分支将记录中的 *gctx_graph 写入由 symbol 和递增序号命名的 .dot，最后一个参数显式为 cudaGraphDebugDotFlags(0)。原件注释注明该计数器没有线程保护。','read'),
'cudaGraphDebugDotFlags':('graph-dot','导出的是哪种图，如何命名','诊断分支将记录中的 *gctx_graph 写入由 symbol 和递增序号命名的 .dot，最后一个参数显式为 cudaGraphDebugDotFlags(0)。原件注释注明该计数器没有线程保护。','read'),
'cudaDeviceEnablePeerAccess':('peer-pool','设备对等访问与池访问分哪两步','以 cudaDeviceCanAccessPeer(&can_access_peer,d,peer_d) 探测这个方向。若非零，调用 cudaDeviceEnablePeerAccess(peer_d,0)，测试接受 cudaSuccess 与 cudaErrorPeerAccessAlreadyEnabled；对远端内存池另以设备位置和读写权限设置访问描述。','read'),
'cudaGridDependencySynchronize':('pdl-sync','CCCL 在何处等待前驱数据','该版本用 CCCL_DISABLE_PDL 控制展开；允许时，NV_PROVIDES_SM_90 分支将等待宏展开为 cudaGridDependencySynchronize()。依赖前驱写入的全局读应在等待后。禁用时宏为空。','read'),
'cudaTriggerProgrammaticLaunchCompletion':('pdl-next','何时允许后继 kernel 开始','允许 PDL 且目标提供 SM90 能力时，触发宏展开为 cudaTriggerProgrammaticLaunchCompletion()。原件把最后一次 load 之后列为放置触发点的经验选项；后继若要读取前驱结果，仍要等待相应依赖。禁用时宏为空。','read'),
'cudaPointerGetAttributes':('pointer-attrs','为什么同一测试的两个 devicePointer 断言不一样','宿主测试先对 addressof(object) 查询属性并要求 cudaSuccess，只有非空 devicePointer 才比较它与 host_address。随后对 get_device_address(object) 的结果再查询，要求成功并无条件比较 devicePointer 与 device_address。测试受 !TEST_COMPILER(NVRTC) 控制。','read'),
'cudaStream_t':('stream-conversion','转换成 cudaStream_t 会创建流吗','测试类型保存 ::cudaStream_t stream_；它的 __host__ __device__ 隐式转换为 const noexcept，直接返回 stream_。此路径传递已有句柄。','read'),
'make_shape':('packed-stride','生成器为 A/B/C/D 使用哪三个 extent','Python 里的 C++ 模板生成 make_cute_packed_stride(StrideX{}, shape)。A 用 (M,K,L)，B 用 (N,K,L)，C 和 D 都用 (M,N,L)；L 是批轴。生成字符串后还需选模板、编译和调用。','read'),
'tile_to_shape':('narrow-reorder','混合输入生成器怎样定义窄矩阵布局','被生成的 C++ 对 LayoutAtomQuant 与由 Shape<int,int,int> 和 StrideNarrow 构成的 layout 取 tile_to_shape 的 decltype，将结果用作 LayoutNarrowReordered。这里构造类型，执行重排需另查消费者。','read'),
'EXPECT_TRUE':('gtest-emitter','SM50 脚本如何把验证写进 C++','Python 用 out.write 生成 EXPECT_TRUE(test::gemm::device::TestAllGemm<Gemm>())。生成文件只说明测试将要求驱动返回真，驱动是否被编译执行要由测试记录确认。','read')}
page='programming/cuda-cpp/interface-parameters-and-evidence.md'
def run():
    inputs={(r['table'],r['physical']):r for r in records('r16_b2_R11_input.tsv.gz')};groups={};out=[];trace=[]
    for x in records('r16_b2_R11_manual_exceptions.tsv'):
        key=x['table'],x['physical'];r=inputs[key];nm=x['subject'];p=r['path'];ns=list(unpack(r['original_locations']));src=lines(r['repo'],r['blob'])
        assert ns and all(('dependent_false' if nm=='dependent_' else nm) in src[n-1] for n in ns)
        if nm=='cp.ndarray':
            a=Path(p).stem
            txt={'arguments':'A、B、C、D 的字符串类型注解都列出 cp.ndarray 与 CUdeviceptr、NumPy、Torch 类型。','frontend':'CupyFrontend.argument 从 cupy_ndarray.data.ptr 取整数地址，再包成 cuda.CUdeviceptr。','type_hint':'Tensor 是一个带引号的 Union 类型名，列出 cp.ndarray 等可表示的输入。'}[a]
            tag,title,body,st=('cupy-'+a,'这里的 cp.ndarray 表示什么',txt+' 这个位置表达 CuPy 数组类型；没有设备端 cp.async 指令。','catalog')
        else:tag,title,body,st=spec[nm]
        anchor='fixed-'+tag;dest=page+'#'+anchor
        item=groups.setdefault(anchor,(title,body,{}))
        a=max(1,min(ns)-3);b=min(len(src),max(ns)+5);uri=url(r['repo'],r['revision'],p,a,b).replace('//blob/','/blob/');item[2][uri]=None;out.append((*key,st,dest,body))
        for n in ns:trace.append((*key,n,r['repo'],r['revision'],r['blob'],p,n,src[n-1],dest))
    patch(page,[(tag,'### '+title+'\n\n'+body+'\n\n'+' · '.join('[固定来源 '+str(i)+']('+u+')' for i,u in enumerate(uris,1))) for tag,(title,body,uris) in groups.items()])
    dump('r16_b2_R11_checked_exceptions.tsv.gz','table physical status primary reason',out);dump('r16_b2_exception_sources.tsv.gz','table physical selector_line repo commit blob path line original primary',trace);print(len(out),len(trace))
if __name__=='__main__':run()
