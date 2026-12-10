import csv,gzip,hashlib,json,re,os,html,shlex
from pathlib import Path
from tempfile import NamedTemporaryFile
from contextlib import contextmanager
from collections import defaultdict,Counter
from urllib.parse import quote
D=Path(__file__).resolve().parent
W=D/'r15_stage/gpu_wiki'
BASE=D/'r14_sample/gpu_wiki'
CARD='hardware/nvidia/B300_hardware_datasheet.md'
BI='microbench/nvidia/B300/instructions.md'
BM=BI.replace('instructions','memory')
BW=BI.replace('instructions','warp-collectives')
H='4b36474c3b9525e96d13427d5a241792c306bb60'
CY='https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/'
MO='https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz'
NP='https://github.com/gpu004/napkin-math-gpu/blob/f2b4f8fbb8ac1316f339a34f75c254aac5bd7bd7/'
FL='https://github.com/junyimei/FlashKDA/blob/ea8683469a7ab9a0f4241c8ecd8a1aab0cd28bb0/docs/cfbi-decode-decision-record.json'
def tab(f):
    with (gzip.open if f.endswith('.gz') else open)(D/f,'rt',newline='') as s:return list(csv.DictReader(s,delimiter='\t'))
@contextmanager
def staged_output(path):
    with NamedTemporaryFile(dir=path.parent,prefix='.'+path.name+'.',delete=False) as f:temp=Path(f.name)
    try:
        yield temp
        temp.chmod((path.stat().st_mode & 0o777) if path.exists() else 0o644)
        os.replace(temp,path)
    finally:
        if temp.exists():temp.unlink()
def out(f,head,rows):
    with staged_output(D/f) as temp:
        with (gzip.open if f.endswith('.gz') else open)(temp,'wt',newline='') as s:
            w=csv.writer(s,delimiter='\t',lineterminator='\n');w.writerow(head.split());w.writerows(rows)
def slug(s):return re.sub('[^a-z0-9]+','-',s.lower()).strip('-')
def uid(s):return hashlib.sha256(s.encode()).hexdigest()[:12]
def uniq(xs):return list(dict.fromkeys(str(x) for x in xs if x not in ('',None,'—')))
def join(xs,sep=' · '):return sep.join(uniq(xs))
def compact(o):
    if isinstance(o,dict):return '，'.join(f'{k}={compact(v)}' for k,v in o.items() if v not in (None,[],{}))
    if isinstance(o,list):return '['+', '.join(compact(x) for x in o)+']'
    return str(o) if o is not None else '未给'
def clean(s):
    s=str(s or '').replace('\r',' ').strip()
    s=re.sub(r'r(?:0[1-9]|1[0-5])_[ab]_[\w.-]+\.(?:py|md)(?:[:：]\d+)?','原版本记录',s)
    s=re.sub(r'(?<![A-Za-z0-9])R(?:0?[1-9]|1[0-5])(?=[AB]?[ 的在以将需从提供缺核]|，)','前期资料',s)
    s=re.sub(r'（?(?:详)?见[： ]*r\d\d_[ab]_[\w.-]+\.tsv(?:\.gz)?(?::[0-9,–—-]+)?）?','',s)
    s=re.sub(r'\s*[；|·，]?\s*r\d\d_[ab]_[\w.-]+\.tsv(?:\.gz)?(?::[0-9,–—-]+)?','',s)
    s=s.replace('本轮','此处').replace('R5/R6','具名 ATH 查询').replace('R10','历史整理').replace('R12','原件复核')
    return s.strip(' |；')
def obj(s):
    try:return json.loads(s)
    except (TypeError,ValueError):return None
def pretty(s):
    parts=[]
    for p in str(s or '').split(' | '):
        o=obj(p);parts.append(compact(o) if isinstance(o,(dict,list)) else clean(p))
    return join(parts,'；')
def field(s):
    s=s.lstrip('/');return re.sub(r'^(?:m\d+[a-z]?_|D\d+_|U\d+_|A\d+_|G\d+_)','',s)
def md(s):return str(s or '—').replace('\n',' ').replace('|','&#124;').replace('<','&lt;').replace('>','&gt;')
def code(s):return '`'+str(s).replace('`',"'").replace('|',r'\|')+'`'
def relative(a,b):
    file,_,fr=b.partition('#')
    return (os.path.relpath(file,Path(a).parent) if file!=a else '')+('#'+fr if fr else '')
