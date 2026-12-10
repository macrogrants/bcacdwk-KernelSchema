"""Reverse-check original actions, selected PCs and private capture identities. Output only allowed summaries."""
import csv
import gzip
import hashlib
import io
import json
import re
import subprocess
import sys
from collections import Counter
from decimal import Decimal as N
from pathlib import Path
from statistics import median

D=Path(__file__).resolve().parent
STUDY=Path.home()/"gpu_wiki_collect_20261203/h3/Antoniomv7/gb300-microbench"
PUB=STUDY/"b6d72b970142dbed778212e25b1e73cb0abf3a38/runs/study-20261021T202311Z"
ACQ=STUDY/"5f6902c536a2d35183d2d2cbe0ec2561364f4884"
INSTALL=Path("/opt/nvidia/nsight-compute/2025.4.1")
sys.path.insert(0,str(INSTALL/"extras/python"))
import ncu_report

def read(path):
    with (D/path).open() as f: return list(csv.DictReader(f,delimiter="\t"))
def emit(name,header,rows):
    with (D/name).open("w") as f:
        w=csv.writer(f,delimiter="\t",lineterminator="\n"); w.writerow(header.split());w.writerows(rows)
def sha(b): return hashlib.sha256(b).hexdigest()
def command(*args): return subprocess.check_output(args)
def ncu(path,*args): return command(INSTALL/"ncu","--import",path,*args).decode()

def public():
    manifest={r["report"]:r for r in read("r11_b_reports.tsv")}
    previous=read("r11_b_pc.tsv")
    opcodes={r["sass_opcode"] for r in previous}; assert len(opcodes)==8
    tally=Counter();out=[]; sit={}; correlation=[]
    focus=['dram__bytes_read.sum','dram__bytes_write.sum','gpu__time_duration.sum','l1tex__m_xbar2l1tex_read_bytes_mem_global_op_tma_ld.sum','sm__cycles_elapsed.avg.per_second']
    for rep in sorted(PUB.rglob("*.ncu-rep")):
        rid=str(rep.relative_to(PUB));old=manifest.pop(rid); h=sha(rep.read_bytes());assert h==old['sha']
        report=ncu_report.load_report(str(rep)); assert report.num_ranges()==report.range_by_idx(0).num_actions()==1
        a=report.range_by_idx(0).action_by_idx(0); orig=list(csv.reader(io.StringIO(ncu(rep,'--page','raw','--csv','--print-fp','--print-units','base','--print-kernel-base','function'))))
        with rep.with_suffix('.csv').open() as f: assert orig==list(csv.reader(f))
        assert len(orig)==3
        vals=dict(zip(orig[0],orig[2],strict=True));units=dict(zip(orig[0],orig[1],strict=True))
        assert a.name()==vals['Kernel Name'] and vals['CC']=='10.3' and vals['device__attribute_display_name']=='NVIDIA B300 SXM6 AC'
        assert N(vals['profiler__replayer_passes'])==1
        assert not any('pcsamp' in k for k in a.metric_names())
        assert all(not a[k].has_correlation_ids() for k in focus if k in vals)
        assert len(a.source_files())==0
        metric_keys=a.metric_names()
        ids=set(); related=[]
        for key in metric_keys:
            if not a[key].has_correlation_ids(): continue
            c=a[key].correlation_ids()
            ids.update(c.as_uint64(i) for i in range(c.num_instances()))
            related.append(key)
        looks_like_sass=sum((a.sass_by_pc(q) or '').strip() not in ('','N/A') for q in ids)
        ops=re.compile(r'^\s*(0x[0-9a-fA-F]+)\s+(?:@!?\w+\s+)?([A-Z][A-Z0-9_.]*)\b',re.M)
        groups={};samples=Counter()
        action_sass=ops.findall(ncu(rep,"--page","source","--print-source","sass"))
        absolute={int(addr,16) for addr,op in action_sass}
        assert absolute and not ids & absolute
        correlation.append([rid,h,len(metric_keys),len(related),len(ids),len(ids&absolute),looks_like_sass,','.join(sorted({k.split('__')[0] for k in related}))])
        for addr,op in action_sass:
            if op not in opcodes: continue
            pc=int(addr,16)
            assert re.search(r'(?<![\w.])'+re.escape(op)+r'(?![\w.])',a.sass_by_pc(pc))
            text=a.ptx_by_pc(pc); info=a.source_info(pc)
            ptx=re.match(r'\s*(?:@!?%?\w+\s+)?([a-z][\w.:]*)\b',text or '')
            tag='SASS';name='';n=0
            if info:
                name=info.file_name();n=info.line(); assert ptx
                if name.startswith('/workspace/'):
                    name=name.removeprefix('/workspace/');raw=(ACQ/name).read_text().splitlines()
                    assert 0<n<=len(raw);tag='author+PTX+SASS'
                else:
                    name=name[name.index('cccl/'):];assert name.endswith('/cp_async_bulk_tensor.h') and n==260
                    tag='header+PTX+SASS'
            groups.setdefault((op,ptx[1] if ptx else '未返回',name,str(n) if n else ''),[]).append(pc)
            samples[tag]+=1
        assert len(samples)==1
        for key,pcs in groups.items():
            sit[rid,*key]=sha(','.join(hex(x) for x in pcs).encode())
        amount=''
        if focus[0] in vals:
            assert (units[focus[0]],units[focus[1]],units[focus[2]])==('byte','byte','ns')
            amount=f"{(N(vals[focus[0]])+N(vals[focus[1]]))/N(vals[focus[2]]):.6f}";assert amount==old['GBps_sum_read_write_over_ns']
        tag,count=next(iter(samples.items())); tally[tag]+=count
        out.append([rid,h,a.name(),vals['ID'],vals['Context'],vals['Stream'],vals['Grid Size'],vals['Block Size'],len(vals),tag,count,len(groups),0,0,amount])
    assert not manifest
    expect={(r['report'],r['sass_opcode'],r['PTX_mnemonic'],r['source_at_debug'],r['original_line']):r['ordered_PC_list_sha256'] for r in previous}
    assert sit==expect
    emit("r12_b_reports.tsv","public_report sha256 function id context stream grid block raw_columns selected_static_link selected_PC selected_groups returned_source_file_count focus_metrics_with_PC_ids decimal_DRAM_GB_per_s",out)
    emit("r12_b_correlation.tsv","report sha256 metric_keys keys_with_correlation_ids distinct_numeric_ids overlap_absolute_pc ids_resolving_nonempty_nonNA_SASS related_metric_prefixes",correlation)
    print('public',len(out),len(sit),tally,'all keys/correlated/PC',*[sum(r[i] for r in correlation) for i in (2,3,5)])
