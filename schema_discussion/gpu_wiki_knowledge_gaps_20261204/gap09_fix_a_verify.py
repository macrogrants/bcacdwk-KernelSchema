"""Recheck the reader's findings by reading fixed Git objects, field receipts and the rendered Wiki."""
from collections import Counter
from decimal import Decimal as N
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit,unquote
import csv, hashlib, json, re, subprocess, sys

D=Path(__file__).resolve().parent
W=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else D.parents[1]/'gpu_wiki'
old=Path('/var/tmp/gpu-wiki-gap08-release.ExJWR1cf/gpu_wiki')
home=Path.home()
col=home/'gpu_wiki_gap_collect_20261204'
gitroot=home/'atrex-kernel-agent/reference-projects/tilelang'
pin='46f3d1c92471d5abe6eaaa36e075ad78d98bd42f'
sys.path.insert(0,'/tmp/gpu-wiki-r06-cmarkgfm')
from cmarkgfm import github_flavored_markdown_to_html
from cmarkgfm.cmark import Options
def sha(data):
    return hashlib.sha256(data).hexdigest()
def git(*args):
    return subprocess.check_output(['git','--no-optional-locks','-C',str(gitroot),*args])
def tab(name,header,rows):
    with (D/f'gap09_fix_a_{name}.tsv').open('w') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(header);w.writerows(rows)
E={p.name.split('-')[0]:p for p in W.rglob('E*.md')}
assert len(E)==221
def at(e,anchor):
    return E[e].read_text().split(f'<a id="{anchor}"></a>',1)[1].split('<a id=',1)[0]
def vals(text):
    return [tuple(cell.strip() for cell in row.strip().strip('|').split('|')) for row in text.splitlines() if re.match(r'^\|\s*\d+\s*\|',row)]
sources=[]
tree=git('ls-tree','-r','--name-only',pin,'benchmark').decode().splitlines()
assert len(tree)==16
assert sorted(p.split('/')[1] for p in tree if p.endswith('/README.md'))==['mamba2','matmul','matmul_fp8']
readmes={}
for f in tree:
    raw=git('show',pin+':'+f)
    if f.endswith('README.md'):
        readmes[f.split('/')[1]]=raw.decode()
        role='运行环境和数表；原单位与显示精度分列'
    elif f.endswith('.png'):role='实际解码像素，标题 NVIDIA H800，横轴 CC0…CC5；README alt/figcaption H100'
    else:
        text=raw.decode()
        role='同目录程序或依赖；没有第四份数表'
        if f in ('benchmark/matmul/benchmark_matmul.py','benchmark/matmul_fp8/benchmark_matmul.py','benchmark/mamba2/benchmark_mamba_chunk_scan.py'):
            role='46f3d1c9 的类型、工作量与 latency 换算；历史源码版本未取回'
            assert 'accum_dtype = T.float32' in text
            assert re.search(r'total_flops / best_latency \* 1e-9',text)
    sources.append(['Tile-AI/tilelang',pin,f,git('rev-parse',pin+':'+f).decode().strip(),sha(raw),role])
license_text=git('show',pin+':LICENSE')
assert b'MIT License' in license_text and b'Tile-AI' in license_text
sources.append(['Tile-AI/tilelang',pin,'LICENSE',git('rev-parse',pin+':LICENSE').decode().strip(),sha(license_text),'作者署名、软件及随附文档条款；正式库只转述数值、自写计算，未转载代码、原图'])
raw_inputs=[(col/'gap06_b/fk.json','两个 FP4 逐精度字段及整卡模型单位'),
            (col/'gap06_b/g_6ae79dd15d2d66cb.json','M063，M64 tagged MMA D readout; method-only name')]
for p,role in raw_inputs:
    sources.append(['ATH 正式查询缓存','4b36474c',str(p.relative_to(col)),'',sha(p.read_bytes()),role])
