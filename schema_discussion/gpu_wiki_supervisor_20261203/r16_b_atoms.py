from r16_b_common import *
from bisect import bisect_right
from r16_b_gemm_fixtures import clean
H='programming/cute-cpp/hopper-mma-operands.md'
L='programming/cute-cpp/warp-mma-registers.md'
def run():
    c=connect();locks=roots();rights={(r['repo'],r['path']):r['file_license'] for r in records('r15_b_release_source_positions.tsv.gz') if '/cute/arch/' in r['path']}
    members=[];abis=defaultdict(list);branches=defaultdict(list)
    for repo,pa,bl in c.execute("select distinct repo,path,blob from items where axis like '③%' and path like '%/cute/arch/mma_sm%'"):
        if not valid_license(rights.get((repo,pa),'')):continue
        ls=lines(repo,bl);items=list(c.execute("select i,n,e,kind,phrase from items where repo=? and blob=? and axis like '③%' and n>0 and n!=''",(repo,bl)))
        coords=defaultdict(list)
        for r in items:coords[r['n']].append(r)
        fn=Path(pa).name
        if re.fullmatch(r'mma_sm(?:70|75|80|89)(?:_sparse)?\.hpp',fn):
            for j,s in enumerate(ls):
                cl=re.match(r'\s*struct (SM(?:70|75|80|89)_\w+)',s)
                if not cl:continue
                end=next((k for k in range(j+1,min(len(ls),j+160)) if ls[k].startswith('};')),None)
                if end is None:continue
                pars={};registers=[];opcodes=[]
                for k in range(j+1,end):
                    if m:=re.match(r'\s*using ([ABCDE])Registers\s*=\s*(\w+)\[(\d+)\];',ls[k]):
                        pars[m[1]]=m[2]+'['+m[3]+']';registers.append((k+1,m[1],pars[m[1]]))
                    if m:=re.search(r'"(mma\.(?:sync|sp)[\w.]+)',ls[k]):opcodes.append(m[1])
                # Different opcode variants and lane shapes are kept as separate forms.
                if not set('ABCD')<=set(pars) or not opcodes:continue
                tag='atom-'+cl[1].lower().replace('_','-');key=(cl[1],tuple(pars.get(k,'—') for k in 'ABCD E' if k!=' '),tuple(dict.fromkeys(opcodes)))
                abis[key].append((repo,pa,j+1,end+1))
                for n,k,v in registers:
                    for r in coords[n]:
                        if r['kind']=='编译期类型绑定' and clean(r['phrase'])==k+'Registers→'+v:members.append((r['i'],L+'#'+tag,repo,locks[repo],pa,bl,n,cl[1],k+'Registers = '+v))
            continue
        if 'mma_sm90_gmma' in fn:
            for n,rs in coords.items():
                if 'static_assert(tnspA == GMMA::Major::K' not in ls[n-1]:continue
                block='\n'.join(ls[max(0,n-23):n]);m=re.findall(r'struct\s+(\w+_RS(?:_\w+)?)\b',block)
                if not m or not re.search(r'using ARegisters\s*=\s*uint32_t\[4\]',block):continue
                for r in rs:
                    if r['kind']=='compile assertion' and clean(r['phrase']).endswith('tnspA==GMMA::Major::K'):members.append((r['i'],H+'#register-a-major',repo,locks[repo],pa,bl,n,m[-1],'tnspA == GMMA::Major::K'))
            continue
        if fn!='mma_sm90.hpp':continue
        f=cc=aa=bb='';branchstart=0;block_idx=[];family=None
        def flush():
            if not family:return
            last=max(family['points'],default=branchstart)
            k=family['K'];guard=family['g'];refs=family['points']
            if not (family['N'] and k and refs):return
            key=(f,cc,aa,bb,k,tuple(sorted(guard)))
            branches[key].append((repo,pa,branchstart,last))
            for n,pr in refs.items():
                for r in coords[n]:
                    if r['kind']=='compile assertion' and clean(r['phrase']).endswith(clean(pr)):
                        tag='select-'+hash_text(repr(key))[:12];members.append((r['i'],H+'#'+tag,repo,locks[repo],pa,bl,n,' / '.join((f,cc,aa,bb)),pr))
        for j,s in enumerate(ls,1):
            if m:=re.match(r'\s*(ss_op_selector(?:_sparse)?|rs_op_selector(?:_sparse)?)\(\)',s):
                flush();f=m[1];cc=aa=bb='';family=None;continue
            if m:=re.search(r'if constexpr \(is_same_v<ElementC,\s*(\w+)>\)',s):
                flush();cc=m[1];aa=bb='';family=None;continue
            if m:=re.search(r'if constexpr \(is_same_v<ElementA,\s*(\w+)> && is_same_v<ElementB,\s*(\w+)>\)',s):
                flush();aa,bb=m.groups();branchstart=j;family={'points':{},'K':0,'g':set(),'N':False};continue
            if not f:continue
            if not (m:=re.search(r'static_assert\((.*?),\s*"',s)):continue
            pr=m[1]
            if not family:
                if pr in ('rank(TileShape_MNK{}) == 3','is_static<TileShape_MNK>::value','size<0>(TileShape_MNK{}) % 64 == 0') or f.startswith('rs_') and pr=='MajorA == GMMA::Major::K':
                    for r in coords[j]:
                        if r['kind']=='compile assertion' and clean(r['phrase']).endswith(clean(pr)):members.append((r['i'],H+'#selector-shape',repo,locks[repo],pa,bl,j,f,pr))
                continue
            if m:=re.fullmatch(r'size<2>\(TileShape_MNK\{\}\) % (\d+) == 0',pr):family['K']=int(m[1])
            elif m:=re.fullmatch(r'Major([AB]) == GMMA::Major::K',pr):family['g'].add(m[1])
            elif pr=='Tile_N % 8 == 0':family['N']=True
            else:continue
            family['points'][j]=pr
        flush()
    tagcount=Counter(k[0] for k in abis)
    allowed={k for k in abis if tagcount[k[0]]==1}
    # Conflicting historical declarations cannot be represented by a shared row.
    skipped={L+'#atom-'+key[0].lower().replace('_','-') for key in abis if key not in allowed}
    members=[v for v in members if v[1] not in skipped]
    text=['# 按 warp MMA 的类型取得每个 lane 的操作数寄存器','下表给 atom 接口每 lane 导入和返回的 C++ 数组类型。A/B 是乘数，C 是累加输入，D 是输出，稀疏形式若有 E 则是元数据。uint32_t 常作为打包容器，不能把一个寄存器误当作一个输入元素。比如 SM80 的 16×8×16 FP16 输入、FP32 累加，A 需四个 32 位字，B 两个，C 和 D 分别为四个 float。表中枚举的是固定 wrapper 的内联汇编形式与参数，不提供动态执行、延迟或内核寄存器分配数。','[Hopper 的 SS/RS 与 warpgroup 接口](hopper-mma-operands.md#accumulator) · [Wiki 入口](../../README.md#by-problem)']
    for arch in sorted({k[0].split('_')[0] for k in allowed}):
        rr=['| atom / 布局 | A | B | C | D | E | 原汇编与接口 |','|---|---|---|---|---|---|---|']
        for k in sorted(q for q in allowed if q[0].startswith(arch+'_')):
            rn,pa,a,b=sorted(abis[k],key=lambda z:z[0]!='reference-projects/cutlass')[0];name,parts,ops=k;tag='atom-'+name.lower().replace('_','-');link=url(rn,locks[rn],pa,a,b)
            rr.append('| <a id="'+tag+'"></a>`'+name+'` | '+' | '.join('`'+t+'`' for t in parts)+' | ['+', '.join(ops)+']('+link+') |')
        text+=['## '+arch,'\n'.join(rr)]
    (W/L).write_text('\n\n'.join(text)+'\n')
    append(H,'register-a-major','四个 32 位源寄存器能否沿 MN-major 供给 A','在这些可设 tnspA 的 SM90 RS atom 中，A 来自每 lane 的四个 32 位字，源码要求 tnspA 为 GMMA::Major::K。切换到 MN-major 即使元素总数和寄存器个数不变也会拒绝。SS 路径从共享内存描述符获得 A，应查它自己的元素类型和 selector。例：64×8×16 F16 的 RS 与 SS 可以从同一头对照。[RS 参数与断言](https://github.com/NVIDIA/cutlass/blob/'+rev+'/include/cute/arch/mma_sm90_gmma.hpp#L177-L194) · [warp MMA 的每 lane 参数](warp-mma-registers.md)')
    append(H,'selector-shape','SM90 selector 的输入 tile 可否动态决定 M','固定 SS/RS 与稀疏 selector 均使用静态 rank-3 的 TileShape_MNK，M 须为 64 的倍数，RS 还要求寄存器 A 的 major 为 K。M=96 无法进入这些 selector 的合法实例；M=128 通过这道门后，还要核 N、K 与对应的数据类型。K 的步长取决于乘数和稀疏性。[SS 入口](https://github.com/NVIDIA/cutlass/blob/'+rev+'/include/cute/arch/mma_sm90.hpp#L355-L381) · [RS 入口](https://github.com/NVIDIA/cutlass/blob/'+rev+'/include/cute/arch/mma_sm90.hpp#L4845-L4874)')
    rs=['| 固定 selector | 累加 | A × B | K tile 整除量 | 分支内另要求 K-major | 原分派 |','|---|---|---|---|---|---|']
    for k,values in sorted(branches.items()):
        f,cc,aa,bb,kk,guard=k;rn,pa,a,b=sorted(values,key=lambda z:z[0]!='reference-projects/cutlass')[0]
        rs.append(f'| <a id="select-{hash_text(repr(k))[:12]}"></a>{f} | {cc} | {aa} × {bb} | {kk} | {", ".join(guard) or "本分支未另加"} | [类型与 N 选择]({url(rn,locks[rn],pa,a,b)}) |')
    append(H,'selector-dtype','更换精度或稀疏性时怎样重算 K 粒度与 major','选择器先按累加类型及 A、B 的有序类型对选分支，再据 N 的可整除宽度挑 atom；这里最小 N 步长均为 8，扩展形状宏会改变可选的较宽 atom。以普通 SS 为例，FP16×FP16→FP16 的 K=16 可通过 K 门，而 FP8×FP8→FP16 需 K 为 32 的倍数并要求 A/B K-major。下表“分支内另要求”叠加在入口条件上。\n\n'+'\n'.join(rs))
    dump('r16_b_mma_facts.tsv.gz','member primary repo revision path blob line scope verified_condition',members);print('legacy',len(allowed),'branch',len(branches),'physical',len(members))
if __name__=='__main__':run()
