"""Check linked fragments in an exported wiki. Each navigation path starts at just its given README."""
from pathlib import Path
import sys, re, hashlib, json
from urllib.parse import unquote
d=Path(__file__).resolve().parent
root=Path(sys.argv[1]).resolve()
def sha(b):return hashlib.sha256(b).hexdigest()
links=re.compile(r'\[([^\]\n]+)\]\(([^()\s]+)\)')
explicit=re.compile(r'<a\s+(?:id|name)=["\']([^"\']+)["\']\s*>')
files={p.relative_to(root):p for p in root.rglob('*') if p.is_file()}
for p in files.values():
    assert not p.is_symlink()
sections={}
def read(p):
    assert p.resolve().is_relative_to(root),(p,root)
    return p.read_text()
def frag(p,a):
    s=read(p)
    if not a:return s
    match=re.search(r'<a\s+(?:id|name)=["\']'+re.escape(a)+r'["\']\s*>',s)
    if not match:
        headings=re.findall(r'^#{1,6}\s+(.+)$',s,re.M)
        assert a in [re.sub(r'[^\w\- ]+','',x.strip().lower()).replace(' ','-') for x in headings],(p,a)
        return s
    return re.split(r'<a\s+(?:id|name)=',s[match.end():],maxsplit=1)[0]
def jump(p,href):
    h,a=(unquote(href)+'#').split('#',1)
    return (p.parent/h).resolve() if h else p, a.rstrip('#')
paths=['hardware/README.md','hardware/nvidia/README.md','hardware/t-head/README.md','microbench/README.md','microbench/nvidia/README.md','microbench/nvidia/b300/README.md','microbench/nvidia/b200/README.md','microbench/nvidia/rtx-5080/README.md','microbench/nvidia/h100-pcie/README.md','microbench/t-head/README.md','microbench/t-head/ppu001/README.md','programming/cute-cpp/README.md']
paths += ['microbench/nvidia/b300/'+v+'/README.md' for v in ('arithmetic','memory','measurement','models','scheduling','tensor')]
for n in (10001,10002,10005,10013,10021,20005,20017,20020,20022,20034,20039,20043,20103,20107,21002,21104,21403,21601,60021):
    q=[str(p) for p in files if p.name.startswith('E'+str(n)+'-') and p.suffix=='.md']
    assert len(q)==1
    paths+=q
for name in paths:
    p=root/name
    sections[name]=read(p)
nref=nanchor=0
for name,s in sections.items():
    p=root/name
    ids=explicit.findall(s)
    assert len(set(ids))==len(ids),(name,'duplicate anchor')
    for _,href in links.findall(s):
        if re.match(r'[a-zA-Z]+:',href):continue
        dest,a=jump(p,href)
        assert dest.resolve().is_relative_to(root) and dest.is_file(),(name,href)
        nref+=1
        if a:nanchor+=1;frag(dest,a)
b300='microbench/nvidia/b300'
ix=read(root/b300/'README.md')
assert set(re.findall(r'\[E(\d{5})\b',ix.split('## 按 E 号直达正文')[1]))=={str(i) for i in [*range(20001,20056),*range(20101,20112)]}
def at(directory,word,checks):
    p=root/directory/'README.md'
    candidates=[(label,href) for label,href in links.findall(read(p)) if word in label]
    assert candidates,(directory,word)
    label,href=candidates[0]
    dst,a=jump(p,href)
    assert a,(word,href)
    body=frag(dst,a)
    assert all(x in body for x in checks),(p,word,[x for x in checks if x not in body])
    return [directory,label,str(dst.relative_to(root))+'#'+a,json.dumps(checks,ensure_ascii=False),'1','0']