assert 'F8- mma m-tag probe'==json.loads(raw_inputs[1][0].read_bytes())['measured_via']
assert round(N(9164)*N('64.4')/72,1)==N('8196.7')
assert '两种 FP4' not in at('E10001','hgx-int8')
assert all(x in at('E10001','fp4-operand-peak') for x in ('peak_tflops','148','1.902','9,164','4,582','8,196.7','#ss-ts-peak'))
assert '#fp4-operand-peak' in at('E20049','ss-ts-peak')
assert 'F8−' not in E['E80007'].read_text() and '行标记' in at('E80007','layout-f')
assert '该行未给输入 dtype' in at('E20006','tcgen05-ld-operands-and-participants')
for k,v in readmes.items():
    assert 'NVIDIA H800 SXM' in v and '560.35.05' in v
    run=re.search(r'Repository commit: `(\w+)`',v)[1]
    proc=subprocess.run(['git','--no-optional-locks','-C',gitroot,'cat-file','-e',run+'^{commit}'],capture_output=True)
    assert proc.returncode!=0
    sources.append(['作者自报运行提交',run,'benchmark/'+k+'/README.md','','','阅读固定父锁发现历史运行对象在此对象库缺失；不推断其编译或分布'])
amd_pin='ebce3d754c46287d8008352c0a012b12f4f0651c'
amd_file='gpu-wiki/docs/amd/cdna4/ref-docs/cdna4-fp8-gemm-optimization.md'
aka=home/'atrex-kernel-agent'
amd=subprocess.check_output(['git','--no-optional-locks','-C',aka,'show',amd_pin+':'+amd_file])
amd_text=amd.decode()
amd_blob=subprocess.check_output(['git','--no-optional-locks','-C',aka,'rev-parse',amd_pin+':'+amd_file]).decode().strip()
sources.append(['AKA 固定历史正文',amd_pin,amd_file,amd_blob,sha(amd),'MI355X gfx950, ROCm 7.1.0; 四相见109–115行，13个整核均值见247–261行；缺运行计数器，未转载代码、图像'])
groups=[]
for line in re.findall(r'^stage [1-4]: (.*)$',amd_text,re.M):
    pairs=[tuple(map(int,x)) for x in re.findall(r'T(\d+)-T(\d+)',line)]
    group={n for i,j in pairs for n in range(i,j+1)}
    assert len(group)==16
    groups.append(group)
