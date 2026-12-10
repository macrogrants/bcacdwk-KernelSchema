"""Answer concrete routing questions using only an exported wiki, then trace to R18 by document+fragment."""
import csv,gzip,hashlib,json,re,subprocess
from pathlib import Path
from opt02_a_build import read_sources,tsv_file
from opt06_a_install import D,P,topics
sources=read_sources(None)
mf=tsv_file(D/'opt06_a_mapping.tsv.gz')
lf=tsv_file(D/'opt06_a_lines.tsv.gz')
def matches(t):return re.sub(r'[,\s*`_]','',t.casefold())
arts={int(x.name[1:6]):x for x in P.rglob('E*.md')}
def section_vec(t,id):
    if not id:return t.split('<a id=',1)[0]
    return t.split('<a id="'+id+'"></a>',1)[1].split('<a id=',1)[0]
def write(name,header,rows):
    with (D/name).open('w',newline='') as f:
        wr=csv.writer(f,delimiter='\t',lineterminator='\n');wr.writerow(header);wr.writerows(rows)
cases=[
 (10001,'execution-limits','同一 SXM6 AC 的 shared 预算各是多少？','49,152/232,448/233,472 分别以 block 默认、block opt-in、SM 计。',['49,152','232,448','233,472','1,024']),
 (10001,'identity','148 和 160 SM 如何对应？','两台公开设备均报 148 SM。160 是系列上限；完整 PCI 三元组只对应 SXM6 AC 的这一实例。',['148','160','3182','20E6']),
 (10004,'inflight-bandwidth-estimate','H100 未标板型时在途预算是否可比？','约 11.4 kB/SM 取决于 3 TB/s、500 ns 与 132 个等效 SM 的假设。',['11.4','132','500']),
 (10010,'tensor-core','119.5 属于哪块板与什么对象？','L20 的 HGEMM 作者给定 FP16 Tensor Core 理论吞吐。L20D 另有设备名。',['119.5','HGEMM','L20D']),
 (10015,'memory','RTX PRO 5000 的两个容量和总线对应哪一版？','48/72 GB、512 bit 和 1,344 GB/s 都在工作站参考资料。没有对该规格作 OEM 机身配对。',['48','72','512','1,344','OEM']),
 (10020,'on-chip-memory','CDNA4 LDS 怎样与 CDNA3 逐卡比较？','gfx950 的 160 KB 和 64 banks 由具体卡档查；CDNA3 对照为 64 KB 和 32 banks。',['160','64','32']),
 (20001,'credux-max-f32','CREDUX 的 31 与 1.70–1.71 的分母是什么？','单 warp 依赖链测周期；另一组 1 CTA/SM、256 threads 的独立归约计 warp-inst/clk/SM。',['31 cyc','1.70–1.71','256 threads']),
 (20002,'latency-conditions','8 B 随机地址链的三档工作集各多久？','默认缓存的 32 KiB、64 MiB、256 MiB 三档分别为 48.30、293.30、664.89 cycles/load。',['48.30','293.30','664.89']),
 (20002,'index-ring-events','4 B 链的 346.230 为何用 ns/load？','1 GiB 索引环按 CUDA event 与每个样本的 100 万 hops 换算，保留各快照各七个样本。',['346.230','1 GiB','7']),
 (20003,'mma-issue','每新增一次 MMA 的三个斜率点来自哪一组操作？','F8F6F4 单 CTA、M128N128K32、R=1…4 给 45.53/46.51/45.50 cyc，整组拟合 45.51。',['45.53','46.51','45.50','45.51','M128N128K32']),
 (20005,'p2p','774.426 能否看作并行双向带宽？','两个单向 CE 窗独立，行列需随 read/write 判定；512 MiB 的传输与 2 MiB 的依赖链各有分母。',['774.426','512 MiB','2 MiB']),
 (20006,'load-wait','TMEM x128 的两组时延为何都保留？','每步加载等 wait 的 101 cyc 与有寄存器压力、旁路指令的 545.81 cyc 来自不同窗。',['101','545.81','wait']),
 (20012,'rcp-approx-f32','RCP 20.04 与无 FTZ 的 42.0 可以互换吗？','FFMA 差分对照与含乘、选择及两条比较的复合链各自计每步周期。',['20.04','42.0','FFMA']),
 (20020,'atomic-return','298–720、298–791 与 532.7 各是哪组原子时间？','前两组分别为专用 RMW 和系统汇总，532.7 是返回旧值驱动下一地址的串行链。',['298–720','298–791','532.7']),
 (20023,'local-and-remote','本 CTA 与 peer shared 用同一链得到什么数？','本地 38.01、远端 201.01 cyc；另有多播的源读与多目标写入计量。',['38.01','201.01']),
 (20031,'mma-sync-latency','9.6 cyc/op 是哪种 MMA 的哪个窗口？','warp 级 m16n8k16 F16 八个独立累加器均摊 9.6。依赖同一累加器为 39.9。',['9.6','39.9','累加器']),
 (20041,'published-layout-checks','FP4 逐元素验证与 swizzle 的输出各是多少？','SW128/64/32 各 8192/4096/2048 个输出，NVFP4 多 seed 的正确配置 16384/16384，最大误差 0；另有 u4/s4/u8 解包的逐位对照。',['8192','4096','2048','16384/16384','PRMT','160万']),
 (20043,'','256 线程、128 reg/thread 和 64 KiB shared 实际能驻留几块？','warp、块、reg 与 shared 的四个上限 8/32/2/3，最小 2 CTA/SM，理论 25%。',['66,560','25%','8/32/2/3']),
 (20049,'','按 CTA group 和 SS/TS 选择 FP4 峰值时还要区分什么？','同为块缩放 K64，SS/TS 的 9164/8196.7 与普通 E2M1 K32 的 4582 TFLOP/s 分列。',['9164','8196.7','4582']),
 (20101,'f16-cg1','同给 M32 K16 ws 的三个 N 能查哪种周期？','pipe 准入 N64/128/256 是 28/44/76 cycles，来自发布字段。',['28','44','76','ws']),
 (20102,'f16-cg1','同一组的完成字段又是多少？','completion 对 (0,0) 的 N64/128/256 为 24.234/23.617/20.266 cycles。337 个结构回退点必须按状态排除。',['24.234','23.617','20.266']),
 (20110,'issue-and-result','CycleScope 的 FLO 两种协议分别得到什么？','18 cycles 的结果延迟和 8.015 cycles/warp-inst/SMSP 的发射间隔各有依赖和参与条件。',['FLO','8.015','18']),
 (21003,'measurement-conditions','不同 FlashInfer 后端在何种窗口比较？','B200 上 0.6.2 每例五次热身和三十次计时、seed 42，中位与 std 为 ms。',['0.6.2','30','42','ms']),
 (21101,'address-sectors','几何相同的 16 sectors 为什么有两组 H100 时长？','16 B/lane 同有 16 sectors、8 lines，64 B half-line 为 8 或 16，streaming 读为 6.447/11.151 ms。',['6.447','11.151','16','half-line']),
 (21302,'timings-sgemm','FP32 在 4096×4096×2048 的两个基线是多少？','双缓冲 1.877713 ms、cuBLAS 2.229022 ms。同形状的 TF32 行另列。',['1.877713','2.229022','TF32']),
 (21504,'lds-xor','MI355X 的 row=2、col=48 两次 XOR 得什么？','该行 mask=16，首次得到 32，再异或同一 mask 恢复 48。',['mask=16','32','48']),
 (21601,'aiu-transfer','AIU 传输可以登记 LBM 为独立端点吗？','输入给到 2–32 KB 的 GMEM→SMEM→GMEM，与逐线程 4 B 拷贝比较；没有 LBM 的独立实测端点。',['2–32 KB','GMEM→SMEM→GMEM','cp.async']),
]
rows=[]
for num,frag,q,answer,terms in cases:
    p=arts[num];path=p.relative_to(P).as_posix();text=section_vec(p.read_text(),frag)
    assert all(matches(t) in matches(text) for t in terms),(num,frag,[t for t in terms if matches(t) not in matches(text)])
    # Route by real index (including the B300 flat ID chooser), then compare with legacy lines assigned to the receiver.
    idx=(p.parent/'README.md').read_text()
    assert ']('+p.name+')' in idx and ('E'+str(num)+' ') in idx
    legacy=[r for r in lf if r['new_path']==path and (not frag or r['new_fragment']==frag)]
    best=max(legacy,key=lambda r:sum(matches(t) in matches(sources[r['old_path']][int(r['source_line'])-1]) for t in terms))
    candidates=[l for l in text.splitlines() if not l.startswith('#')]
    excerpt=max(candidates,key=lambda l:sum(matches(t) in matches(l) for t in terms))
    rows.append([num,frag,q,answer,' / '.join(terms),p.parent.relative_to(P).as_posix()+'/README.md',path,excerpt[:420],best['old_path'],best['source_line'],sources[best['old_path']][int(best['source_line'])-1][:310]])
