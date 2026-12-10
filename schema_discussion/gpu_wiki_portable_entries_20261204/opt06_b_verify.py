"""Export the complete portable tree and verify the reader-visible navigation and editorial handoff."""
from collections import Counter, defaultdict, deque
import csv
import gzip
import hashlib
from html.parser import HTMLParser
import io
import itertools
import json
import os
from pathlib import Path
import re
import shutil
import sys
import tempfile
from urllib.parse import unquote, urlsplit

import mistune
from cmarkgfm import github_flavored_markdown_to_html
from cmarkgfm.cmark import Options

D = Path(__file__).resolve().parent
candidate = (Path(sys.argv[1]) if len(sys.argv)>1 else Path.home()/'gpu_wiki_portable_work_20261204/gpu_wiki').resolve()
def records(path):
    with (gzip.open(path,'rt') if path.suffix=='.gz' else path.open()) as f:
        return list(csv.DictReader(f,delimiter='\t'))
def save(path, header, rows):
    with path.open('w') as f:
        writer=csv.writer(f,delimiter='\t',lineterminator='\n')
        writer.writerow(header)
        writer.writerows(rows)
def sha(data):
    return hashlib.sha256(data).hexdigest()
def digest(path):
    return sha(path.read_bytes())
class Doc(HTMLParser):
    def __init__(self,text):
        super().__init__(convert_charrefs=True)
        self.links=[]; self.anchors=set(); self.table_widths=[]; self.row=None; self.label=None
        self.feed(text);self.close()
    def handle_starttag(self,t,attrs):
        a=dict(attrs)
        if 'id' in a:
            assert a['id'] not in self.anchors,a['id']
            self.anchors.add(a['id'])
        if t=='a' and 'href'in a:
            assert self.label is None,a
            self.label=[];self.href=a['href']
        if t=='table': self.table_widths.append([])
        if t=='tr': self.row=0
        if t in ('th','td') and self.row is not None:self.row+=1
    def handle_data(self,s):
        if self.label is not None:self.label.append(s)
    def handle_endtag(self,t):
        if t=='a' and self.label is not None:
            self.links.append((''.join(self.label),self.href)); self.label=None
        if t=='tr' and self.row is not None:
            self.table_widths[-1].append(self.row);self.row=None

temp=tempfile.TemporaryDirectory(prefix='R06 independent tree ')
P=Path(temp.name)/'single GPU wiki export'
shutil.copytree(candidate,P)
files=sorted(p for p in P.rglob('*') if p.is_file())
assert not any(p.is_symlink() for p in candidate.rglob('*'))
Bprefix=('programming','profile','examples')
def owned(p):
    return p==P/'README.md' or p.relative_to(P).parts[0] in Bprefix
def part(p):
    return str(p.relative_to(P))
def bucket(p):
    return p.relative_to(P).parts[0]
dirs=sorted({P,*[p for p in P.rglob('*') if p.is_dir()]})
ids={p.name[:6]:p for p in files if re.fullmatch(r'E\d{5}-[a-z0-9]+(?:-[a-z0-9]+)*\.md',p.name)}
all_e=[p for p in files if p.name.startswith('E') and p.suffix=='.md']
assert set(ids.values())==set(all_e) and len(ids)==205,(len(ids),len(all_e))
prior={r['path']:r['sha256'] for r in records(D/'opt06_b_before.tsv')}
byte_changes=[]
for p in files:
    if owned(p):
        old=prior.get(part(p),'')
        if digest(p)!=old:
            byte_changes.append((part(p),'add' if not old else 'edit',old,digest(p),p.stat().st_size))
assert set(prior)<={part(p) for p in files}
save(D/'opt06_b_changes.tsv',('path','action','r05_sha256','r06_sha256','r06_bytes'),byte_changes)
# Reconstruct the exact prior byte strings for each editorial qualifier and the removed source URL.
checks=[]
for num in (60008,60010,60018):
    p=next(P.rglob(f'E{num}-type-selections.tsv')); s=p.read_text()
    matches=list(re.finditer(r'sm100_fmha_(?:bwd_kernel|fwd_mainloop|mla)_tma_warpspecialized',s))
    assert len(matches) in (2,10,18)
    candidates=[tuple(range(len(matches)))] if num!=60008 else itertools.combinations(range(len(matches)),9)
    for choice in candidates:
        old=s
        for i in sorted(choice,reverse=True):
            j=matches[i].end();old=old[:j]+'（KernelWiki）'+old[j:]
        if sha(old.encode())==prior[part(p)]: break
    else: raise AssertionError(p)
    assert old.replace('（KernelWiki）','')==s
    checks.append((part(p),'具名实现后删除祖先括注',len(choice),prior[part(p)],digest(p)))
