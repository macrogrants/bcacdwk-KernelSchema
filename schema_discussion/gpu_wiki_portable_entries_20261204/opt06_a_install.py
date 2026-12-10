"""Build the 28 local indexes from the reader questions and actual files. No Git writes."""
import os
import re
from pathlib import Path

D = Path(__file__).resolve().parent
P = Path.home() / 'gpu_wiki_portable_work_20261204' / 'gpu_wiki'
files = {int(q.name[1:6]):q for area in ('hardware', 'microbench') for q in (P/area).rglob('E*.md')}
topics = {}
for line in (D/'opt06_a_questions.txt').read_text().splitlines():
    if not line or line.startswith('#'):
        continue
    number, short, question, cues = line.split('|')
    topics[int(number)] = (short, question, cues.replace('；', '，'))
assert len(topics) == len(files) == 111 and topics.keys() == files.keys()
# Subdirectories carry their own complete set. ID ranges below are computed using the actual leaf entries.
specs = {}
def group(path,title,label,question,terms):
    specs[path] = (title,label,question,terms)
group('hardware','GPU 硬件规格','各厂商卡档','这块卡有多少资源，哪些数值只适用于特定板型？','单卡、系统与软件预设')
group('hardware/nvidia','NVIDIA 硬件规格','NVIDIA','怎样选 B300 的 shared 额度、Hopper 板型或 RTX 工作站峰值？','Blackwell、Hopper、Ampere、RTX')
group('hardware/amd','AMD Instinct 硬件规格','AMD Instinct','比较 MFMA 或 LDS 时，该用哪一卡的 CU、bank 与带宽？','MI300X、MI308X、MI355X')
group('hardware/t-head','平头哥 PPU 硬件规格','平头哥 PPU','PPU001 怎样映射 shared bank，软件预设有哪些边界？','32 banks、每 bank 4 B')
group('microbench','GPU 微基准与算子测量','各厂商测量','如何选取与目标卡一致的指令、访存或算子实验？','设备型号与测量窗口')
group('microbench/nvidia','NVIDIA 微基准与算子测量','NVIDIA','如何按卡查指令周期、带宽及算子在同形状下的计时？','B300、B200、Hopper、L20、GeForce RTX')
group('microbench/amd','AMD Instinct 微基准与算子测量','AMD Instinct','如何从 dispatch、ATT、LDS 访问或 MFMA tile 找到瓶颈？','MI300X、MI308X、MI355X')
group('microbench/t-head','平头哥 PPU 微基准','平头哥 PPU','哪种访存访问同一 bank，AIU 请求从哪里搬到哪里？','PPU001、GMEM 与 SMEM')
b300 = 'microbench/nvidia/b300'
group(b300,'B300 微基准与模型','B300','指令等待、访存吞吐、调度或模型参数应该查哪个实验？','SM103、同一计时窗口')
for path,title,question,cues in [
    ('arithmetic','算术与 warp 指令','等待前一条指令与发射多条独立指令各要多久？','CREDUX、FFMA、MUFU、整数与转换'),
    ('memory','访存与数据搬运','访问哪些地址、搬多少字节，带宽或延迟才可比较？','指针链、TMA、shared、NVLink、PCIe'),
    ('scheduling','调度、驻留与同步','CTA 能否驻留，warp 在哪里争发射，屏障何时释放？','SMSP、寄存器、mbarrier、尾波'),
    ('tensor','张量指令与矩阵运算','TMEM 怎样读写，MMA 何时完成，怎样折算矩阵吞吐？','tcgen05、SS/TS、CTA group、FP4'),
    ('measurement','设备查询与计时方法','该用哪个时钟、计数和分母解释整核或局部测量？','clock64、CUDA event、FlashKDA、SASS 校准'),
    ('models','按条件查询模型参数','给定 SASS 或矩阵形状，模型取什么值，哪些格是回退？','CycleScope、准入间隔、完成周期、guard')
]:
    group(b300+'/'+path,'B300 '+title,title,question,cues)
for path,label,q,c in [
    ('nvidia/b200','B200','怎样比对 FlashInfer 后端、时钟校正 MFU 或双 CTA 驻留？','SM100、0.6.2、TMEM'),
    ('nvidia/h100','H100（板型未注明）','怎样从 warp 地址算 sector，从混合归约估 shared 与 SHFL 的开销？','half-line、bank、spill'),
    ('nvidia/h100-pcie','H100 PCIe','怎样配对精度功耗、ALU 混发和缓存工作集的周期？','GH100 PCIe、80 GB HBM2e'),
    ('nvidia/h200','H200','哪些张量精度可用，长序列 FFPA 快在前向还是反向？','Hopper、D=512、SDPA'),
    ('nvidia/l20','L20','如何配对 attention 的分块或逐形状 GEMM 的精度与 swizzle？','split-Q、SGEMM 的 378 格'),
    ('nvidia/rtx-3080-laptop','RTX 3080 Laptop','同一移动卡上加深 attention 流水何时受益？','H=8/48；GEMM 另有 cuBLAS 对照'),
    ('nvidia/rtx-4090','RTX 4090','哪些 attention 或 HGEMM 结果给齐形状和算法分子？','FP16、cuBLAS'),
    ('nvidia/rtx-5080','RTX 5080','怎样把低精度矩阵负载功耗和缓存延迟分开？','GB203、NVML 与指针链'),
    ('nvidia/rtx-5090','RTX 5090','改变归约宽度会增加几轮 shared 交换？','BF16 Hadamard、8K–32K'),
    ('amd/mi300x','MI300X','怎样匹配 ATT 的一条指令与 dispatch，或还原 MFMA 分片？','gfx942、rocprofv3、CK tile'),
    ('amd/mi308x','MI308X','为何同一 dispatch 的 LDS 冲突百分比和时间占比不同？','位压缩 mask、P50、墙钟'),
    ('amd/mi355x','MI355X','怎样验证 LDS 的行相关 XOR 和 D256 attention 性能？','gfx950、16×128 tile'),
    ('t-head/ppu001','PPU001','bank 冲突与 AIU 搬运分别该选哪一组地址？','4 B bank、2–32 KB')
]:
    group('microbench/'+path,label+' 微基准',label,q,c.replace('；','，'))

