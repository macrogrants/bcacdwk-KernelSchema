"""从 NCU 自己的行号恢复发布方的固定 CUDA 源；汇总可逆的关系，原件留在采集区。"""
import csv
import io
import re
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from r09_b_common import rows,dump
from r09_b_reports import DIR,run,digest

SRC=DIR.parents[2]/'5f6902c536a2d35183d2d2cbe0ec2561364f4884'
FAMILIES={'memory_paths':{'ldgsts':'memory_paths/ldgsts.cu','tma':'memory_paths/tma.cu'},
          'TMA calibration':{'tma_benchmark_kernel':'memory_paths/tma.cu'},
          'umma_throughput':{'1sm':'umma_throughput/umma_1sm.cu','2sm':'umma_throughput/umma_2sm.cu'}}
TARGET=('cp.async.cg.shared.global','cp.async.bulk.tensor','tcgen05.mma')
def one(item):
    i,r=item;p=DIR/r['report'];family=r['family']
    if family not in FAMILIES:return [r['report'],r['sha256'],f'r08_b_launches.tsv:{i}','PTX 缺、CUDA 无 lineinfo',*['']*10,'同报告 SASS 见 r09_b_report_source.tsv'],[],[]
    choices=FAMILIES[family]
    path=next(v for k,v in choices.items() if k in r['kernel'].lower() or k in r['report'].lower())
    src=SRC/path
    raw=list(csv.reader(io.StringIO(run(p,'--page','raw','--csv','--print-kernel-base','mangled').decode())))
    kernel=dict(zip(raw[0],raw[2]))['Kernel Name']
    text=run(p,'--page','source','--print-source','ptx').decode()
    header=[];entry_line=None;active=False;ptx=defaultdict(list)
    for s in text.splitlines():
        m=re.match(r'^\s*(\d+)\s+(.+?)\s*$',s)
        if not m:continue
        line,code=m.groups()
        if code.startswith(('.version ','.target ')):header.append(code)
        m2=re.search(r'\.entry\s+([^ (]+)',code)
        if m2:
            active=m2[1]==kernel
            if active:entry_line=line
        if active and any(code.lstrip().startswith(pre) for pre in TARGET):
            op=code.split()[0];ptx[op].append(int(line))
    assert entry_line is not None and ptx,(r['report'],kernel)
    mapping=run(p,'--page','source','--print-source','cuda,sass','--resolve-source-file',str(src)).decode()
    local_lines=src.read_text().splitlines()
    selected=defaultdict(list);headers=defaultdict(list);file_ok=False;current_path='';current_line=None
    for s in mapping.splitlines():
        if s.startswith('File Path:'):
            current_path=s.split(':',1)[1].strip();file_ok=Path(current_path)==src
            current_line=None
        source_line=re.match(r'^\s*(\d+)\s+',s)
        if source_line:current_line=int(source_line[1])
        ins=re.match(r'^\s*(0x[0-9a-f]+)\s+(?:@!?\w+\s+)?([A-Z][A-Z0-9._]+)',s)
        if file_ok and current_line and ins and ins[2].startswith(('LDGSTS.','UTMALDG.','UTCHMMA')):
            assert 0<current_line<=len(local_lines);selected[current_line,ins[2]].append(ins[1])
        elif current_line and ins and 'cccl/' in current_path and ins[2].startswith('UTMALDG.'):
            headers[current_path.split('cccl/',1)[1],current_line,ins[2]].append(ins[1])
    if not selected:
        assert src.is_file()
    facts=[]
    for (lineno,op),pcs in sorted(selected.items()):
        facts.append([r['report'],r['sha256'],path,lineno,op,len(pcs),pcs[0],pcs[-1],
                      'ncu cuda,sass 源关联；编译器行号可能落到行内 asm 的操作数/结尾'])
    foreign=[[r['report'],r['sha256'],'cccl/'+k[0],k[1],k[2],len(v),v[0],v[-1],'报告的调试行归属；源文本由本地工具解析，采集容器内相同头字节尚未验证'] for k,v in sorted(headers.items())]
    return [r['report'],r['sha256'],f'r08_b_launches.tsv:{i}','同一 report 的 PTX 与归档源行已配对' if selected else 'PTX 专用函数已核；所选 SASS 在此 .cu 未恢复行关联',
            path,digest(src.read_bytes()),kernel,entry_line,' | '.join(header),digest(text.encode()),
            ' | '.join(f'{k} x{len(ns)} @ {ns[0]}..{ns[-1]}' for k,ns in ptx.items()),
            len(selected),str(sum(len(v) for v in selected.values())),digest(mapping.encode()),'静态专用函数区间；各 PC 的动态周期/字节无依据'],facts,foreign

def main():
    with ThreadPoolExecutor(max_workers=3) as ex:obj=list(ex.map(one,rows('r08_b_launches.tsv')))
    dump('r09_b_debug.tsv','report report_sha256 joined_launch status source_at_acquisition_rev source_sha256 mangled_entry PTX_entry_line PTX_header PTX_view_sha256 selected_PTX_within_entry line_opcode_groups selected_SASS_PCs resolved_view_sha256 boundary',[r for r,_,_ in obj])
    dump('r09_b_debug_coordinates.tsv','report report_sha256 original_source original_line static_opcode number_of_static_PCs first_PC last_PC join_type',(f for _,facts,_ in obj for f in facts))
    dump('r09_b_debug_header_coordinates.tsv','report report_sha256 header_from_debug line static_opcode static_PCs first_PC last_PC boundary',(f for _,_,h in obj for f in h))
    print('resolved authored sources',sum(bool(a) for _,a,_ in obj),'header-only',sum(bool(h) for _,_,h in obj),'author line groups',sum(len(a) for _,a,_ in obj))
if __name__=='__main__':main()
