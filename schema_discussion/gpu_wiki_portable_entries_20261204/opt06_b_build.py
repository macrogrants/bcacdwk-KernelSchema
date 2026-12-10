"""Build the portable reader indexes using the files and reviewed entries already present."""
import csv
from pathlib import Path
import os
import re

D = Path(__file__).resolve().parent
P = Path.home() / 'gpu_wiki_portable_work_20261204/gpu_wiki'
def read_tsv(path):
    with path.open() as f:
        return list(csv.DictReader(f, delimiter='\t'))

def edits(name):
    rows = [v.split('|') for v in (D / name).read_text().splitlines()]
    assert all(len(row) == 3 for row in rows)
    return {key:(question, scope) for key, question, scope in rows}

pages = {p.name[:6]: p for p in P.rglob('E?????-*.md')}
profiles = P/'profile/nsight-compute'
programming = P/'programming'
examples = P/'examples'
b_pages = {r['id']: P/r['path'] for r in read_tsv(D/'opt02_b_entries.tsv')}
assert len(b_pages) == 94 and all(path == pages[key] for key, path in b_pages.items())
decisions = {'E'+k:v for k,v in edits('opt06_b_entries.txt').items()}
tables = edits('opt06_b_tables.txt')
assert set(decisions)==set(b_pages)
actual_tables = {p.stem:p for p in programming.rglob('E*.tsv')}
assert set(actual_tables)==set(tables)
def link(origin, label, target, fragment=''):
    return '['+label+']('+os.path.relpath(target,origin)+('#'+fragment if fragment else '')+')'

def entry(origin, code, title, anchor=''):
    return link(origin,code+' '+title,pages[code],anchor)

def write_index(folder, title, parent_label, body):
    text = '# '+title+'\n\n'
    if folder != P:
        text+=link(folder,parent_label,folder.parent/'README.md')+' › '+link(folder,folder.name,folder/'README.md')+'\n\n'
    (folder/'README.md').write_text(text+body.strip()+'\n')

def heading(anchor, label):
    return '<a id="'+anchor+'"></a>\n\n## '+label

def table(headers, rows):
    return '\n'.join('| '+' | '.join(row)+' |' for row in [headers, ['---']*len(headers), *rows])

def child_grid(folder, rows):
    return table(['目录','适用的问题与条件'], [(link(folder,label,folder/path/'README.md'),desc) for path,label,desc in rows])

def numbered(*keys):
    return ['E'+str(k) for k in keys]

groups = {
 'cuda-cpp': ('CUDA C++','按需要检查的输入或输出选题。带 TSV 的条目可继续按操作名、输入分支或形状筛行。', [
    ('numeric','量化 GEMM、attention、MoE 与状态',list(range(50001,50011))),
    ('execution','启动、访存、同步与通信',[50011,50012,50013,50014,50015,50016,50029]),
    ('libraries','编译分派、设备库与张量准入',[50017,50018,50019,50020,50025,50030,50031,50032]),
    ('results','转换、正确性和性能窗口',[50021,50022,50023,50024]),
    ('timings','同一输入的计时数据',[50026,50027,50028])]),
 'cute-cpp': ('CuTe C++','从具体 operand、shape/stride、目标架构或编译诊断选题。条件表按判断式找所选类型，字段表按名字和值找实现。',[
    ('layout','地址、scale 与操作数布局',[60001,60002,60003,60007,60010,60019,60020]),
    ('atoms','MMA、GMMA、TMEM 与稀疏元数据',[60004,60005,60006,60009,60014]),
    ('collectives','流水、collective 与 epilogue',[60008,60011,60012,60013,60017,60021]),
    ('kernels','卷积、GEMM 测试与 FMHA',[60015,60016,60018])]),
 'cute-dsl': ('CuTe DSL','从 Python 接口的数值、布局、JIT 参数或异步完成条件选题。各条目明确编译目标和实际操作数。',[
    ('reference','独立参考、view、数值与 JIT',[70001,70002,70006,70007,70011]),
    ('pipeline','copy、warp、MMA 与环形流水',[70003,70004,70005,70013]),
    ('operators','attention、状态、归约与 SM120',[70008,70009,70010,70012])]),
 'ptx': ('PTX 指令与目标','查完整 PTX 指令时保留 ISA 版本、target、地址空间与操作数类型。包装器表以实现中的 wrapper 名和参数名检索。',[
    ('matrix','矩阵指令、目标与 TMEM',[80001,80002,80005,80007]),
    ('memory','异步访存、同步、数值与内联约束',[80003,80004,80006,80008])]),
 'sass': ('SASS 反汇编与性能判读','静态反汇编按同一 cubin、函数和相对偏移定位。报告中的地址按同一 action 查，模型数据另有字段与单位。',[
    ('disassembly','指令位置、计数与依赖',[90001,90002,90003,90004])])}

