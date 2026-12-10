"""核 ATH 正式接口分母，按既有台账还原已授权证据深度，不存 verb 原文。"""
import hashlib
import json
import os
import subprocess
from collections import Counter,defaultdict
from pathlib import Path
from r09_b_common import D,rows,dump,js

ATH=Path.home()/'athanor'
ENV={**os.environ,'PATH':'/opt/venv/python3.13.12/bin:/usr/bin:/bin'}
def query(args):
    proc=subprocess.run(['bash','tools/query.sh',*args],cwd=ATH/'b300kb',env=ENV,check=True,capture_output=True)
    return json.loads(proc.stdout)
def main():
    version=subprocess.check_output(['git','-C',str(ATH),'rev-parse','HEAD'],text=True).strip()
    assert version=='4b36474c3b9525e96d13427d5a241792c306bb60'
    counts=query(['topic'])
    verify=query(['verify','--group','anchors'])
    assert verify['ok'] and verify['n_pass']==verify['n_checks']==3 and verify['atoms_probe_harness']==6177 and verify['atoms_pending_review']==42
    probe=query(['get','i:redux.sync.max.f32/merged'])
    assert probe['id']=='i:redux.sync.max.f32/merged' and probe['unit']=='cyc' and probe['measured']['latency']=='31 cyc'
    e=next(r for _,r in rows('r06_a_exact.tsv') if r['atom']==probe['id'])
    assert hashlib.sha256(probe['claim'].encode()).hexdigest()==e['claim_sha256']
    denom=list(rows('r06_a_topic_coverage.tsv'))
    route=list(rows('r06_a_routes.tsv')); exact={r['atom']:(l,r) for l,r in rows('r06_a_exact.tsv')}
    bykey={r['atom']:r for _,r in route}
    assert set(bykey)==set(exact) and len(route)==len(bykey)==4842
    obs=Counter((r['native_topic'],r['kind']) for _,r in route)
    extra=[];work=defaultdict(list)
    def rec(typ,key,n,seen,missing,locator,role):
        extra.append([typ,key,n,seen,missing,locator,role])
    for l,r in denom:
        k=(r['topic'],r['kind']);n=int(r['native']);seen=obs[k]
        assert counts['topics'][k[0]]['by_kind'][k[1]]==n and int(r['certified_native'])==seen
        rec('原生主题×种类','/'.join(k),n,seen,n-seen,f'r06_a_topic_coverage.tsv:{l}','未披露 ID 仅计数，勿猜键')
    assert counts['total']==sum(int(r['native']) for _,r in denom)==6219
    for l,r in rows('r06_a_cell_families.tsv'):
        n=int(r['native']);seen=int(r['r6_seen']); family=r['family']
        assert sum(k.startswith('c:'+family+'/') for k in bykey)==seen
        rec('cell族',family,n,seen,n-seen,f'r06_a_cell_families.tsv:{l}',r['formal_query'])
    for l,r in rows('r06_a_instruction_families.tsv'):
        for c in ['distinct_findings','distinct_i','measured_fields','verdict_fields','only_verdict','blocked']:
            v=int(r[c]);rec('指令/发现族投影',r['family']+'/'+c,v,v,0,f'r06_a_instruction_families.tsv:{l}',r['proposed_anchor'])
    csvrows=defaultdict(Counter)
    for _,r in rows('r06_a_csv_replay.tsv'):
        csvrows[r['source_row'].rsplit(':',1)[0]][r['state']]+=1
    for k,c in csvrows.items():
        rec('历史表物理行',k,c.total(),c['实取'],c.total()-c['实取'],'r06_a_csv_replay.tsv',js(c))
    for name,col in [('r06_a_observations.tsv','view'),('r06_a_open.tsv','gap_type'),('r06_a_aggregates.tsv','response'),('r06_a_source_merges.tsv','relation'),('r06_b_curves.tsv','')]:
        if col:
            for key,n in Counter(r[col] for _,r in rows(name)).items():
                rec('辅助观测或待核的独立口径',key,n,'','',name,'与原子、工作集、方法或指针重叠；各自计数')
    for l,r in route:
        main=bykey[r['main_atom']]
        assert main['atom']==main['main_atom'] and '#' in r['target_page_anchor']
        assert r['citation']==exact[r['atom']][1]['citation']
        id=r['atom'];group=(r['native_topic'],r['kind'],r['target_page_anchor'],r['state']);work[group].append(id)
    tasks=[]
    for (topic,kind,anchor,state),keys in sorted(work.items()):
        tasks.append([topic,kind,anchor,state,len(keys),'r06_a_routes.tsv',keys[0],keys[-1],
                      'R10A' if anchor.startswith('hardware/') else ('R11A' if anchor.startswith('programming/') else 'R10B'),
                      '按前四列等值过滤；原键→main_atom/own_evidence→该表来源条件、单位→更正→自写主段。pending 只写复核状态'])
    assert sum(r[4] for r in tasks)==4842
    dump('r09_b_h2_denominators.tsv','unit subdivision native_or_enumerated seen_full missing_or_partial evidence interpretation',extra)
    dump('r09_b_h2_work.tsv','native_topic kind proposed_anchor R6_state keys source_table first_id last_id H4_owner execution',tasks)
    gates=[['topic',version,counts['total'],len(counts['topics']),'r06_a_topic_coverage.tsv','35 种题类交叉逐格与此次接口计数比对'],
           ['verify --group anchors',version,verify.get('total',len(verify.get('checks',[]))),str(verify.get('passed',verify.get('ok',''))),'r04_b_counts.tsv','验收结构 '+str(list(verify))],
           ['get '+probe['id'],version,'cyc','31',e['citation'],'与冻结的 claim 指纹吻合；单 warp 依赖与吞吐另列']]
    dump('r09_b_h2_recheck.tsv','verb ATH_rev denominator_or_unit observed evidence scope',gates)
    print('live counts',counts['total'],'verified gate keys',list(verify),'types',len(extra),'shards',len(tasks))
if __name__=='__main__':main()