assert len(groups)==4 and set.union(*groups)==set(range(64))
assert 0 in groups[0] and 12 in groups[0] and 4 in groups[2]
wiki_groups=[{n for i,j in re.findall(r'(\d+)–(\d+)',r[1]) for n in range(int(i),int(j)+1)} for r in vals(at('E21504','ds-read-b128-phases'))]
assert wiki_groups==groups
def bank(addr):
    return [(addr//4+j)%64 for j in range(4)]
assert bank(0)==bank(256)==[0,1,2,3]
amdraw=re.findall(r'^\| (.*?) \| ([\d.]+) \| ([\d.]+) \| (4096|8192) \|',amd_text.replace('**',''),re.M)
amdwiki=vals(at('E21504','fp8-gemm-stages'))
assert len(amdraw)==len(amdwiki)==13
for (stage,t,rate,dim),(parsed,label,pt,pv) in zip(amdraw,amdwiki):
    assert (dim,t,rate)==(parsed,pt,pv.replace(',',''))
assert round(2*8192**3/(N('0.343')*10**9),2)==N('3205.57')
tab('mi355x',['原表阶段','M=N=K','平均ms','原报TFLOP/s','按显示ms复算TFLOP/s'],[[stage,dim,t,v,f'{2*int(dim)**3/(N(t)*10**9):.4f}'] for stage,t,v,dim in amdraw])
tab('sources',['来源','pin','实物或引用文件','blob','sha256','核到的事实及使用界限'],sources)
h=at('E21701','h800-sxm-gemm')
c=at('E10009','h800-sxm-chunk-scan')
dst=vals(h)
assert len(dst)==7
controls=[]
for bench,pos in [('matmul',1),('matmul_fp8',4)]:
    src=vals(readmes[bench]);assert len(src)==7
    for inp,out in zip(src,dst):
        key,t,raw=inp; ops=2*8192**2*int(key)
        rate=N(ops)/(N(t)*10**9)
        assert (key,t,raw)==(out[0],out[pos],out[pos+1])
        assert round(rate,2)==N(out[pos+2]) and round(rate)==int(raw)
        controls.append([bench,key,ops,t,'s',raw,f'{rate:.6f}',f'{rate/1000:.6f}','三份 README 之一；时间按 ms 才能回到整列原报量级'])
src=vals(readmes['mamba2']);dst=vals(c)
assert len(src)==len(dst)==6
for inp,out in zip(src,dst):
    key,t,raw=inp;ops=8*int(key)*80*64*(256+2*128)
    rate=N(ops)/(N(t)*10**9)
    assert (key,str(int(key)//256),t,raw)==out[:4]
    assert round(rate,3)==N(out[4])
    controls.append(['mamba2',key,ops,t,'ms',raw,f'{rate:.6f}','','两原列与用显示毫秒重算分列'])
assert '图内标题写 NVIDIA H800' in c and 'NVIDIA H100' in c and 'CC0…CC5' in c
tab('measurements',['实验','K或seq_len','FLOP','原时间数字','原单位','原报TFLOP/s','按ms重算TFLOP/s','按s重算TFLOP/s','边界'],controls)
class Doc(HTMLParser):
    def __init__(self,p):
        super().__init__(); self.ids=set(); self.refs=[]
        self.feed(github_flavored_markdown_to_html(p.read_text(),options=Options.CMARK_OPT_UNSAFE))
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.add(a['id'])
        if 'href' in a:self.refs.append(a['href'])
ids=['E10001','E10009','E20006','E20049','E21701','E80007','E10020','E21504']
owned={E[e] for e in ids}
for p in list(owned):
    for parent in p.parents:
        if not parent.is_relative_to(W):break
        owned.add(parent/'README.md')
docs={p:Doc(p) for p in W.rglob('*.md')}
nav=W/'hardware/nvidia/README.md'
model_link='../../programming/cuda-cpp/E50010-attention-timing-windows.md#kda-decode-fla-layouts'
assert model_link in docs[nav].refs and 'NVIDIA H20-3e' in nav.read_text()
assert 'kda-decode-fla-layouts' in docs[E['E50010']].ids
checks=[]
for p in sorted(owned):
    f=p.relative_to(W); earlier=old/f; n=0
    assert sha(p.read_bytes())!=sha(earlier.read_bytes()),f
    for link in docs[p].refs:
        u=urlsplit(link)
        if u.netloc or u.scheme:continue
        dest=(p.parent/unquote(u.path)).resolve() if u.path else p
        assert dest.is_relative_to(W) and dest.is_file(),(f,link)
        if u.fragment:assert dest in docs and unquote(u.fragment) in docs[dest].ids,(f,link)
        n+=1
    checks.append([str(f),sha(earlier.read_bytes()),sha(p.read_bytes()),n])
tab('files',['wiki_path','R08冻结SHA','修后SHA','渲染后局部链接'],checks)
initial=[('gap09_a_initial.md','8818fae02e9733c8ef2c360524449542978bf0b9e4e5f01a7773cfc4d23f9a7f'),('gap09_b_initial.md','672957adb6536536c65f45f3ec34c13a0897628ec936c368079bc696428e7b94')]
assert all(sha((D/file).read_bytes())==expect for file,expect in initial)
print(json.dumps({'W_changed':len(owned),'changed_entries':len(ids),'links':sum(x[-1] for x in checks),'source_files_in_benchmark':len(tree),'published_README_tables':{k:len(vals(v)) for k,v in readmes.items()},'H800_fixed_rows':len(controls),'MI355X_GEMM_rows':len(amdwiki),'wave64_service_phases':len(wiki_groups),'figure_identity_join':'README machine NVIDIA H800 SXM, caption/alt NVIDIA H100, PNG NVIDIA H800 with CC0–CC5','original_readers_hashes_unchanged':True},ensure_ascii=False,indent=2))
