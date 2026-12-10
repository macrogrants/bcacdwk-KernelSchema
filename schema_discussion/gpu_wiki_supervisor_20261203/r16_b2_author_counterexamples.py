from r16_b2_core import *
def readpart(p):
    pg,an=p.split('#');s=(W/pg).read_text();m='<a id="'+an+'"></a>';assert s.count(m)==1,(p,s.count(m));body=s.split(m,1)[1];end='<!-- end '+an+' -->';return body.split(end,1)[0] if end in body else body[:1600]
def run():
    old={r['fact']:r['primary'] for f in ('r16_b2_old2_physical.tsv.gz','r16_b2_old3_physical.tsv.gz') for r in records(f)};com='programming/cuda-cpp/communication-requests-and-window-lifetimes.md#';q=[]
    def one(case,p,asked,answer,terms,f,why):
        body=readpart(p);assert all(t in body for t in terms),(p,terms,body[:180]);q.append((case,p,asked,answer,why,f,hash_text(body)))
    one('nvfp4 vs MXFP4',old['12544'],'把 MX 的 32 个 E8M0 block 改为 NVFP4','每 16 个局部 E4M3；不能继续按每 32 个 E8M0 寻址。',['E4M3','16','E8M0','32'],'r16_b2_old2_physical.tsv.gz','读取与编程格式，不是运行计时')
    one('归约取消',old['18706'],'4096 个值由全 1 改为带抵消，仍每4项提升','真实和 1366，CPU：half1、分4为1024、分128为893、FP32为1366。',['1366','1024','893','2048'],'r16_b2_old3_accumulation_controls.tsv','CPU 每次 IEEE 舍入，不断言硬件内部实现')
    one('SM103 目标后缀',old['11553'],'从 sm_103f 改成 generic sm_103','固定 13.1.115 的 x2 f32.max、u32.min 只有 sm_103f/a 在六靶中通过。',['sm_103f/103a','sm_90a/100a/103/120a','LDTM.STAT'],'r16_b2_old3_ldred_builds.tsv','静态产物，未执行')
    one('stmatrix 与 ldmatrix',old['19529'],'在相同 SM75 上用 stmatrix 替换 ldmatrix','这两份 x1.m8n8 的结果不同，SM75 读形式可汇编、写形式拒绝。',['sm_75','sm_80','STSM.16.M88','ldmatrix'],'r16_b2_old_ptx_controls.tsv','固定输入与汇编')
    one('名称与等长对照',old['19989'],'保持所有 PTX 输入只将符号名换成同长度 control_gemm','在 SM100/103a，control_gemm 与普通名均为224条，cutlass_gemm 为240条。',['224','240','control_gemm','11960'],'r16_b2_isolated_ptx_name_comparison.tsv','选中函数的SASS，没有设备耗时')
    one('热路径计数',old['18454'],'把旧脚本中 8 GB 改按其实际 8 GiB，仍用5.32 ms','双向合计 17,179,869,184B，约3.229 TB/s；作者3.01系H100原报告物理DRAM。',['17,179,869,184','3.229','3.01','5.32'],'r16_b2_old3_physical.tsv.gz','原作者窗口与独立算术')
    one('LU stage',old['15025'],'同一2CTA布置把LA、LU都按两份平均','LA真实32768B、LU16384B，只有LU的手算高出一倍。',['32768','16384','1476'][:2],'r16_b2_old3_physical.tsv.gz','旧作者 stage=0 读回与算术')
    one('连接重试',com+'net-connect-status','connect 返回 success 但 sendComm 为 null','保留 handle 再次调用；有对象后才能发 isend。',['sendComm','非空','再次调用'],'r16_b2_transport_evidence.tsv.gz','原 ABI；并无本地网络完成观测')
    one('通信请求',com+'net-registration-and-flush','改成已返回 request、但 test 尚未 done','仍须等 test；收到 buffer 是否要 iflush 由端点可见性决定。',['request','test','iflush'],'r16_b2_transport_evidence.tsv.gz','原 ABI')
    one('tuner fallback',com+'tuner-ring-simple','移除 tuner 文件中的匹配规则','固定示例偏好 Ring/Simple；channel=-1 沿用默认。',['Ring/Simple','channel=-1'],'r16_b2_transport_evidence.tsv.gz','仅指定版示例选择')
    one('跨流重用',com+'nixl-stream-attached','不把应用 stream 传入 createXferRequest','postXfer 选内部 pool，不可把另一流的局部顺序当完成。',['extra_params.customParam','pool','进度/完成'],'r16_b2_transport_evidence.tsv.gz','固定 GPUNetIO 后端')
    dump('r16_b2_author_counterexamples.tsv','case formal_primary changed_input verified_answer evidence_grade proof_focussed_table section_sha256',q);print(len(q))
if __name__=='__main__':run()
