"""Reconcile entry numbers, their source objects and the signed R04/R05 tickets on the supplied Wiki."""
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import urlsplit, unquote
import csv
import hashlib
import re
import sys

D = Path(__file__).resolve().parent
W = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else D.parents[1] / 'gpu_wiki'


def rows(table):
    with (D / (table + '.tsv')).open() as stream:
        return list(csv.DictReader(stream, delimiter='\t'))


def write(name, header, data):
    with (D / ('gap08_a_' + name + '.tsv')).open('w') as stream:
        w = csv.writer(stream, delimiter='\t', lineterminator='\n')
        w.writerow(header)
        w.writerows(data)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


pages = {p.name.split('-')[0]: p for p in W.rglob('E*.md')}
base = {Path(r['path']).name.split('-')[0] for r in rows('gap01_a_wiki')
        if re.search(r'(^|/)E[0-9]{5}-[^/]+\.md$', r['path'])}
reserved = {r['E']: r for r in rows('gap03_a_reservations')}
assert pages.keys() - base == reserved.keys() and not base - pages.keys()
assert (len(base), len(pages), len(reserved)) == (205, 221, 16)
all_paths = list(W.rglob('E*.md'))
assert len(pages) == len(all_paths)
reservations_by_path = {r['wiki_path']: e for e, r in reserved.items()}
for e in reserved:
    assert str(pages[e].relative_to(W)) == reserved[e]['wiki_path']


def rel(e, anchor):
    return str(pages[e].relative_to(W)) + '#' + anchor


def check(location):
    path, sep, anchor = location.partition('#')
    file = W / path
    assert file.is_file(), location
    if sep:
        assert '<a id="' + anchor + '">' in file.read_text(), location
    return file


def hrefs(file):
    raw = re.findall(r'(?:\]\()([^\s)]+)\)', file.read_text())
    found = set()
    for target in raw:
        u = urlsplit(target)
        if u.scheme or u.netloc:
            continue
        path = (file.parent / unquote(u.path)).resolve() if u.path else file
        if path.is_relative_to(W):
            found.add(str(path.relative_to(W)) + ('#' + unquote(u.fragment) if u.fragment else ''))
    return found


# One source file can support several reader questions. Track both its object and the reason.
source_rows = []
def source(e, bucket, origin, filename, pin, sha, role, ledger, coordinate):
    assert re.fullmatch(r'[0-9a-f]{64}', sha)
    source_rows.append((e, bucket, origin, filename, pin, sha, role, ledger, coordinate))


order4 = rows('gap04_a_orders')
s4 = {r['source_id']: r for r in rows('gap04_a_sources')}
for o in order4:
    e = reservations_by_path.get(o['actual_primary_path_anchor'].partition('#')[0])
    if not e:
        continue
    for sid in o['checked_source_ids'].split():
        r = s4[sid]
        bucket = 'SDK' if r['origin'] == 'SDK' else 'H1'
        source(e, bucket, r['origin'], r['path'], r['frozen_pin_or_SDK'], r['sha256'],
               r['kind_or_limit'], 'gap04_a_sources/' + sid, r['source_coordinates'])

for i, r in enumerate(rows('gap06_a_sources'), 2):
    for e in reserved:
        if e + '-' in r['current_E']:
            source(e, 'H1', r['mount'], r['native_path'], r['pin'], r['sha256'],
                   r['scope'], f'gap06_a_sources:{i}', r['coordinates'])

for i, r in enumerate(rows('gap05_b_sources'), 2):
    ids = [e for e in ('E40017', 'E40018', 'E40019') if e in r['wiki']]
    for e in ids:
        name = r['physical_source_or_get']
        role = r['review']
        if ' / ' in r['wiki']:
            role = '同一 ATH 开发树的共同方法或输入；不得按关联 E 重计运行。' + role
        bucket = 'SDK' if r['origin'] == '本机NVIDIA SDK' else 'H2'
        source(e, bucket, r['origin'], name, r['pin_or_version'], r['sha256'], role,
               f'gap05_b_sources:{i}', r['locator'])

