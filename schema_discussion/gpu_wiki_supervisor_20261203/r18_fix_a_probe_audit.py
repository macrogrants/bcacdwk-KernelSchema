"""Recheck each published compute_units_ext UID only through its official get verb."""
import os,json,subprocess,re,collections
from concurrent.futures import ThreadPoolExecutor
from r17_a_edit import D,W,digest,write,AID
from pathlib import Path
def main():
    root=Path.home()/'athanor';sha='4b36474c3b9525e96d13427d5a241792c306bb60'
    assert subprocess.check_output(['git','-C',root,'rev-parse','HEAD'],text=True).strip()==sha
    queue={}
    for p in sorted((W/'microbench/nvidia/B300').glob('probe-compute-units-ext-*.md')):
        for l in p.read_text().splitlines():
            if not l.startswith('|') or not AID.search(l):continue
            for uid in re.findall(r'`get (c:compute_units_ext/[0-9a-f]+)`',l):
                if uid not in queue:queue[uid]=(str(p.relative_to(W)),AID.search(l)[1])
    def query(arg):
        uid,(page,a)=arg
        raw=subprocess.check_output(['bash',str(root/'b300kb/tools/query.sh'),'get',uid]);o=json.loads(raw)
        assert o['found'] and o['id']==uid
        try:j=json.loads(o['claim'])
        except (json.JSONDecodeError,TypeError):return (page,a,uid,'truncated','','','','','','','','','','',o['citation'],digest(raw))
        c=j.get('m8_sass') or {}; hist=c.get('loop_hist') or {}
        return (page,a,uid,j.get('U2_instr',''),j.get('U6_dep_shape',''),j.get('U7_coexist',''),j.get('m2_latency_cyc',''),j.get('U4_ilp_accumulators',''),c.get('loop_instr_total',''),c.get('target_opcode_in_backedge',''),c.get('expected',''),c.get('confirmed',''),json.dumps(hist,sort_keys=True,separators=(',',':')),j.get('provenance',{}).get('phase',''),o.get('citation',''),digest(raw))
    with ThreadPoolExecutor(max_workers=4) as pool: res=list(pool.map(query,queue.items()))
    write('r18_fix_a_probe_sources.tsv.gz','page reader_anchor uid tested dependency coexist fitted_latency ilp loop_total target expected confirmed loop_hist phase citation stdout_sha256',res)
    print('queried',len(res),'families',len(set(r[0] for r in res)),'truncated',sum(r[3]=='truncated' for r in res))
if __name__=='__main__':main()