data = {
    20101:('逐形状查 MMA 的 pipe 准入间隔','2,730 个 N 点，含一处与 beat 80 登记值冲突','完整 guard、cycles、字段状态'),
    20102:('逐形状查 MMA 的 completion 周期','4,359 个 N 点，337 点是未测的结构回退','完整 guard、cycles、字段状态'),
    21302:('逐形状查 SGEMM 的时间与 swizzle','27 个 M/N/K × 14 个实现，378 格','FP32/TF32、平均 ms、作者 TFLOP/s')
}
examples={
    20002:('memory','pointer_chase.cu','用 clock64 测 4 B 的 .cg 索引环'),
    20050:('instructions','warp_issue.cu','用 SHFL 对照单链、四链和活动 warp 数'),
    21101:('memory','warp_addresses.py','按 lane 枚举 sector、half-line 和 bank'),
}
def ids_str(nums):
    ranges = []
    for n in sorted(nums):
        if ranges and n == ranges[-1][-1] + 1:
            ranges[-1].append(n)
        else:
            ranges.append([n])
    return '、'.join('E'+str(a[0]) + ('–'+str(a[-1]) if len(a)>1 else '') for a in ranges)
def link(label, parent, target):
    return '['+label+']('+os.path.relpath(target,parent)+')'
def table(head, rows):
    return ['| '+' | '.join(head)+' |','| '+' | '.join(['---']*len(head))+' |',*['| '+' | '.join(row)+' |' for row in rows]]
def compact(nums):
    return ids_str(nums) if len(ids_str(nums))<44 else '、'.join('E'+str(n) for n in (min(nums),max(nums)))+' 等'
def nav(parent):
    key=parent.relative_to(P).as_posix()
    title = specs[key][0]
    subs=[q for q in parent.iterdir() if q.is_dir()]
    out=['# '+title,'']
    if subs:
        rows=[]
        for sub in sorted(subs,key=lambda x:list(specs).index(x.relative_to(P).as_posix())):
            subkey=sub.relative_to(P).as_posix()
            nums=[n for n,f in files.items() if f.is_relative_to(sub)]
            _,label,question,cues=specs[subkey]
            rows.append((link(label,parent,sub/'README.md'),compact(nums),question,cues))
        if key==b300:
            out += ['## 按要回答的问题查找','','六组收录 66 篇。已有 E 号时，可从下方的编号表直达正文。','']
        out += table(('入口','收录编号','读者问题','关键词或条件'),rows)
    if key==b300:
        out += ['','## 按 E 号直达正文','']
        nums=sorted(n for n,f in files.items() if f.is_relative_to(parent))
        assert len(nums)==66
        # Each row reads left-to-right in increasing E number.
        labels=[link('E'+str(n)+' '+topics[n][0],parent,files[n]) for n in nums]
        out += table(('条目','条目','条目'),[labels[i:i+3] for i in range(0,len(labels),3)])
    direct=sorted(n for n,q in files.items() if q.parent==parent)
    if direct:
        rows=[]
        for n in direct:
            name,q,cues=topics[n]
            target=files[n]
            rows.append((link('E'+str(n)+' '+name,parent,target),q,cues))
            if n in data:
                desc,question,keywords=data[n]
                rows.append((link('E'+str(n)+' 数据表（TSV）',parent,target.with_suffix('.tsv')),desc+'，'+question,keywords))
        if len(rows)==1:
            (label,q,cues),=rows
            out += [label+'　'+q+'　'+cues+'。']
        else:
            out += table(('条目或数据','读者问题','关键词或适用条件'),rows)
        supports = []
        for n in direct:
            if n in examples:
                group_name,filename,what=examples[n]
                d=P/'examples'/group_name
                supports.append('E'+str(n)+' '+what+'。'+link('源码',parent,d/filename)+' · '+link('运行方法与输出',parent,d/'README.md'))
        if supports:
            out += ['','## 可复现实例','',*supports]
    return '\n'.join(out).rstrip()+'\n'
if __name__=='__main__':
    actual_dirs={q for area in ('hardware','microbench') for q in [P/area,*(q for q in (P/area).rglob('*') if q.is_dir())]}
    assert {P/key for key in specs}==actual_dirs
    for folder in sorted(actual_dirs):
        (folder/'README.md').write_text(nav(folder))
    print(f'{len(actual_dirs)} indexes, {len(files)} articles, {len(data)} data files')