p=ids['E40009'];s=p.read_text();url=' · [公开参考表原件](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv)'
insert='[本地许可](CycleScope-LICENSE.txt)'
assert sha(s.replace(insert,insert+url).encode())==prior[part(p)]
checks.append((part(p),'删除可选上游仓跳转，保留 500 组本地数据与许可',1,prior[part(p)],digest(p)))
for p in sorted((P/'examples').glob('*/README.md')):
    head,_,rest=p.read_text().partition('\n')
    original=head+'\n\n'+rest.partition('<a id="run"></a>\n\n')[2]
    assert sha(original.encode())==prior[part(p)]
    checks.append((part(p),'原命令与预期输出逐字不变，新增标题后的本地导航',1,prior[part(p)],digest(p)))
save(D/'opt06_b_editorial.tsv',('path','change','occurrences','r05_sha256','r06_sha256'),checks)
alternate_renderer=mistune.create_markdown(escape=False,plugins=['table'])
def renderer(source):
    return github_flavored_markdown_to_html(source,options=Options.CMARK_OPT_UNSAFE)
docs={};links={};ext=[];cross=[];anchor_text={}
for p in files:
    if p.suffix!='.md':continue
    t=p.read_text(); doc=Doc(renderer(t)); docs[p]=doc
    raw=set(re.findall(r'<a id="([^"]+)"',t))
    if raw!=doc.anchors: raise ValueError(('lost anchor in rendering',part(p),raw-doc.anchors,doc.anchors-raw))
    if p.name=='README.md':
        independent=Doc(alternate_renderer(t))
        assert independent.links==doc.links and independent.anchors==doc.anchors and independent.table_widths==doc.table_widths,p
        for widths in doc.table_widths: assert len(set(widths))==1,(p,widths)
        assert t.startswith('# ') and (len(t.splitlines())<44 if p.parent==P else True)
    resolved=[]
    for label,href in doc.links:
        u=urlsplit(href)
        if u.scheme:
            assert u.scheme in ['https','http'],(p,href)
            ext.append((part(p),label,href));continue
        assert not u.netloc and not u.path.startswith('/'),(p,href)
        target=(p.parent/unquote(u.path)).resolve() if u.path else p
        assert target.is_relative_to(P) and target.is_file(),(part(p),label,href)
        fragment=unquote(u.fragment)
        resolved.append((target,fragment,label,href))
        if bucket(p) in ('profile','programming') and bucket(target) in ('microbench','hardware') or bucket(p) in ('microbench','hardware') and bucket(target) in ('profile','programming'):
            cross.append([part(p),label,part(target),fragment])
    links[p]=resolved
for p,edges in links.items():
    for target,frag,label,href in edges:
        if frag:assert target in docs and frag in docs[target].anchors,(part(p),href)
save(D/'opt06_b_cross_domain.tsv',['source','label','target','fragment'],sorted(cross))
save(D/'opt06_b_optional_specs.tsv',['page','purpose','url'],sorted(ext))
coverage=[]; dirsummary=[]
for folder in dirs:
    readme=folder/'README.md'
    assert readme in docs,folder
    expected={p/'README.md' if p.is_dir() else p for p in folder.iterdir() if p!=readme}
    represented={p for p,_,_,_ in links[readme]}
    assert expected<=represented,(part(folder),[part(p) for p in expected-represented])
    if folder!=P and owned(readme):
        assert folder.parent/'README.md'in represented,('parent',part(folder))
    for p in sorted(expected):
        label=next(l for t,_,l,_ in links[readme] if t==p)
        hint=next((line for line in readme.read_text().splitlines() if ']('+os.path.relpath(p,folder)+')' in line),'')
        coverage.append([part(readme),part(p),'directory' if p.name=='README.md' else 'file',label,hint])
    dirsummary.append([part(folder),part(readme),len([x for x in folder.iterdir() if x.is_dir()]),sum(p.is_file() and p!=readme for p in folder.iterdir()),len(expected),len(docs[readme].table_widths)])
