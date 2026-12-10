from r16_b_common import *
import os,sys,tempfile,tarfile,io
def run():
    wroot=W.parent;operator='kernel_wiki/aka-cuda-operators-20261030/operators/gemm/dense/mxfp4_gemm'
    cur=subprocess.check_output(['git','-C',str(wroot),'rev-parse','HEAD'],text=True).strip()
    root_oid=subprocess.check_output(['git','-C',str(wroot),'rev-parse',cur+':'+operator],text=True).strip()
    evidence=[]
    page='programming/cuda-cpp/b300-mxfp4-gemm.md';f=W/page;t=f.read_text();basepat='../../'+operator+'/'
    if basepat in t:
        t=t.replace('本页的冻结候选、证书及历史输入定位面向已有原包权限的读者；','本页的冻结候选、证书与历史输入供已有原包权限的读者回查。算子包位于 KernelSchema 提交 `'+cur+'` 的 `'+operator+'`（目录对象 `'+root_oid+'`）。下列原包文件及行号以该目录为起点；在仓库根用 `git show <提交>:<算子包路径>/<文件>` 查看。')
        def fix(m):
            result=[]
            for item in m[1].split(' &#124; '):
                if item.startswith(basepat):
                    rel,frag=item[len(basepat):].split('#',1);blob=subprocess.check_output(['git','-C',str(wroot),'rev-parse',cur+':'+operator+'/'+rel],text=True).strip();raw=subprocess.check_output(['git','-C',str(wroot),'cat-file','blob',blob])
                    if frag.startswith('L'):assert int(frag[1:])<=len(raw.splitlines())
                    else:
                        import json
                        assert frag in json.loads(raw)
                    evidence.append((page,cur+'/'+operator+'/'+rel,frag,blob,'冻结原包字段位置，仅对原受众开放'));result.append('`'+rel+'#'+frag+'`')
                else:result.append('[固定 CuTe DSL 谓词]('+item+')')
            return ' · '.join(result)
        t=re.sub('`('+re.escape(basepat)+'[^`]+?)`',fix,t);f.write_text(t)
    mrev='b6d72b970142dbed778212e25b1e73cb0abf3a38';asset='data/study-20261021T202311Z.tar.gz';bundle=Path.home()/'gpu_wiki_collect_20261203/h3/Antoniomv7/gb300-microbench'/mrev/asset;link='https://github.com/Antoniomv7/gb300-microbench/blob/'+mrev+'/'+asset;member='runs/study-20261021T202311Z/analysis/precision_cutedsl_vs_cublaslt.csv'
    with tarfile.open(bundle,'r:gz') as tz:raw=tz.extractfile(member).read()
    rows_=list(csv.DictReader(io.StringIO(raw.decode())))
    for pg,an,value,num in [(page,'source-e01-nvf4-cublaslt',28.072534,7),('programming/cute-dsl/b300-blockscaled-gemm.md','source-e01-nvf4-cutedsl',33.770667,6)]:
        assert abs(float(rows_[num-2]['mean_kernel_time_us'])-value)<0.000001
        pp=W/pg;s=pp.read_text();ss=s.splitlines()
        for j,line in enumerate(ss):
            if '<a id="'+an+'"></a>' in line:
                source='[作者固定研究包]('+link+') 中 `'+member+'` 第 '+str(num)+' 行的 `mean_kernel_time_us`'
                ss[j]=re.sub(r'\[固定原来源\]\(https://github.com/Antoniomv7/gb300-microbench/tree/[0-9a-f]+\)',source,line)
        pp.write_text('\n'.join(ss)+'\n');evidence.append((pg,link+'!'+member,'L'+str(num)+' mean_kernel_time_us',hashlib.sha256(raw).hexdigest(),str(value)))
    pp=W/'profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-async-copy.md';s=pp.read_text();s=re.sub(r'\[发布[^]]*\]\(https://github.com/Antoniomv7/gb300-microbench/tree/[0-9a-f]+\)','[取固定研究包的 campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep]('+link+')',s);pp.write_text(s)
    if evidence:dump('r16_b_original_package_witness.tsv','page source field oid_or_hash finding',evidence)
    from r15_b_verify_overloads import run as compile_examples
    gl=compile_examples.__globals__;gl['W']=W
    def reroute(name,fields,rows):dump('r16_b_formal_cxx.tsv',fields,rows)
    gl['dump']=reroute;compile_examples()
    o=(W/page).read_text().split('<a id="epilogue-oracle"></a>',1)[1];snippet=re.search(r'```python\n(.*?)\n```',o,re.S)[1]
    with tempfile.TemporaryDirectory() as td:
        base=Path(td);(base/'problem').mkdir()
        ref=subprocess.check_output(['git','-C',str(wroot),'show',cur+':'+operator+'/problem/reference.py']);(base/'problem/reference.py').write_bytes(ref)
        env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1','OMP_NUM_THREADS':'1','MKL_NUM_THREADS':'1'}
        q=subprocess.run(['/opt/venv/python3.13.12/bin/python','-B','-c',snippet],cwd=base,text=True,capture_output=True,env=env,check=True)
        assert q.stdout.strip().splitlines()==['28 16512','14 16512','15 16512'],q.stdout
        dump('r16_b_formal_cpu_oracle.tsv','primary snippet_sha256 fixed_commit original_reference_sha256 outcome',[(page+'#epilogue-oracle',hash_text(snippet),cur,hashlib.sha256(ref).hexdigest(),q.stdout.strip())])
    print('formal 3 C++ and 3 BF16 matrices')
if __name__=='__main__':run()
