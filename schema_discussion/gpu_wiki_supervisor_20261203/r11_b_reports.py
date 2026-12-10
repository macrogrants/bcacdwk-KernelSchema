"""Reopen the 34 public sessions. Publish selected static links and derived checks only."""
import csv
import hashlib
import io
import re
import subprocess
import sys
from collections import Counter, defaultdict
from decimal import Decimal
from pathlib import Path

from r09_b_common import D, dump, rows
from r09_b_reports import DIR
from r08_b_reports import FOCUS

INSTALL = Path('/opt/nvidia/nsight-compute/2025.4.1')
sys.path.insert(0, str(INSTALL / 'extras/python'))
import ncu_report
from r09_b_h1 import ROOT, VER

def digest(x):
    return hashlib.sha256(x).hexdigest()

def run(*cmd):
    return subprocess.check_output(list(map(str,cmd)))

def fixed_module(path):
    source = run('git','-C',ROOT,'show',VER+':'+path)
    ns = {}
    exec(compile(source,path,'exec'),ns)
    return ns

def import_page(p,*args):
    return run(INSTALL/'ncu','--import',p,*args).decode()

def main():
    rules = fixed_module('src/aka/execution/profiling/nvidia/ncu_classification.py')
    rule_cols = {k for _,r in rows('r03_b_ncu_rules.tsv') for k in re.findall(r'=(\w+__\w+(?:\.\w+)*) ',r['source_metrics_and_missing_defaults'])}
    all_interesting = { (r['report'],r['selected_opcode']):int(r['static_occurrences']) for _,r in rows('r09_b_report_instructions.tsv') }
    prior_debug = {r['report']:r for _,r in rows('r09_b_debug.tsv')}
    presence=defaultdict(dict)
    for _,row in rows('r08_b_presence.tsv'):
        presence[row['report']][row['metric']] = row['presence']=='present'
    outputs=[];sites=[]
    for i,r in rows('r08_b_launches.tsv'):
        rid=r['report']; path=DIR/rid
        assert digest(path.read_bytes()) == r['sha256']
        session={x[0]:x[1] for x in csv.reader(io.StringIO(import_page(path,'--page','session','--csv'))) if len(x)==2}
        assert session['Nsight Compute Target']==r['collector']
        raw=list(csv.reader(io.StringIO(import_page(path,'--page','raw','--csv','--print-units','base','--print-fp','--print-kernel-base','function'))))
        with (DIR/r['author_csv']).open() as f: assert raw==list(csv.reader(f))
        columns,units,values=raw
        v=dict(zip(columns,values,strict=True))
        assert all((key in v)==presence[rid][key] for key in FOCUS)
        result=ncu_report.load_report(str(path))
        assert result.num_ranges()==1 and result.range_by_idx(0).num_actions()==1
        act=result.range_by_idx(0).action_by_idx(0)
        assert act.name()==v['Kernel Name']
        bypc=defaultdict(list)
        coord_re=re.compile(r'^\s*(0x[\da-fA-F]+)\s+(?:@!?\w+\s+)?([A-Z][A-Z\d._]*)\b')
        all_sass=import_page(path,'--page','source','--print-source','sass')
        for line in all_sass.splitlines():
            m=coord_re.match(line)
            if not m or (rid,m[2]) not in all_interesting: continue
            pc,opcode=int(m[1],16),m[2]
            sa=act.sass_by_pc(pc) or ''
            assert re.search(r'(?<![A-Za-z0-9._])'+re.escape(opcode)+r'(?![A-Za-z0-9._])',sa),(rid,pc,opcode,sa)
            ptx=act.ptx_by_pc(pc) or ''
            # Predicate is separate where the tool renders @p before the PTX mnemonic.
            match=re.match(r'\s*(?:@!?%?\w+\s+)?([a-z][\w.:]*)\b',ptx)
            pop=match[1] if match else ''
            info=act.source_info(pc)
            fname=info.file_name() if info else ''
            src=fname.split('/workspace/')[-1] if fname.startswith('/workspace/') else ('cccl/'+fname.split('/cccl/',1)[1] if '/cccl/' in fname else (Path(fname).name if fname else ''))
            lineno=info.line() if info else ''
            key=(opcode,pop,src,lineno)
            bypc[key].append(pc)
        actual=Counter()
        for (op,pt,src,ln),pcs in bypc.items():
            actual[op]+=len(pcs)
            if src and src==prior_debug[rid]['source_at_acquisition_rev']:
                orig=DIR.parents[2]/'5f6902c536a2d35183d2d2cbe0ec2561364f4884'/src
                assert digest(orig.read_bytes())==prior_debug[rid]['source_sha256'] and ln<=len(orig.read_text().splitlines())
                role='作者采集修订已核'
            elif src: role='报告内头文件调试坐标；采集时原头字节未核'
            else: role='本 PC 无源码行'
            sites.append([rid,r['sha256'],op,pt or '未返回',src,ln,role,len(pcs),hex(pcs[0]),hex(pcs[-1]),digest(','.join(hex(x) for x in pcs).encode()),'IAction 同一 PC；静态映射，原操作数留 rep'])
        assert actual=={op:n for (q,op),n in all_interesting.items() if q==rid}
        sels={k:v[k] for k in rule_cols if k in v}
        findings=rules['classify'](sels)
        num_pc_metrics=sum('pcsamp' in k for k in act.metric_names())
        scalar_keys=[x for x in FOCUS[:5] if x in v]
        scalar_with_pc=[x for x in scalar_keys if act[x].has_correlation_ids()]
        assert not scalar_with_pc
        totalk=sum(map(len,bypc.values()))
        withpt=sum(len(x) for k,x in bypc.items() if k[1])
        withsrc=sum(len(x) for k,x in bypc.items() if k[2])
        w=(Decimal(v[FOCUS[0]])+Decimal(v[FOCUS[1]]))/Decimal(v[FOCUS[2]]) if FOCUS[0] in v else None
        scalars=' | '.join(k for k in scalar_keys)
        outputs.append([rid,r['sha256'],r['family'],r['method'],f'r08_b_launches.tsv:{i}',prior_debug[rid]['joined_launch'],
                        len(columns),r['collector'],r['importer'],r['passes'],r['replay'],scalars, f'{w:.6f}' if w is not None else '',
                        len(sels),','.join(sorted(sels)),','.join(f'{j[0]}-{j[2]}' for j in findings) or '无 emit',num_pc_metrics,
                        'API暴露' if hasattr(act,'timed_warp_samples') else '此版 IAction 无 timed_warp_samples 方法',
                        totalk,withpt,withsrc,len(scalar_with_pc),prior_debug[rid]['status']])
    dump('r11_b_reports.tsv','report sha family variant previous_launch previous_debug_launch verified_columns collector importer passes replay aggregate_focus GBps_sum_read_write_over_ns classifier_present_n classifier_available_inputs classifier_outputs raw_pcsamp_key_count timed_warp_api selected_static_PC with_PTX with_source aggregate_metrics_with_correlation_ids debug_scope',outputs)
    dump('r11_b_pc.tsv','report sha sass_opcode PTX_mnemonic source_at_debug original_line source_verification selected_PC_count first_PC last_PC ordered_PC_list_sha256 meaning',sites)
    print('reports/cols/selected PC/PTX/source', len(outputs),sum(r[6] for r in outputs),*[sum(r[i] for r in outputs) for i in (18,19,20)])
    print('families',Counter((r[2],r[15]) for r in outputs),'groups',len(sites))
if __name__=='__main__':main()