def link(a,b,txt):return '['+txt+']('+relative(a,b)+')'
def ext(url,label='原件'):return f'[{label}]({url})'
LOCKS=sorted(tab('r03_a_locks.tsv'),key=lambda a:-len(a['path']))
LOC={x['fact_id']:x['link'] for x in tab('r07_a_locators.tsv')}
def cite(src,key='',fid=''):
    if fid in LOC:
        if LOC[fid].startswith('http'):return ext(LOC[fid],'厂商原列')
        return code('Nsight Compute 2025.4.1 / '+LOC[fid].split('/2025.4.1/')[-1])
    if src.startswith('b300kb://'):return code('get '+src[9:].split('@')[0].split('#/')[0]) if '@' in src else code('get '+src[9:])
    if key.startswith(('q:','c:','f:','i:','p:','t:','d:','m:','s:','n:')):return code('get '+key)
    if src.startswith('http'):
        url=re.match(r'[^ \t；，|]+',src)[0];return ext(url,'原文')+(' '+md(src[len(url):]) if src[len(url):].strip() else '')
    if 'Moral' in src or 'gb300-microbench' in src or 'b6d72b970142' in src or 'study-20261021' in src:return ext(MO,'Moral 数据包')+' '+code(re.split('(?:tar.gz!|study-20261021T202311Z/)',src)[-1])
    if '/profiles/' in src or 'profiles/' in src:
        path='profiles/'+src.split('profiles/',1)[1];path,_,p=path.partition('#');return ext(NP+path.split(' ')[0],'gpu004 原运行')+(' '+code(p) if p else '')
    if 'cfbi-decode' in src:return ext(FL,'作者记录')+' '+code(src.partition('#')[2])
    if 'CycleScope@' in src and ':' in src:
        co=src.partition(':')[2].split(' | ')[0];return ext(CY+co.split('#')[0].split(':')[0],'CycleScope 固定版')+' '+code(co.split('#',1)[-1] if '#' in co else co)
    m=re.search(r'(?:(\S+)@)?([0-9a-f]{40}):(.+)',src)
    if m:
        sha=m[2];p=m[3].lstrip('./')
        root=next((r for r in LOCKS if r['sha']==sha and (r['path']=='.' or p.startswith(r['path']+'/') or m[1]==r['path'])),None)
        if root or sha=='ebce3d754c46287d8008352c0a012b12f4f0651c':
            base=(root['url'].removesuffix('.git').replace('git@github.com:','https://github.com/') if root else 'https://github.com/alibaba/atrex-kernel-agent')+'/blob/'+sha+'/'
            if root and root['path']!='.' and p.startswith(root['path']+'/'):p=p[len(root['path'])+1:]
            p,_,tail=p.partition(':');p,_,ptr=p.partition('#')
            if p and ' ' not in p:
                n=re.match(r'(\d+)(?:[–-](\d+))?',tail)
                l=('#L'+n[1]+('-L'+n[2] if n[2] else '')) if n else ''
                return ext(base+quote(p,safe='/._-')+l,Path(p).name+((' L'+n[1]) if n else ''))+(' '+code(ptr or tail) if (ptr or tail) and not n else '')
    return code(clean(src).replace('/home/shaohanyong.shy/','~/'))
REC=tab('r13_a_records.tsv.gz'); BY={r['row_id']:r for r in REC}
RAW={}
for f in dict.fromkeys(r['source_line'].split(':')[0] for r in REC):
    for x in tab(f):RAW[x['id']]=x
SECTIONS={x['formal_anchor']:x for x in tab('r13_a_sections.tsv.gz')}
routes={}; groups={}; nav=defaultdict(set); heads={}; guides={}; minor=defaultdict(list); ids_by_uid=defaultdict(list)
def add(a,book,title,category,cols,values,members=(),identity='',scope='',specific='',fixed=''):
    page,_,frag=a.partition('#');assert page.startswith(('hardware/','microbench/')),a
    from r15_a_editor import collapse_book
    original_book=book
    book,book_title=collapse_book(book,title,category,page)
    if book!=original_book:
        heads[book]=book_title
        guides.setdefault(book,'按所需操作选择字段。对应的表给原条件、单位、测量或模型身份及固定版本出典。')
    dest=str(Path(page).with_name(book+'.md')) if book and page.startswith('microbench/') else page
    group=(dest,title,category,tuple(cols),scope);key=identity or '\x1e'.join(map(str,values))
    head=groups.setdefault(group,{})
    rid=fixed or slug(category)[:12]+'-'+uid('|'.join((dest,title,category,key)))
    if rid.startswith('-'):rid='v'+rid
    adr=dest+'#'+rid
    if rid in head:assert head[rid]==values,(dest,rid,head[rid],values)
    head[rid]=values;nav[a].add((dest,title,category,rid))
    for r in members:
        assert r['row_id'] not in routes,(r['row_id'],a,category)
        routes[r['row_id']]=(adr,specific or r['paragraph_or_table_row'],category)
        k=RAW[r['row_id']].get('key','')
        if k.startswith(('q:','c:','f:','i:','p:','d:','n:','t:','s:','m:','pr:')):ids_by_uid[k].append(adr)
    return adr
def track(r,adr,label,method):
    assert r['row_id'] not in routes,r
    routes[r['row_id']]=(adr,label,method)
def rawrows(f):return [(r,RAW[r['row_id']]) for r in REC if r['source_line'].split(':')[0]==f and r['formal_anchor'].startswith(('hardware/','microbench/'))]
def groupby(xs,fn):
    z=defaultdict(list)
    for x in xs:z[fn(x)].append(x)
    return z