for r in rows('gap07_a_sources'):
    k = r['key']
    # Fixed manuals, packages, executable collector dictionary and matching rules/sections.
    if k in {'ncu610.deb','ncu611.deb','query610','query611','cli61','prof61','rn61','miggpu','cuda_products'} or k.startswith(('2026.1.0/', '2026.1.1/')):
        source('E40017','H3','NVIDIA',k,r['version'],r['sha256'],'厂商版本、定义或实物；不计为 action',
               'gap07_a_sources/' + k,r['section_or_command'])
for r in rows('gap07_b_sources'):
    if r['键'] in ('P01','P01C','P01M'):
        source('E40019','H3',r['发布者'],r['文件或成员'],r['固定提交'],r['SHA256'],
               'NCU 导出、采集脚本或核实现；同一发布树', 'gap07_b_sources/' + r['键'],r['数据位置'])

write('new_entry_sources',['E','来源轴','作者或容器','实物或返回项','固定版本','sha256','适用范围或来源角色','原账行','出处坐标'],source_rows)
objects=defaultdict(lambda: defaultdict(set))
for e,bucket,_,_,_,sha,*rest in source_rows:
    objects[e][bucket].add(sha)

distinctions = {
'E10022':'GK180 单卡、两档 Boost、ECC；规格而非 CUDA 核名。',
'E10023':'GM200 的 24 SM 与 FP64 单元配置；不同于 GK180。',
'E10024':'GP100 SXM 的原厂卡/八卡列，另有 P100/GTX Titan 归约；P40 只做相邻设备说明。',
'E10025':'GV100 芯片/产品和实测 GEMM 的两种时钟及误差；Titan V 另有图例。',
'E10026':'A100 SXM4 40 GB 的 1555 GB/s；与 SXM 80 GB、PCIe 40 GB 分开。',
'E10027':'RTX 2080 Ti 的运行资源及并发 streams，与同卡 CUTLASS 图和 SDK 示意图互链。',
'E10028':'Ampere RTX A6000 的 84 SM 与具名调参；作者另标 A100 的时窗留有主语。',
'E10029':'A4500 的设备身份与可见资源；六份 action 的访问计数在 E40018。',
'E10030':'A100 PCIe 40 GB 论文设备和 12 对形状的入口；SXM4 40 GB 的规格独列。',
'E21008':'B200 4096³ FP16 整核 ms 与 tile/consumer 的模型参数；寄存器或单 MMA 的 cycles 另查。',
'E21701':'三版布局与五幅发行对照，cuBLAS/cuDNN/前版/@power 分母各自保留；无板型图例不借已知 SKU。',
'E21702':'按设备、N、D、后端与方向查独立 attention 图；图/path 身份冲突、重复表及画图演示均标边界。',
'E21703':'三种具体 A100/H100 板型上的 W4A16 split-K/DP，M=1/16，36 个对照；与 GEMM 发布图分开。',
'E40017':'每个校准量及分母、发布版指标字典；以量查含义，原正式回执不等同于可导入报告。',
'E40018':'A4500 同一套六份报告按每个 action 配指标，和 E10029 共享物理输入；问题是操作与流量。',
'E40019':'具名自测工作负载/阶段、分类前提与原语义的结果；独立 shared-stride 测量不反认为同一 selftest。',
}

cross = {
'E21701':['a2','a40','l40','titan-v','rtx-2080-ti','a100-release','h100-release','h100-sxm5-700w','sm100-at-power'],
'E21702':['h800-pcie','h20z','t4','h20','h200','l20','rtx-5090'],
'E21703':['a100-pcie-40gb','a100-sxm-80gb','h100-pcie']}
cards = W/'hardware/nvidia/README.md'
central = hrefs(cards)
groups = {
 'E21008': [('B200',rel('E21008','full-problem'))],
 'E40017': [('B300',rel('E40017','calibration'))],
 'E40018': [('RTX A4500',rel('E40018','samples'))],
 'E40019': [('B300',rel('E40019','workload-preconditions'))]}
for e,anchors in cross.items():
    groups[e]=[(a,rel(e,a)) for a in anchors]
for o in order4:
    path = o['actual_primary_path_anchor']
    if path.partition('#')[0] in reservations_by_path and path.startswith('hardware/'):
        e=reservations_by_path[path.partition('#')[0]]
        groups[e]=[(e,path)]
