from pathlib import Path
from bs4 import BeautifulSoup
import csv, re, subprocess,hashlib
H=Path.home()
D=Path(__file__).resolve().parent
wiki=D.parents[1]/'gpu_wiki'
col=H/'gpu_wiki_collect_20261203'
cards={
 'MI300X':('v-b9eb4e70ab9a','160','MI350/CDNA4 的 allocator 常量，在 MI300X 页仅作他卡项目对照'),
 'MI308X':('v-e09445168e30','39','旧库 206 / 5.3 的 BF16 ridge'),
 'MI355X':('v-2aeb214737a3','256','256 bytes/clock 的作者架构对照'),
 'A100-SXM-80GB':('v-28d28c8b536a','4.8','FP64 CUDA 的 FLOP/B，9.7 / 2.039'),
 'B200':('v-4a22433a7f95','228','源 JSON 的 shared_memory_kb_per_sm，非每 CTA'),
 'B300':('tensor-core','14 PFLOPS','固定厂商 PDF p5 单 GPU HGX dense FP4'),
 'H100-PCIe':('v-2032f52bd1b7','64','论文 GH100 的 FP64 per SM 原列'),
 'H100-SXM':('v-b2dd11487237','3.35','旧库 SXM HBM 带宽 TB/s'),
 'H100':('v-e9c5b1e1d6cd','96','模板注记的 SMEM，非官方每 SM 或每 CTA 上限'),
 'H200':('v-627f35430645','989.4','工具内 FP16 roofline 分母'),
 'H20':('v-83753937db09','74','旧库 FP8 ridge，296.0/4.0'),
 'H800-SXM5':('v-69ff4528c266','3.35','MLA 作者模型假定的名义带宽'),
 'L20':('v-51a82d43dee5','119.5','HGEMM 作者 FP16 理论分母'),
 'RTX-3080-Laptop':('workloads','2.532172','D64 B1 H8 N8192 的二级流水及使用作者实测窗'),
 'RTX-4090':('v-00535a55863f','330','作者 FP16 性能分母'),
 'RTX-5080':('v-68c8f8b26dc2','2','论文 GB203 FP64 per SM 原列'),
 'RTX-5090':('v-ab443d40aaa4','170','作者模型输入 SM 数'),
 'RTX-PRO-5000-Blackwell':('v-bcb0ac8c7c5e','512','旧库引用 512-bit，源级相符；未认证现有 OEM 板'),
 'RTX-PRO-6000-Blackwell-Max-Q':('v-bd8d10f63e49','96','旧库 Max-Q 型号 96 GB GDDR7 ECC'),
 'RTX-PRO-6000-Blackwell-Workstation':('v-85963a7de596','tcgen05.mma','本节明确写对照列 SM100；同一原行 SM120 的 warp MMA 分列'),
 'PPU001':('v-b6e9c2cddb4a','32','项目的 bank 数和基准配置，没有该行的已测带宽'),
}
root=H/'atrex-kernel-agent'
def git_witness(repo,rev,path):
    odb=col/'r03_a_tools/objects'
    cand=[root,root/'reference-projects'/repo,*odb.glob('*/'+rev)]
    for a in cand:
        if not a.exists():continue
        s=subprocess.run(['git','-C',str(a),'show',rev+':'+path],capture_output=True)
        if s.returncode==0:return s.stdout.decode(errors='replace')
    raise RuntimeError((repo,rev,path))
def witness(page,anchor,token):
    t=page.read_text(); st=t.index('id="'+anchor+'"');near=t[st:t.index('\n',st)] if t[t.index('id="'+anchor+'"')-3]==' ' else t[st:st+1800]; near=t[st:st+1600] if anchor in ('workloads','tensor-core') else t[st:t.index('\n',st)]
    if page.name.startswith('B300_'):
        body=subprocess.check_output(['pdftotext','-f','5','-l','5','-layout','/tmp/r18a_raw/hgx.pdf','-'],text=True)
        return 'NVIDIA 4169750 Oct25 p5',token in body,hashlib.sha256(body.encode()).hexdigest()
    if 'arxiv.org' in near and 'github.com' not in near:
        m=re.search(r'arxiv.org/html/([^#]+)#([^\)]+)',near);p,a=m.groups()
        f=col/'h1/arxiv'/p/(p+'.html');b=BeautifulSoup(f.read_bytes(),'html.parser').find(id=a).get_text(' ',strip=True)
        return m.group(0),token in b,hashlib.sha256(b.encode()).hexdigest()
    for m in re.finditer(r'github.com/([^/]+)/([^/]+)/blob/([a-f0-9]{40})/([^\)#?]+)(?:\?plain=1)?#L(\d+)(?:-L(\d+))?',near):
        owner,repo,rev,path,start,end=m.groups()
        raw=git_witness(repo,rev,path); ss='\n'.join(raw.splitlines()[int(start)-1:int(end or start)])
        if token.lower() in ss.lower():return m.group(0),True,hashlib.sha256(ss.encode()).hexdigest()
    return 'need check',False,''
f=(D/'r18_a_cards.tsv').open('w');w=csv.writer(f,delimiter='\t',lineterminator='\n')
w.writerow(['card','formal_anchor','entry_link','sample','original_fixed_locator','value_in_original','span_sha256'])
home=(wiki/'README.md').read_text()
for p in sorted((wiki/'hardware').rglob('*.md')):
    c=p.name.split('_hardware_')[0];a,v,ctx=cards[c]
    loc,ok,digest=witness(p,a,v); rout=p.relative_to(wiki).as_posix()
    w.writerow([c,rout+'#'+a,rout in home,ctx,loc,ok,digest]); print(c,ok)