def private():
    rev='448ab852500e244b07dff024418c27e6d097f320'; root=D.parents[1]
    def git(*args):return command('git','-C',root,*args)
    def raw(p):return git('show',rev+':'+p)
    base='kernel_wiki/aka-cuda-operators-20261030/operators/'
    paths=set(git('ls-tree','--full-tree','-r','--name-only',rev,'--',base).decode().splitlines())
    contracts=sorted(p[:-len('/problem/shape_cases.json')] for p in paths if p.endswith('/problem/shape_cases.json'))
    m={r['csv']:r for r in read('r11_b_private.tsv')}
    focus=['dram__bytes_read.sum','dram__bytes_write.sum','sm__throughput.avg.pct_of_peak_sustained_elapsed','smsp__issue_active.avg.pct_of_peak_sustained_active']
    totals=Counter(); b=Counter(); scan=Counter()
    for op in contracts:
        paths_in=[p for p in paths if p.startswith(op+'/')]
        result=op+'/performance/ncu/result.json'
        if result not in paths: continue
        j=json.loads(raw(result));certb=raw(op+'/performance/CERTIFIED_BEST.json');cert=json.loads(certb);sel=json.loads(raw(op+'/performance/SELECTION.json'))
        assert sha(certb)==sel['certificate_sha256'] and cert['tree']==j['formal_candidate_tree']==sel['candidate_tree']
        assert cert['fixed']['full_pass'] and cert['domain']['full_pass']
        for sub,key in [('problem','contract_sha256'),('candidate','source_files')]:
            for name,digest in j[key].items():assert sha(raw(op+'/'+sub+'/'+name))==digest
        for ck,shape in j['shapes'].items():
            p=op+'/performance/ncu/'+ck+'.csv';dat=raw(p);r=m.pop(p)
            assert sha(dat)==r['sha256'];rr=list(csv.reader(io.StringIO(dat.decode())));idx=next(i for i,row in enumerate(rr) if 'Kernel Name' in row and 'ID' in row)
            cols,units=rr[idx:idx+2];records=[dict(zip(cols,z,strict=True)) for z in rr[idx+2:]]
            dur='gpu__time_duration.sum';assert units[cols.index(dur)]=='ns' and not any(k in cols for k in focus)
            nvtx=next(k for k in cols if 'Push/Pop_Range' in k)
            capture=[];seen=set()
            for ci,ks in enumerate(shape['kernels']):
                rs=[v for v in records if re.search(r'\baka_capture_'+str(ci)+r'\b',v[nvtx])]
                assert len(rs)==len(ks)==shape['kernel_counts'][ci] and [k['Kernel Name'] for k in rs]==[k['name'] for k in ks]
                for v,k in zip(rs,ks):
                    ident=tuple(v[x] for x in ['Process ID','ID','Context','Stream'])
                    assert ident not in seen;seen.add(ident)
                    assert (v['device__attribute_display_name'],v['CC'])==('NVIDIA L20D','10.3') and abs(N(v[dur])/1000-N(str(k['duration_us'])))<N('1e-9')
                subtotal=sum(N(v[dur]) for v in rs)/1000
                assert abs(subtotal-N(str(shape['samples_us'][ci])))<N('1e-9')
                capture.append(subtotal);b[len(ks)]+=1
            assert len(capture)==5 and len(seen)==len(records)
            assert abs(median(capture)-N(str(shape['kernel_sum_us'])))<N('1e-9')
            totals['csv']+=1;totals['launch']+=len(records)
        if op.endswith('/mxfp4_gemm'):
            assert not any(p.endswith(('.cubin','.fatbin','.ncu-rep','.so','.sass','.ptx')) for p in paths_in)
            inf=json.loads(raw(op+'/problem/shape_cases.json'))['0']['input_kwargs'];assert inf['m']%128 and inf['n']%128==0 and inf['k']%256==0 and inf['k']%96
            for a in ('tcgen05_kernels.cuh','kernel.cu','solution.py'): assert 'candidate/'+a in [p[len(op)+1:] for p in paths_in]
            assert 'kind::mxf4.block_scale.block32' in raw(op+'/candidate/tcgen05_kernels.cuh').decode()
        totals['certified']+=1
    assert not m
    print('private',len(contracts),dict(totals), sorted(b.items()))
if __name__=='__main__':
    if sys.argv[1:] == ['private']: private()
    else: public()
