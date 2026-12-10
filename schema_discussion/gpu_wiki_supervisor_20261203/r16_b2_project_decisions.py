from r16_b2_core import *
from r16_b2_client_transport import href,pages
def run():
    nc='reference-projects/flashinfer/3rdparty/nccl';nx='reference-projects/flashinfer/3rdparty/nixl'
    cases=[
    ('net-connect-status','connect 返回 ncclSuccess 并写回空 sendComm，下一步做什么？','在该 net v11 接口中，这表示非阻塞连接本次尚未建成。保留 listen 交换得到的 handle，再次调用 connect，直到得到非空 sendComm。accept 的 recvComm 同理。若 sendDevComm/recvDevComm 指向有效对象，还应处理相应设备 offload 协议。不能用空 communicator 调 isend 或 irecv。',nc,'plugins/net/README.md',77,92),
    ('net-registration-and-flush','request 为 NULL 与 test 报 done 有何差别？','regMr 用 data、size、HOST/CUDA 类型和通信对象返回 mhandle，DMA-BUF 形式另需 fd 与 offset。isend/irecv 允许因暂不可执行而返回空 request，此时应重试提交；非空 request 交给 test 判断完成，若 size 非空还可得到字节数。接收后是否要 iflush 再等第二份 request，要看目标可见性和插件属性。',nc,'plugins/net/README.md',93,112),
    ('tuner-ring-simple','示例 tuner 没有命中配置时偏好哪个协议？','固定示例在找不到配置文件或没有匹配 collective 规则时偏好 Ring/Simple。文件指定的算法/协议改动 cost，channel=-1 表示沿用默认。插件是否真的返回该配置还要对照运行中的 ABI、可用算法和消息/拓扑，规则不是运行时间。',nc,'plugins/tuner/example/README.md',147,157),
    ('ep-equal-token','NCCL EP 表里的 Dispatch 和 Combine 带宽可以合为一次 allreduce 吗？','原 EP 表每 rank 128 tokens、每节点 8 GPU。1/2/4/8 节点时，Dispatch GB/s 分别为 224.3/76.7/53.6/48.8，Combine 为 185.2/73.0/50.0/43.8。应沿方向、rank 数与节点数对比；这些作者带宽没有提供独立 B300 GEMM kernel 的耗时。',nc,'contrib/nccl_ep/README.md',84,96),
    ('nixl-stream-attached','在应用 stream 外提交 NIXL RDMA，何时能覆盖缓冲？','GPUNetIO 的 stream-attached 路径在 createXferRequest 的 extra_params.customParam 传已有 stream，可以按该流与应用前后任务排序。未传 stream 时，postXfer 从内部 pool 选通信 stream，应用须使用实际进度/完成机制建立依赖，不能用任意其他流的局部顺序代替。该版本支持一张 NIC 和一个 GPU；oob_interface 是连接控制用的网口，cuda_streams 配内部池。',nx,'src/plugins/gpunetio/README.md',23,41),
    ]
    sections=[]
    for tag,title,body,rp,p,a,b in cases:
        rv=roots()[rp];bl=subprocess.check_output(['git','-C',POOL/rp,'rev-parse',rv+':'+p],text=True).strip();assert 0<a<=b<=len(lines(rp,bl));sections.append((tag,'### '+title+'\n\n'+body+'\n\n[固定作者定义和原条件]('+href(rp,rv,p,a,b)+')'))
    patch(pages['comm'],sections)
if __name__=='__main__':run()
