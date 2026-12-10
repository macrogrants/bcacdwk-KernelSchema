from r16_b2_core import *
from r16_b2_collective import outpage
from r16_b2_guard import htmlcode
from r16_b2_documents import contexts,cleanmd,capture,nav
from r09_b_common import rows as physical
pg='programming/cuda-cpp/versioned-project-interface-contracts.md'
def work():
    q={r['physical']:r for r in records('r16_b2_R11_input.tsv.gz') if r['table']=='r11_a_project_docs.tsv' and r['owner']=='B'};manual={r['blob']:r['primary'] for r in records('r16_b2_manual_witness.tsv.gz')};groups=defaultdict(list);out=[];refs=[]
    for i,r in physical('r11_a_project_docs.tsv'):
        if str(i) not in q:continue
        repo,pa,bl=r['repo'],r['path'],r['blob'];rev=roots()[repo];ss=lines(repo,bl);header=n0(r['section_line']) or 1;terms=[]
        for tag,col in (('API','source_api_with_lines'),('version','version_with_lines')):
            for tok in r[col].split(' | '):
                if not tok.strip():continue
                m=re.fullmatch(r'(.+?)@(\d+)',tok)
                if not m:continue
                n=int(m[2]);assert 0<n<=len(ss),(pa,n)
                terms.append((tag,m[1],n,ss[n-1].strip()))
        original=r['technical_reading'];lead=next((x for x in terms if x[1] in x[3]),None);obj=lead[1] if lead else Path(pa).stem
        if bl in manual:
            out.append(('r11_a_project_docs.tsv',i,'read',manual[bl],'同一冻结原章与该专题的手册实际命题，另留此记录的独立 API/版本定位。'));state='read';primary=manual[bl];why='同一原版、同一手册主题'
        else:
            normative=[];heading=''
            for ln,l in enumerate(ss,1):
                s=cleanmd(l).strip();low=s.lower()
                if re.match(r'^#{1,6}\s',l):heading=cleanmd(l.lstrip('#').strip());continue
                if re.fullmatch(r'[\s =\-:~_*]+',s) or not s:continue
                if len(s)<23 or len(s)>620 or not re.search(r'(?:must|requires?|supports?|returns?|cannot|not |only|depends? on|enables?|asynchronous|synchroniz|provides?|align|ordered|compile|execution policy|memory resource)',s,re.I):continue
                refer=any(x[1].lower() in low for x in terms) or any(x.lower() in low for x in re.findall(r'(?:cuda::)?[A-Za-z_][A-Za-z_0-9:]{3,}',original))
                score=3*refer+bool(re.search('must|requires?|only|cannot|returns?',s,re.I))+bool(re.search(r'\d|cuda::|\b[A-Z_]{4,}\b',s))
                if re.match(r'^[].<>|[(\-*_/+V\d ]+$',s):continue
                normative.append((score,ln,s,heading))
            # Distinguish actual API/version selection from release indexes or contributor/host policy sources.
            infrastructure=(re.search(r'命名约定、兼容政策、课程或导航|工程协作|IDE 配置',original) is not None or 'PUBLICATIONS' in pa or 'CONTRIBUT' in pa)
            if not normative or infrastructure:
                state='catalog';primary='';why='原记录仅登记该具体项目说明、章节、实际 API/版本命中或工程导航。保留物理行和原文，未从名字增加设备行为。'
                if any(re.search(r'GPU|CUDA|kernel',x[3],re.I) for x in terms):why+='本记录的名称登记不代替相关算子或硬件原件。'
            else:
                chosen=max(normative,key=lambda x:(x[0],-x[1]));_,ln,line,head=chosen;a,b,actual=capture(pa,ln,ln,ss,head,False)
                if len(actual)>580 or not actual:a=b=ln;actual=line
                # Retain the source's actual technical condition; the previous topic question is independent from a doc's evidence type.
                key=(original,head,actual,tuple((kind,x) for kind,x,_,_ in terms if kind=='version'));tag='doc-'+hash_text(repr(key))[:13];primary=pg+'#'+tag;state='read'
                why='经固定原文的适用/返回/资源条件复核；API 名和版本表为原始文件的定位投影。';groups[key].append((repo,rev,pa,bl,a,b,terms))
            out.append(('r11_a_project_docs.tsv',i,state,primary,why))
        refs.append((i,repo,rev,pa,bl,header,original,r['source_api_with_lines'],r['version_with_lines'],repr(terms),state,primary,why))
    data=['[架构、接口与目标标签](target-selection.md) · [GPU Wiki](../../README.md#by-problem)']
    by=defaultdict(list)
    for (orig,h,actual,versions),xs in sorted(groups.items()):
        tag='doc-'+hash_text(repr((orig,h,actual,versions)))[:13];repo,rev,p,bl,a,b,terms=xs[0];src=url(repo,rev,p,a,b).replace('.md#','.md?plain=1#')
        by[orig].append('| <a id="'+tag+'"></a>'+htmlcode(h or Path(p).stem)+' | '+htmlcode(actual)+' | '+(', '.join(htmlcode(t[1]) for t in versions) or '按固定原件')+' | [原文]('+src+') |')
    for orig,rows0 in sorted(by.items()):data+=['<details>\n<summary>'+html.escape(orig)+'</summary>\n','| 原场景 | 实际原条件或返回 | 所列版本 | 原证 |\n|---|---|---|---|\n'+'\n'.join(rows0),'</details>']
    outpage(pg,'版本化工程说明中哪些条件可以用于当前接口','先核文档中给出的实际接口/作用域、适用条件和版本。以原文为准；同名 CUDA 对象或一个开发工具说明不足以证明某目标硬件执行了相应操作。','\n\n'.join(data));patch('programming/cuda-cpp/target-selection.md',[('r16-project-doc-conditions','### 框架/API 说明所指的作用域和发行条件\n\n[逐原文件对照实际限制或返回](versioned-project-interface-contracts.md)')])
    dump('r16_b2_R11_project_docs.tsv.gz','table physical status primary reason',out);dump('r16_b2_project_docs_witness.tsv.gz','physical repo revision path blob original_heading prior_topic selected_APIs selected_versions original_named_positions state primary reason',refs);print(len(out),len(groups),Counter(v[2] for v in out))
def n0(x):m=re.match(r'\d+',str(x));return int(m[0]) if m else 0
if __name__=='__main__':work()