save(D/'opt06_b_tree_index.tsv',['directory_index','direct_target','kind','rendered_link_label','index_markdown_line'],coverage)
save(D/'opt06_b_directory_counts.tsv',['directory','index','direct_subdirectories','direct_files_excluding_self','targets_found','rendered_tables'],dirsummary)
todo=[P/'README.md']; reached=set()
while todo:
    p=todo.pop()
    if p in reached:continue
    reached.add(p)
    if p.name=='README.md':todo += [t for t,_,_,_ in links[p]]
assert reached==set(files),[part(p) for p in set(files)-reached]
# Combine the complete original coordinate sets with all R05 B decisions.
delta={r['old_anchor']:r for r in records(D/'opt05_b_anchor_delta.tsv')}
bp=records(D/'opt03_b_mapping.tsv.gz');ap=records(D/'opt06_a_mapping.tsv.gz');matched_delta=0;changed=0
def check_landing(row):
    if not row['new_path']:
        assert row.get('decision',row.get('action'))=='remove' and row['reason'];return
    p=P/row['new_path']
    assert p.is_file(),row
    if row['new_fragment']:assert row['new_fragment'] in docs[p].anchors,row
coordinates=set()
for row in bp:
    key=(row['old_path'],row['old_fragment'])
    assert key not in coordinates;coordinates.add(key)
    if (review:=delta.get('#'.join(key))):
        matched_delta+=1
        a,_,b=review['actual_r05_landing'].partition('#')
        changed += (a,b)!=(row['new_path'],row['new_fragment'])
        row['new_path'],row['new_fragment']=a,b
    check_landing(row)
for row in ap:
    key=(row['old_path'],row['old_fragment'])
    assert key not in coordinates;coordinates.add(key);check_landing(row)
