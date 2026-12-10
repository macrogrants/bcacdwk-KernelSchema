"""Bind independent R06 reader questions to exact inputs, current fragments and the original R03 tickets."""
from pathlib import Path
import csv, subprocess, hashlib, collections as C, json, re
D=Path(__file__).resolve().parent;W=D.parent.parent/'gpu_wiki';H=Path.home();CACH=H/'gpu_wiki_gap_collect_20261204/gap06_a'
def rows(name):
 with (D/(name+'.tsv')).open() as f: return list(csv.DictReader(f,delimiter='\t'))
def put(name,headers,data):
 with (D/('gap06_a_'+name+'.tsv')).open('w') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(headers);w.writerows(data)
def sha(x):return hashlib.sha256(x).hexdigest()
mounts={r['mount']:r for r in rows('gap01_a_mounts')}
wiki={f.name.split('-')[0]:str(f.relative_to(W)) for f in W.rglob('E*.md')}
def out(s):
 k,a=s.split('#',1);p=wiki[k];assert '<a id="'+a+'">' in (W/p).read_text();return p+'#'+a
S={r['source_id']:r['path'] for r in rows('gap04_a_sources')}
L='reference-projects/LeetCUDA';F=L+'/ffpa-attn';Q='reference-projects/quack';C0='reference-projects/cutlass';C1='reference-projects/cutex/third_party/cutlass';A='reference-projects/FlashMLA';T='gpu-wiki/3rdparty/modern-gpu-programming-for-mlsys'
facts=[
('HOP','H100 50 MB 能否按 SM 再乘？显存 DDR 如何复算？','已签两个 FP64 域；RF 总量和 DDR 频率不完整，论文标题 MB/SM 仍有歧义','PCIe/SXM5 57/66 TPC，29184/33792 KB RF，1593/2619 MHz，2039/3352 GB/s；50 MB/卡','E10005#physical-resource-totals E10006#physical-resource-totals','NVIDIA 白皮书，p39/40；只转述字段/核算','H100 A100P'),
('VOL','V100 转换造成的最大逐格误差怎样改变？','E10025 已有 83/112.7 与 4 TFLOP/s；未给残差和幅度','N4096 ±16 的 8.32→0.24；N8192 ±1 时补一侧约−30%，补两侧约小10倍，CUDA9.1.128 脚注','E10025#half-input-refinement','Markidis 等, arXiv:1803.04014v1，式1–3、图5/8/9、脚注1；自写公式','V100'),
('SGM','A6000 行和相邻 A100 图真的来自同一张卡？N256有几次 kernel？','R04A 把无逐卡列的表1九行称同卡；p3 明写 A6000，p21 类型标注冲突','限定 A6000 明示实验、A100 文字与未逐行标的表1；N256 两段12.416+6.912=19.328 µs。6个尺寸有实值','E10028#sgemm E10028#cublas-shape-trace','Boehm 2022 p1/3/18/21/22；事实转述，图与 trace 未复制','A6000'),
('W4P','每卡 split 因子及 A100 单次下的 4 倍 grid 是多少？','E21703 原有36对表1–6，缺 §3.4 原表7/8 与因子图','A100 80GB=4、H100=8。M16 N=K4096 表7/8 带全13种观察；52.93/27.9=1.90，1.72/0.75=2.29；未辨 A100 板型、小版本','E21703#split-factor-and-profile','Hoque 等 arXiv:2402.00025v2 图9–12、表7/8，p3 Algorithm 1；自写事实表','W4 A100P'),
('FRAT','旧 FFPA 的 N16K/8K 和 D320…1024 速度图怎样对应？','仅已给部分吞吐/论文表，可换头维和方向后找不到个别倍率','10张图×8 case，152个方向值，第十六千的 decode 3.3/2.8 vs 八千2.3/1.8；L20 1K仅反向；相同的B/H/N/D不能证明原session；核固定演示填值和空字段','E21702#figure-speedups','FFPA 原图标签及绘图程序；作者数值自行重排，不复制原图/原程序','ATT'),
('RMS','RMSNorm 图里用哪个分母、哪一种反向、同一数值合同吗？','既有5090/84格或H100 softmax不能回答未具名机型的两套基准','19种前向、22种差值反向，82柱。一类用 sqrt 内 eps，一类在 sqrt 外；GPU标签缺失。两张合图只复用','E70010#rmsnorm-timing-windows','QuACK 0735c7d4，项目 Apache-2.0，事实转述和自读柱；不复刻图片','QUA'),
('2CTA','2SM VS32 的 CTA tile 与 void-C 的 beta 指针能否实际通过？','1SM 主循环 K449 已有；2SM epilogue 指针路径未示','二组宿主切换；CTA=128,192,768，beta=0通过，1、ptr-to-zero、array-of-null 分别失败；无设备运行','E60016#grouped-void-c','CUTLASS BSD-3-Clause；只给输入输出，未复制框架或用例','GRP STAGE'),
('DLVERS','异常 producer 在其他旧锁传什么？','R05A原3个前端均只测试接受调用的普通 producer','14挂载/12锁，2锁无参、7锁先stream=-1，遇ValueError回退无参，3锁这个实现路径不存在','E70007#dlpack-version-matrix','仅提取构造函数体作自写宿主 mock；CuTe DSL 包文件不分发','DL'),
('EPIVER','2CTA epilogue 的 N 维 stride 与 FP6/版本门禁？','E70003只给 warp分组与 tile_m；无实际N构造参数或旧版入口拒绝','旧新两版 C开关得(32,2)或(16,2)，stride(1,64)；FP6 拒绝，4×1 override 只新锁支持。假 layout 收集器，无MLIR','E70003#epi-width-and-stride','cutex 工程的说明与两份固定 NVIDIA helper 分开；不复制实现','STAGE'),
('KIN','同一批 activity 为什么为5、2.5、9 µs？','已有通常的event/NCU分母，缺原库多次同名launch、外部工具一秒占位','原聚合函数实返5/2.5/9；缺名允许则0、外部工具返回1秒；两个缓存扰动量8e9和256e6 B','E50010#flashmla-kernel-timer','FlashMLA 的实现与注释，事实转述和自造时间线','DENSE B2W'),
('APP','双缓冲 Step7 的四组计数等谁、初始化为何不会执行？','E80004/CuTe已答通用语义，缺该附录初值、角色和127欠账','1/1/1/128；WG1 warp3发TMA、warp0发MMA、WG0 128到达；CTA thread0 嵌 WG1 禁止初始化','E80004#step7-barrier-participants','教材 Step7 伪 CUDA 及 §Deadlocks，自写推导；没有新增 TIRx 编程域','B200'),
('RAST','旧稿 16 TB 与后文 8 GiB 是不是同一 K？','E50006已有 K4096 行 4160/576≈7.22；K8192 的 16 TB 笔误和256 MiB不在此窗','K8192 单tile4MiB×4096=16GiB，读一遍256 MiB；保留已有 K4096 的比例，双向索引','E50024#raster-l2-bytes E50006#detail-27','AKA 历史 ebce3d75 原稿两节，自写算式','RANK'),
('COUNTER','SM120 V2 两个 headline 是同一绝对计数吗？','E50023正文有49.92/49.93，原两个出处与sector计数窗口由R06B复查','加 E50023→E40008 回链，global LSU 为880/990=88.89%；报告身份边界由B单独签','E40008#sm120-tma-sectors','迁移前两篇内部记录；只述所需分母','HREP')]
orig={'HOP':[(L,S['S07'],'p39–40 表3')],'VOL':[(L,S['S02'],'p5脚注1, p6–9 §V–VII, Fig5/8/9')],'SGM':[(L,S['S01'],'p1,3,18,21,22；脚注51/56/58/59')],'W4P':[(L,S['S03'],'p2–3 §2.1–2.3；p5–7 图9–12 表7/8')],'FRAT':[(F,'src/ffpa_attn/cli/_bench.py','88,107–175,620–637,707–810,1444–1504')],'RMS':[(Q,'benchmarks/pytorch_benchmark_rmsnorm.py','13–61,73–106,175–193,347–381'),(Q,'benchmarks/pytorch_benchmark_rmsnorm_backward.py','18–92,166–215,287–297,511–548'),(Q,'quack/rmsnorm.py','314–319,543–550,1485–1501')],'2CTA':[(C0,'test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_2sm_256x192.cu','58–96'),(C0,'include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp','371–428')],'DLVERS':[],'EPIVER':[(C1,'python/CuTeDSL/cutlass/utils/blackwell_helpers.py','82–171'),(C0,'python/CuTeDSL/cutlass/utils/blackwell_helpers.py','172–271,1709–1888'),('reference-projects/cutex','docs/compute_epilogue_tile_shape_analysis.md','95–245')],'KIN':[(A,'tests/kernelkit/bench.py','27–100,103–158,166–205')],'APP':[(T,'appendix/debugging_warp_specialized.md','87–129,149–169')],'RAST':[('.','gpu-wiki/docs/nvidia/common/ref-docs/tile-rasterization-l2-locality.md','40–48,315–350')],'COUNTER':[('.','gpu-wiki/docs/nvidia/blackwell-geforce/ref-docs/cutedsl/sm120-moe-data-prep-optimization.md','V2 NCU table')]}
for m in [F,Q]:
 v=mounts[m];repo=Path(v['read_from']).expanduser()
 root='docs/assets/perf' if m==F else 'benchmarks/visual_outputs'
 for p in subprocess.check_output(['git','-C',str(repo),'ls-tree','-r','--name-only',v['pin'],root]).decode().splitlines():
  if p.endswith('.png') and not p.endswith('_T.png'):
   orig['FRAT' if m==F else 'RMS'].append((m,p,'原图题、图例、全部图中显示的形状与方向'))
