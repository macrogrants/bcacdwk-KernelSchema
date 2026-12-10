"""Read original experience records plus their historical source paragraphs; keep coordinates and diagnostic routing."""
import json
import re
from collections import Counter,defaultdict
from r03_b_source import Objects
from r09_b_common import rows,dump
from r09_b_h1 import ROOT

P=re.compile(r'\bncu\b|nsight[ -](?:compute|systems)|\b(?:rocprof[a-z0-9_-]*|nsys|acuprof|kineto|CUPTI)\b|\b(?:smsp|dram|sm|l1tex|lts|gpu|launch|profiler)__\w+|counter.*profiler',re.I)
old_paths={}
rk='r03_b_records.tsv'
def tags(t):
    qs=[
        ('old-amd',r'\brocprof\w*|SQ_WAVES|rocprofiler|Omniperf'),
        ('old-timeline',r'nsight systems|\bnsys\b|CUPTI|kineto'),
        ('hotspots',r'PC sampl|pcsamp|SourceCounters|[Ss]ource [Cc]orrel|[Dd]isassembl|lineinfo|nvdisasm|\bSASS\b'),
        ('decision',r'estimated.speedup|\b[Hh]euristic|rule.result'),
        ('traffic',r'dram__|l1tex__|lts__|GB/s|TB/s|[Hh]it [Rr]ate|[Cc]oalesc|[Bb]ank.conflict|sector'),
        ('scheduler',r'SchedulerStats|WarpStateStats|smsp__|[Ss]coreboard|[Ee]ligible [Ww]arp|[Ss]tall'),
        ('resources',r'[Oo]ccupancy|registers?.(per|/).thread|[Ss]pill|[Ss]mall.grid|[Tt]ail [Ee]ffect'),
        ('sol',r'sm__throughput|[Rr]oofline|[Ss]peed[Oo]f[Ll]ight|compute.bound|MFU'),
        ('window',r'[Rr]eplay|[Cc]lock.control|[Cc]ache.control|[Ww]arm.?up|NVTX|--kill|CUDA [Gg]raph|\b[Dd]uration\b|[Nn]oise'),
        ('launch',r'--launch|--kernel|--devices?|--target-processes|[Gg]rid|[Bb]lock [Ss]ize|[Kk]ernel [Nn]ame'),
        ('read',r'--import|\.ncu-rep|--page|[Pp]ars(e|ing)|[Cc]sv|[Cc]olumn|--query-metrics|--list-section'),
    ]
    return [k for k,p in qs if re.search(p,t,re.I)]
def identifiers(t):
    return ','.join(dict.fromkeys(re.findall(r'(?<!\w)(?:smsp|dram|sm|l1tex|lts|gpu|launch|profiler)__[\w.]+|(?<!\w)--(?:[a-z][a-z0-9-]+)',t)))[:900]
def terms(t):
    return ','.join(dict.fromkeys(('counter…profiler' if x.group().lower().startswith('counter') else x.group().lower()) for x in P.finditer(t)))[:220]
def path_case(p,target):
    if 'orin-profiling' in p:return 'NVIDIA Jetson Orin/SM8.7，源码目录 b200 与原章冲突'
    if '/amd/' in p:return target+'，按原 AMD 章'
    if '/hopper/' in p:return target+'，按原 Hopper 章'
    if 'geforce' in p:return target+'，按原 SM120 章'
    return target or '版本及卡型依原段'
def main():
    reader=Objects(ROOT);docs=defaultdict(list); blobs={}; members=defaultdict(list)
    origins=defaultdict(list)
    for i,r in rows('r03_b_migration_origins.tsv.gz'):
        origins[r['record']].append((i,r))
    for i,r in rows('r03_b_old_sections.tsv'):
        docs[r['path']].append((i,r))
    table=[]; record=[]; sections=0; named=0
    for path,parts in docs.items():
        s=reader.read(parts[0][1]['blob']).splitlines();blobs[path]=s
        for i,r in parts:
            sections+=1;lo,hi=map(int,(r['start'],r['end']))
            t='\n'.join(s[lo-1:hi])
            if not P.search(t):continue
            topic=tags(t) or ['read']
            if '/amd/' in path:topic=['old-amd']+[k for k in topic if k!='old-amd']
            ordinal=len(table)+2
            members[path].append((lo,hi,ordinal))
            table.append([path,r['blob'],lo,hi,r['section_anchor'],terms(t),identifiers(t),'|'.join(topic),topic[0],f'r03_b_old_sections.tsv:{i}',
                          '历史原段；使用前回源核原卡、采集器和证据层；独立程序示例不作采集'])
    for i,r in rows(rk):
        doc=json.loads(reader.read(r['record_blob'])); assert r['record_id']==doc['id']
        d=doc['payload']; t=json.dumps(d,ensure_ascii=False); path=r['old_path']
        tokens=P.search(t); topic=(tags(t) or ['read'])
        if '/amd/' in path:topic=['old-amd']+[k for k in topic if k!='old-amd']
        refs=origins[r['record_id']]; anchors=[]
        for oi,it in refs:
            a=it['line_or_original_interval'];ints=[int(n) for n in re.findall(r'\d+',a)] if re.fullmatch(r'[\d,; .–-]+',a) else []
            if it['canonical_source']!=path or not ints:continue
            for lo,hi,ix in members.get(path,[]):
                if any(lo<=k<=hi for k in ints):anchors.append(ix)
        explicit=r['primary_topic'].startswith('工具')
        if explicit or tokens: state='直接诊断或先前分类候选，回本记录原段';top=topic[0];named+=1
        elif anchors: state='迁移值直接关联含工具词的历史段，可引该段；本记录无独立采集';top='history'
        else:state='本记录未命中专向判据；同页其他段独立处理，沿 R3 原主题去向';top='history'
        if r['migrated_type']=='symptom-card':state+='；生成器首成员路径，回技术卡集合'
        branch=terms(t) if tokens else ''
        record.append([r['record_id'],r['migrated_type'],r['record_path'],r['record_blob'],r['old_tree'],path,r['old_blob'],path_case(path,r['product'] or r['arch']),r['dsl'],str(explicit),branch,state,top,'|'.join(topic) if tokens or explicit else '',','.join(map(str,sorted(set(anchors)))),'r03_b_migration_origins.tsv.gz:'+str(refs[0][0]) if refs else '',f'{rk}:{i}',r['primary_topic']])
    reader.close()
    dump('r11_b_history_sections.tsv.gz','old_path blob start end old_heading matched_tokens method_flags_and_metrics topics main_question r3 evidence',table)
    dump('r11_b_history_records.tsv.gz','id type record_path record_blob old_revision old_path old_blob original_scope frontend prior_tool_candidate matched_tokens state main_question other_questions direct_matching_section_ledger_rows first_migration_origin original_record previous_route',record)
    print(len(record),named,len(docs),sections,len(members),len(table),Counter(x[11].split('；')[0] for x in record))
if __name__=='__main__':main()