case_jumps = {
 'E40010':('BLF-BATCHED-C00','blf-batched-c00'), 'E40011':('CUF-DSL-BS-SM103-C04','cuf-dsl-bs-sm103-c04'),
 'E40012':('einsum','dgf-bf16-einsum-bhd-hdr-bhr-c03'), 'E40013':('FAF-BWD-HD192-2C-C04','faf-bwd-hd192-2c-c04'),
 'E40014':('FIF-MLA-FP16-C02','fif-mla-fp16-c02'), 'E40015':('MLF-MLDEC-H128-NOSPLIT-C01','mlf-mldec-h128-nosplit-c01'),
 'E40016':('reduce-R03','trf-tk-reduce-r03')}
def groups_index(folder, intro, sections):
    blocks = [intro]
    if len(sections)>1:
        blocks.append(' · '.join('['+name+'](#'+anchor+')' for anchor,name,ids in sections))
    seen=[]
    for anchor,name,ids in sections:
        rows=[]
        for code in numbered(*ids):
            question,scope=decisions[code]
            assert b_pages[code].parent == folder
            if code in case_jumps:
                label,frag=case_jumps[code]
                assert label in scope and '<a id="'+frag+'">' in b_pages[code].read_text()
                scope=scope.replace(label,link(folder,label,b_pages[code],frag),1)
            rows.append([entry(folder,code,question),scope])
            seen.append(code)
            for path in sorted(folder.glob(code+'-*.tsv')):
                short,desc=tables[path.stem]
                count=len(read_tsv(path))
                rows.append([link(folder,code+' 表 · '+short,path),f'{count:,} 行。'+desc])
        blocks+= [heading(anchor,name),table(['条目或本地表','可用输入与查询条件'],rows)]
    assert set(seen)=={p.name[:6] for p in folder.glob('E*.md')} and len(seen)==len(set(seen))
    return '\n\n'.join(blocks)

for dirname,(label,intro,sections) in groups.items():
    folder=programming/dirname
    write_index(folder,label,'编程目录',groups_index(folder,intro,sections))

folder=programming
rows=[
 ('cuda-cpp','CUDA C++ · E50001–E50032','先确认张量 ABI、数值舍入、stream 或库入口。'+entry(folder,'E50002','FMHA 的 out 与 LSE','contract')+'。'),
 ('cute-cpp','CuTe C++ · E60001–E60021','从 shape/stride、copy atom、架构或 collective 查布局与分派。'+entry(folder,'E60001','VS16 的 SFA/SFB 坐标','scale-layout')+'。'),
 ('cute-dsl','CuTe DSL · E70001–E70013','从 Python/JIT 的输入、目标和流水查到输出。'+entry(folder,'E70001','独立的 blockscaled 参考')+'。'),
 ('ptx','PTX · E80001–E80008','按 ISA、完整指令和目标选操作数与准入。'+entry(folder,'E80001','K96 的 block16/block32')+'。'),
 ('sass','SASS · E90001–E90004','按 cubin 函数、相对 PC 或报告绝对 PC 定位。'+entry(folder,'E90001','例 89 的两个首偏移','same-cubin')+'。')]
write_index(folder,'按编程问题选五种栈','GPU Wiki',child_grid(folder,rows)+'\n\n同一项工作可以跨栈追踪。要验 BF16 写回，先选 CUDA C++ 或 CuTe DSL 的数值入口。要问哪些字节或指令进了实际测窗，再选'+link(folder,'Nsight Compute 的平台与采集版本',profiles/'README.md')+'。'+link(folder,'可在本地运行的样例',examples/'README.md')+'。')

