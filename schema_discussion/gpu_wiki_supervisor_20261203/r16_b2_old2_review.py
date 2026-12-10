from r16_b2_old_review import spans
from r16_b2_core import *
from r16_a2_core import original,OLD,ref
from r16_b2_ptx import decode
from posixpath import relpath
import itertools
device={'add':'两输入相加，cc 产生进位，addc 可消费进位。','addc':'相加并消费进位。','sub':'两输入相减，cc 产生借位条件。','subc':'相减并消费前面的借位。','mul':'乘积按 lo/hi/wide 或浮点类型写目的。','mad':'对指定宽度的乘积再加第三项。','fma':'融合乘加，按目的类型及舍入模式舍入一次。','div':'商写目的，按 signed/unsigned 或浮点模式解释。','rem':'余数写目的。','min':'按该类型取较小值，NaN 行为受修饰影响。','max':'按该类型取较大值，NaN 行为受修饰影响。','neg':'取相反数。','abs':'取绝对值。','popc':'统计置一位数。','clz':'统计前导零。','brev':'反转位序。','bfind':'查找最高有效的特殊位，规则依符号类型。','dp4a':'用打包四字节求内积并加 32 位累加器。','dp2a':'选择指示半部的两个打包值做内积并累加。','ex2':'计算指定精度的 2 的幂。','lg2':'计算指定精度的以 2 为底的对数。','sqrt':'按规定精度求平方根。','rsqrt':'求倒平方根。','rcp':'求倒数。','sin':'近似正弦。','cos':'近似余弦。','tanh':'按规定精度求双曲正切。','selp':'依据谓词选两个数据项之一。','slct':'依据控制输入的符号选项。','and':'逐位 AND。','or':'逐位 OR。','xor':'逐位 XOR。','not':'逐位取反。','cnot':'输入为零时返回 1，否则返回 0。','shl':'左移并补零。','shr':'右移，有符号与无符号填充不同。','shf':'组合两个源字，再按 wrap 或 clamp 的移位数取出一个字。','mov':'移动位表示；不做数值转换。','ld':'从指定地址空间读取，返回类型及向量长度由后缀决定。','st':'向指定地址空间写所列标量或向量。','barrier':'按 ID、参与数和同步/到达形式处理 CTA barrier。','membar':'以指定作用域建立前后访存的次序。','fence':'按指定次序、scope 或 proxy 建立可见性。','atom':'原子改写一个地址并返回旧值；CAS 还需比较值。','red':'按选定操作将数据原子归并到地址，不向调用者返回旧值。','setp':'比较输入并写谓词；浮点 unordered、NaN 限定由操作选择。','bra':'分支到指定标签，可由谓词保护。','match':'比较参与 warp lane 数据，返回匹配 mask 及相应谓词。','activemask':'返回当前活跃 lane 的 bitset。','wmma':'按 warp 协作的 WMMA 形状与寄存器组加载、MMA 或写回。','bar':'sync/arrive/red 分别控制等待、到达及谓词归约。'}
lines_rx=re.compile(r'(?:^|[;"\n])\s*(?:@!?%?\w+\s+)?([a-z][a-z0-9]*(?:\.[a-zA-Z0-9_:]+)+)\s+([^;\n"]{1,245});',re.M)
def representation(source):
    # Ignore comments and prose, only undistorted original statements. Placeholder examples remain explicitly examples.
    source='\n'.join(ln.split('//')[0] for ln in source.splitlines());out=[]
    for m in lines_rx.finditer(source):
        op,args=m.groups();fam=op.split('.')[0];a=' '.join(args.split())
        if fam not in device:
            try:kind,sem=decode(op,op+' '+a+';')
            except (TypeError,ValueError):continue
            if not sem or fam not in ('mma','wgmma','tcgen05','prmt','lop3','cvt','shfl','elect','redux','vote','bfe','isspacep','mapa','prefetch','setmaxnreg','mbarrier','cp','ldmatrix','stmatrix'):continue
        else:sem=device[fam]
        out.append((op,a,sem))
    return out
def cj(s):return '<code>'+html.escape(s).replace('|','&#124;').replace('[','&#91;').replace(']','&#93;')+'</code>'
def getv(a,b,repo,path,lookup):
    origin0=POOL/repo;vr=roots()[repo];c=subprocess.run(['git','-C',origin0,'rev-parse','--verify',vr+':'+path],capture_output=True,text=True)
    if c.returncode:return None
    data=lines(repo,c.stdout.strip());m=next((j for j,v in enumerate(data) if re.search(lookup,v,re.I) and j>4),None)
    if m is None:return None
    lo,hi=max(1,m-1),min(len(data),m+7);return (repo,vr,path,c.stdout.strip(),lo,hi,hash_text('\n'.join(data[lo-1:hi])),url(repo,vr,path,lo,hi).replace('//blob/','/blob/').replace('.md#','.md?plain=1#'))
