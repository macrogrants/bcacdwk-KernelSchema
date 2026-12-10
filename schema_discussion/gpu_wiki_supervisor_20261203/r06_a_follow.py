"""Follow named thermal/measurement series, cited pages, engineering conflicts and B's returned keys."""
from r06_a_classify import *
from r06_a_replay import getids
from r05_b_input import page
from collections import defaultdict
def main():
    seen,kp=gather();jobs={}
    def add(args,reason,scope=''):
        jobs.setdefault(tuple(args),(reason,scope))
    sections={'卡型、时钟及资源':'identity chip_scale clocks clock_model droop_model capacity memory_system capabilities',
              '计算与指令':'fp32_alu fp64_alu int_alu cvt_unit packed_16b sfu_mufu lsu_ref fp32_throughput dependency_shape predication_divergence',
              'MMA 数据供给与启动固定成本':'block_scale mma_handshake handshake mma_sync_path prologue idesc collector_ws issuer_poll_cost mma_tmem_write_port mma_accumulate_vs_overwrite',
              '同步、调度与稳态':'sched_remaining grid_sched fence_cost per_scheduler_placement scheduler_sharing steady_thermal'}
    for reason,groups in sections.items():
        for g in groups.split():
            root='q:arch/'+g
            if any(k==root or k.startswith(root+'.') for k in seen):add(['get',root],reason+'，在已有正式量中命名的族')
    for k in sorted(seen):
        if k.startswith('q:') and k.endswith('[0]'):add(['get',k[:-3]],'查询该公开曲线的成员；索引名称来自既有正式精确返回')
    for k in sorted(seen):
        if k.startswith('n:') and '~'not in k:
            cmp=k[2:];args=['search',cmp.split('.')[-1]+' contains connections','--kind','component','--limit','20']
            add(args,'该已见组件的上游、下游及共享边')
    # Nontechnical citations may be absent; page indicates source-only coordinates if so.
    for k in sorted(seen):
        if not k.startswith('p:') or 'layer2_components/'in k or '/idioms/'in k and not k.endswith('reference_notes.md'):continue
        d,c=page(k)
        for i,line in enumerate(c.splitlines(),1):
            for name in re.findall(r'(?<![\w.-])([A-Za-z0-9_./-]+\.md)\b',line):
                base=name.rsplit('/',1)[-1]
                if not base or base=='README.md':continue
                add(['page',base],'正式页中实有的引用 '+k+'#L'+str(i))
    for r in read('r05_a_quantity_open'):
        k=r['atom_id'];p=k.split('.curve')[0];add(['get',p],'R5 部分曲线：核父项显示的来源、单位和截断')
    add(['search','DFMA 61824 register gate 448 nacc=64 0x3333 GPU1','--kind','cell','--limit','10'],'R6 B 独立发现的寄存器门禁原问题')
    for family,terms in [('chip','cuBLAS nvJet kernel naming tile CGA precision'),('chip','profiler validation calibration reference datasets hardware performance'),('compute','ibuffer warp scheduler rf_cache uniform pipe group register'),('sync','cluster topology barrier shares prior SM DSMEM synchronization')]:
        add(['search',terms,'--kind','page' if family=='chip' else 'component','--topic',family,'--limit','20'],'已见 README/组件的具名读者问题',family)
    logs=[];hits=defaultdict(set);nt=defaultdict(set)
    for (a,(why,t)),d in zip(jobs.items(),batch(q,list(jobs))):
        ids=set(k for k,_,_ in getids(d))
        for k in ids:hits[k].add(js(a))
        if t:
            for h in d.get('results',[]):
                if not h.get('linked_as'):nt[h['id']].add(t)
        limits={k:d[k] for k in ('count','showing','total_matches','other_match_count','omitted_for_cap','truncated','source_files') if k in d}
        logs.append([js(a),why,js(limits),js(sorted(ids)),hashlib.sha256(js(d).encode()).hexdigest()])
    out('follow_queries','argv purpose limits returned_ids canonical_sha256',logs)
    out('public_followup','atom native_topics example_argv',[[k,js(sorted(nt[k])),sorted(v)[0]] for k,v in sorted(hits.items())])
    print('documented followups',len(logs),'keys',len(hits),'new',len(set(hits)-seen))
if __name__=='__main__':main()
