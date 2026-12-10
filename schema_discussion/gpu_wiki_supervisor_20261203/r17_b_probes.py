"""Author checks on examples, fixed objects and original NCU reports. No GPU launch is claimed."""
from r17_b_compact import *
from r16_a2_core import original
from r16_scope_arbiter import digest,span
import os,sys,subprocess,tempfile
def tests():
    out=[];cpu='programming/cuda-cpp/b300-mxfp4-gemm.md#epilogue-oracle';pg,aid=cpu.split('#')
    s=(W/pg).read_text().split('<a id="'+aid+'"></a>')[1];code_=re.search(r'```python\n(.*?)\n```',s,re.S)[1]
    rev='2d5e8bd0da39182f040e0a8c9e2b66c9e33eb0e9'
    op='kernel_wiki/aka-cuda-operators-20261030/operators/gemm/dense/mxfp4_gemm/problem/reference.py'
    ref=subprocess.check_output(['git','-C',str(W.parent),'show',rev+':'+op])
    with tempfile.TemporaryDirectory() as wd:
        td=Path(wd);(td/'problem').mkdir();(td/'problem/reference.py').write_bytes(ref)
        run=subprocess.run(['/opt/venv/python3.13.12/bin/python','-B','-c',code_],cwd=wd,env={**os.environ,'OMP_NUM_THREADS':'1','MKL_NUM_THREADS':'1','PYTHONDONTWRITEBYTECODE':'1'},check=True,capture_output=True,text=True)
        values=run.stdout.strip().splitlines();assert values==['28 16512','14 16512','15 16512'],values
        out.append(('CPU 参考',cpu,h(code_),'; '.join(values),hashlib.sha256(ref).hexdigest()))
    from r15_b_verify_overloads import run as cc
    cc.__globals__['W']=W
    cc.__globals__['dump']=lambda f,cols,rows:out.extend(('C++ 定版头',p,ch,outcome,version) for p,ch,version,outcome in rows)
    cc()
    # The documented CUDA sample is compiled as a host TU containing runtime calls.
    p='programming/cuda-cpp/launch-and-data-movement.md';s=(W/p).read_text().split('<a id="cuda-runtime-decisions"></a>')[1]
    snippet=re.search(r'```cpp\n(.*?)\n```',s,re.S)[1]
    with tempfile.TemporaryDirectory() as wd:
        fp=Path(wd)/'probe.cu';fp.write_text('#include <cuda_runtime.h>\n'+snippet)
        subprocess.run(['/usr/local/cuda/bin/nvcc','-std=c++17','-c',str(fp),'-o',str(Path(wd)/'probe.o')],capture_output=True,check=True)
        out.append(('CUDA host 编译',p+'#cuda-runtime-decisions',h(snippet),'fill_word 编译成功；未执行设备工作','nvcc 13.1'))
    write('examples.tsv','layer primary excerpt_sha256 observed witness',out)
def reports():
    sys.path.insert(0,'/opt/nvidia/nsight-compute/2025.4.1/extras/python')
    import ncu_report as nr
    base=Path.home()/'gpu_wiki_collect_20261203/h3/Antoniomv7/gb300-microbench/b6d72b970142dbed778212e25b1e73cb0abf3a38/runs/study-20261021T202311Z'
    expected={'00':None,'01':None,'02':None,'03':771648,'04':557536,'05':None,'06':193408,'07':121792,'08':None}
    values=[]
    for f in sorted((base/'gemm-profile-hot').glob('[0-9][0-9]_*.ncu-rep')):
        key=f.name[:2];ch=hashlib.sha256(f.read_bytes()).hexdigest();ctx=nr.load_report(str(f));ran=ctx.range_by_idx(0);act=ran.action_by_idx(0)
        assert ctx.num_ranges()==1 and ran.num_actions()==1
        d=act.metric_by_name('gpu__time_duration.sum');rd=act.metric_by_name('dram__bytes_read.sum');wr=act.metric_by_name('dram__bytes_write.sum')
        if expected[key]:assert d.value()==expected[key]
        if key=='06':assert rd.value()==1077597184 and rd.num_instances()==0
        values.append((f.relative_to(base),ch,act.name(),d.value(),d.unit(),rd.value(),rd.unit(),wr.value(),wr.unit(),rd.num_instances(),0,0))
    assert len(values)==9
    write('report_import.tsv','public_member sha256 action duration duration_unit dram_read read_unit dram_write write_unit read_instances range_ordinal action_ordinal',values)