platforms={
 'nvidia-sm103': [('2025.4.0.0','B300 SXM6 AC · 2025.4.0.0 · E40001、E40003–E40007','同一 action 的 DRAM 字节、duration、回放、分类阈值、occupancy 与逐 PC 数据。'),
                  ('2025.4.1.0','L20D · 2025.4.1.0 · E40002','同一算子和 case 的五个 capture，先聚合本窗各 launch 的 ns，再取中位 µs。'),
                  ('2026.1.1.0','B300 SXM6 AC · 2026.1.1.0 · E40009–E40016','七套 500 个参考 case，按套件、输入、ordinal 和 launch 几何查询 active cycles。')],
 'nvidia-sm90': [('2025.1.1.0','H100 PCIe · 2025.1.1.0 · E40008','attention 的单 launch 耗时和缺项。报告由 2025.4.1.0 导入，采集版为 2025.1.1.0。')]}
write_index(P/'profile','按性能工具选择报告','GPU Wiki',child_grid(P/'profile',[('nsight-compute','Nsight Compute（NCU）· E40001–E40016','选择 SM103 的 B300/L20D 或 SM90 的 H100 PCIe，再按报告的采集版本查 range/action、capture 或参考 case。')]))
write_index(profiles,'Nsight Compute 报告按哪台设备采集','性能工具',child_grid(profiles,[
 ('nvidia-sm103','NVIDIA SM103 · B300 / L20D','B300 的 2025.4.0.0 单 action 与 2026.1.1.0 周期参考。L20D 的 2025.4.1.0 五窗聚合。'),
 ('nvidia-sm90','NVIDIA SM90 · H100 PCIe','2025.1.1.0 的一次 attention 采集，保留单窗 duration 与缺失的计数。')])+'\n\n报告首页的设备名、CC 和采集版决定入口。读取本地样例中的 CSV、JSON 或自己的 .ncu-rep，可查'+link(profiles,'性能报告样例',examples/'profiling/README.md')+'。')
for gpu,rows in platforms.items():
    folder=profiles/gpu
    label='SM103 的 B300 与 L20D' if gpu=='nvidia-sm103' else 'SM90 的 H100 PCIe'
    write_index(folder,label+' 按采集版本选报告','Nsight Compute 平台',child_grid(folder,rows))
leafs=[
 ('nvidia-sm103/2025.4.0.0','B300 SXM6 AC · Nsight Compute 2025.4.0.0','先确定一次 range/action。DRAM 读写、耗时、寄存器和 PC 样本各取该 action 中对应的 metric。',[('actions','字节、重放与计数',[40001,40003,40004,40005,40006,40007])]),
 ('nvidia-sm103/2025.4.1.0','L20D · Nsight Compute 2025.4.1.0','报告设备名为 NVIDIA L20D，CC 10.3。此组记录可查测窗结构。复算自己的时长可使用本地 CSV 输入。',[('captures','每个 case 的五个 capture',[40002])]),
 ('nvidia-sm103/2026.1.1.0','B300 SXM6 AC · Nsight Compute 2026.1.1.0','按套件、case 和实际输入选目标 launch。`sm__cycles_active.max` 是各 SM 活跃周期的最大值。同一 case 做三次，表中列中位与范围。',[('method','采集口径与时钟',[40009]),('suites','七套工作负载的 500 个具体 case',list(range(40010,40017)))]),
 ('nvidia-sm90/2025.1.1.0','H100 PCIe · Nsight Compute 2025.1.1.0','采集卡为 H100 PCIe，后续导入使用 2025.4.1.0。查同一 launch 已有的计数、时长和缺项。',[('action','attention 单次启动',[40008])])]
for loc,title,intro,sections in leafs:
    folder=profiles/loc
    body=groups_index(folder,intro,sections)
    if loc.endswith('2026.1.1.0'):
        body+='\n\nE40009–E40016 的参考数据由 The CycleScope authors 以 MIT 许可发布。'+link(folder,'CycleScope-LICENSE.txt',folder/'CycleScope-LICENSE.txt')+'。'
    write_index(folder,title,'该平台的采集版本',body)
