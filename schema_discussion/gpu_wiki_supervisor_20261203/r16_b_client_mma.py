from r16_b_common import *
from r16_b_gemm_fixtures import clean
from r16_b_release import READ
pg='programming/cute-cpp/warp-mma-registers.md'
def run():
    c=connect();locks=roots();rights={(r['repo'],r['path']):r['file_license'] for r in records('r15_b_release_source_positions.tsv.gz') if 'mma_sm120' in r['path']};pats=defaultdict(list);out=[]
    for repo,pa,bl in c.execute("select distinct repo,path,blob from items where axis like '③%' and (path like '%/arch/mma_sm120.hpp' or path like '%/arch/mma_sm120_sparse.hpp')"):
        if not valid_license(rights.get((repo,pa),'')):continue
        rows=defaultdict(list)
        for r in c.execute("select * from items where repo=? and blob=? and axis like '③%' and n>0 and n!=''",(repo,bl)):rows[r['n']].append(r)
        ls=lines(repo,bl)
        for j,s in enumerate(ls):
            m=re.fullmatch(r'struct (SM120_(?:SPARSE_)?16x8x(?:32|64)_TN)<(\w+),\s*(\w+),\s*(\w+)>',s.strip())
            if not m:continue
            family,a,b,acc=m.groups();hi=next((k for k in range(j+1,min(len(ls),j+70)) if ls[k].startswith('};')),None)
            if not hi:continue
            block='\n'.join(ls[j:hi+1]);opcode=re.search(r'"(mma\.sync\.[\w:.]+)\s',block);guard=re.search(r'\#if defined\((CUTE_\w+)\)',block)
            if not opcode or not guard:continue
            fs={};members=[]
            for k in range(j+1,hi+1):
                d=re.fullmatch(r'\s*using ([ABCDE])Registers\s*=\s*(\w+)\[(\d+)\];',ls[k])
                if d:
                    par=d[1]+'Registers';v=f'{d[2]}[{d[3]}]';fs[d[1]]=v
                    members.extend((r['i'],k+1,par+'='+v) for r in rows[k+1] if r['kind']=='编译期类型绑定' and clean(r['phrase'])==par+'→'+v)
                if opcode[1] in ls[k]:
                    members.extend((r['i'],k+1,opcode[1]) for r in rows[k+1] if r['kind']=='PTX spelling' and r['phrase'].split('；')[0]==opcode[1])
            if not set('ABCD')<=fs.keys():continue
            key=family,a,acc,guard[1],tuple(fs.get(k,'—') for k in 'ABCDE');pats[key].append((b,repo,pa,bl,j+1,hi+1,members,opcode[1]))
    tbl=['| atom | 输入 A | 原特化中的 B | 累加 | A / B / C / D / E 每 lane 寄存器 | 启用宏与原件 |','|---|---|---|---|---|---|']
    for key,xs in sorted(pats.items()):
        fam,a,acc,guard,fs=key;t='client-'+hash_text(repr(key))[:12];bset=sorted(set(x[0] for x in xs));(_,repo,pa,bl,lo,hi,_,_)=sorted(xs,key=lambda x:x[1]!='reference-projects/cutlass')[0]
        tbl.append(f'| <a id="{t}"></a>{fam} | {a} | '+', '.join(bset)+f' | {acc} | '+' / '.join(fs)+f' | [{guard}]({url(repo,locks[repo],pa,lo,hi)}) |')
        for b,repo,pa,bl,lo,hi,ms,opcode in xs:
            out.extend((i,pg+'#'+t,READ,repo,locks[repo],pa,bl,n,f'{fam}<{a},{b},{acc}>: {arg}; {opcode}') for i,n,arg in ms)
    append(pg,'sm120-dense-sparse','SM120 的同一输入类型换成稀疏形式，哪一侧的寄存器数变了','SM120 的 16×8×32 稠密与 16×8×64 稀疏 TN atom 使用完整 A/B 有序类型对选择模板。以 E2M1×E2M1→FP32 为例，A 仍为四个 u32，B 从两个增至四个 u32，另需一个 u32 的有序稀疏元数据 E；C 和 D 各四个 float。这个接口暴露的 per-lane 参数与 kernel 的总寄存器占用分开。表只收固定源码中确有对应内联汇编的实例。\n\n'+'\n'.join(tbl))
    dump('r16_b_client_mma.tsv.gz','member primary status repo revision path blob line reason',out);print(len(pats),len(out))
if __name__=='__main__':run()
