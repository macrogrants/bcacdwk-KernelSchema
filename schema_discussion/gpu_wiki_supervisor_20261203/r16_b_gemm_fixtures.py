"""Decode the complete legacy Gemm template and exact TestAllGemm invocation. Group only simultaneous geometry choices."""
from r16_b_common import *
from collections import namedtuple
from bisect import bisect_left,bisect_right
pg='programming/cute-cpp/warp-gemm-test-cases.md'
cut='reference-projects/cutlass'
def split_args(s):
    fields=[]; depth=0;lo=0
    for n,c in enumerate(s):
        if c=='<':depth+=1
        if c=='>':depth-=1
        if c==',' and depth==0:fields.append(s[lo:n]);lo=n+1
    if depth:return []
    return [*fields,s[lo:]]
def clean(s):return re.sub(r'\s+','',s)
def brief(s):
    for a,b in [('cutlass::',''),('gemm::',''),('threadblock::',''),('epilogue::thread::',''),('arch::',''),('layout::',''),('GemmShape',''),('ColumnMajor','C'),('RowMajor','R')]:s=s.replace(a,b)
    return s
scope=re.compile(r'^\s*(?:TEST|CUTLASS_TEST_L\d)\s*\(\s*(\w+)\s*,\s*(\w+)')
def run():
    c=connect();revs=roots();rights={(r['repo'],r['path']):r['file_license'] for r in records('r15_b_release_source_positions.tsv.gz') if 'test/unit/gemm/'in r['path']}
    files=c.execute("select distinct repo,path,blob from items where axis like '③%' and path like 'test/unit/gemm/device/%.cu' and (repo like '%cutlass' or repo=?)",(cut,)).fetchall()
    cases=defaultdict(list);harness={};members=[]
    for repo,path,bl in files:
        if not valid_license(rights.get((repo,path),'')):continue
        ls=lines(repo,bl)
        if not any('#include "testbed.h"' in l for l in ls):continue
        hpath=path.rsplit('/',1)[0]+'/testbed.h';oid=subprocess.run(['git','-C',str(POOL/repo),'rev-parse',revs[repo]+':'+hpath],capture_output=True,text=True)
        if oid.returncode:continue
        hdr=oid.stdout.strip()
        # Different versions must meet the same observable harness contract.
        if (repo,hdr) not in harness:
            ht='\n'.join(lines(repo,hdr));harness[repo,hdr]=all(x in ht for x in ['TestAllGemmBasic','if (!sufficient())','return true;','compare_reference','bool TestAllGemm()','problem_size_k[]','kSplitKSerial'])
        if not harness[repo,hdr]:continue
        rows=list(c.execute("select i,n,e,kind,phrase from items where repo=? and blob=? and axis like '③%' and n != '' order by n",(repo,bl)))
        nums=[r['n'] for r in rows]
        for idx,line in enumerate(ls):
            m=scope.match(line)
            if not m:continue
            n=idx;depth=0;opened=False;parts=[]
            for n in range(idx,min(len(ls),idx+130)):
                s=ls[n].split('//')[0];parts.append(s);depth+=s.count('{')-s.count('}');opened|='{' in s
                if opened and depth==0:break
            if not opened or depth:continue
            body=re.sub(r'/\*.*?\*/','', '\n'.join(parts),flags=re.S);body=body.partition('{')[2].rsplit('}',1)[0]
            if re.search(r'#|\b(?:if|for|while)\s*\(',body):continue
            alias={};decls=list(re.finditer(r'\busing\s+(\w+)\s*=\s*(.*?);',body,re.S))
            for a in decls:
                val=clean(a[2]);val=re.sub(r'\b[A-Za-z_]\w*\b',lambda x:alias.get(x[0],x[0]),val);alias[a[1]]=val
            if not (g:=re.fullmatch(r'(?:cutlass::)?gemm::device::Gemm<(.*)>',alias.get('Gemm',''))):continue
            rest=clean(re.sub(r'\busing\s+\w+\s*=\s*.*?;','',body,flags=re.S));match=re.fullmatch(r'EXPECT_TRUE\(test::gemm::device::(TestAllGemm(?:Basic)?)<Gemm>\(\)\);',rest)
            if not match:continue
            args=split_args(g[1]);tup=re.compile(r'(?:(?:cutlass|gemm)::)*GemmShape<(\d+),(\d+),(\d+)>')
            if len(args)<12 or len(args)>19 or not all(tup.fullmatch(v) for v in args[9:12]):continue
            geom=tuple('×'.join(tup.fullmatch(x).groups()) for x in args[9:12])
            # The public formula is for factual operands, instruction/CTA/warp geometry and test scope.
            # Restrict extras to the actually represented set; nonstandard epilogue, Swizzle or Operator are kept by their own signatures.
            conf=tuple(args[:9]+args[12:])
            if len(str(conf))>800:continue
            guard=tuple(x.strip() for x in ls[:idx] if re.match(r'^#(?:if|endif|else)',x))
            guard=';'.join(guard[-5:])
            key=(conf,match[1],hdr,guard)
            between=[r for r in rows[bisect_left(nums,idx+1):bisect_right(nums,n+1)] if type(r['e']) is int and r['e']<=n+1]
            if not between:continue
            cases[key].append((repo,path,bl,idx+1,n+1,m[1],m[2],geom,between,hpath,guard))
    data=['# CUTLASS warp GEMM 的类型、tile 与测试边界','选择旧架构实现时，先固定 A/B 类型和布局、累加和输出、数学算子，再核 CTA、warp 和指令三层形状是否来自同一实例。下表每组三个 tile 的次序为 CTA / warp / instruction。R 为 row-major，C 为 column-major。未显式传入的尾参数沿该提交 Gemm 模板的默认值。每行描述固定源用例给出的模板与测试入口，运行结果需要同一构建的测试报告。','[返回 CuTe 集合操作](selecting-a-collective.md#test-name) · [Wiki 入口](../../README.md#by-problem)']
    buckets=defaultdict(list);witness=[]
    for (conf,runner,hdr,guard),xs in cases.items():
        # Keep one bounded row for each truly distinct operator/configuration; avoid multiplying source duplicates.
        geomset=sorted({x[7] for x in xs});tag='case-'+hash_text(repr((conf,runner,hdr,guard)))[:12];fac=conf[:9];extras=conf[9:];arch=brief(fac[8]);rules=[brief(v) for v in extras];url0=url(xs[0][0],revs[xs[0][0]],xs[0][1],xs[0][3],xs[0][4])
        signature=' / '.join(brief(fac[i])+' '+brief(fac[i+1]) for i in (0,2,4))+' / '+brief(fac[6]);gstr='；'.join(' / '.join(g) for g in geomset)
        tail='，'.join(rules) if rules else '该版默认';text=f'| <a id="{tag}"></a>{signature} | {brief(fac[7])} | {gstr} | `{tail}` | [{runner} · {xs[0][0].split("/")[-1]} {revs[xs[0][0]][:8]}]({url0}) |'
        buckets[arch].append(text)
        for repo,path,bl,a,b,suite,case,geo,rows0,hp,guard0 in xs:
            for r in rows0:
                if r['kind'] not in ('编译期类型绑定','编译期类型门类','配置常量','测试/运行检验片段','显式特化参数','test declaration','模板选取/显式参数'):continue
                if r['kind']=='配置常量':continue
                witness.append((r['i'],pg+'#'+tag,repo,revs[repo],path,bl,r['n'],r['e'],suite,case,runner,hp,hdr,guard0,repr(geo),str(conf)))
    for arch,rows0 in sorted(buckets.items()):
        data+=[f'## {arch}', '<details>\n<summary>查看相同架构下的类型、成组 tile 和测试入口</summary>\n','| A / B / C输出 / 累加 | 操作类 | 同实例三层形状 M×N×K | 显式尾参数：epilogue、swizzle、stage、对齐及算子按模板顺序 | 原用例 |\n|---|---|---|---|---|\n'+'\n'.join(sorted(rows0)),'</details>']
    (W/pg).write_text('\n\n'.join(data)+'\n');dump('r16_b_fixture_facts.tsv.gz','member primary repo rev path blob start end suite case runner harness_path harness_blob preprocessor_context CTA_warp_instruction all_non_geometry_template_arguments',witness)
    print('fixture_groups',len(cases), 'members',len(witness),'archs',len(buckets),'bytes',(W/pg).stat().st_size)
    append('programming/cute-cpp/selecting-a-collective.md','legacy-testbed','旧版 Gemm 单测期待 true 时，核函数一定跑过吗',f"""固定 CUTLASS 的 TestAllGemmBasic 用对齐量构造 M/N 小尺寸和接近 512 的非整块尺寸，K 同时测试一次对齐量及一个超过流水深度的尺寸，alpha=1、beta=2。只有启用串行 split-K 的 Gemm 才跑多于一个 slice。进入 run 后先查共享内存是否足够，资源不足可以直接返回 true；初始化失败还会记录 GoogleTest 的失败状态。因此即使最外层布尔为真，仍要核测试框架状态、是否执行到 gemm_op 与参考输出。带显式 stride 参数的 TestAllGemm 调 Basic，无参重载的 Basic 路径另受 NDEBUG 控制。[运行与验数]({url(cut,rev,'test/unit/gemm/device/testbed.h',297,409)}) · [用例与重载]({url(cut,rev,'test/unit/gemm/device/testbed.h',415,538)}) · [按类型、算子和三层 tile 找真实用例](warp-gemm-test-cases.md)""")
if __name__=='__main__':run()