tests=[
(b300,'分支重汇合',['BSYNC','13/16','taken']),
(b300,'晚到 warp',['59.19','16.31','3.02','ceil(start + 14)']),
(b300,'谓词计数',['BAR.RED.POPC.DEFER_BLOCKING','B2R.RESULT']),
(b300,'每地址争用',['线程/地址','574','517','461','1.48']),
(b300,'工作集与 cyc/load',['ld.global.nc','155.81','117.44','2513.79']),
(b300,'issue、return_chain',['LDCU','return_chain','return_interval_cycles=2']),
(b300,'CE/SM 逐方向',['717.387','764.161','7 样本']),
(b300,'同时双向的 aggregate',['711.38','1422.76','451.97','合计的一半']),
(b300,'预留 1 KiB',['cudaOccupancyMaxActiveBlocksPerMultiprocessor','580.105.08','13.2.51','75 KiB','114 KiB']),
(b300,'opt-in 限额',['49,152','232,448','233,472']),
(b300,'按行宽',['592.43','1186.32','2371.47','nGathers=512']),
(b300,'32/64 KiB 单次完成',['32 KiB','64 KiB']),
(b300,'单 SM 与整卡速率',['84.5816','7,164.56']),
(b300,'每发或末尾',['733','334.6','65.5']),
(b300,'整次 GEMM',['decode','0.025556736092561667']),
(b300+'/memory','模拟器的 issue',['return_chain','return_interval_cycles=2']),
(b300+'/models','实测 cyc/load',['155.81','117.44']),
(b300+'/arithmetic','依赖 FFMA',['4.06','FFMA']),
(b300+'/measurement','SASS 结果延迟',['BREV','8.015','18 cycles']),
(b300+'/scheduling','CTA 驻留预算',['75 KiB','76 KiB']),
(b300+'/tensor','tcgen05 每发或每组',['65.5','334.6']),
('programming/cute-cpp','C/D Should meet',['NoSmemWarpSpecialized','C4/D8','768 bit','LinearCombination']),
('microbench/nvidia/h100-pcie','FP8 cuBLASLt',['0.759','0.217','4.710','233.44']),
('microbench/nvidia/rtx-5080','混发 INT32',['15.96/14','1024','比例']),
('microbench/nvidia/b200','SpMV 的 3.16',['circuit5M','201.44','估算','未压缩']),
('microbench/nvidia/b200','nvCOMP 的 85%',['1000','约 5%','60.61']),
('microbench/t-head/ppu001','AIU / cp.async',['1000','8192 B','16 行分配一个 warp']),
('hardware/t-head','PPU0015 / M890',['__HGGC_ARCH__ >= 150','5D im2col','1024 B']),
('microbench/t-head','shared 跨距',['stride=8','262144 B','8 个不同字'])
]
r=[at(*v) for v in tests]
(d/'audit2a_routes.tsv').write_text('given_directory\tselected_visible_link\tfirst_article_fragment\tchecked_text_or_values\tclicks\tunrelated_articles\n'+''.join('\t'.join(v)+'\n' for v in r))
print(f'{len(files)} files in the isolated export; {len(paths)} A-edited pages; {nref} local Markdown links, {nanchor} fragment links, all resolvable. {len(r)} direct routes; 66 numbered B300 entries.')
baseline=d/'audit1a_initial_files.tsv'
before={line.split('\t',1)[1]:line.split('\t',1)[0] for line in baseline.read_text().splitlines()}
owned=[]
for name in sorted(paths):
    p=root/name
    tag='full document'
    if name=='programming/cute-cpp/README.md':
        oldroot=Path(sys.argv[2]).resolve()
        def line(r):
            return (next(x for x in (r/name).read_text().splitlines() if x.startswith('| [E60021 epilogue builder'))+'\n').encode()
        old=sha(line(oldroot)); new=sha(line(root)); tag='E60021 index row (including LF)'
    else:old=before[name];new=sha(p.read_bytes())
    assert old!=new,name
    owned.append('\t'.join((name,tag,old,new)))
(d/'audit2a_changed_entities.tsv').write_text('wiki_relative_path\tpartition\tinitial_SHA256\trevised_SHA256\n'+'\n'.join(owned)+'\n')
