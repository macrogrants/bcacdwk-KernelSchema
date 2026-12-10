"""Recompute every visible CSV row boundary from all 144 public instruction carriers."""
from r06_a_discover import *
from r04_a_catalog import digest
def main():
    v=read('r04_a_variants');names=[r['ptx_or_probe_label']for r in v]
    pat=re.compile(r'(?<!\S)([a-zA-Z][\w-]*),('+'|'.join(re.escape(n)for n in sorted(names,key=len,reverse=True))+r'),')
    found=defaultdict(list);ncol={'instruction_measured.csv':3,'tensorcore.csv':4,'sync_async.csv':2,'memory_bandwidth.csv':2}
    for vr,response in zip(v,batch(q,[['get',r['atom_id']]for r in v])):
        assert vr['atom_id']==response['id'];s=response['source_text'];a,b=map(int,s['lines'].split('-'));body=s['text'];mm=list(pat.finditer(body));short=body.endswith(' ...')
        assert mm and mm[0].start()==0 and (short or len(mm)==b-a+1)
        for i,match in enumerate(mm):
            end=mm[i+1].start() if i+1<len(mm) else len(body);row=next(csv.reader([body[match.start():end].strip()]));col=ncol[s['page'].rsplit('/',1)[1]];key=s['page']+':'+str(a+i)
            assert len(row)>col+2 and a+i<=b
            found[key].append((row[1],row[col],row[col+1],row[col+2],response['id'],not short or i+1<len(mm)))
    outrows=[]
    for r in read('r05_a_csv_facts'):
        key=r['source_line_key'];rs=found.get(key,[]);full=any(v[-1] for v in rs);visible=bool(rs)
        if rs:assert all((r['op'],r['metric'],r['original_value'],r['original_unit'])==v[:4]for v in rs)
        assert (full,visible)==(r['row_state']=='实取',r['row_state']!='该原行首不可见')
        outrows.append([key,r['row_state'],r['atom_id'],r['metric'],r['original_unit'],digest(r['original_value']) if visible else '',js(sorted(set(v[4]for v in rs))),js(sorted(set(v[4]for v in rs if v[5])))])
    assert len(found)==179 and sum(bool(r[-1]!='[]') for r in outrows)==178 and len(outrows)==184
    out('csv_replay','source_row state atom field original_unit value_sha256 carriers_with_visible_row carriers_with_row_end',outrows)
if __name__=='__main__':main()
