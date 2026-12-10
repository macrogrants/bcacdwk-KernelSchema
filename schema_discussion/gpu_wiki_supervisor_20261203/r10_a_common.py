"""R10 卡页取证共用的源行读写函数。TSV 的坐标为物理起始行。"""
import csv
import functools
import gzip
import json
import re
import subprocess
from collections import defaultdict
from pathlib import Path

D=Path(__file__).resolve().parent
C=Path.home()/'gpu_wiki_collect_20261203'
SHA='e09aea9a1c888171d188559398e9d9ebe5b9eadf'
ROOT=C/'h1/aka'/SHA
PRIVATE='448ab852500e244b07dff024418c27e6d097f320'
B='hardware/nvidia/B300_hardware_datasheet.md#'
HEAD='id source_row source_coordinate original_subject scope field source_value original_unit conditions evidence reader_use main_anchor action main_id rights'.split()
@functools.lru_cache(None)
def read(f):
    p=D/f
    with (gzip.open(p,'rt') if f.endswith('.gz') else p.open()) as s:
        rr=csv.DictReader(s,delimiter='\t');_=rr.fieldnames;out=[]
        while True:
            i=rr.line_num+1
            try:row=next(rr)
            except StopIteration:break
            out.append((i,row))
    return out
def dump(name,head,rows):
    with (D/('r10_a_'+name+'.tsv')).open('w') as s:
        w=csv.writer(s,delimiter='\t',lineterminator='\n');w.writerow(head)
        for row in rows:w.writerow([str(x).replace('\n',' ↩ ') for x in row])
@functools.lru_cache(None)
def blob(repo,rev,path):
    return subprocess.check_output(['git','-C',repo,'show',rev+':'+path]).decode()
def rawv(v):
    if v is None:return 'null'
    if isinstance(v,str):return v
    return json.dumps(v,ensure_ascii=False,separators=(',',':'))
def route(card,sect):
    vendor='amd' if card.startswith(('MI','gfx','AMD','RDNA','CDNA')) else 'nvidia'
    return f'hardware/{vendor}/{card}_hardware_datasheet.md#{sect}'
def section(k):
    k=k.lower()
    for tag,pat in [
        ('roofline',r'roofline|ridge|脊点'),('power-thermal',r'tdp|tgp|cooling|thermal|temperature|power|°c|瓦'),('interconnect',r'nvlink|pcie|pci |hbi|p2p|nic|switch'),('numeric-behavior',r'format|accum|precision mode|numerical|浮点格式'),('memory',r'vram|gddr|hbm|memory bandwidth|memory interface|memory data rate|bandwidth.*d2d|global memory|capacity_gb|mem.*capacity'),('on-chip-memory',r'cache|l2|l1|lds|bank|smem|tmem|register file|vgpr|sgpr|shared.mem|register_file|shared_memory'),('tensor-core',r'tensor.*(throughput|peak)|mfma|(^|\W)(bf16|fp16|tf32|fp8|fp6|fp4|int8|mma)(\W|$)'),('compute',r'fp32|fp64|flops|tops|cuda throughput'),('synchronization',r'barrier|fence|synchron|clusterlaunchcontrol'),('identity',r'architecture|capability|sm_arch|vendor|product|form factor|release|llvm target'),('execution-limits',r'.*')]:
        if re.search(pat,k):return tag
def use(s):
    return {'memory':'为显存常驻量或带宽分母选取本板型对应值。','on-chip-memory':'确定缓存工作集或每 SM/CTA 的资源预算，保留原分母。','execution-limits':'用于核对该层级的 launch 资源或并发假设。','power-thermal':'配置功率上限、板型散热及负载持续时间分别判断。','interconnect':'核实端点和单双向分母后再解释传输。','compute':'为该精度和执行单元选算力分母。','tensor-core':'按数据格式、执行单元及稠密／结构稀疏选择矩阵计算分母。','identity':'按原产品和体系结构筛选适用实例。','numeric-behavior':'核对操作数、scale 与输出精度。','roofline':'用同种计算路径和存储层的 FLOP/s ÷ byte/s 比较输入算术强度。','synchronization':'确定参与者、同步对象和完成边界。'}.get(s,'按该原字段回查对应的运行环境或技术条件。')
def row(id,ref,loc,sub,scope,field,val,unit,cond,kind,meaning,anchor,act='可写',primary='',rights=''):
    return [id,ref,loc,sub,scope,field,val,unit or '原字段无独立单位',cond,kind,meaning,anchor,act,primary or id,rights]
def display_unit(value,col,key):
    # Keep the originating spelling and mixed expression. Do not infer a numeric unit from a display field.
    pat=r'(?<![A-Za-z0-9])(?:(?:[kKMGTPE]?i?B|bytes?)(?:/(?:s|SM|CU|clock|clk|wave|thread))?|(?:[TP]?FLOPS|[PT]?OPS)(?:/W)?|FLOPs/Byte|[GM]Hz|GT/s|Gbps|Gb/s|[kK]?W|bits?|°C|cycles?|threads?|lanes?|regs/thread)(?![A-Za-z])'
    hit=list(dict.fromkeys(re.findall(pat,value,re.I)))
    if hit:return ', '.join(hit)
    if 'sparsity' in col.lower() or 'peak' in col.lower():
        return 'TOPS（INT 行，见同行及主表表头）' if key.startswith('INT') else ('TFLOPS' if re.search(r'FP\d|BF16|TF32',key) else col)
    return col if re.search(r'FLOP|TOPS|cycles|latency|bandwidth',col,re.I) else '原格无独立单位'
def gid(f,i):return f'{f}:{i}'
