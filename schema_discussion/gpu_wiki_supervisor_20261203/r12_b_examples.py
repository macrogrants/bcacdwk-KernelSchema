"""Run direct reverse checks on public artifacts and emit bounded, source-specific witnesses."""
import collections
import csv
import hashlib
import io
import json
import re
import struct
import subprocess
from pathlib import Path
from statistics import median
from r12_b_reports import ACQ,D,PUB,emit,ncu,read,sha

def main():
    out=[]
    public={r['public_report']:r for r in read('r12_b_reports.tsv')}
    pairs={}
    for p in sorted((PUB/'gemm-profile-hot').glob('*.worker.json')):
        worker=json.loads(p.read_bytes());h=worker['operands_sha256'];assert worker['validation']['first_launch']==worker['validation']['after_profiled_launch']=='PASS'
        if worker['variant'].startswith('persistent_2cta'):
            shape=worker['label'].split('/')[0]
            if shape in pairs:assert pairs[shape]==h
            pairs[shape]=h
        b=p.name.split('.',1)[0];rep=p.with_name(b+'.ncu-rep');rid=str(rep.relative_to(PUB))
        h,u,v=list(csv.reader(io.StringIO(ncu(rep,'--page','raw','--csv','--print-kernel-base','mangled'))))
        fn=v[h.index('Kernel Name')]
        out.append(['BF16 报告',rid,public[rid]['sha256'],sha(fn.encode()),'原 worker A/B 摘要与前后 PASS；此列按完整 NCU 函数名哈希，不是模块哈希'])
    assert sorted(collections.Counter(z[3] for z in out).values())==[1,1,1,3,3]
    local=Path.home()/'gpu_wiki_collect_20261203/h3/local/r8-sm103'
    for row in read('r08_a_dsl.tsv'):
        t=row['requested_target'];v=row['scale_vector'];m=row['M'];src=local/'dsl'/t/f'vs{v}-m{m}'
        if t!='sm_103a':
            log=(src/'build.log').read_text();assert 'gate base True' in log and 'OpError' in log and not list(src.glob('*.cubin'))
            out.append(['DSL 门禁',str(src.relative_to(local)),sha(log.encode()),'未生 cubin','base=True，OpError']);continue
        p=next(src.glob('*.ptx'));c=next(src.glob('*.cubin'))
        for fn,field in [(p,'ptx_sha256'),(c,'cubin_sha256'),(src/'disassembly.sass','disasm_sha256')]:assert sha(fn.read_bytes())==row[field]
        ps=p.read_text();s=subprocess.check_output(['cuobjdump','--dump-sass',c],text=True);func=None;found=None
        for raw in s.splitlines():
            if f:=re.search(r'^\s*Function : (\S+)',raw):func=f[1]
            if pc:=re.search(r'/\*([0-9a-f]+)\*/\s+(?:@!?\w+\s+)?(UTCOMMA(\.2CTA|\.BLOCK16)?)\b',raw):
                found=(func,int(pc[1],16),pc[2]);break
        assert found and '.entry '+found[0]+'(' in ps
        expect={('32','128'):(0x2370,'UTCOMMA'),('16','128'):(0x2670,'UTCOMMA.BLOCK16'),('32','256'):(0x28d0,'UTCOMMA.2CTA')}
        assert found[1:]==expect[v,m]
        out.append(['DSL 同编译',str(src.relative_to(local)),sha(c.read_bytes()),sha(found[0].encode()),f'首相对 PC {hex(found[1])} {found[2]}'])
    chain=Path.home()/'gpu_wiki_collect_20261203/h1/b300-validation/cutlass-example89/r03-b-chain'
    for x,y in [('bin.2.sm_103a.cubin','89_sm103_fp4_ultra_gemm.cubin'),('bin.1.sm_103a.cubin','bin_dlink.cubin')]:
        b=(chain/x).read_bytes();assert b==(chain/'keep'/y).read_bytes();out.append(['原示例89',x,sha(b),y,'最终 ELF 提取与本次 keep 对象逐字节相同'])
    for suffix,expect in [('f16',0x08200000),('f32',0x08200010)]:
        p=local/('sm_103a/mma_f8f6f4_D_'+suffix);pt=(p/'probe.ptx').read_text()
        assert str(expect) in pt;di=subprocess.check_output(['cuobjdump','--dump-sass',p/'probe.cubin'],text=True);assert re.search(r'/\*00a0\*/\s+UTCQMMA\b',di)
        out.append(['D descriptor',p.name,sha((p/'probe.cubin').read_bytes()),hex(expect),'相对 0xa0 都是 UTCQMMA'])
    f16=lambda x:struct.unpack('e',struct.pack('e',x))[0]
    a=2048.;b=a
    for _ in range(32):a=f16(a+1);b+=1
    assert (a,f16(b),f16(2048.+32))==(2048.,2080.,2080.)
    nap=next((Path.home()/'gpu_wiki_collect_20261203/h3/gpu004').glob('*/f2b4f8*'))
    for row in read('r08_b_napkin_runs.tsv'):
        p=nap/row['source'];j=json.loads(p.read_text());m=j.get('measured',j);ms=json.loads(row['raw_pointer_round_ms'])
        assert len(ms)==7 and m['checks']['pointer_chase_cycle'] and abs(median(ms)-m['hbm_latency_ns'])<1e-9 and ms==m['samples_ms']['hbm_latency_ns']
        out.append(['指针链',row['source'],sha(p.read_bytes()),f"{m['hbm_latency_ns']:.6f}",'百万依赖步，七轮中位 ms×1e6/1e6 = ns/load'])
    emit('r12_b_examples.tsv','layer original sha256 symbol_sha_or_result boundary',out)
    print('public probes',len(out))
if __name__=='__main__':main()