write('opt06_a_spot.tsv',['id','section_or_lead','reader_question','answer','terms_verified_at_destination','entry_index','actual_article','actual_excerpt','r18_page','r18_line','r18_evidence'],rows)
# All 18 old cross-topic cases, including a removed heading row. Retain old source and each verified landing point.
control=[]
for r in tsv_file(D/'opt02_a_controls.tsv'):
    p=r['old_path'];i=int(r['line'])
    legacy=sources[p][i-1];targets=[t for t in [r['new_target'],*r['related_targets'].split()] if t]
    for dest in targets:
        path,sep,frag=dest.partition('#')
        doc=(P/path).read_text();assert len(section_vec(doc,frag))>40
    control.append([p,i,r['reader_question'],legacy[:300],*([r['new_target'],r['related_targets'],r['retained_observation_or_boundary']])])
write('opt06_a_mixed_questions.tsv',['r18_page','r18_line','question','original_line','primary','related_technical_sections','reading_and_conditions'],control)
# The eight R18 INDEX rows represented technical experiments. Check the authorized source, store only hashes and fresh explanations.
tool=Path.home()/'athanor/b300kb/tools/query.sh'
raw=subprocess.check_output(['bash',str(tool),'get','p:data/idioms/INDEX.md'])
src=json.loads(raw)
assert src['found'] and src['id']=='p:data/idioms/INDEX.md'
txt=Path(src['claim_file']).read_text()
words={200:'sm_103a',202:'验证',204:'8×32',205:'metadata',206:'1.6M',207:'16384/16384',208:'8192/4096/2048',209:'多个|多 seed',210:'meta_loc'}
newwords={200:'CUDA 13.2',202:'端到端检查',204:'8×32',205:'元数据',206:'160 万',207:'BF16 INTER',208:'8,192',209:'NVFP4',210:'meta_loc'}
section=section_vec(arts[20041].read_text(),'published-layout-checks')
checks=[]
for idx,(i,token) in enumerate(words.items(),271):
    original=txt.splitlines()[i-1]
    assert re.search(token,original,re.I) and matches(newwords[i]) in matches(section),(i,token)
    checks.append([idx,i,hashlib.sha256(original.encode()).hexdigest(),newwords[i],next(l for l in section.splitlines() if matches(newwords[i]) in matches(l))])
write('opt06_a_layout_source.tsv',['r18_line','authorized_excerpt_line','source_line_sha256','condition','published_check'],checks)
print(len(cases),'reader questions,',len(control),'mixed routes,',len(checks),'layout source coordinates')
