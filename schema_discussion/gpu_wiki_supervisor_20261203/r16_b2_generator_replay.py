from r16_b2_core import *
from r16_b_duplicates import tree
from concurrent.futures import ThreadPoolExecutor
import io,tarfile
BASE=Path(tempfile.gettempdir())/'ks_r16b_gen_runs'
def replay():
    cs=sql();rv=roots();reps=defaultdict(list)
    for r,p,b in cs.execute("select distinct repo,path,blob from corpus where path='python/cutlass_library/generator.py'"):
        ident=subprocess.check_output(['git','-C',str(POOL/r),'rev-parse',rv[r]+':python/cutlass_library'],text=True).strip();reps[ident].append((r,p,b))
    BASE.mkdir(exist_ok=True)
    def one(item):
        tr,parents=item;r,p,bl=parents[0];work=BASE/tr
        work.mkdir(exist_ok=True)
        if not (work/'python/cutlass_library/generator.py').exists():
            buf=subprocess.check_output(['git','-C',str(POOL/r),'archive',rv[r],'python/cutlass_library'])
            with tarfile.open(fileobj=io.BytesIO(buf)) as tf:tf.extractall(work,filter='data')
        src=(work/p).read_text();ver=rv[r];modern='compute_capabilities_feature_set' in (work/'python/cutlass_library/manifest.py').read_text()
        caps='50;60;61;70;75;80;89;90a;100a;103a;120a' if modern else '50;60;61;70;75;80;89;90;100;103;120'
        tests=[('all',caps,'13.1.0','')]
        if 'def GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled(' in src:
            tests += [(lab,'103a' if modern else '103',v,'GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled') for lab,v in [('ultra-12-9','12.9.0'),('ultra-13-0','13.0.0')]]
        out=[]
        for key,cap,v,func in tests:
            of=work/(key+'.json.gz')
            if of.exists():
                with gzip.open(of,'rt') as g:old=json.load(g)
                if old.get('args')!=[cap,v,func] or old.get('worker')!=hashlib.sha256((D/'r16_b2_generator_worker.py').read_bytes()).hexdigest():of.unlink()
            if not of.exists():
                env={**os.environ,'R16_GENERATOR_ROOT':str(work),'R16_GENERATOR_OUTPUT':str(of),'R16_GENERATOR_ARCH':cap,'R16_GENERATOR_TOOLKIT':v,'R16_GENERATOR_SINGLE':func,'PYTHONDONTWRITEBYTECODE':'1'}
                q=subprocess.run([sys.executable,'-B',str(D/'r16_b2_generator_worker.py')],capture_output=True,text=True,cwd=work,env=env)
                if q.returncode:raise ValueError((r,v,q.stderr[-1400:]))
            with gzip.open(of,'rt') as g:data=json.load(g)
            out.append((tr,key,v,cap,func,r,ver,bl,len(parents),sum(z[2] for z in data['cases']),data['admitted'],len(data['trace']),json.dumps(parents),hashlib.sha256(of.read_bytes()).hexdigest()))
        return out
    import sys
    with ThreadPoolExecutor(max_workers=3) as pp:out=[r for g in pp.map(one,reps.items()) for r in g]
    dump('r16_b2_generator_runs.tsv','source_tree run toolkit architectures named_entry parent revision generator_blob matching_parents prefilter_candidates accepted_by_manifest traced_functions parent_records output_sha256',out);print('runs',len(out),[(r[1],r[8:12]) for r in out])
if __name__=='__main__':replay()
