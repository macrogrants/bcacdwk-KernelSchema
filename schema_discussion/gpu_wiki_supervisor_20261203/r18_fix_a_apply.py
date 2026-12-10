"""R18: reproduce the three paper tables from the frozen HTML, keeping old public IDs."""
from r17_a_edit import D,W,AID,rows,write,digest,Path,table
import hashlib,re,os,difflib,sys,json
from bs4 import BeautifulSoup

V='2512.02189v3'
URL='https://arxiv.org/html/'+V+'#'
SRC=Path.home()/f'gpu_wiki_collect_20261203/h1/arxiv/{V}/{V}.html'
P=BeautifulSoup(SRC.read_bytes(),'html.parser')
FIELDS={
 'microbench/nvidia/B200/instructions.md':('S6.T7','paper-s6-t7','B200'),
 'microbench/nvidia/H200/instructions.md':('S6.T7','paper-s6-t7','H200'),
 'microbench/nvidia/B200/memory.md':('S4.T1','paper-s4-t1','DE'),
}
ROOT=D/'r18_fix_a_before'
STAMP=D/'r18_fix_a_changed_pages.tsv'
def read_table(k):
    return [(r['id'],[td.get_text(' ',strip=True) for td in r.find_all(['th','td'],recursive=False)]) for r in P.find(id=k).find_all('tr')]
def link(label,anchor):return '['+label+']('+URL+anchor+')'
def panel(src,t,anchor,mode):
    tag='<a id="'+anchor+'"></a>';i=src.index(tag)
    match=re.search(r'\n<a id="(?!aaron-)[^"]+"></a>',src[i+len(tag):])
    j=i+len(tag)+match.start()+1 if match else len(src)
    old=src[i:j]
    ids={}
    for line in old.splitlines():
        m=re.search(r'\btr=(\d+)',line);aid=AID.search(line)
        if aid and m:ids[int(m[1])]=aid[1]
    items=read_table(t);proof=[];first_data=3 if mode in ('LZ4','chunks') else 2
    assert set(ids)==set(range(first_data,len(items)+1)),(len(ids),t)
    body=[]
    if mode=='LZ4':
        head='### LZ4 的数据模式如何改变输入和输出带宽？'
        desc='Aaron Jarmusch 等使用 100 MB 数据集和 LZ4，分别计压缩输入与解压输出的字节。'+link('表 II，CC BY 4.0',t)
        hdr=['数据模式','压缩比','输入 GB/s','输出 GB/s','时延 ms','原行']
    elif mode=='chunks':
        head='### 解压 chunk 大小时应保持多少在途操作？'
        desc='Aaron Jarmusch 等在 B200 上通过 nvCOMP 启用硬件解压，载荷为 100 MB。作者将维持约 85% 以上峰值带宽的最小并发数记为流水深度，并另列饱和批大小、相对串行的最大倍数。'+link('表 III，CC BY 4.0',t)
        hdr=['chunk','峰值 GB/s','流水深度（并发操作）','饱和批大小','相对串行的最大倍数','原行']
    elif mode=='DE':
        head='### 100 MB 数据集的解压吞吐和时延'
        desc='Aaron Jarmusch 等用 64 KB chunk 解压 100 MB 数据集。输入和输出带宽分别按压缩数据读入量、解压数据产生量计，时延覆盖端到端解压。cascaded 与 ans 只报告输出带宽和时延。'+link('表 I，CC BY 4.0',t)
        hdr=['格式','压缩比','输入 GB/s','输出 GB/s','时延 ms','作者用例','原行']
    else:
        head='### B200 与 H200 同负载的逐精度吞吐' if mode=='B200' else '### H200 各精度的吞吐和缺项'
        link2=link('表 VI 的 INT8/INT32 原行','S6.T6.2.9')+' · '+link('§VI.A 的整数单位','S6.SS1.p8')
        desc='Aaron Jarmusch 等的表 VII 并列同负载的 B200 和 H200，% Peak 用 B200 的理论峰值作分母。FP6、FP4 的 H200 栏均为 N/A，速度栏的 New 表示 B200 新增精度，这两行没有可计算的加速比。'+link('表 VII，CC BY 4.0',t)
        desc+='\n\n表 VII 标题统写 TFLOPS。浮点行沿用该单位；B200 的 INT8 数值 3928.5 在表 VI 的 INT8→INT32 行相同，正文明确写作 **3928.5 TOPS**。H200 的 3088.4 是表 VII 同一 INT8 行的对照值，作者未在该格另标整数单位。按同一整数吞吐口径，3928.5 / 3088.4 ≈ 1.27。'+link2
        if mode=='B200':
            desc+='\n\n表 VI 的 m64n8k16 单独给 latency 与该 shape 的 throughput；表 VII 的 FP4、FP6 数字来自精度模式汇总。'+link('精度模式与峰值百分比','S6.SS2.p3')
            hdr=['精度','B200 吞吐','B200 / 理论峰值','H200 吞吐','作者的 B200/H200 速度栏','原行']
        else:hdr=['精度','H200 吞吐','作者的 B200/H200 速度栏','原行']
    assert 'TOPS' in P.find(id='S6.SS1.p8').get_text(' ',strip=True)
    for rn,(rowid,c) in enumerate(items[first_data-1:],first_data):
        name=c[0];ident=ids[rn];lab='<a id="'+ident+'"></a>'+name
        if mode=='LZ4':
            assert re.fullmatch(r'\d+\.\d+x',c[1]);vals=[lab,c[1][:-1]+'×',*c[2:]]
        elif mode=='chunks':
            assert re.fullmatch(r'\d+\.\d+x',c[-1]);vals=[lab,*c[1:-1],c[-1][:-1]+'×']
        elif mode=='DE':
            comp,inp,out,lat,use=c[1:]
            assert comp=='N/A' or re.fullmatch(r'\d+[.]\d+x',comp)
            vals=[lab,comp[:-1]+'×' if comp.endswith('x') else comp,inp,out,lat,use or '—']
        else:
            b,pct,h,speed=c[1:]
            assert re.fullmatch(r'\d+\.\d%',pct)
            if speed=='New':
                assert h=='N/A' and name in ('FP4','FP6')
            else:
                m=re.fullmatch(r'(\d+\.\d+) × \\times',speed)
                assert m and h!='N/A' and round(float(b)/float(h),2)==float(m[1])
                speed=m[1]+'×'
            bv=b+(' TOPS' if name=='INT8' else ' TFLOPS')
            hv=h if h=='N/A' else h+('（INT8 同行对照，单位见上）' if name=='INT8' else ' TFLOPS')
            vals=[lab,bv,pct,hv,speed] if mode=='B200' else [lab,hv,speed]
        row=vals+[link('第 '+str(rn)+' 行',rowid)]
        body.append(row)
        proof.append((mode,ident,rowid,json.dumps(c,ensure_ascii=False),digest('|'.join(row).encode()),digest(str(P.find(id=rowid)).encode())))
    new=tag+'\n\n'+head+'\n\n'+desc+'\n\n'+'\n'.join(table(hdr,body))+'\n'
    if j<len(src):new+='\n'
    return src[:i]+new+src[j:],proof
