"""Resolve R10 implementation/metric referrals to the fixed file, line and admissible technical subject."""
from functools import lru_cache
import hashlib
import re
import subprocess
from r13_a_plan import rows,write,ROOT,uniq
from r13_b_routes import blocked,stack_of,sem
from r13_b_catalog import BF,H100,a,CUDA
from r10_a_common import ROOT as LOCK
kinds=('交给代码/算子岗·实现、静态 tile 或测试条件','交给 Programming·模板配置/动态共享内存门禁','实现示例或检查步骤','交叉·原卡/工作负载','交给 Profile·工具计数定义','交给 Profile·NCU 指标名与描述','交给 Profile·NCCL Inspector 的 send/recv 字段','排除作卡资源；实现假设单列')
wanted={r['id']:r for r in rows('r10_a_secondary.tsv') if r['action'] in kinds}
files={}
keys={r['source_coordinate'].rsplit(':',1)[0] for r in wanted.values()}
for i,r in enumerate(rows('r11_a_source_files.tsv.gz'),2):
    key=r['rev']+':'+r['repo']+'/'+r['path']
    if key in keys:files[key]=(r,i)
@lru_cache(None)
def gitlines(repo,blob):
    return subprocess.check_output(['git','-C',str(LOCK/repo),'cat-file','blob',blob]).splitlines()
out=[]
for k,r in wanted.items():
    loc,num=r['source_coordinate'].rsplit(':',1);f,line=files[loc];source=gitlines(f['repo'],f['blob'])[int(num)-1]
    why=blocked(f['repo'],f['path'],f['license'],f['R11_disposition']);dest='';text=source.decode('utf-8','replace').strip()
    if why:act='来源或权源限制';desc=why+'；原卡属性如有独立依据，沿卡页。'
    elif r['action'].startswith('交给 Profile'):
        act='跨引工具测法'; dest=a(H100,'other-tools') if 'AMD' in r['reader_use'] or ('指标名' not in r['action']) else a(BF,'metrics')
        desc=r['reader_use']+' 本原行为指标或工具说明。'
    elif r['action']=='实现示例或检查步骤':
        act='方法索引';desc=r['reader_use']
    elif r['id']=='CONST-7':
        act='工作负载模型';dest='programming/cuda-cpp/kernel-optimization.md#reuse'
        match=re.search(r'peak_bandwidth_TBps\s*=\s*([\d.]+)',text)
        assert match and match[1]=='3.35'
        text=match[0];desc='原文 H100 带宽估算调用传 peak_bandwidth_TBps=3.35；R3 扫描只截到整数 3。该分母属于上述工作负载示例。'
    else:
        p=f['path'];stack=stack_of(f['repo'],p,{});act='跨引实现工况'
        family='resource'
        if 'bench' in p.lower():family='reference'
        elif r['field'] in ('2SM','TMA') or r['source_value'] in ('2 SM','2SM','1SM'):family='tiling'
        dest=sem(family,stack);desc=f"{r['source_value']} 是此处的实现配置或原说明，保留该例的输入、架构与调用处。"
        if 'interview/notes' in p:act='示例条件';desc='该面试笔记的估算或教程配置。缺具名硬件和原测法。'
    out.append(dict(id=k,anchor=dest,role=act,reading=desc,source_file=f'r11_a_source_files.tsv.gz:{line}',blob=f['blob'],line=num,line_sha256=hashlib.sha256(source).hexdigest(),source_slot=text if dest and '专有' not in f['license'] else r['field'],file_license=f['license']))
write('r13_a_source_edges.tsv','id anchor role reading source_file blob line line_sha256 source_slot file_license',out)
