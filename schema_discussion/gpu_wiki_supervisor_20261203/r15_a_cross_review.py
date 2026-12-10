"""Check every current A→B record and the visible B→A navigation against actual HTML anchors."""
import csv,gzip,html,os,re
from pathlib import Path
from urllib.parse import unquote,urlsplit
from collections import defaultdict,Counter
from r15_a_common import D,W,tab,out
def main(w=W):
    ids={}
    def exists(a):
        pg,sep,frag=a.partition('#')
        if pg not in ids:
            f=w/pg
            ids[pg]=set(re.findall(r'<a id="([^"]+)"',f.read_text())) if f.is_file() else set()
        return (w/pg).is_file() and (not sep or frag in ids[pg])
    reports=[]
    pairs=[('r15_a_positions.tsv.gz','primary'),('r15_a_upstream.tsv.gz','primary'),('r15_a_h3.tsv','primary'),('r15_a_corrections.tsv.gz','reader_judgment'),('r15_a_corrections.tsv.gz','exact_related_fields'),('r15_a_ath_union.tsv.gz','A_route'),('r15_a_ath_union.tsv.gz','B_route'),('r15_a_cross_published.tsv','primary')]
    for file,column in pairs:
        ct=Counter()
        for r in tab(file):
            for a in r[column].split(' | '):
                if a.startswith(('programming/','profile/')):ct[a]+=1
        assert all(exists(a) for a in ct),[(a,c) for a,c in ct.items() if not exists(a)]
        reports.append((file+' / '+column,'A → B',sum(ct.values()),len(ct),'实树正式主锚均可达'))
    upstream=tab('r15_a_upstream.tsv.gz');h3={r['source_line']:r for r in tab('r15_a_h3.tsv')}
    for r in tab('r15_b_A_receipt_redirects.tsv'):
        old=upstream[int(r['source_line'])-2];new=r['new_reader_primary']
        assert old['primary']==new and h3[old['source_line'].split(':')[1]]['primary']==new and exists(new)
    b={x['member']:x for x in tab('r15_b_release_reports.tsv')};raw={x['id']:x for x in tab('r10_b_h3_observations.tsv.gz') if x['view']=='moral_ncu'}
    witness=[]
    for r in tab('r15_a_positions.tsv.gz'):
        if r['row_id'] in raw:
            x=raw[r['row_id']];report=b[x['key']];assert r['primary']==report['primary'] and exists(r['primary'])
            witness.append((r['row_id'],x['key'],report['sha256'],x['metric'],x['unit'],r['primary']))
    assert len(witness)==204 and len({s[1] for s in witness})==34
    out('r15_a_204_report_targets.tsv','position report sha256 field unit primary',witness)
    device={r['field']:r['primary'] for r in tab('r15_a_moral_device_keys.tsv')};matches=0
    for r in tab('r15_b_release_report_fields.tsv.gz'):
        if r['key'] in device:
            assert exists(r['primary']) and device[r['key']]==r['primary'];matches+=1
    assert matches==5644
    reports.append(('r15_b_release_report_fields.tsv.gz / primary','B → A',matches,len(device),'34 报告的 166 个设备键逐编号和实际卡表锚'))
    from markdown_it import MarkdownIt
    from r15_a_check import Page
    md=MarkdownIt('commonmark',{'html':True}).enable('table');links=[]
    for file in [w/'README.md']+[f for top in ('programming','profile') for f in (w/top).rglob('*.md')]:
        rel=file.relative_to(w).as_posix();p=Page();p.feed(md.render(file.read_text()))
        for href in p.links:
            if urlsplit(href).scheme:continue
            pg,sep,frag=unquote(href).partition('#');dest=os.path.normpath(os.path.join(os.path.dirname(rel),pg)) if pg else rel
            if dest.startswith(('hardware/','microbench/')):
                anchor=dest+('#'+frag if sep else '');assert exists(anchor),(rel,href,anchor);links.append(anchor)
    reports.append(('README + programming + profile 的全部 Markdown 链接','B → A',len(links),len(set(links)),'渲染后相对路径和段内锚通过'))
    out('r15_a_cross_anchor_checks.tsv','population direction positions distinct_targets result',reports)
    print('8 上游位置及 H3 原行，204 个报告原字段，5,644 个 B 设备字段，以及各正式跨岗台账、根与 B 回链全部通过。',len(links),'个 B / 根回链')
if __name__=='__main__':
    import sys
    main(Path(sys.argv[1]) if len(sys.argv)>1 else W)