for v in rows('gap06_a_cutlass_versions'):
 if v['runtime_blob']:orig['DLVERS'].append((v['mount'],v['runtime'],v['original_constructor']))
facts.extend([
('DEC','B200 不同 MTP 怎样用逻辑字节复算 45 个组合？','H1 R03 初签空；既有 B200 缺本份调度和图计时','18形状、45个实报组合，4227072 B/4.862 µs≈0.87 TB/s；MTP3 跳过FA2。','E21006#paged-decode-backends','FlashInfer 0cb2bc9b 此文件为 NVIDIA BSD-3-Clause。自行重排数据，打印样例而非本轮实跑。','SELF'),
('AMD','MI355X 512计划槽的两种K分组差多少？','此前仅归入 AMD 编程或词命中，实际有其他卡微测注记','30.4 vs 34.9 µs：少4.5 µs、以8 waves为基准少12.9%；slice256、ratio128、无 overlap','E21504#hca-compression-decode','AMD AITER 该文件 MIT；仅转述具名原作者测量与条件，未扩写其他编程语言。','RANK'),
('CUBP','P100以及 GTX Titan 的注释有实数还是只有模板？','原头/调参义项已有，精确两卡、规模和速率未保留','P100 591/583；GTX Titan 255.1/228.7 GB/s；各两种输入，重复政策不计独立实测','E10024#cub-reduce-device-rates','CCCL 87686768 原 CUB 头 SPDX BSD-3，数值与模板用途转述。','CUB P100'),
('STR','例 47 的 1.196、0.996、0.994是否同一基准？','例的整数锁频在同名卡检索中易被认作额定；五个实值先前未签','5种相同矩阵的模式，用各自基准；广播例和H100例63未给同次测量；另一区分220→245的原理。','E50006#streamk-original-timings','CUTLASS 两份锁内例为 BSD-3-Clause；Triton 教材只取该卡与对照，不引入新增编程域。','W4'),
('PROPS','H200 每次 1.7ms 指 kernel 还是设备属性读取？','旁注被检索为 H200 性能数字，现E未答固定 ordinal 0 的缓存','同步调用约1.7 ms/call、函数局部静态初始化、换当前卡仍读0号，缺原报告','E10007#property-query-latency','FlashInfer 0cb2bc9b 的 FMHA v2 文件；原注释和固定实现事实转述，无设备复测。','HREP')])
orig.update({'DEC':[('reference-projects/flashinfer','benchmarks/bench_cute_dsl_decode.py','14–83,110–144,158–205')],'AMD':[('reference-projects/aiter','aiter/ops/flydsl/kernels/fused_compress_attn.py','2136–2163')],'CUBP':[('reference-projects/flashinfer/3rdparty/cccl','cub/cub/device/dispatch/tuning/tuning_reduce.cuh','252–293，375、386、475、496重复栏')],'STR':[(C0,'examples/47_ampere_gemm_universal_streamk/ampere_gemm_universal_streamk.cu','39–94、125–150、295、419–430'),(C0,'examples/47_ampere_gemm_universal_streamk/ampere_gemm_universal_streamk_broadcast.cu','38–66；无样例结果'),(C0,'examples/63_hopper_gemm_with_weight_prefetch/63_hopper_gemm_with_weight_prefetch.cu','66–92'),('reference-projects/triton','python/tutorials/03-matrix-multiplication.py','116–145：A100 220→245')],'PROPS':[('reference-projects/flashinfer','csrc/fmha_v2/fused_multihead_attention_utils.h','708–725')]})
src=[];claims=[];review=C.defaultdict(list);history=rows('gap02_b_old446')
for k,q,old,new,land,rights,orders in facts:
 places=' | '.join(out(x) for x in land.split())
 claims.append([k,q,old,new,places,rights,orders])
 for m,p,loc in orig[k]:
  v=mounts[m];repo=Path(v['read_from']).expanduser();pin=next(z['pin'] for z in history if z['path']==p) if k in ('RAST','COUNTER') else v['pin']
  raw=subprocess.check_output(['git','--no-optional-locks','-C',str(repo),'show',pin+':'+p]);oid=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
  src.append([k,m,pin,p,oid,sha(raw),len(raw),loc,places,rights])
  if pin==v['pin']:review[m,p.split('/')[0] if '/' in p else '.'].append(k)
