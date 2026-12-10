from r16_b_common import *
from r16_b_release import ROLE,READ
from r16_b_gemm_fixtures import clean
C='reference-projects/flashinfer/3rdparty/cccl'
P='programming/ptx/wrapper-parameter-checks.md'
K='programming/cuda-cpp/launch-and-data-movement.md'
def rr(s):return s.replace('|','&#124;')
def run():
    c=connect();locks=roots();rv=locks[C];w=[];groups=defaultdict(list);targets=dict(enumerate(records('r03_b_target_actions.tsv.gz'),2));cc={s:dict(enumerate(records(f),2)) for s,f in [('doc','r03_b_cccl_ptx.tsv.gz'),('test','r03_b_cccl_ptx_tests.tsv.gz')]};routes={(r['source_kind'],r['physical']):r['primary'] for r in records('r15_b_release_cccl.tsv.gz')}
    for r in c.execute("select * from items where axis like '③%' and repo=? order by blob,n",(C,)):
        pa,bl,n,kind,phrase=r['path'],r['blob'],r['n'],r['kind'],r['phrase']
        ls=lines(C,bl)
        if r['op']=='合并到该指令重载/测试门禁':
            z=targets[r['pos']];tab,idx=z['canonical_evidence'].split(':');n=int(z['hit_line']);typ='test' if 'tests' in tab else 'doc';entry=cc[typ][int(idx)]
            if typ=='doc':
                if z['blob']!=entry['doc_blob'] or not int(entry['heading_line'])<=n<=int(entry['declaration_line']) or not set(z['target'].split(','))<=set(entry['doc_target_tokens'].split(',')):continue
                actual=entry['wrapper_symbol']+' '+entry['typed_arguments']+'; '+entry['doc_target_tokens'];prim=routes['overload',idx]
            else:
                if z['blob']!=entry['blob']:continue
                g=entry['target_guard'];raw=ls[n-1];near=' '.join(ls[max(0,n-1):n+17]);target=z['target']
                if not all(t.replace('SM_','SM_').upper() in (raw+' '+g).upper() for t in target.split(',')) or entry['wrapper'] not in near:continue
                actual=entry['wrapper']+' / '+entry['ptx_spelling']+' / '+g;prim=routes['compile-test',idx]
            w.append((r['i'],prim,ROLE,C,rv,pa,bl,n,actual,'该 R3 行仅再次索引同一重载的目标标记；文档版本与源码位置或同一测试 guard 已核到原签名。'))
        elif '/__ptx/instructions/generated/' in pa and kind=='compile assertion':
            pr=phrase.removeprefix('该实例通过编译的必要断言 ');s=ls[n-1].strip()
            if clean('static_assert('+pr+',') not in clean(s):continue
            eq=re.findall(r'(__\w+) == (\w+)',pr)
            if not eq or len({k for k,v in eq})!=1 or ' || '.join(k+' == '+v for k,v in eq)!=pr:continue
            context=' '.join(ls[max(0,n-32):n-1]);decls=list(re.finditer(r'\b(?:void|bool|_B\d+|_Type|::cuda::std::uint\d+_t)\s+([a-z][a-z0-9_]+)\s*\(([^{};]*?)\)\s*\{',context))
            if not decls:continue
            decl=decls[-1];signature=' '.join(decl[2].split());param=eq[0][0];vals=tuple(v for k,v in eq);key=(decl[1],param,vals)
            groups[key].append((r['i'],pa,bl,n,signature,pr))
        elif pa.endswith('cuda/annotated_ptr/access_property.pass.cpp') and kind=='compile assertion':
            pr=phrase.removeprefix('该实例通过编译的必要断言 ')
            if re.fullmatch(r'(?:alignof|sizeof)\(cuda::access_property(?:::(?:shared|global|persisting|normal|streaming))?\) == (?:1|8)',pr) and clean(pr) in clean(ls[n-1]):
                w.append((r['i'],K+'#access-property-size',READ,C,rv,pa,bl,n,pr,'固定标签或携值对象的具体大小/对齐。'))
        elif pa.startswith('thrust/testing/') and isinstance(n,int) and kind in ('C++ 调用的实参','模板选取/显式参数','测试/运行检验片段'):
            # Affirm both the configured custom system/tag and what its caller actually verifies.
            start=n-1
            while start>=max(0,n-24) and not re.search(r'^void Test\w+Dispatch(?:Implicit|Explicit)\(',ls[start]):start-=1
            if start<max(0,n-24):continue
            stop=next((j for j in range(start+1,min(len(ls),start+26)) if ls[j].strip()=='}'),None)
            if stop is None or n-1>stop:continue
            body=' '.join(ls[start:stop]);before=' '.join(ls[max(0,start-17):start])
            if 'my_system sys' in body and 'sys.is_valid()' in body and 'validate_dispatch()' in before:
                evid='自定义显式执行策略的 validate_dispatch 与 sys.is_valid 检查'
            elif 'retag<my_tag>' in body and '13, vec.front()' in body and re.search(r'=\s*13;',before):
                evid='隐式 iterator tag、重载写入 13 和同一测试的 sentinel 断言'
            else:continue
            w.append((r['i'],K+'#thrust-overload-check',ROLE,C,rv,pa,bl,n,ls[n-1].strip(),evid+'；仅为分发见证，未据此登记算法数值结果或测时。'))
    append(K,'access-property-size','把每个 access_property 标签存成一个运行时对象需要多少字节','在 CCCL 的固定测试中，shared、global、persisting、normal、streaming 五个标签各 sizeof=1、alignof=1，能携带属性的 cuda::access_property 对象则 sizeof=8、alignof=8。按 object 保存 32 项要预留 256 B，不能按 32 个空标签估算。标签对 cache 的实际效果还取决于访问和硬件。['+'固定断言]('+url(C,rv,'libcudacxx/test/libcudacxx/cuda/annotated_ptr/access_property.pass.cpp',38,55)+')')
    append(K,'thrust-overload-check','Thrust 测试返回 13 或 sys.is_valid()，验证了什么','显式执行策略测试向算法传 my_system，替代重载调用 validate_dispatch，随后 sys.is_valid() 应为真。隐式版本给迭代器加 my_tag；替代重载会在目标位置写 13，调用者用 vec.front() 的 13 检查是否走到了这条重载。partition 的正确性要另用可分的真实序列和返回的分界迭代器验证。输入 [1,2,1,1,2] 按偶数分区，应有两个元素在分界之前。['+'显式与隐式分发]('+url(C,rv,'thrust/testing/partition.cu',925,995)+') · [算法结果与 split 位置]('+url(C,rv,'thrust/testing/partition.cu',26,52)+')')
    report=['# CUDA PTX wrapper 的限定参数','先按指令家族、参数名以及完整 C++ 签名识别重载。相同符号能因 rank、地址空间、输入格式和 ISA 版本选中不同实现。下表只解释其列出的这一个编译断言；同一重载的 target/ISA guard、其他参数类型、同步协议仍应分别检查。比如 cta_group 只接收 1 或 2，不说明任意设备都能发射任意双 CTA 指令。','[完整家族与 ISA 门禁](instruction-wrappers.md) · [Wiki 入口](../../README.md#by-problem)','| wrapper | 实参 | 准入枚举 | 约束示例 |\n|---|---|---|---|']
    for (op,arg,vals),xs in sorted(groups.items()):
        tag='allow-'+hash_text(repr((op,arg,vals)))[:12];i,pa,bl,n,sig,pr=xs[0]
        report[-1]+=f'\n| <a id="{tag}"></a>`{op}` | `{arg}` | '+', '.join(vals)+f' | [形参和断言]({url(C,rv,pa,max(1,n-16),n+4)}) |'
        w.extend((i,P+'#'+tag,READ,C,rv,pa,bl,n,signature,pr) for i,pa,bl,n,signature,pr in xs)
    (W/P).write_text('\n\n'.join(report)+'\n');append('programming/ptx/instruction-wrappers.md','typed-modifiers','wrapper 名相同，哪个修饰符仍会被拒绝','编译器先按地址空间、形参和 tag 选重载，再检查 cta_group、scope、kind、sem 或 reduce op 的枚举。[按 wrapper 的具体参数核准入值](wrapper-parameter-checks.md)')
    dump('r16_b_cccl_review.tsv.gz','member primary status repo rev path blob line witnessed_scope reason',w);print('members',len(w),'groups',len(groups))
if __name__=='__main__':run()
