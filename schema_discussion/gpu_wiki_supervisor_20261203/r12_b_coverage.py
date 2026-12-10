"""Count identity sets at their own granularity, separately from the adjudicated reader questions."""
import collections
import csv
import gzip
import hashlib
import json
import re
import subprocess
from pathlib import Path
from r12_b_reports import D,emit
from r05_b_cells import ask,get,extract
def rows(name):
    p=D/name
    with (gzip.open(p,'rt') if name.endswith('.gz') else p.open()) as f:yield from csv.DictReader(f,delimiter='\t')
def distinct(name,key):return {r[key] for r in rows(name)}
def main():
    cov=[]
    def add(view,count,unit,basis):cov.append([view,count,unit,basis])
    locks={x['repo']:x['rev'] for x in rows('r11_a_repositories.tsv')};pool=Path.home()/'gpu_wiki_collect_20261203/h1/aka'/locks['.'];trees={}
    for key,rev in locks.items():
        raw=subprocess.check_output(['git','-C',pool/key,'ls-tree','-r','-z',rev]);tab={}
        for entry in raw.split(b'\0')[:-1]:
            meta,p=entry.split(b'\t',1);mode,kind,oid=meta.decode().split();tab[p.decode()]=(kind,oid)
        trees[key]=tab
    used=collections.Counter()
    for row in rows('r11_a_source_files.tsv.gz'):
        kind,oid=trees[row['repo']].pop(row['path']);assert row['blob']==oid and locks[row['repo']]==row['rev'];used[kind]+=1
    assert not any(trees.values());add('H1 固定位置',f"{len(locks)} / {len(set(locks.values()))} / {used['blob']} / {used['commit']}",'仓位 / 修订 / blob 位置 / gitlink','git ls-tree 每路径及对象值 ↔ r11_a_source_files')
    seen=set(); counts=collections.Counter();actual=collections.Counter()
    for f in distinct('r10_b_inventory.tsv','shard'):
        for r in rows(f):
            assert r['id'] not in seen and r['physical_source'] and r['anchor'];seen.add(r['id']);counts[f,r['view']]+=1;actual[r['view']]+=1
    assert counts=={(r['shard'],r['view']):int(r['logical_rows']) for r in rows('r10_b_inventory.tsv')}
    add('R10B 行 ID',len(seen),'工况、重投影、样本、定位等；唯一索引','12 主分片按 inventory 实录去重')
    for name in sorted({r['source'] for r in rows('r10_a_page_shards.tsv')}):
        n=sum(1 for _ in rows(name));m=sum(int(x['records']) for x in rows('r10_a_page_shards.tsv') if x['source']==name);assert n==m;add('R10A '+name,n,'卡档分片物理记录',name+' ↔ page_shards.records')
    for v in ('variant','projection','historical_csv','case','quantity','finding','pending','counter','explicit_null','published_model_coordinate','moral_sample','ncu_reference'):
        add('R10B '+v,actual[v],'该视图行；logical_key、样本及量值分开','r10_b_inventory.tsv ↔ 分片物理实读')
    h10={r['atom']:r for r in rows('r10_b_h2_coverage.tsv.gz')}; h11=distinct('r11_a_ath.tsv','atom');x11=distinct('r11_a_ath_cross.tsv.gz','atom');assert h11.isdisjoint(x11) and h11|x11==set(h10)==distinct('r11_a_ath_lookup.tsv.gz','native_atom')
    official=ask('verify','--group','anchors');assert official['ok'];atoms=official['atoms'];assert atoms==6219 and official['atoms_probe_harness']==6177 and official['atoms_pending_review']==42
    add('ATH 正式总数、实见、未具名',f'{atoms}/{len(h10)}/{atoms-len(h10)}','可返回身份证与总额的差额','query.sh verify --group anchors；R10/R11 实名键集合互比')
    add('ATH R10B / R11A 主键',f"{sum(x['R9_owner']=='R10B' and bool(int(x['B_view_rows'])) for x in h10.values())} / {len(h11)} / {len(x11)}",'R10B 主归属 / R11A 编程主键 / R11A 跨引','各表用 native_atom 或 atom；相交责任不相加')
    add('R10B 工况与量',f"{sum(x['kind']=='cell' for x in h10.values())}/2206 ; {sum(x['kind']=='quantity' for x in h10.values())}/1688","实名 cell / 总 cell 与实名 quantity / 总 quantity",'R10B 键及 R6 逐主题原始分母')
    for name in ['r11_a_build_matrix.tsv','r11_a_cross_r10.tsv','r11_a_r10_resolution.tsv','r11_a_pending.tsv','r11_a_operators.tsv','r11_a_operator_builds.tsv','r10_b_pending.tsv','r11_b_h2.tsv.gz','r11_b_h3.tsv.gz','r11_a_relation_groups.tsv.gz','r11_b_history_records.tsv.gz','r11_b_private_contracts.tsv','r11_b_private.tsv','r11_b_pc.tsv','r11_b_reports.tsv','r10_b_transfer.tsv']:
        add(name,sum(1 for _ in rows(name)),'该表自身有标题数据行','分片实读；各层不相加')
    sourcebuild=Path.home()/'gpu_wiki_collect_20261203/h3/local/r8-sm103'
    counts=collections.Counter()
    for f in ('r08_a_builds.tsv','r08_a_version_builds.tsv'):
        for r in rows(f):
            p=sourcebuild/r['archive_relative_to_local_r8_sm103']
            for fn,col in [('probe.ptx','ptx_sha256'),('probe.cubin','cubin_sha256'),('probe.sass','disassembly_sha256')]:
                if r[col]: assert hashlib.sha256((p/fn).read_bytes()).hexdigest()==r[col]
                elif fn=='probe.cubin': assert not (p/fn).exists()
            counts[int(r['ptxas_rc'])==0]+=1
    add('PTX 汇编实例',f'{counts[True]} / {counts[False]}','成功 cubin / 给定输入被拒', '480 行从原件重算 SHA；160 形式×工具版本 ×3 target')
    emit('r12_b_coverage.tsv','population actual granularity verification',cov)
    # These seven pairs have equal citations per pair. The seven written inequalities are checked independently.
    out=[]
    for r in rows('r06_b_registers.tsv'):
        ck,dk=r['新cell'],r['对应dead'];c=get(ck);z=get(dk);cell,_=extract(c)
        assert c['citation'].split('@')[-1]==z['citation'].split('@')[-1]
        reason=cell['provenance']['reason'];m=re.search(r'(\d+) regs/thread x (\d+) threads = (\d+) > (\d+)',reason)
        assert m;regs,thr,need,lim=map(int,m.groups());assert regs*thr==need
        assert cell['m1_throughput_op_per_cyc_sm'] is None
        out.append([ck,dk,c['citation'].split('@')[-1],regs,thr,need,lim,'<' if need<lim else '>', '实际 launch 失败，原吞吐字段 null；原错码未给'])
    emit('r12_b_inequalities.tsv','cell same_source_dead origin regs threads product source_limit recomputed_sign scope',out)
    print('identity',len(seen),len(h10),'GT/LT',collections.Counter(x[-2] for x in out))
if __name__=='__main__':main()