def freeze():
    for name,expected in [('r18_a_初答.md','410bbec544c1f7a5d40d84907caa5a9ae1d48fdbdfd58183600e3d0cc27877a4'),('r18_b_初答.md','a5bd903403dfc073f4c7a655b470a897e24733e69e082a18e75ee945466084cb')]:
        assert digest((D/name).read_bytes())==expected,name
def main():
    freeze();base={r['path']:r['sha256'] for r in rows('r17_final_path_sha256.tsv')};result=[];proof=[];diff=[];final={}
    ROOT.mkdir(exist_ok=True)
    for p,(t,a,mode) in FIELDS.items():
        off=W/p;saved=ROOT/p
        if saved.is_file():old=saved.read_text()
        else:
            old=off.read_text();assert digest(old.encode())==base[p]
            saved.parent.mkdir(exist_ok=True,parents=True);saved.write_text(old)
        assert digest(old.encode())==base[p]
        new,receipts=panel(old,t,a,mode)
        if mode=='DE':
            for other,anc,tag in [('S5.T2','paper-s5-t2','LZ4'),('S5.T3','paper-s5-t3','chunks')]:
                new,more=panel(new,other,anc,tag);receipts+=more
            t='S4.T1, S5.T2, S5.T3'
        assert sorted(AID.findall(old))==sorted(AID.findall(new))
        assert not re.search(r'(?:N/A|New)\s*(?:×|GB/s|TFLOPS)|%\s+%|[x×]\s+×|\\times',new)
        assert off.read_text() in (old,new)
        proof+=receipts;final[p]=new
        diff.extend(difflib.unified_diff(old.splitlines(True),new.splitlines(True),'R17/'+p,'R18/'+p))
        result.append([p,t,len(receipts),base[p],digest(new.encode())])
    import subprocess
    rev='0735c7d47572bff49b334d5edf35731dffbd2465'
    qroot=Path.home()/'gpu_wiki_collect_20261203/h1/aka/e09aea9a1c888171d188559398e9d9ebe5b9eadf/reference-projects/quack'
    qdoc=subprocess.check_output(['git','-C',qroot,'show',rev+':AI/hadamard_roofline_analysis.md']).decode().splitlines()
    for name,n in [('A100-SXM-80GB',48),('H100-SXM',49),('B200',50),('RTX-5090',51)]:
        p='hardware/nvidia/'+name+'_hardware_datasheet.md';off=W/p;saved=ROOT/p
        if not saved.exists():
            assert digest(off.read_bytes())==base[p];saved.parent.mkdir(exist_ok=True,parents=True);saved.write_bytes(off.read_bytes())
        old=saved.read_text();source=qdoc[n-1];ratio=source.split('|')[-2].strip();assert re.fullmatch(r'[0-9.]+x',ratio)
        before=next(l for l in old.splitlines() if 'SMEM / GMEM | '+ratio+' × |' in l)
        new=old.replace(before,before.replace(ratio+' ×',ratio[:-1]+'×'));assert off.read_text() in (new,old)
        final[p]=new;result.append([p,'QuACK L'+str(n),1,base[p],digest(new.encode())])
        proof.append((name,AID.search(before)[1],'QuACK:'+str(n),source,digest(new.splitlines()[old.splitlines().index(before)].encode()),digest(source.encode())))
        diff.extend(difflib.unified_diff(old.splitlines(True),new.splitlines(True),'R17/'+p,'R18/'+p))
    write('r18_fix_a_changed_pages.tsv','page source_table corrected_rows before_sha256 after_sha256',result)
    write('r18_fix_a_rows.tsv','view reader_anchor paper_row raw_cells published_row_sha256 source_html_row_sha256',proof)
    (D/'r18_fix_a.diff').write_text(''.join(diff))
    for p,new in final.items():
        off=W/p
        if off.read_text()==new:continue
        temp=off.parent/('.'+off.name+'.r18-repair');temp.write_text(new);os.replace(temp,off)
    print('fixed',len(result),'tables',len(proof),'rows')
if __name__=='__main__':main()
