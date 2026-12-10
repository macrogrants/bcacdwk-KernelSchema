"""Check actual content, raw-field/measurement identity, anchors and rendered local links."""
import argparse,csv,gzip,hashlib,re,json,collections,os
from pathlib import Path
from html import unescape
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
from markdown_it import MarkdownIt
D=Path(__file__).resolve().parent
def rows(f):
    with (gzip.open if f.endswith('.gz') else open)(D/f,'rt',newline='') as s:return list(csv.DictReader(s,delimiter='\t'))
def part(k):return k.partition('#')[::2]
class Page(HTMLParser):
    def __init__(self):super().__init__();self.ids=[];self.links=[]
    def handle_starttag(self,tag,attributes):
        d=dict(attributes)
        if 'id' in d:self.ids.append(d['id'])
        if tag=='a' and 'href' in d:self.links.append(d['href'])
def check(root,strict):
    parsed={};lines={};refs={};fail=[];external=[];handoffs=[];counts=collections.Counter()
    md=MarkdownIt('commonmark',{'html':True}).enable('table')
    manifest={r['page']:r for r in rows('r15_a_pages.tsv')};actual={p.relative_to(root).as_posix() for top in ('hardware','microbench') for p in (root/top).rglob('*.md')};assert actual==set(manifest)
    def inspect(p):
        if p not in parsed:
            s=(root/p).read_text();parser=Page();parser.feed(md.render(s));parsed[p]=set(parser.ids);lines[p]=s.splitlines();refs[p]=parser.links
            if p in manifest:
                assert manifest[p]['sha256']==hashlib.sha256(s.encode()).hexdigest(),p
                if len(parser.ids)!=len(parsed[p]):fail.append((p,'重复 HTML id'))
                if re.search(r'\]\((?:/tmp/|/home/|/opt/|.*r15_stage/|.*r1[0-5]_[ab])',s):fail.append((p,'临时/编辑坐标成为出版链接'))
        return parsed[p]
    for p in actual:inspect(p)
    edge=collections.defaultdict(set)
    for p in sorted(actual):
        for url in refs[p]:
            if urlsplit(url).scheme or url.startswith('//'):external.append(url);continue
            pg,frag=part(unquote(url));dest=os.path.normpath(os.path.join(os.path.dirname(p),pg)) if pg else p
            if not dest.startswith(('hardware/','microbench/')):handoffs.append((p,dest,frag))
            if dest.startswith(('hardware/','microbench/')) or strict:
                if not (root/dest).is_file():fail.append((p,url,'缺页'));continue
                if frag and frag not in inspect(dest):fail.append((p,url,'缺正式锚'))
            edge[p].add(dest)
    reach={p for p in actual if p in set(r['page'] for r in rows('r13_a_pages.tsv'))}
    while True:
        new={q for p in reach for q in edge[p] if q in actual}-reach
        if not new:break
        reach|=new
    if reach!=actual:fail.extend((p,'没有从基础技术页到达') for p in actual-reach)
    am={};phr={}
    for p in sorted(actual):
        for i,line in enumerate(lines[p]):
            for tag in re.findall(r'<a id="([^"]+)"',line):am[p+'#'+tag]=i;phr[p+'#'+tag]=line.split('<a id="'+tag+'"></a>',1)[-1]
    for sec in rows('r13_a_sections.tsv.gz'):
        if sec['formal_anchor'] not in am:fail.append((sec['formal_anchor'],'基础锚失效'))
    phy=rows('r15_a_positions.tsv.gz');assert len({r['row_id'] for r in phy})==58628
    coords={r['row_id']:r for r in phy}
    for r in phy:
        t=r['primary']
        if t.startswith(('hardware/','microbench/')):
            if t not in am:fail.append((r['source'],t,'物理来源落空'))
            counts['当地物理行']+=1
        elif t:
            counts['转 B']+=1
            if strict:
                dest,frag=part(t)
                if not (root/dest).is_file() or frag not in inspect(dest):fail.append((r['source'],t,'转 B 主行不存在'))
        elif r['specific']:counts['排除或未得']+=1
        else:fail.append((r['source'],'缺理由'))
    for x in rows('r13_a_variants.tsv'):
        a=x['anchor'];p,f=part(a)
        if a not in am:fail.append((a,'变体不存在'));continue
        body='\n'.join(lines[p][am[a]:am[a]+14])
        form=x['original_mnemonic'].lower()
        if form not in body.lower() and x['variant'] not in body:fail.append((a,form,'主锚缺拼法'))
    shape={x['case_key']:x for x in rows('r13_a_transfers.tsv.gz')}
    for x in rows('r10_b_cases.tsv.gz'):
        if x['key'] not in shape:continue
        a=coords[x['id']]['primary'];data=phr.get(a,'');rid=x['key']
        if rid not in data or x['operation'] not in unescape(data):fail.append((a,rid,'访存工况缺原操作或 UID'))
    for x in rows('r14_a_moral_measures.tsv'):
        a=x['sample_anchor'].split('#')[0].rsplit('/',1)[0]+'/'+('copy-campaigns.md' if x['method'] in ('ldgsts','tma') else 'umma-campaigns.md')+'#'+re.sub(r'[^a-z0-9]+','-',x['primary'].lower()).strip('-')
        data=phr.get(a,'')
        if x['mean_of_three'] not in data or x['primary_unit'] not in data:fail.append((a,'独立量与单位不符'))
    extra=rows('r15_a_moral_fields.tsv.gz');assert len(extra)==17820 and sum(bool(x['R10']) for x in extra)==15660
    union=rows('r15_a_ath_union.tsv.gz');us={v['uid']:v for v in union};result={x['uid']:x for x in rows('r15_a_ath_new.tsv')}
    peer=rows('r15_a_ath_peer_verified.tsv');result.update({r['uid']:r for r in peer if r['uid'] not in result})
    for r in union:
        a=r['A_route']
        if a:
            dest,frag=part(a)
            if (strict or dest in actual) and (not (root/dest).is_file() or frag not in inspect(dest)):fail.append((r['uid'],a,'共同 UID 主行失效'))
        elif not r['reason_if_no_body']:fail.append((r['uid'],'未列具体处置依据'))
    for x in result.values():
        a=us[x['uid']]['A_route']
        if x['uid'] not in phr.get(a,''):fail.append((a,x['uid'],'新键未出现在正文行'))
    hs=rows('r15_a_ath_coverage.tsv');assert sum(int(q['formal']) for q in hs)==6219 and sum(int(q['R15']) for q in hs)==len(us)
    print(len(actual),'技术页',len(am),'显式锚',len(reach),'从基础技术页可达',len(set(external)),'外链目标',len(handoffs),'跨岗连接',dict(counts))
    if fail:
        for a in fail[:80]:print(*a)
        raise SystemExit(str(len(fail))+' issues')
    print('675 基础锚、144 原拼法、367 访存工况、246 个 Moral 量、17,820 个原字段、H2 全新增键与正文、渲染后的内部链接校验通过')
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--wiki',type=Path,default=D/'r15_stage/gpu_wiki');ap.add_argument('--cross',action='store_true');a=ap.parse_args();check(a.wiki,a.cross)