def run(third=False):
    batch='3' if third else '2';size=1474 if third else 1940
    rs={int(r['r13_line']):r for r in records('r16_a2_old_B_handoff'+batch+'.tsv.gz')};prev={int(r['r13_line']) for r in records('r16_a2_old_B_handoff.tsv.gz')};assert not prev&set(rs) and len(rs)==size
    if third:assert set(rs).isdisjoint(int(r['r13_line']) for r in records('r16_a2_old_B_handoff2.tsv.gz'))
    extras={int(r['id']):r['specific'] for r in records('r16_b2_old'+batch+'_extra.tsv')};sections=defaultdict(list);assigned={};out=[];witness=[];asm_proof=[];evidence=[];nref={}
    file0=D/('r16_b2_old'+batch+'_native_sources.txt')
    if file0.exists():
        for x in file0.read_text().splitlines():
            nums,repo,p,pat=x.split('|')
            for i in map(int,nums.split(',')):
                v=getv(0,0,repo,p,pat)
                assert v,(i,repo,p,pat);nref.setdefault(i,[]).append(v);evidence.append((i,*v))
    role=set(spans('12668,12690,13078,13108-13110,13128-13130,13181,13271,13335,13471,13485,13660,13795,13829,13935,19491,19570,19621,19640,19769,19880,19939,19980,20368,20468,20513,20893,20896,21004,21340,21451-21452,21927-21930,22187-22192,22231,22242,22252,22270,22278,22280,22307,22332,22345,22357,22369,22382,23133-23134,23196'))
    scoped={22372,13024} # Standalone excluded front-end examples with no other selected programming material in that cell.
    if third:
        role=set(spans('11544,11546,11603,12130,12160,14033,14152,14171-14176,14205,14422,14481,14548,14589,14590,14678,14679,14765,14771-14774,14808,14828-14829,14855-14860,14876,14881,14889,14930,14996,15007,15089,15108-15114,15208,15323,15329,15367,15397,18146,18306-18308,18423-18424,18586-18592,18612'))
        scoped=set(spans('15296-15298'))
    for ln in (D/('r16_b2_old'+batch+'_decisions.txt')).read_text().splitlines():
        if ln.startswith('@'):pg=ln[1:];continue
        pick,title,body=ln.split('|',2);ids=[i for i in spans(pick) if i in rs];assert ids and not any(i in assigned for i in ids);key=ids[0];tag='arch-case-'+hash_text(str(key)+title)[:12];dest=pg+'#'+tag;paths=defaultdict(list);instr=defaultdict(list)
        for i in ids:
            assigned[i]=key;r=rs[i];p=r['path'];a=int(r['first']);b=int(r['last']);bl,ss=original('@old',OLD,p);src='\n'.join(ss[a-1:b]);dig=hash_text(src);assert r['blob']==bl and r['sha256']==dig
            st=READ
            if i in scoped:st=OUT
            elif i in role or re.fullmatch(r'[\s*#>]*(?:[A-Za-z0-9 ,()/_–—.-]+)[:：][\s*]*',src) and len(src.split())<16:st=ROLE
            if r['shape']=='代码围栏内分片' and (19395<=i<=20021 or i in (13100,13101,22349) or third):
                for op,ar,sem in representation(src):instr[op,ar,sem].append((i,p,a,b));asm_proof.append((i,op,ar,sem,bl,a,b,dig,dest))
            reason= ('独立前端代码/接口超出编程范围；没有把该行实现当作另一个前端的代码。' if st==OUT else '旧作者导航、题序、图表标签或研究定位，在同章相关技术问题保留来源。' if st==ROLE else '按原段、所在例与消费条件回查；具名正文回答“'+title+'”。原模型数字归原作者，独立演算或静态汇编另标。')
            out.append((i,st,dest if st!=OUT else '',reason,dig));witness.append((i,p,bl,a,b,dig,key,st,dest,ref('@old',OLD,p,a,b)));paths[p].append((a,b))
        refs=['[旧章 '+Path(p).stem+' L'+str(min(a for a,b in z))+'–'+str(max(b for a,b in z))+']('+ref('@old',OLD,p,min(a for a,b in z),max(b for a,b in z))+')' for p,z in paths.items()]
        refs+=['[固定源码 '+basename(v[2])+' L'+str(v[4])+']('+v[-1]+')' for v in nref.get(key,())]
        content=['### '+title,body+(' '+extras[key] if key in extras else ''),' · '.join(refs)]
        if instr:
            so=['| 指令与原操作数 | 输入、结果或作用域 | 原例 |','|---|---|---|']
            for (op,ar,sem),z in instr.items():
                i,p,a,b=z[0];so.append('| '+cj(op+' '+ar)+' | '+sem+' | [L'+str(a)+']('+ref('@old',OLD,p,a,b)+') |')
            content+=['<details>\n<summary>该问题的原指令与操作数</summary>\n','\n'.join(so),'</details>']
        sections[pg].append((tag,'\n\n'.join(content)))
    assert set(assigned)==set(rs)
    for p,vals in sections.items():patch(p,vals)
    dump('r16_b2_old_A_handoff'+batch+'.tsv.gz','r13_line status primary reason source_sha256',sorted(out));dump('r16_b2_old'+batch+'_physical.tsv.gz','r13_line path blob first last sha256 fact status primary original',sorted(witness));dump('r16_b2_old'+batch+'_native.tsv','fact repo revision path blob first last source_sha256 url',evidence);dump('r16_b2_old'+batch+'_instruction_sites.tsv.gz','r13_line instruction operands meaning blob first last sha256 primary',asm_proof);print(len(assigned),sum(map(len,sections.values())),len(asm_proof),len(evidence),Counter(r[1] for r in out))
from os.path import basename
if __name__=='__main__':run()