put('delta',['fact','reader_question','prior_answer_and_gap','new_or_corrected_claim','formal_page_anchor','rights_and_boundary','related_orders'],claims)
put('sources',['fact','mount','pin','native_path','verified_blob','sha256','bytes','coordinates','current_E','scope'],src)
extra={'H100':'HOP','V100':'VOL','A6000':'SGM','W4':'W4P','ATT':'FRAT','QUA':'RMS','GRP':'2CTA','STAGE':'2CTA EPIVER','DL':'DLVERS','DENSE':'KIN','B200':'APP','HREP':'COUNTER','B2W':'KIN'}
extra.update({'W4':'W4P STR','P100':'CUBP','CUB':'CUBP','SELF':'DEC','HREP':'COUNTER PROPS'})
old={}
for name,k,p,v,l in [('gap04_a_orders','work_order','actual_primary_path_anchor','raw_values_and_recomputation','checked_source_ids'),('gap04_b_actions','工单','正式 Wiki 落点','实际录入与复算','固定来源、页/表/返回行'),('gap05_a_orders','order','landing','checked_result','local_receipt_or_prior_evidence'),('gap05_b_orders','order','wiki_destination','checked_against','boundary')]:
 for r in rows(name):
  key=(name[3:5],r[k]);old[key]=(r[p],r[v],r[l])
