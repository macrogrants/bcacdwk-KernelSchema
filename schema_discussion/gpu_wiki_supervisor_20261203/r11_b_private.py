"""Index only authorized case coordinates and checks; keep timings, shapes and deployment values at original sources."""
import csv
import hashlib
import io
import json
import re
import subprocess
from collections import Counter
from decimal import Decimal
from pathlib import Path
from statistics import median
from r08_b_reports import FOCUS
from r09_b_common import D,dump

ROOT=D.parents[1]
REV='448ab852500e244b07dff024418c27e6d097f320'
BASE='kernel_wiki/aka-cuda-operators-20261030/operators/'
DUR='gpu__time_duration.sum'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
    files={}
    for ln in subprocess.check_output(['git','-C',str(ROOT),'ls-tree','-r',REV,'--',BASE]).decode().splitlines():
        ident,path=ln.split('\t');files[path]=ident.split()[2]
    def body(path):
        data=(ROOT/path).read_bytes()
        assert hashlib.sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()==files[path],path
        return data
    paths=[];cases=[];counts=Counter()
    for contract in sorted(p for p in files if p.endswith('/problem/shape_cases.json')):
        op=contract.removesuffix('/problem/shape_cases.json')
        folder=op+'/performance/ncu/'
        path=folder+'result.json'; oid=files.get(path,'');author_counts=Counter()
        rep=sum(x.startswith(folder) and x.endswith('.ncu-rep') for x in files)
        if not oid:
            paths.append([op,REV,path,'',rep,0,0,0,0,0,'现有快照无此结果',contract,'',''])
            continue
        res=json.loads(body(path));env=res['environment']
        assert env['name']=='NVIDIA L20D' and '2025.4.1.0 (build 37053803)' in env['ncu'] and env['build_target']=='10.3a'
        cert=json.loads(body(op+'/performance/CERTIFIED_BEST.json'))
        assert res['formal_candidate_tree']==cert['tree'] and cert['fixed']['full_pass'] and cert['domain']['full_pass']
        for sub,key in [('candidate','source_files'),('problem','contract_sha256')]:
            for fi,dig in res[key].items():assert sha(body(op+'/'+sub+'/'+fi))==dig
        diag_rows=[]
        for sk,v in sorted(res['shapes'].items(),key=lambda x:int(x[0])):
            file=folder+sk+'.csv';data=body(file);rr=list(csv.reader(io.StringIO(data.decode())))
            hidx=next(i for i,z in enumerate(rr) if 'ID' in z and 'Kernel Name' in z and DUR in z);h,u=rr[hidx:hidx+2]
            raw=rr[hidx+2:]; enum={k:i for i,k in enumerate(h)}; assert len(h)==len(set(h))
            ix=next(i for i,k in enumerate(h) if 'Push/Pop_Range' in k)
            assert u[enum[DUR]]=='ns' and v['status']=='measured' and not v['timeout'] and v['returncode']==0
            keys=[f'{k}@{enum[k]+1}({u[enum[k]]})' for k in FOCUS if k in enum]
            assert len(v['samples_us'])==len(v['kernels'])==len(v['kernel_counts'])==5
            pos=0; one=0; ranges=[];seen=set()
            for n,ks in enumerate(v['kernels']):
                start=pos+hidx+3; one+=(len(ks)==1); micro=Decimal(0)
                assert len(ks)==v['kernel_counts'][n]
                for k in ks:
                    t=raw[pos]; pos+=1
                    assert re.search(r'\baka_capture_'+str(n)+r'\b',t[ix])
                    assert (t[enum['device__attribute_display_name']],t[enum['CC']])==('NVIDIA L20D','10.3')
                    assert t[enum['Kernel Name']]==k['name'];ident=tuple(t[enum[x]] for x in ['Process ID','ID','Context','Stream'])
                    assert ident not in seen;seen.add(ident)
                    val=Decimal(t[enum[DUR]])/1000
                    assert abs(val-Decimal(str(k['duration_us'])))<Decimal('1e-9');micro+=val
                assert abs(micro-Decimal(str(v['samples_us'][n])))<Decimal('1e-9')
                ranges.append(str(start) if len(ks)==1 else f'{start}-{start+len(ks)-1}')
            assert pos==len(raw)
            assert abs(Decimal(str(v['kernel_sum_us']))-median(Decimal(str(x)) for x in v['samples_us']))<Decimal('1e-9')
            origin='R8 已有同原件' if op.endswith('/mxfp4_gemm') else '同批经核的其他算子'
            cases.append([op.split('/')[-1],sk,file,sha(data),hidx+1,hidx+2,','.join(ranges),len(v['kernels']),one,5-one,len(raw),
                          ' | '.join(keys),';'.join(k for k in FOCUS if k not in enum),path+'#/shapes/'+sk,
                          '逐行身份、kernel 名、ns→µs、每 capture 的所有 kernel 之和对上 samples_us，五次中位对上 shape/kernel_sum_us',origin,
                          '仅定位、字段单位与核对状态；原输入、时长、设备 ID 和整表留原授权位置'])
            author_counts.update({'cases':1,'launches':len(raw),'single':one,'multi':5-one})
            diag_rows.append(str(len(cases)+1))
        counts.update(author_counts)
        paths.append([op,REV,path,oid,rep,author_counts['cases'],author_counts['single']+author_counts['multi'],author_counts['single'],author_counts['multi'],author_counts['launches'],
                      '证书 candidate tree 相符、fixed/domain full_pass、candidate/contract 已逐文件核 SHA；原采集时长与静态 launch 开销分流',
                      contract,diag_rows[0]+'-'+diag_rows[-1],f'candidate {len(res["source_files"])}, contract {len(res["contract_sha256"])}'])
    dump('r11_b_private.tsv','operator case csv sha256 header_line units_line data_lines_per_capture_in_order captures single_kernel_captures multiple_kernel_captures kernel_rows present_keys_1based_column_original_unit absent_focus_keys result_shape same_launch_check dedupe rights',cases)
    dump('r11_b_private_contracts.tsv','operator_path revision result_locator result_blob binary_report_count shape_csvs captures single_kernel_captures multiple_kernel_captures kernel_rows result_state shape_contract r11_private_lines validated_hash_fields',paths)
    print(len(paths),len(cases),counts,Counter(tuple(x[11].split(' | ')) for x in cases).most_common(1)[0][1])
if __name__=='__main__':main()