example_files = {
 'memory':[
 ('E20002','pointer_chase.cu','4 B 索引环的依赖加载','给 entries、steps，以兼容 CUDA Toolkit 和 C++17 编译。CPU 可校验终点，计时需要 GPU。'),
 ('E21101 / E21103','warp_addresses.py','每 warp 的 sector、half-line 与 shared bank','Python 3.9+ 标准库，枚举 32 个 lane 和整 CTA 的 16 B 槽。')],
 'instructions':[('E20050','warp_issue.cu','一个或八个 warp 的 SHFL 依赖和发射','CUDA Toolkit、C++17 可用于静态反汇编，采集六种工况需要匹配的 GPU。')],
 'operators':[
 ('E50001 / E70001','mxfp4_writeback.py','MXFP4 尾行、alpha 与旧 C','Python 3.9+ 标准库，M129/N128/K256、独立 A/B，核 BF16 写回的 28、14、15。'),
 ('E50002','fmha_contract.py','三种 FMHA 入口写什么','Python 3.9+ 标准库，输入 V=(2,6)、sink 与逐头 scale，核 out、旧 LSE 和返回值。'),
 ('E50004','moe_rounding.py','MoE 三处 BF16 舍入','Python 3.9+ 标准库，单 token、可变路由分数，核 FC1、加权激活、FC2 与两路合并。')],
 'layout':[('E60001','scale_layout.py','SFA/SFB 物理偏移','Python 3.9+ 标准库，SM103 例 89 的 K-major、M128/N256/K64/L1，核 512/1,024 B。')],
 'profiling':[
 ('E40001 / E40002 / E40005 / E40007 / E90002','ncu_action.py','同一 action 的带宽、五窗与 PC','默认 Python 3.9+ 标准库。CSV 是 capture/launch/ns。读取自己的二进制报告再加 NCU Report Interface。'),
 ('E40002','windows.csv','五窗算术的人工输入','每行一次 launch，容许同一 capture 有多个 launch。本例合计后中位 3.5 µs。'),
 ('E40004','ncu_classifier.py','从单次启动的指标得诊断标签','Python 3.9+ 标准库，给完整 metric 键及单位，默认可直接运行。'),
 ('E40004','store_metrics.json','存储字节阈值的人工输入','同一个 action 的 SM=20%、memory=40%、store=15 B/sector，预期 D-medium。')],
 'disassembly':[
 ('E80001 / E80002 / E90001','blockscaled.ptx','完整的单 CTA 教学输入','PTX 9.1、sm_103a，CUDA 13.1.115 可离线重组。该模块只用于汇编。'),
 ('E90001','probe_excerpt.sass','教学对象的真实两行反汇编','含 probe_block16 函数名及首条 UTCOMMA.BLOCK16，相对偏移 0xb0。'),
 ('E80001 / E90001','sass_offsets.py','按完整符号和 CTA group 配对','Python 3.9+ 标准库，传同一构建的 PTX 和 SASS 文本，输出静态次数和相对偏移。')]}

for sub, entries in example_files.items():
    folder=examples/sub
    orig=(folder/'README.md').read_text()
    title,_,rest=orig.partition('\n')
    run_anchor='<a id="run"></a>'
    if run_anchor in rest:
        rest=rest.partition(run_anchor)[2].lstrip()
    assert {row[1] for row in entries}=={p.name for p in folder.iterdir() if p.is_file() and p.name!='README.md'}
    rows = [(link(folder,name,folder/name),codes+' · '+subject+'。'+scope) for codes,name,subject,scope in entries]
    lead=table(['源文件或输入','关联条目、用途与先决条件'],rows)
    write_index(folder,title[2:],'样例目录',lead+'\n\n'+run_anchor+'\n\n'+rest.strip())

