from r15_b_common import *
from r08_b_reports import ROOT
from decimal import Decimal as Dec
def nice(s):return f'{int(Dec(s)):,}' if s else '本组未采'
def table(headers,entries):
 return '\n'.join(['| '+' | '.join(headers)+' |','|'+'|'.join(['---']*len(headers))+'|']+['| '+' | '.join(str(v) for v in values)+' |' for values in entries])
def old_paras(src,anchor):
 s=(D/src).read_text();s=s.partition('<a id="'+anchor+'"></a>')[2].partition('<a id="')[0];s=re.sub(r'\[([^\]]+)\]\((r\d+[^\)]+)\)',r'\1',s)
 return '\n'.join(l for l in s.splitlines() if not l.startswith(('#','[')) and 'R10/R11' not in l and not re.match(r'^(518 个|34 个逐|65 个|全 851 个)',l)).strip()
def main():
 rr=allrows('r08_b_launches.tsv'); asserts=allrows('r11_b_rules.tsv');reps={r['report']:r for r in allrows('r11_b_reports.tsv')};pc=defaultdict(list)
 for r in allrows('r11_b_pc.tsv'):pc[r['report']].append(r)
 src='https://github.com/Antoniomv7/gb300-microbench/tree/b6d72b970142dbed778212e25b1e73cb0abf3a38/data'
 with (ROOT/'analysis/gemm_profile.csv').open() as f: g={(r['shape_id'],r['variant']):r for r in csv.DictReader(f)}
 pos=[];parts=[]
 for group in ['BF16 GEMM','memory_paths','umma_throughput','TMA calibration']:
  sel=[r for r in rr if r['family']==group]; parent=BF+'#one-launch' if group.startswith(('BF','TMA')) else CP+('#umma' if group.startswith('umma') else '#traffic-window')
  name={'BF16 GEMM':'b300-bf16-launch-comparison','memory_paths':'b300-copy-campaigns','umma_throughput':'b300-umma-campaigns','TMA calibration':'b300-tma-byte-calibration'}[group]
  p=BF.rpartition('/')[0]+'/'+name+'.md'
  tit={'BF16 GEMM':'三种 BF16 实现各在哪些形状值得复测','memory_paths':'18 次拷贝测量如何按方法和轮次比较','umma_throughput':'单 SM 和双 SM 的六次 UMMA launch 究竟测到什么','TMA calibration':'TMA 读量校准怎样辨认计数器所在路径'}[group]
  prose={'BF16 GEMM':'固定同一组输入逐个运行两种 persistent kernel 和 cuBLASLt 的第一个支持算法。每个输入先看输出 PASS，再在同一个报告取物理 DRAM 读写和 GPU 时长。热缓存、5 次普通预热、application replay、NVTX 指定范围。graph 均值取另一次计时。更换形状会改变算法、缓存复用和分块，选最短 kernel 后还要在应用的调用序列重测。',
   'memory_paths':'固定 B300 SXM6 AC，每轮交错采 LDGSTS 与 TMA，不能把三个 campaign 当作一次更长的 launch。对同一 stage 与 in-flight KiB 的配对比较，按 (DRAM read + write)/duration 得十进制 GB/s；保留源地址、double-buffer 协议，再以作者的独立 event 窗判断程序有用字节吞吐。',
   'umma_throughput':'这六个刻意缩窄网格的探针每次只覆盖一或两个 SM。elapsed SM 时钟与整核运行时长来自同一 action，可解释这次采集的窗口。想答每条 UMMA 的周期，请接相应微测的热循环、每组条数和活跃 SM 分母。',
   'TMA calibration':'只流读一条已知有效载荷的 TMA 路径，把请求的 global TMA read 与程序的有效字节直接对齐，再与 DRAM 读写分别核。该对照校验了这一路径的单位和方向；将它套到 GEMM 时仍须区分片上流量、DRAM 流量和缓存命中率的分母。'}[group]
  body=[]
  for i,r in enumerate(sel):
   key=slug(r['report'].replace('.ncu-rep',''));target=p+'#'+key;pos.append((r['report'],r['sha256'],target));z=reps[r['report']]
   result= '；'.join(x for x in [r['shape_or_config'],r['method']] if x)
   body.extend([region(p,key),'### '+(r['shape_or_config']+' · '+r['method'] if group=='BF16 GEMM' else r['report'].split('/')[0]+' · '+r['method']+' '+r['shape_or_config'].replace('"','')),''])
   if group in ('memory_paths','TMA calibration','BF16 GEMM'):
    t,rd,wr=map(Dec,[r['gpu_ns'],r['dram_read_byte'],r['dram_write_byte']]); assert abs(Dec(r['derived_dram_GBps'])-(rd+wr)/t)<Dec('.000001')
    body.append(f'一次 launch 用 **{t/1000:,.3f} µs**。DRAM 读 {int(rd):,} B、写 {int(wr):,} B，合计除以 {int(t):,} ns 得 **{(rd+wr)/t:,.3f} GB/s**。'+(f'单独的 global TMA load 计数为 {nice(r["tma_byte"])} B。' if r['tma_byte'] else '此报告仅请求该组 DRAM 字节与时间。'))
    if group=='BF16 GEMM':
     ref=g[r['shape_or_config'],r['method']]
     best=min((float(q['graph_mean_kernel_time_us']),k[1]) for k,q in g.items() if k[0]==r['shape_or_config'])
     body.append(f'保持作者输入不变时，另窗 graph 均值 **{float(ref["graph_mean_kernel_time_us"]):,.3f} µs**；该形状三项中的最小值是 {best[0]:,.3f} µs（{code(best[1])}）。worker 在首次、profile 后均通过同一参考。' )
    if group=='TMA calibration':
     useful=Dec(r['calibration_useful_B']);body.append(f'应用计算的有效读量 {int(useful):,} B；同窗 TMA read / 有效字节 = {Dec(r["tma_byte"])/useful:.6f}，而 DRAM read / 有效字节 = {rd/useful:.6f}。对新 tile 重做分子定义，避免把 L2→L1TEX 重复载入当作 DRAM 必须访问的字节。')
   else:
    body.append(f'原 action 用 **{Dec(r["gpu_ns"])/1000:,.3f} µs**，{code("sm__cycles_elapsed.avg.per_second")} 为 **{nice(r["sm_hz"])} cycle/s**。网格 {code(r["grid"])}、block {code(r["block"])}。A-high 的低 waves 提示与刻意限制 SM 数的目的相符。')
   body.append(f'在 {code(r["report"])}（SHA-256 {code(r["sha256"])}）定位 action {r["launch_id"]}、context {r["context"]}、stream {r["stream"]}，函数 {code(r["kernel"])}，grid {code(r["grid"])}、block {code(r["block"])}。采集 {r["collector"].split(" (")[0]}，复导 {r["importer"]}；原表 {r["checked_columns"]} 列。')
   if pc[r['report']]:
    pp=[]
    for x in pc[r['report']]:
     t=x['PTX_mnemonic'] if x['PTX_mnemonic'] else '报告仅有静态机器指令'
     note=(code(x['source_at_debug'])+' 第 '+x['original_line']+' 行') if x['source_at_debug'] else '原报告未提供可归属源码行'
     pp.append(f'{code(x["sass_opcode"])} 有 {x["selected_PC_count"]} 个所选静态位置，首地址 {code(x["first_PC"])}；{code(t)}，{note}')
    body.append('同报告定位：'+'。'.join(pp)+'。这些 PC 的命中次数和各自字节数需要动态采样证据。')
   body.append('')
  page(p,tit,prose+' [作者发布包]('+src+')', '\n\n'.join(body),parent)
  sub(parent,link(parent,p,tit)+'。')
 dump('r15_b_public_reports.tsv','member sha256 primary',pos)
 # Put resource/accounting and method explanations near the next user action.
 sub(BF+'#metrics',old_paras('r11_b_选指标.md','sol') or '核同一报告的 sustained-active 或 sustained-elapsed 分母。')
 sub(H100+'#same-launch',old_paras('r11_b_已有工具.md','old-h100').split('原件 SHA')[0]+' 原件 SHA-256 为 `6f28aa71689562a696090665fa568a660088ee8c894ed5bcaf5f6fab7051a50a`，固定 CuTeX `1690d578bd07f7cb01de46616510646b9bef63c1`。')
 sub(H100+'#other-cards',old_paras('r11_b_已有工具.md','other-h100').split('详情与边界')[0])
 sub(H100+'#other-tools',old_paras('r11_b_已有工具.md','window').partition('[518')[0])
 p=BF.rpartition('/')[0]+'/b300-classifier-rules.md'; main=BF+'#classifier'
 o=[]
 for i,r in enumerate(asserts):
  a='rule-'+slug(r['rule'])+'-'+str(i+1);ident=f'{r["rule"]} · {r["implementation_confidence"]}'
  o += [region(p,a)+'\n\n### '+ident, r['interpretation_and_alternative']+'。'+r['minimum_action']+'。', '触发条件为 '+code(r['predicate'])+'。'+(r['calculation']+'。' if r['calculation'] else '')+'输入：'+esc(r['original_inputs_and_missing_defaults'])+'。','测试 '+code(r['synthetic_positive'])+' 触发，控制 '+code(r['synthetic_control'])+' 不触发。Moral 的 34 份原报告中各输入的覆盖为 '+esc(r['public_report_input_presence'])+'。固定 AKA 根 `e09aea9a` 的分类器第 '+r['code_lines']+' 行。']
 page(p,'从分类器的 18 条分支识别误报与缺计数','标签描述解析后的输入。先列实际采到的键和单位，再读触发阈值。原源预设的默认值也能参与判断；下列成对的正例与控制是 CPU 合成输入。','\n\n'.join(o),main);sub(main,link(main,p,'按 A–N 与 fallback 检查正反输入、缺值与下一项采集')+'。')
 # Private case/capture grouping is releasable; values, original inputs, host identity stay in original.
 s=defaultdict(list)
 for i,r in rows('r11_b_private.tsv'):s[r['operator']].append(r)
 p=PR.rpartition('/')[0]+'/l20d-capture-accounting.md';parent=PR+'#other-operators';out=[]
 for name,rg in sorted(s.items()):
  counts=defaultdict(list)
  for r in rg:counts[(r['single_kernel_captures'],r['multiple_kernel_captures'],r['kernel_rows'],r['data_lines_per_capture_in_order'])].append(r['case'])
  out += [region(p,slug(name))+'\n\n### '+code(name), '同批原目录 '+code(rg[0]['csv'].rsplit('/',1)[0])+'，十个 shape 各五个 capture，以同一窗内所有 launch 的 ns 求和后除以 1000，与该 shape 的 `samples_us` 逐次对。'+link(p,oper(name),'输入和调用合同')+'。',table(['case 序号','每 case 的单／多 launch 窗','每 case 的 launch 数','每窗的 CSV 物理行（顺序同 capture）'],[(code(', '.join(c)),a+' / '+b,k,code(l)) for (a,b,k,l),c in counts.items()])]
 page(p,'十个 shape 的五次采集怎样对上一个验收结果','仅供已有内部算子包访问权的读者。20 项有结果的算子共 200 份 CSV、1,000 窗、1,900 次 launch。按算子、case 和原行比对窗口行数；原始输入、时长和部署信息在原包。其余冻结问题根据各自的验收而定。','\n\n'.join(out),parent);sub(parent,link(parent,p,'逐算子核对 case 的 CSV 窗与 launch 数')+'。')
if __name__=='__main__':main()