entry_rows=[]
card_routes=[]
for e in sorted(reserved):
    r=reserved[e];p=pages[e]; entry=str(p.relative_to(W))
    leaf=p.parent/'README.md'; leaf_targets=hrefs(leaf)
    assert any(x.partition('#')[0] == entry for x in leaf_targets),(e,leaf)
    for key,target in groups[e]:
        check(target)
        routes = [idx for idx in (cards,W/'microbench/nvidia/cross-card/README.md',pages['E10001'],leaf)
                  if target in hrefs(idx)]
        if not routes and e.startswith('E100'):
            routes=[cards] if entry in central else []
        assert routes,(e,key,target)
        card_routes.append((e,key,target,' | '.join(str(a.relative_to(W)) for a in routes)))
    counts = [len(objects[e][b]) for b in ['H1','H2','SDK','H3']]
    primary = 'SDK' if e in ['E10029','E40018'] else ('H2' if e in ['E40017','E40019'] else 'H1')
    entry_rows.append([e,entry,r['input_groups'],primary,*counts,distinctions[e],str(leaf.relative_to(W)),len(groups[e])])
write('new_entries',['E','冻结正文','题源','首建主要来源','H1不同SHA','H2不同SHA','SDK不同SHA','H3不同SHA','独立问题与重复处理','本级入口','检查的设备或条件入口数'],entry_rows)
write('card_routes',['E','设备或板型坐标','落点','含直链的目录或设备页'],card_routes)

# Reopen sections retained by all original owners. Historical test scripts have separate source-level validation.
tickets=[]
for r in rows('gap06_a_r45_tickets'):
    loc=r['current_page'];file=check(loc);anchor=loc.split('#')[1]
    segment=file.read_text().split('<a id="'+anchor+'"></a>',1)[1].lstrip()
    excerpt=' '.join(x.strip() for x in segment.splitlines() if x.strip())[:215]
    assert excerpt,loc
    tickets.append([r['work_order'],r['owner'],loc,digest(file),r['previous_acceptance'],r['R06_reader_fact'],excerpt,'已打开对应正文，原工单验法另跑'])
ext={
'G1':('E10001','hgx-int8','E20049','int8-denominators','单 GPU 与平台均摊可离线算；原厂未解释两载体的差额。'),
'G2':('E80007','x8-fragment','E20014','row-major-quant-writeback','四版规范、同组 lane/列、坐标例和静态反例。原设备实际 sector 数、未用 lane 的一般值无从补。'),
'G3':('E40017','gb110-collector-dictionary','E40017','one-action-collection','两版官方包及指标口径可实核；旧 ATH 仅有 minor，缺逐 action 原分母、Session、build 与重复。'),
'G4':('E40019','shared-stride-reference','E40017','one-action-collection','同核对照已入；具备公开授权、同一 B300 2026.1 完整 build 与八项目标字段的同窗原件仍缺。'),
'G5':('E20031','dense-s8-warp','E20049','int8-denominators','两独立发布各有计时协议；event 未披露每次时间/频率，周期换算用另窗测钟，未追填旧 probe。'),
'G6':('E20027','bulk-four-stages','E20015','placed-warp-observations','补大 tile 和不同放置的已有点；同一 probe 下固定指令、读 warp/中性、压力或 ILP 密扫的转折仍缺。')}
for q,(e,a,e2,b,limit) in ext.items():
    loc=rel(e,a);p=check(loc)
    side=rel(e2,b);check(side)
    tickets.append([q,'R08',loc,digest(p),limit,side,'','按正式答案和缺件分列'])
assert len(tickets)==64 and Counter(r[1] for r in tickets)=={'R04A':16,'R04B':24,'R05A':9,'R05B':9,'R08':6}
write('coverage',['题或工单','首轮','主要答案','当前正文SHA','签答或边界','R06核读主题或第二落点','现文锚后开头','本轮检查范围'],tickets)
scopes=Counter(r['R06_reader_scope'] for r in rows('gap06_a_shard_verdicts'))
assert sum(scopes.values()) == 742 and scopes['原生用途已筛，未签额外问题'] == 346
print('205 -> 221; 16 distinct additions',Counter(r[3] for r in entry_rows))
print('device/condition routes',len(card_routes),'entry/source associations',len(source_rows))
print('64 signed rows; 346/742 no additional independent ticket after screening')