folder=examples
write_index(folder,'本地样例与输入','GPU Wiki',child_grid(folder,[
 ('memory','访存 · E20002 / E21101 / E21103','Python 枚举 H100 的 sector、half-line 与 bank。CUDA C++ 的 4 B 索引链可在 CPU 自检，设备计时需 GPU。'),
 ('instructions','发射与依赖 · E20050','CUDA C++ 的 full-warp SHFL，一条链与四条独立链可离线检查 SASS，周期需 GPU。'),
 ('operators','算子输出 · E50001 / E50002 / E50004 / E70001','Python 标准库，给定人工 A/B、sink、旧 C 或路由，检查 GEMM、FMHA 与 MoE 的输出。'),
 ('layout','CuTe 布局 · E60001','Python 标准库，给 SM103 例 89 的 M/N/K、VS16，枚举全部 scale 地址。'),
 ('profiling','性能报告 · E40001 / E40002 / E40004 / E40005 / E40007 / E90002','Python 标准库可用本地 CSV/JSON 核五窗、带宽和阈值。读取自己的 .ncu-rep 需要 NCU Report Interface。'),
 ('disassembly','PTX 与 SASS · E80001 / E80002 / E90001','Python 标准库可读随附 PTX/SASS。重建 cubin 另需支持 sm_103a 的 ptxas 和 cuobjdump。')])+'\n\n进入相应目录后按命令运行。Python 例使用 3.9 或更新版本，CUDA 编译目标按设备选择。')

root = [
 '从设备、指令、性能报告或编程接口选择入口。每个条目只有一个 E 号，文件名由编号和英文主题组成。E1 开头是硬件，E2–E3 是微测，E4 是性能报告，E5–E9 依次是 CUDA C++、CuTe C++、CuTe DSL、PTX、SASS。',
 heading('by-card','按卡查资源'),
 '同一台 B300 SXM6 AC 上，shared 默认 49,152 B/block、opt-in 232,448 B/block、总额 233,472 B/SM。MI355X 的 gfx950 卡档另列每 CU 的 160 KB LDS 与 64 个 bank。'+entry(P,'E10001','B300 的 CTA 与 SM 资源','execution-limits')+' · '+entry(P,'E10020','MI355X 的 LDS 容量与 bank 数','on-chip-memory')+' · '+link(P,'全部卡档',P/'hardware/README.md'),
 heading('by-instruction','按指令或访存查测法'),
 'B300 的 CREDUX.MAX.F32 单 warp 依赖链为 31 cyc，独立归约在 256 threads、1 CTA/SM 下为 1.70–1.71 warp-inst/clk/SM。要算 H100 的地址分布，可从 lane 的 sector 和 half-line 例进入。'+entry(P,'E20001','CREDUX 的两个分母','credux-max-f32')+' · '+entry(P,'E21101','H100 的访存地址与 bank')+' · '+link(P,'按卡与测量对象查微测',P/'microbench/README.md'),
 heading('by-tool','按工具、平台和采集版查报告'),
 '用 B300 的 NCU 2025.4.0.0 查 4096³ BF16 persistent-2CTA 热启动的物理 DRAM 带宽，或用 L20D 的 2025.4.1.0 查五个 capture 的时长中位数。'+entry(P,'E40001','同一 action 的读写字节与 ns','gemm-hot')+' · '+entry(P,'E40002','L20D 的五窗合并','launch')+' · '+link(P,'性能工具与平台',P/'profile/README.md'),
 heading('by-problem','按编程问题选择技术栈'),
 'SM103 的 CUTLASS 例 89 在 M128/N256/K64、VS16 下，SFA/SFB 分别占 512/1,024 B。要验证一个 cubin 具体发了哪条指令，可从 SASS 的函数相对偏移查起。'+entry(P,'E60001','从坐标求 scale 布局','scale-layout')+' · '+entry(P,'E90001','按同一 cubin 配对函数与偏移','same-cubin')+' · '+link(P,'五种编程栈',programming/'README.md'),
 '各层 '+link(P,'README.md',P/'README.md')+' 按问题列出下一层，最下层把正文与同号的 TSV 放在一起。已知编号可直接搜文件名，例如 `E60001-`。需要复算时到'+link(P,'本地样例与输入',examples/'README.md')+'，各目录附有运行命令、所需环境与预期输出。']
write_index(P,'GPU Wiki','', '\n\n'.join(root))

# Drop catalogue-only ancestry qualifiers from already-named C++ implementations.
for code in ('E60008','E60010','E60018'):
    path = actual_tables[code+'-type-selections']
    old=path.read_text()
    path.write_text(old.replace('（KernelWiki）',''))
# The local MIT notice is the legal notice that accompanies these reference cases.
# The Markdown path is the optional upstream comparison link from R05.
p=pages['E40009']
s=p.read_text()
p.write_text(re.sub(r' · \[公开参考表原件\]\(https://github\.com/CycleScope-project/[^)]+\)','',s))
