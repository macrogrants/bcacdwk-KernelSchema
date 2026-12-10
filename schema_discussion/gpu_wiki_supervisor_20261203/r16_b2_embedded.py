from r16_b2_core import *
from r16_b2_collective import outpage
from r16_b2_guard import condition,question,htmlcode
from r16_b2_ptx import decode
from r16_b2_calls import runtimes,runtime_note
from r16_b2_progress import settled
from r09_b_common import rows as source_rows
from functools import lru_cache
import html
pg='programming/cuda-cpp/archived-cutlass-source-conditions.md'
@lru_cache(200)
def linemap(repo,bl):
    src='\n'.join(lines(repo,bl));start=[0,*[m.end() for m in re.finditer(r'\n',src)]];out={}
    for m in re.finditer(r'<div class="line">(.*?)</div>',src,re.S):
        raw=m[1];z=re.search(r'<a (?:name|id)="(l\d+)"',raw)
        if not z:continue
        body=html.unescape(re.sub('<[^>]*>','',re.sub(r'<span class="lineno">.*?</span>','',raw,flags=re.S))).replace('\xa0',' ')
        out[z[1]]=(body,bisect.bisect_right(start,m.start()))
    return out
def getlocids(txt):
    out=[]
    for x in txt.replace('|',',').split(','):
        m=re.fullmatch(r'(l\d+)(?:-(l\d+))?',x.strip())
        if not m:continue
        a=int(m[1][1:]);b=int((m[2] or m[1])[1:])
        out.extend('l'+str(v).zfill(5) for v in range(a,b+1))
    return out
def run():
    c=sql();done=settled();group=defaultdict(list);R11=defaultdict(list);native=[]
    h3=dict(source_rows('r03_b_doxygen_facts.tsv.gz'));rv=roots()
    for r in c.execute("select * from corpus where path like '%.html'"):
        if r['i'] in done:continue
        z=h3[int(r['pos'])];a=z['source_line_anchor'];b=z['end'];mp=linemap(r['repo'],r['blob']);keys=getlocids(a+'-'+b if b else a);assert keys and all(k in mp for k in keys)
        shown=' '.join(mp[k][0].strip() for k in keys);facts=(z['kind'],z['value'],shown)
        native.append((r['i'],r['repo'],r['path'],r['blob'],a,b,mp[a][1],facts,r['scope']))
    todo={(r['table'],r['physical']):r for r in records('r16_b2_R11_input.tsv.gz') if r['table']=='r11_a_generated_facts.tsv.gz' and r['owner']=='B'}
    for (tab,i),r in todo.items():
        ls=linemap(r['repo'],r['blob']);ids=getlocids(r['original_locations']);assert ids and all(z in ls for z in ids)
        for z in ids:
            idx=int(z[1:]);ks=['l'+str(n).zfill(5) for n in range(idx,idx+8)];full=' '.join(ls[k][0].strip() for k in ks if k in ls)
            # Recover a complete statement when an assertion or binding continues past the first historical source line.
            if ';' in full:full=full.split(';',1)[0]+';'
            kk=(r['original_kind'],r['exact_subject'],full)
            R11[tab,i].append((r['repo'],r['path'],r['blob'],z,z,ls[z][1],kk,''))
    def explain(row):
        repo,p,bl,a,b,phys,(kind,v,code),owner=row
        if kind in ('compile assertion','编译门禁'):
            cond=condition(code);expr=cond[1] if cond else v.removeprefix('该实例通过编译的必要断言 ');result=question(expr) or '固定旧模板要求这个条件在实例化时为真，读源形状、类型和该处作用域来判断。'
            return '编译门限',expr,result
        if kind in ('PTX spelling','PTX'):
            sp=v.split('；')[0];fam,ex=decode(sp,code);return '内联 PTX',sp,ex or '记录给定旧源中的指令拼写，目标产物、耗时和运行需独立证据。'
        if kind in ('CUDA operation','API','CUDA timing'):
            op=v.split('；')[0].removeprefix('调用 ');return 'CUDA API',op,runtime_note.get(op,'旧源出现该 API；实际实参或返回值按该行调用与错误路径核。')
        if kind=='CUDA launch':return '启动',v,'按该旧入口给出的 grid、block、动态 shared 与 stream 顺序恢复发射配置；没有设备实跑证明。'
        if kind=='绑定':return '关联类型',v,'按该固定嵌入头的原类型或模板形状解释，不继承新版类型选择。'
        return kind,v,'以固定嵌入源行中的实际参数和作用域为准。'
    def add(row):
        cat,x,msg=explain(row);repo,p,bl,a,b,line,orig,owner=row;k=cat,x,p,owner
        group[k].append((repo,p,bl,a,b,line,msg,orig));return pg+'#embedded-'+hash_text(repr(k))[:12]
    d1=[]
    for i,*r in native:
        d=add(tuple(r));d1.append((i,READ,d,r[0],rv[r[0]],r[1],r[2],r[3],r[4],r[5],r[6][2],'按同一固定 HTML 的原行标识与解码后的源语句重建；不绑定到不同修订的同名源码。'))
    d2=[]
    for (t,n),rr in R11.items():
        ds=[add(row) for row in rr];d2.append((t,n,'read',' | '.join(dict.fromkeys(ds)),','.join(row[3] for row in rr),'逐个历史 HTML 锚打开到真实嵌入源码并核原绑定/动作/条件。'))
    out=defaultdict(list)
    for (cat,v,p,owner),xs in sorted(group.items()):
        tag='embedded-'+hash_text(repr((cat,v,p,owner)))[:12];repo,pa,bl,a,b,n,msg,o=xs[0];src=url(repo,rv[repo],p,n,n)
        # A quoted instruction mention in a diagnostic does not establish assembly: the visible wording intentionally stays at the source/lexeme grade for such rows.
        out[cat].append('| <a id="'+tag+'"></a>'+htmlcode(v)+' | '+msg+' | '+htmlcode(owner or Path(p).stem)+'；Doxygen '+htmlcode(a)+' | [冻结 HTML 原片段]('+src+') |')
    blocks=['[返回指标/编译判断](target-selection.md) · [Wiki 入口](../../README.md#by-problem)']
    for cat,vs in sorted(out.items()):blocks+=['## '+cat,'<details>\n<summary>查看历史源文档中可实际复核的条件</summary>\n','| 绑定、调用或必要条件 | 使用含义 | 原范围 | 证据 |\n|---|---|---|---|\n'+'\n'.join(vs),'</details>']
    outpage(pg,'如何读定版 Doxygen 保存的旧 CUTLASS 实现','这里使用提交中的原始 HTML 文档和内部 lNNNNN 源行。它们有独立 blob 身份，不能仅凭原文件名断定等于当代 include 树。链接落在实际 HTML 物理行；内部行标识再定位到绑定、操作或断言。','\n\n'.join(blocks));patch('programming/cuda-cpp/target-selection.md',[('r16-embedded-source','### Doxygen 中的旧同名头能否证明当前模板行为\n\n按嵌入 HTML 的 blob、原行 id 与当时的参数读，另以当前 include/ 父锁作比较。[固定旧实现的条件](archived-cutlass-source-conditions.md)')])
    dump('r16_b2_embedded_members.tsv.gz','member status primary repo revision path blob embedded_start embedded_end HTML_line native_statement reason',d1);dump('r16_b2_R11_embedded.tsv.gz','table physical status primary exact_lines reason',d2);print(len(d1),len(d2),len(group))
if __name__=='__main__':run()