tickets=[]
for r in rows('gap03_a_actions'):
 t,owner=r['work_order'],r['owner'];p,ans,evid=old[owner[1:3],t];fp,_,a=p.partition('#');f=W/fp
 assert f.exists() and (not a or ('id="'+a+'"') in f.read_text()),(t,p)
 tickets.append([t,owner,p,sha(f.read_bytes()),ans,evid,extra.get(t,''),'原工单脚本在R06树重验；'+('另见本轮独立复读' if t in extra else '本轮未另跑真机')])
put('r45_tickets',['work_order','owner','current_page','current_sha256','previous_acceptance','previous_coordinate_or_limit','R06_reader_fact','R06_verification_scope'],tickets)
assert len(tickets)==58
sh=rows('gap06_a_shards');ns=rows('gap06_a_native_samples');native=C.defaultdict(list)
for z in ns:native[z['mount'],z['top']].append(z)
deliv=[];exclude=set('cmake .github .gitlab .azuredevops .githooks .dev .devcontainer ci cmake docker licenses .cursor .claude groovy .agents .gersemi .vscode .branch_notes makefiles logos .ci config pkg'.split())
r4a={(x['mount'],x['native_top']):x['outcome_and_limit'] for x in rows('gap04_a_shard_review')}
r5a={(x['R3_mount'],x['native_shard']):x['concrete_result'] for x in rows('gap05_a_shard_review')}
for x in sh:
 m=x['mount'];t=x['native_top'];key=(m,t);samp=native[key]
 if key in review:
  cls='本轮具体问题深核';why='；'.join(dict.fromkeys(review[key]))
 elif x['R06_screen'].startswith('同片'):
  cls='同路径同blob分片复用';why=x['content_canonical']
 elif key in r4a or key in r5a:
  cls='前轮问题回验';why=r4a.get(key,r5a.get(key,''))
 elif x['prior_tickets']:
  cls='前轮问题回验';why=' → '.join([x['prior_tickets'],'见R04/R05逐工单再验；签题不覆盖本片所有用途'])
 elif t in exclude or (any(m.endswith('/'+a) for a in ('fmt','spdlog','libbacktrace')) and not x['prior_tickets']):
  cls='非目标原生用途有据';why='构建、检查、依赖、日志格式化或宿主追踪；本片样本显示 '+samp[0]['original_context_short'] if 'original_context_short' in samp[0] else '构建、CI、支持库或宿主工具；实际输入例如 '+samp[0]['source']+'（'+samp[0]['original_body_short'][:70]+'）'
 elif x['samples_with_rejoined_terms']!='0':
  cls='旧义项与现文操作数联查';why='有正向定位的原件仅反映已校的操作数；见取样账。'
 else:
  cls='原生用途已筛，未签额外问题';why='已取 '+str(len(samp))+' 份原件上下文，前工程已筛本片设备/实测及编程义项；本阶段未获得适用的独立新增。'
 if m==A and t=='benchmark':
  cls='原测关键文件未取得';why='两个基准输入能说明表生成，缺 all_perf.csv；不能重放H800交点的绝对毫秒。'
 if m=='.' and t=='gpu-wiki':why+='；另见661原工具/历史坐标账；旧文R06纠错 RAST、COUNTER。'
 deliv.append([m,x['pin'],t,x['physical_positions'],x['R03_state'],cls,why,x['content_canonical'],x['body_samples'],x['current_reader_destinations'],x['previous_card_screen_counts'],x['previous_program_fact_states_unique_blob']])
put('shard_verdicts',['mount','pin','top','native_positions','R03','R06_reader_scope','decision_or_fact','identical_content_shard','native_samples','matched_current_anchors','prior_hardware_screen','prior_program_semantics'],deliv)
before=json.loads((CACH/'before.json').read_text());before['programming/cute-dsl/E70010-rmsnorm-speedup.tsv']='new'
put('files',['wiki_path','before_sha256','after_sha256'],[[p,pre,sha((W/p).read_bytes())] for p,pre in sorted(before.items())])
print('tickets',len(tickets),'facts',len(claims),'physical sources',len(src),'files',len(before),C.Counter(x[5]for x in deliv))