def candidates():
    pp={r['candidate']:r for r in tab(D/'r16_b2_candidate_publication.tsv')}
    max1={r['fact']:r['fixed_source_answer'] for r in tab(D/'r16_scope_max1_facts.tsv')}
    max2={r['fact']:r['candidate_reader_text'] for r in tab(D/'r16_scope_max2_fact_candidates.tsv')}
    alt={'Q-softmax-schedule':['8192','8193','16385','256/4','宿主'],'P-inspector':['244','242','Send','slurm_job_id','42'],'C-conv-roles':['X/W/Y','Y/W/X','Y/X/W','(11,36)'],'H-merged-fence-measure':['约 70','15→110','没有本行对应卡','二手','source-c-sector'],'H-pipeline':['D-1','D-2','三次','untested','4.4.2']}
    checked=[];refs=[]
    for k,r in pp.items():
        dst=r['primary']
        if not dst:checked.append((k,'文献或范围','',r['answer_or_scope'],''));continue
        p,a=dst.split('#');section=(W/p).read_text().split('id="'+a+'"',1)[1].split('<a id=',1)[0]
        if (want:=max1.get(k,max2.get(k))) in section:check='原答句'
        else:
            assert all(key in section for key in alt[k]),k
            check='关键限定 '+','.join(alt[k])
        checked.append((k,'正文',dst,check,h(section)))
    for q in tab(D/'r16_b2_candidate_source_recheck.tsv'):
        oid,ls=original(q['parent'],q['commit'],q['path']);got=digest(span(ls,int(q['first']),int(q['last'])))
        assert (oid,got)==(q['blob'],q['source_sha256'])
        refs.append((q['candidate'],q['parent'],q['commit'],q['path'],oid,q['first'],q['last'],got))
    assert len(checked)==50 and len(refs)==154
    write('candidates.tsv','candidate status primary inspected_condition section_sha256',checked);write('candidate_sources.tsv','candidate parent revision path blob first last interval_sha256',refs)

def diagnostic():
    from r16_scope_arbiter import POOL
    import io
    p='programming/cute-cpp/diagnosing-instantiation-errors.md';s=(W/p).read_text().split('<a id="static-layout-counterexample"></a>')[1]
    snippet=re.search(r'```cpp\n(.*?)\n```',s,re.S)[1]
    dest=[]
    with tempfile.TemporaryDirectory() as wd:
        td=Path(wd)
        raw=subprocess.check_output(['git','-C',str(POOL/'reference-projects/cutlass'),'archive','e8ecfad75b44d1ad56264f5001d877e9e47fe080','include'])
        with tarfile.open(fileobj=io.BytesIO(raw),mode='r:') as archive:archive.extractall(td,filter='data')
        for label,code_,want in [('stride=(1,4)',snippet,True),('stride=(1,2)',snippet.replace('Int<4>{}','Int<2>{}'),False)]:
            fp=td/'layout.cu';fp.write_text(code_);q=subprocess.run(['/usr/local/cuda/bin/nvcc','-std=c++17','-c',str(fp),'-I'+str(td/'include'),'-o',str(td/'layout.o')],capture_output=True,text=True)
            assert (q.returncode==0)==want,(label,q.stderr)
            if not want:assert 'static assertion failed' in q.stderr and 'cosize' in q.stderr,q.stderr
            dest.append((p+'#static-layout-counterexample',label,h(code_),q.returncode,'size=6, cosize=10' if want else 'cosize=10 断言拒编'))
    write('static_rejection.tsv','primary changed_input snippet_sha256 nvcc_return result',dest)

if __name__=='__main__':
    for f in (tests,diagnostic,reports,candidates):f();print(f.__name__,'OK',flush=True)
