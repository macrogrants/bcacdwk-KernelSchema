"""离线读取发布包的 34 个 NCU 报告，保留静态图定位与选定助记符统计。"""
import csv
import hashlib
import io
import re
import subprocess
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

DISC = Path(__file__).resolve().parent
DIR = (Path.home() / 'gpu_wiki_collect_20261203/h3/Antoniomv7/gb300-microbench'
       / 'b6d72b970142dbed778212e25b1e73cb0abf3a38/runs/study-20261021T202311Z')
KEYS = ('UTCHMMA', 'UTMALDG', 'UTMALDG2', 'UTMALDG4', 'UTCOMMA', 'LDGSTS', 'UTCCP', 'UBLKCP', 'UTCBAR', 'UTMALD', 'UTMAST')

def digest(data):
    return hashlib.sha256(data).hexdigest()

def run(path, *args):
    proc = subprocess.run(['ncu', '--import', str(path), *args], capture_output=True, check=True)
    return proc.stdout + proc.stderr

def write(name, columns, data):
    with (DISC/name).open('w') as f:
        out = csv.writer(f, delimiter='\t', lineterminator='\n')
        out.writerow(columns)
        out.writerows(data)

def report(item):
    i, row = item
    p = DIR/row['report']
    assert digest(p.read_bytes()) == row['sha256']
    raw = list(csv.reader(io.StringIO(run(p,'--page','raw','--csv','--print-units','base','--print-kernel-base','function').decode())))
    assert len(raw) == 3, (p,len(raw))
    data = dict(zip(raw[0],raw[2],strict=True))
    with (DIR/row['author_csv']).open() as original:
        header, units, values = list(csv.reader(original))
    author = dict(zip(header,values,strict=True))
    assert data['Kernel Name'] == author['Kernel Name'] and row['kernel'] in data['Kernel Name']
    assert data['device__attribute_display_name'] == row['gpu']
    source = run(p,'--page','source','--print-source','sass')
    locations = defaultdict(list)
    static_rows = []
    for line in source.decode().splitlines():
        hit = re.match(r'^\s*(0x[0-9a-fA-F]+)\s+(?:@!?\w+\s+)?([A-Z][A-Z0-9.\_]+)\b',line)
        if hit:
            address, op = hit.groups()
            static_rows.append(address)
            if op.split('.')[0] in KEYS:
                locations[op].append(address)
    def view_status(view):
        stdout = run(p,'--page','source','--print-source',view)
        lines = stdout.decode().splitlines()
        if 'Unable to open source file' in stdout.decode():
            return '默认源码路径未命中；按明确的采集修订解析见 r09_b_debug.tsv',digest(stdout)
        if 'not available' in stdout.decode() or 'No lineinfo' in stdout.decode():
            return '导入器明确缺少该视图',digest(stdout)
        return f'导入器 PTX 源视图 {len(lines)} 行；专用 entry 另核' if view=='ptx' else f'导入器源码视图 {len(lines)} 行',digest(stdout)
    ptx, ptx_hash = view_status('ptx')
    cuda, cuda_hash = view_status('cuda')
    assert len(set(static_rows)) == len(static_rows)
    out = [row['report'],row['sha256'],row['family'],data['Kernel Name'],row['gpu'],row['cc'],row['collector'],
           row['importer'],f'r08_b_launches.tsv:{i}',len(static_rows),static_rows[0] if static_rows else '',
           static_rows[-1] if static_rows else '',digest(source),ptx,ptx_hash,cuda,cuda_hash]
    refs = [[row['report'],row['sha256'],op,len(addrs),addrs[0],addrs[-1],
             hex(int(addrs[0],16)-int(static_rows[0],16)),f'r08_b_launches.tsv:{i}',
             '同一原报告所含静态机器码；聚合计数无逐 PC 归因']
            for op,addrs in sorted(locations.items())]
    return out,refs

def main():
    with (DISC/'r08_b_launches.tsv').open() as f:
        rows=list(csv.DictReader(f,delimiter='\t'))
    with ThreadPoolExecutor(max_workers=4) as pool:
        res=list(pool.map(report,enumerate(rows,2)))
    write('r09_b_report_source.tsv',
          'report report_sha256 family raw_kernel raw_GPU CC collector importer parent_launch static_SASS_PCs first_PC last_PC sass_view_sha256 PTX_view PTX_sha256 CUDA_view CUDA_sha256'.split(),
          [r[0] for r in res])
    write('r09_b_report_instructions.tsv',
          'report report_sha256 selected_opcode static_occurrences first_PC last_PC first_offset_from_initial_PC parent_launch use'.split(),
          (a for _,rr in res for a in rr))
    print('reports',len(res),'selected report/opcode pairs',sum(len(s) for _,s in res))

if __name__=='__main__':
    main()
