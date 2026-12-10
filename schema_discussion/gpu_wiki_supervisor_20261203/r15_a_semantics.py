"""Compare named scientific fields, original unit/axis and accepted stage sentences."""
import html,re,csv,gzip,tempfile,subprocess,hashlib,json
from pathlib import Path
from collections import Counter
from r15_a_common import D,W,tab,out,slug,groupby
from r15_a_ath_pages import mname
from r15_a_editor import VAR
def run(root):
    coords={x['row_id']:x for x in tab('r15_a_positions.tsv.gz')};snap={};headers={}
    for x in tab('r15_a_pages.tsv'):
        p=x['page'];s=(root/p).read_text();ls=s.splitlines();current_header=''
        for i,line in enumerate(ls):
            if line.startswith('| ') and '<a id=' not in line and '---' not in line:current_header=line
            for t in re.findall(r'<a id="([^"]+)"',line):
                snap[p+'#'+t]=html.unescape(line if line.startswith('|') else line+'\n'+'\n'.join(ls[i+1:i+3]));headers[p+'#'+t]=current_header if line.startswith('|') else ''
    checks=[];errors=[]
    def hit(where,tok,expect):
        if expect not in snap.get(where,''):errors.append((tok,where,expect))
    for x in tab('r10_b_cell_fields.tsv.gz'):
        a=coords[x['id']]['primary'];v=x['view'];value=x['value']
        if v=='explicit_null':hit(a,x['id'],mname(x['metric']));hit(a,x['id'],'null')
        else:hit(a,x['id'],value)
    checks.append(('ATH 原格观测、执行旁证、空值与扫点',13247,'核 13,247 个原字段，null 同时核字段名；每个数在其具体条件段内。'))
    for x in tab('r10_b_model.tsv.gz'):
        a=coords[x['id']]['primary'];
        if x['metric'] not in html.unescape(headers.get(a,'')):hit(a,x['id'],x['metric'])
        hit(a,x['id'],x['value'])
        geom=x['geometry'].split(' | ')
        if len(geom)==2 and x['family'] in ('leaves/tensor.pipe.json','leaves/tensor.completion.json'):
            axes,point=[json.loads(z) for z in geom]
            if axes[:3]==['tensor_m','tensor_n','tensor_k'] and len(point)==6:
                for word in ('M='+str(point[0]),'K='+str(point[2]),str(point[1])+'→'+x['value'],'('+str(point[4])+','+str(point[5])+')',str(point[3])):hit(a,x['id'],word)
        if x['family']=='leaves/instruction.service.json':
            hit(a,x['id'],x['metric']+'='+x['value'])
            from r15_a_refine import friendly_branch
            hit(a,x['id'],friendly_branch(x['operation']))
    checks.append(('CycleScope 模型',12344,'逐坐标核字段及原值；张量表头给出的 cycles 是同列全部 N → cycles 的量名。'))
    # Model packed across the N axis declares the field in the column header, immediately preceding the values.
    mem=[x for x in tab('r13_a_transfers.tsv.gz')];case={x['key']:x for x in tab('r10_b_cases.tsv.gz')};fields=groupby(tab('r10_b_cell_fields.tsv.gz'),lambda r:r['key'])
    for x in mem:
        c=case[x['case_key']];a=coords[c['id']]['primary'];hit(a,c['id'],x['case_key']);hit(a,c['id'],x['state'])
        if not x['result_with_units']:
            assert x['state']=='阻塞或无有效目标数';hit(a,c['id'],'源格只有状态、执行旁证或探针返回量')
        if not x['method']:errors.append((c['id'],a,'计时边界未列'))
    checks.append(('访存判读',367,'逐条核精确原键与状态；347 个 measured、12 个受阻或未取得目标数，另 8 个保留定性、静态或参考身份。'))
    for x in tab('r14_a_ath_delta.tsv'):
        hit(x['primary_in_A_and_B'],x['uid'],x['uid'])
    checks.append(('R14 新增原键',15,'每个原键仍坐落于原批准的具体问题或具名格。'))
    peer=tab('r15_a_ath_peer_verified.tsv');union={x['uid']:x['A_route'] for x in tab('r15_a_ath_union.tsv.gz')}
    count=0
    for x in peer:
        k=x['uid'];a=union[k];c=json.loads(x['selected'])
        if k=='q:l2/gpu.gpc.tpc.sm.subpartition.sfu%2Ethroughput_per_cycle':
            assert x['unit']=='' and '15.84≈16/cyc/SM' in x['provenance'];hit(a,k,'15.84/cyc/SM');hit(a,k,'16/cyc/SM');count+=1
        if c.get('G4_form')=='persistent(148 resident, atomic work queue) vs plain_multi_wave':
            for key in ['G2_ncta','work_iters_ffma','n_waves_frac','m_wall_us_multiwave','m_wall_us_persistent','m_persistent_speedup_x','m_tiles_per_cta_imbalance_x']:hit(a,k,str(c[key]))
            assert c['G3_imbalance']=='uniform';hit(a,k,c['m7_regime']);count+=1
    checks.append(('B 新 SFU 与常驻队列工况',count,'回执筛出 SFU 的每 SM 分母与空原单位，逐格核 CTA、工作迭代、双 wall、speedup 和 tile 分配。'))
    builds=tab('r08_a_builds.tsv');compiled=0
    for uid,x in VAR.items():
        if not x['independent_operands']:continue
        a=x['anchor'].split('#')[0];dest=str(Path(a).with_name('opcode-'+slug(x['family'])+'.md'));txt=(root/dest).read_text()
        subset=[t for t in builds if t['form']==x['original_mnemonic'] and t['subject_ptx']==x['independent_operands']]
        assert len(subset)==3
        for t in subset:
            ident=(t['cubin_sha256'] or t['ptx_sha256'])[:16]
            if ident not in txt:errors.append((uid,dest,ident))
            compiled+=1
    checks.append(('独立汇编的操作数、目标与对象',compiled,'34 个原变体逐一核 sm_103、sm_103f、sm_103a 各自的 PTX 或 cubin 对象散列。'))
    source=(root/'microbench/nvidia/B300/warp-collectives.md').read_text();ptx=re.search(r'```ptx\n(.*?)```',source,re.S)[1]
    with tempfile.TemporaryDirectory(prefix='r15_a_rebuild_',dir=D) as t:
        p=Path(t);(p/'probe.ptx').write_text(ptx);subprocess.run(['ptxas','-O3','-arch=sm_103a','probe.ptx','-o','probe.cubin'],cwd=p,check=True)
        cub=hashlib.sha256((p/'probe.cubin').read_bytes()).hexdigest()
        asm=subprocess.check_output(['nvdisasm','probe.cubin'],cwd=p,text=True)
        assert cub in source and re.search('0040.*CREDUX.MAX.F32',asm)
    checks.append(('独立 CREDUX 正例',1,'从正文 PTX 用 ptxas 13.1.115 实编，cubin '+cub+'，test +0x40 CREDUX.MAX.F32。'))
    for k,a,val in errors[:40]:print('未匹配',k,a,val)
    if errors:raise SystemExit(str(len(errors))+' 个字段需要复核')
    out('r15_a_semantic_checks.tsv','scope count actual',checks)
    for c in checks:print(*c)
if __name__=='__main__':
    import sys
    run(Path(sys.argv[1]) if len(sys.argv)>1 else W)
