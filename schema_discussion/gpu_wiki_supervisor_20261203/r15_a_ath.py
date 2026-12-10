"""Record questions, exact public-verb responses and per-question additions. No index access."""
import os,csv,gzip,hashlib,json,subprocess,shlex
from collections import Counter
from pathlib import Path
D=Path(__file__).resolve().parent
Q=Path.home()/'athanor/b300kb/tools/query.sh'
H='4b36474c3b9525e96d13427d5a241792c306bb60'
def read(n):
    with (gzip.open if n.endswith('.gz') else open)(D/n,'rt') as s:return list(csv.DictReader(s,delimiter='\t'))
def write(n,rows,keys):
    with (gzip.open if n.endswith('.gz') else open)(D/n,'wt') as s:
        w=csv.DictWriter(s,fieldnames=keys.split(),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
def ask(*args):
    b=subprocess.check_output(['bash',Q,*args],env=({**os.environ,'PATH':'/opt/venv/python3.13.12/bin:/usr/bin:/bin'} if args[0]=='verify' else None));return json.loads(b),hashlib.sha256(b).hexdigest()
def short(v):return json.dumps(v,ensure_ascii=False,separators=(',',':'))
questions=[
('chip','page','dual die NV-HBI GPC routing','如何在双 die 上解释 GPC 路由与内部 fabric？'),
('chip','page','GPU dynamic clock thermal droop under sustained tensor load','哪个芯片说明区分了持续张量负载下的时钟与名义频率？'),
('chip','quantity','HBM copy bandwidth sm_103 sm_100','跨架构对照中的 copy 带宽与单向读带宽怎样区分？'),
('chip','quantity','frequency sustained power droop fma','持续 FMA 会遇到哪个时钟、功耗工况？'),
('chip','quantity','NVLink lanes count per direction per GPU','每 GPU 端口数量与每方向链路带宽如何区分？'),
('compute','component','tensor core reads scale factor collector buffer','block scale 和累加器经过哪些 SM 部件？'),
('compute','component','uniform datapath warp scheduler operand register file','标量 uniform 与普通 warp 的操作数通路如何关联？'),
('formats','quantity','bfloat16 tf32 compact payload bytes per element','估算 BF16 和 TF32 的逻辑输入字节时有哪些可取的量？'),
('formats','quantity','fp8 int8 scale value bits per element','FP8 与 INT8 如何区分位宽、缩放和峰值命名？'),
('compute','cell','DFMA predication half warp dependency chain','DFMA 依赖链在非连续 warp 布局的发射代价是多少？'),
('compute','cell','MUFU.RCP independent accumulators FFMA coexist','倒数指令与 FFMA 共存时，单发与多发的代价如何变化？'),
('compute','cell','LOP3 dependency chain predicate uniform divergence','逻辑指令的真依赖会如何改变吞吐？'),
('compute','cell','IADD3 IMAD paired instruction mixed issue','整数加和 IMAD 混发能否沿用独发估算？'),
('compute','cell','HADD2 two packed elements predication','打包加法的每指令与每元素分母相差多少？'),
('compute','cell','FMNMX scheduler placement active warps','浮点 min/max 估算中使用了多少调度器和 warp？'),
('compute','cell','MUFU.EX2 sparse active mask schedulers','指数近似在稀疏 warp 分布上的时钟和执行单元如何计？'),
('compute','cell','SHF shift independent accumulators chain','移位指令何时受累加器依赖限制？'),
('compute','quantity','MMA handshake first issue commit wait cold','第一条 MMA 的启动时间与末尾 wait 如何拆分？'),
('compute','quantity','per scheduler placement DFMA ilp8 cycles','DFMA 八条独立链的 warp 布置比较用哪个量？'),
('compute','quantity','dependency shape MUFU RCP independent accumulators','倒数链单个指令的 issue 和依赖关系怎样表达？'),
('compute','quantity','operand supply tensor core TMEM cp issue occupancy','A 从 TMEM 供给时应计入哪个 cp 窗？'),
('compute','quantity','coexistence smem read ceiling FMA contention','共享读取与计算共存时，单 SM 资源上界是什么？'),
('sync','cell','named barrier block threads round trip CTA','具名同步栅在多少线程参与时测到怎样的往返？'),
('sync','cell','grid wave quantization occupancy 2 CTA work','改变每 SM 常驻 CTA 时一波的时间边界怎样移动？'),
('sync','cell','cooperative grid barrier arrival skew','合作网格的最慢到达线程会怎样影响全网格等待？'),
('sync','cell','persistent grid uniform workload tail imbalance','固定槽位的 persistent 网格对尾部不均衡有多敏感？'),
('sync','cell','warp scheduler issue branch divergent reconvergence','分支重聚和活跃 warp 布置的成本如何观测？'),
('sync','cell','async occupancy neutral shared read tmemory store','共享读取与 TMEM 存储共存时，如何用中性参照分离真实占用？'),
('sync','quantity','grid barrier handwritten round trip CTA count','手写全网格 barrier 在多少 CTA 下有完整往返？'),
('sync','quantity','wave quantization step per launch versus grid work','如何从波数阶梯里扣掉 launch 成本？'),
('sync','quantity','mbarrier arrive expect tx fence proxy async','声明预期字节和跨代理 fence 的开销分别取哪个计时窗？'),
('sync','quantity','tail fraction persistent imbalance single long CTA','长尾占总时间的比例用什么负载分布归一？'),
]
questions.extend([
('chip','page','L2 slice address mapping GPC memory partitions','一个地址经过哪级 L2 分区，芯片结构页对此能证到哪里？'),
('chip','quantity','SM clock nominal tensor clock boost peak specification','将 tensor 算力归一到 cycle 时应取哪个 nominal、boost 或 sustained 时钟？'),
('chip','quantity','FP64 tensor peak sm_80 versus sm_90','跨架构 FP64 比较时可用哪些精度与原设备分母？'),
('compute','component','TMA descriptor MMU peer DSMEM network cluster','在 cluster 的 TMA 搬运中，描述符与目的网络有哪些具名连接？'),
('formats','quantity','integer packed payload element width fp32 int4','估算整数打包与普通 FP32 的输入 footprint 时，怎样选择 payload 字节？'),
('compute','cell','DADD with DFMA shared FP64 pipe coex','双精度加法与 FMA 共占 FP64 路径时两侧的行能否配对？'),
('compute','cell','MUFU SIN with FFMA solo degradation','近似正弦和标量 FMA 共存时，如何校正中性对照？'),
('compute','cell','IMAD.WIDE chain multiple accumulators ILP','估算 64 位地址生成时 IMAD.WIDE 的依赖链与独立链哪个适用？'),
('compute','cell','FADD single-chain 1 accumulator throughput FFMA','FADD 热循环中每个回边有多少目标运算，单链吞吐是否包含控制成本？'),
('compute','cell','MUFU.EX2 HFMA2 predication all off','谓词关闭指令后，打包浮点和特殊函数是否还有发射成本？'),
('compute','quantity','collector operand read register reuse conflict','寄存器操作数复用和 collector 冲突应采用哪一条字段定义？'),
('compute','quantity','tcgen05 commit mbarrier queue credit handshake','轮转 barrier 与每组多发分别会如何改变 MMA 握手开销？'),
('compute','quantity','FP64 ALU int pipe coexistence neutral control','总吞吐、相对减速和中性对照的分母如何区分？'),
('sync','cell','grid dispatch order SM assignment first block resident waves','调度顺序回执能否从 block id 推得目标 SM？'),
('sync','cell','grid tail imbalance random ten percent long workload','一成 CTA 工作量放大时，尾部与整核 wall 的关系如何改变？'),
('sync','cell','grid barrier spin timeout handwritten occupancy 1 CTA per SM','手写轮询等待何时发生超时，常驻门槛怎样进入判断？'),
('sync','cell','CTA barrier named participants 128 256 block size','仅部分线程参与的 CTA 屏障往返是否具有相同的工作量基线？'),
('sync','quantity','cluster gang scheduling residency maximum active blocks per GPC','cluster 的最大常驻数由哪些放置约束限定？'),
('sync','quantity','grid launch wall event CPU overhead empty kernel','空核启动的 event 窗与 CPU 提交时间如何分别选量？'),
])
def run():
    assert subprocess.check_output(['git','-C',Q.parents[2],'rev-parse','HEAD'],text=True).strip()==H
    old={r['uid']:r for r in read('r14_a_ath_union.tsv.gz')};got={};qs=[];hits=[]
    for num,(topic,kind,term,question) in enumerate(questions,1):
        args=['search',term,'--topic',topic,'--kind',kind,'--limit','15']; v,dig=ask(*args);new=[]
        for j,h in enumerate(v['results'],1):
            uid=h['id']
            hits.append(dict(q=num,rank=j,uid=uid,excerpt=h.get('claim_excerpt',False),window=short(h.get('claim_window',[])),folded=h.get('sibling_atoms_folded',0),unmatched=h.get('terms_unmatched',0)))
            if uid in old or uid in got:continue
            z,sha=ask('get',uid);assert z['found'] and z['id']==uid
            claim=z.get('claim','')
            if z.get('claim_file'):claim=Path(z['claim_file']).read_text()
            st=z.get('source_text',{});selected={}
            try:
                o=json.loads(claim.partition(" || ")[2] or claim)
            except (ValueError,TypeError):o=None
            if isinstance(o,dict):
                for k,x in o.items():
                    if k=='provenance':selected[k]={a:b for a,b in x.items() if a in ('gpu','phase','run','script','source_family','probe')}
                    elif x is not None and k not in ('raw','stdout','argv','note','raw_line') and not str(k).startswith('m7_sass'):selected[k]=x
            if not selected and st.get('text'):
                try:
                    o=json.loads(st['text'])
                    if isinstance(o,dict):
                        selected={k:x for k,x in o.items() if k.startswith(('G','m_','status')) and x is not None}
                except ValueError:pass
            # Only selected scalar measurements / axes with their lawful source pointers enter discussion.
            got[uid]=dict(uid=uid,q=num,rank=j,native_topic=topic,kind=kind,confidence=z.get('confidence',''),key=z.get('path',''),value=short(z.get('value')),unit=z.get('unit') or '',selected=short(selected),claim_text=(claim if not selected else '')[:600],claim_chars=z.get('claim_chars',len(claim)),claim_sha=hashlib.sha256(claim.encode()).hexdigest(),source_span=st.get('lines',''),source_excerpt=st.get('excerpt',False),omitted=short(z.get('omitted_for_cap',[])),source_chars=st.get('chars',''),shown_chars=len(st.get('text','')),citation=z['citation'],sha256=sha,head=H);new.append(uid)
        qs.append(dict(q=num,question=question,native_topic=topic,kind=kind,params=shlex.join(args),returned=len(v['results']),count=v.get('count'),distinct=v.get('distinct_groups'),omitted=v.get('omitted_for_cap',0),excerpt_chars=v.get('excerpt_chars',''),new=len(new),union=len(old)+len(got),remaining=6219-len(old)-len(got),sha256=dig,head=H))
    for name,rr in [('queries',qs),('hits',hits),('new',list(got.values()))]:write('r15_a_ath_'+name+'.tsv',rr,' '.join(rr[0]))
    v,dig=ask('verify','--group','anchors');(D/'r15_a_ath_verify.json').write_text(json.dumps({'head':H,'sha256':dig,'verify':v},ensure_ascii=False,indent=2))
    print('new',len(got),Counter((r['native_topic'],r['kind']) for r in got.values()))
if __name__=='__main__':run()
