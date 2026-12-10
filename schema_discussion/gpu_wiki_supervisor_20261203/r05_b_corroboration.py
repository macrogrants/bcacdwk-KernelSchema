"""Extract checks supporting or invalidating measured work, without archiving SASS listings or logs."""
from r05_b_cells import *
def main():
 rows=read('r05_b_cell_context.tsv');keep=[]
 for r in rows:
    if {'m8_sass','m8_correctness','m7_regime','reconcile'}&set(r['visible_top_fields'].split(',')):keep.append(r)
 results=[];exceptions=[]
 with ThreadPoolExecutor(8)as ex:
    for old,d in zip(keep,ex.map(get,[r['id']for r in keep])):
        r,carrier=extract(d);k=d['id'];f=old['family'];source=d['citation'];ss=r.get('m8_sass')
        if isinstance(ss,dict):
            for fld,v in ss.items():
                if isinstance(v,(float,int)) and not isinstance(v,bool) and re.search(r'measured|target_opcode_in_backedge|expected|loop_instr_total|static_opcode_count',fld,re.I):
                    results.append([k,source,carrier,'/m8_sass/'+fld,v,'counter native count' if 'measured' in fld else 'code instruction count','动态计数用于证明实际执行的目标；静态计数需查 target 与回边'])
        p=r.get('provenance',{});p=p if isinstance(p,dict) else {}
        strings=js(r.get('m7_regime',''))+' '+js(r.get('m8_correctness',{}))+' '+js(r.get('reconcile',''))+' '+js(p.get('reason',''))+' '+js(p.get('note',''))
        flags=[meaning for pattern,meaning in [('hoist|提升','循环中目标访问可能被提升，应以实执行指令数计算'),('eliminat|折叠|CSE|强度削减','目标工作可能被编译器消去或折叠'),('reference.only|4x.saving=reference|引 KB','含先前来源重引'),('upper.bound|上界','仅能给出所述上界'),('lower.bound|下界','仅能给出所述下界'),('pollut|污染|contaminated','测量混入并发/寄存器或其它工作'),('not biject|DATA-LOSS|layout-verify UNRESOLVED','旧线性读回不能证明整块排列；另核 M003'),('needs.reprobe|未测|not exposed','某些原条件缺测或没有可观测接口'),('misalign|未对齐','违反相应对齐约束会出错'),('NVCOMP|nvCOMP','该算法需另用对应程序库'),('cross.NUMA','未获得跨 NUMA 对照'),('single.buffer|single-.?CTA','单缓冲或单 CTA 限制并发'),('refuted','与引用的先前主张不一致'),('confirmed','作者标为已有复核') ] if re.search(pattern,strings,re.I)]
        if flags:exceptions.append([k,source,carrier,js(flags),','.join([x for x in ('m7_regime','m8_correctness','reconcile') if x in r]+[f'provenance/{x}' for x in ('reason','note') if x in p]),old['evidence']])
 emit('counters',['id','citation','carrier','field','value','measure','interpretation'],results)
 emit('conditions_and_exceptions',['id','citation','carrier','reported_qualification','source_fields','evidence'],exceptions)
 print(len(results),len(exceptions))
if __name__=='__main__':main()