assert matched_delta==len(delta)==519 and len(coordinates)==70846
with (D/'opt06_b_mapping.tsv.gz').open('wb') as file:
    with gzip.GzipFile(filename='',mode='wb',fileobj=file,mtime=0) as zipped:
        with io.TextIOWrapper(zipped,encoding='utf8') as t:
            w=csv.DictWriter(t,fieldnames=list(bp[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(bp)
table_checks=records(D/'opt05_b_table_review.tsv')
for row in table_checks:
    p=P/row['table'];cells=records(p)
    assert len(cells)==int(row['rows']) and ','.join(cells[0])==row['fields']
    assert p in {target for target,_,_,_ in links[ids[p.name[:6]]]}
    assert p in {target for target,_,_,_ in links[p.parent/'README.md']}
    if not any(part(p)==r[0] for r in checks):assert digest(p)==row['sha256']
cycles=records(D/'opt05_b_case_checks.tsv')
assert len(cycles)==500 and all(any(row['case'].lower() in docs[ids[f'E400{i:02}']].anchors for i in range(10,17)) for row in cycles)
assert digest(next(P.rglob('CycleScope-LICENSE.txt')))=='66baa6ffec3b6167d92aa115eceebfbe41afcad0bb7f094d11caf0f7c15ca0e4'
# Each step uses a rendered link label from the preceding page; no file search shortcuts.
routes=[]
def walk(question,steps,needles):
    p=P/'README.md';path=[part(p)]
    frag=''
    for wanted in steps:
        choices=[(q,f) for q,f,label,_ in links[p] if wanted in label]
        assert len(choices)==1,(wanted,part(p),choices)
        p,frag=choices[0];path.append(part(p)+('#'+frag if frag else ''))
    t=p.read_text()
    if frag:
        t=t.split('<a id="'+frag+'"></a>',1)[1]
        # Named section may include non-heading anchors and tables. Stop at the next new heading.
        headings=list(re.finditer(r'^##\s',t,re.M))
        if t.lstrip().startswith('## ') and len(headings)>1:t=t[:headings[1].start()]
        elif not t.lstrip().startswith('## ') and headings:t=t[:headings[0].start()]
    assert all(n in t for n in needles),(question,needles,part(p),frag)
    routes.append([question,' › '.join(steps),' → '.join(path),'; '.join(needles)])
walk('B300 的默认、opt-in、每 SM shared 各是多少？',['E10001'],['49,152','232,448','233,472'])
walk('MI355X 的 CU 有多少 LDS 和 bank？',['E10020'],['160 KB','64 banks'])
walk('CREDUX 的单链延迟和独立发射率用什么分母？',['E20001'],['31 cyc','1.70–1.71','warp-inst/clk/SM'])
walk('4096³ BF16 的物理带宽算自哪三个原值？',['E40001'],['43,549,696','67,417,088','84,864','1,307.584'])
walk('VS16 逐坐标映到多大 SFA、SFB？',['E60001'],['M=128,N=256,K=64,L=1','0–511','0–1023'])
walk('H100 PCIe 采集与导入版本不同，缺哪些指标？',['性能工具与平台','Nsight Compute（NCU）','NVIDIA SM90','H100 PCIe · 2025.1.1.0','E40008'],['2025.1.1.0','2025.4.1.0','dram__bytes_read.sum'])
walk('FlashAttention HD192 C04 的真实输入是什么？',['性能工具与平台','Nsight Compute（NCU）','NVIDIA SM103','2026.1.1.0','FAF-BWD-HD192-2C-C04'],['SQ=256','SK=1280','Dq=128','登记 hd=192'])
walk('L20D 的五窗能在哪里找到人工 CSV？',['本地样例与输入','性能报告 ·','windows.csv'],['capture,launch,ns','A,r0-a0,1000'])
walk('向量化逐元素计时如何按 shape、variant 筛行？',['五种编程栈','CUDA C++ ·','E50026 表'],['operator\tvariant\tshape\tmean_ms','hardshrink\tout_f16x8pack\tS=4096, K=4096\t0.01702213'])
walk('CuTe 某个 GMMA 条件选了哪种类型？',['五种编程栈','CuTe C++ ·','E60005 表 · GMMA 分支'],['operation\trule\tcondition\toutcome\timplementation','Layout_SW32_Atom','tnsp == Major::MN'])
walk('DSL 环形流水在什么时候翻 phase？',['五种编程栈','CuTe DSL ·','E70013 '],['consumer_wait','consumer_release','翻 phase'])
walk('fence 与 mbarrier 的 wrapper 支持哪些 scope？',['五种编程栈','PTX ·','E80004 表'],['mbarrier_test_wait','scope_cta, scope_cluster'])
walk('静态 SASS 的函数首偏移在哪？',['五种编程栈','SASS ·','E90001 '],['0xc080','0xf380','0xb0'])
walk('输入 store=15 B/sector 的单 action JSON 长什么样？',['本地样例与输入','性能报告 ·','store_metrics.json'],['.pct_of_peak_sustained_elapsed','ratio": 15'])
walk('人工 CUDA GEMM 是否逐项检查 M129 尾行？',['本地样例与输入','算子输出 ·','mxfp4_writeback.py'],['129','0x62'])
walk('怎样读同一模块真实的 SASS 两行摘录？',['本地样例与输入','PTX 与 SASS ·','probe_excerpt.sass'],['Function : probe_block16','UTCOMMA.BLOCK16'])
save(D/'opt06_b_routes.tsv',['question','selected_rendered_labels','linked_files_in_export','answer_strings_in_landing'],routes)
save(D/'opt06_b_tree_sha256.tsv',['path','bytes','sha256'],[(part(p),p.stat().st_size,digest(p)) for p in files])
a_manifest=records(D/'opt06_a_manifest.tsv')
assert all(digest(P/r['path'])==r['sha256'] for r in a_manifest)
stats={'renderer':'cmark-gfm, all README independently cross-checked with Mistune','a_r06_fingerprints_matched':len(a_manifest),'files':len(files),'directories':len(dirs),'readme':len(dirs),'entries':len(ids),'b_entries':len([k for k in ids if k[1] in '456789']),'b_tables':len(table_checks),'b_table_rows':sum(int(r['rows']) for r in table_checks),'six_example_files_excluding_readmes':sum(bucket(p)=='examples' and p.name!='README.md' for p in files),'r06_b_owned_readme':sum(owned(p) and p.name=='README.md' for p in files),'r06_b_changes':len(byte_changes),'rendered_local_links':sum(map(len,links.values())),'rendered_explicit_anchors':sum(len(doc.anchors) for doc in docs.values()),'directory_to_direct_target_edges':len(coverage),'cross_A_B':len(cross),'external_optional_references':len(ext),'reachable_from_root_via_indexes':len(reached),'by_suite_case_anchors':len(cycles),'route_questions':len(routes),'old_pages':sum(f=='' for _,f in coordinates),'old_fragments':sum(f!='' for _,f in coordinates),'b_mapping_rows':len(bp),'b_delta_rows':matched_delta,'b_delta_landing_changed':changed,'r06_sha256_manifest':digest(D/'opt06_b_tree_sha256.tsv')}
(D/'opt06_b_verified.json').write_text(json.dumps(stats,indent=2)+'\n')
print(json.dumps(stats,indent=2))
