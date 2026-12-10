"""Reconstruct the tested 3.x convolution from the driver's real arguments and types."""
from r16_b2_core import *
from r16_b2_scope import known
from unittest.mock import patch as substitute
import r16_scope_max1_select as sel
pg='programming/cute-cpp/selecting-a-collective.md'
def compact(s):
    for k in ('cutlass::','cute::','conv::collective::','epilogue::fusion::','epilogue::thread::','gemm::kernel::'):
        s=s.replace(k,'')
    return s.replace('layout::','').replace('arch::','')
def fmtshape(s):return compact(s).replace('Shape<','(').replace('> ',') ').replace('>',')').replace('_','')
def run():
    cases=list(records('r16_scope_max1_conv_cases.tsv.gz'));cases_by={r['case']:r for r in cases};targets=defaultdict(list);witness=[];case_dest={}
    for r in cases:
        key=r['case'];s=lines(r['repo'],r['blob']);lo=int(r['start']);hi=int(r['end'])
        if r['closed']=='0':
            ns=[n for n in range(lo-1,hi) if re.match(r'\s*using ProblemShape\s*=',s[n])];assert len(ns)==2 and sel.full_tokens(s[ns[0]])==sel.full_tokens(s[ns[1]])
            s1=s.copy();s1[ns[1]]='';src='\n'.join(s1)
            with substitute.object(sel,'source',return_value=src):
                cb=next(x for x in sel.test_cases(r['repo'],r['path'],r['blob']) if x['lo']==lo)
            ma,ep=cb['ma'],cb['ep'];assert cb['full'] and not cb['unknown']
            r.update(operator=ma[2],main_A_B_acc='|'.join(ma[3:10]),epilogue_C_D='|'.join(ep[7:13]),tile_cluster_stage_schedule='|'.join(ma[10:]),optional_fusion=ep[14] if len(ep)==15 else '')
        # Capture compute/storage precision from the actual epilogue used by this case, even for a source-local unused ElementOut.
        ts=sel.test_cases(r['repo'],r['path'],r['blob']) if r['closed']=='1' else [cb];cf=next(x for x in ts if x['lo']==lo)
        ma,ep=cf['ma'],cf['ep'];assert cf['full']
        tile,cluster,stage,sched=ma[10:14];assert 'StageCountAutoCarveout' in stage or 'StageCount' in stage,stage
        stage_fmt='按 epilogue SharedStorage 扣除后自动计算' if 'SharedStorage' in stage else compact(stage)
        vals=(compact(ma[0]),compact(ma[2]).split('::')[-1],tuple(compact(v) for v in ma[3:10]),tuple(compact(v) for v in ep[5:13]),compact(ep[14]) if len(ep)==15 else '默认',stage_fmt,compact(sched),compact(ep[13]),r['TestAllConv_calls'].replace('test::conv::device::TestAllConv<Conv>','测试').replace('; ','、'),r['testbed_tokens_sha256'],r['guard'])
        targets[vals].append((r,tile,cluster))
    table=['| 目标 / op | A 与 B、累加 | epilogue 的计算、C / D | tile 与 cluster（配对） | 调度、融合与运行调用 | 固定用例 |','|---|---|---|---|---|---|'];caseproof=[]
    for vals,rows0 in sorted(targets.items()):
        arch,op,ma,ep,fun,st,sch,es,run,hdr,guard=vals;anc='r16-conv-config-'+hash_text(repr(vals))[:14];r,t,cl=sorted(rows0,key=lambda x:x[0]['repo']!='reference-projects/cutlass')[0]
        geos='、'.join(' / '.join((fmtshape(t),fmtshape(cl))) for t,cl in sorted({(z[1],z[2]) for z in rows0}))
        def al(v):return re.sub(r'128/sizeof_bits_v<([^>]+)>',r'128 / bits(\1)',v)
        entry=f'| <a id="{anc}"></a>{arch} / {op} | A {ma[0]}, {ma[1]}, 对齐 {ma[2]}；B {ma[3]}, {ma[4]}, 对齐 {ma[5]}；累加 {ma[6]} | 计算 {ep[1]}；C {ep[2]}/{ep[3]}/{al(ep[4])}，D {ep[5]}/{ep[6]}/{al(ep[7])} | {geos} | {st}，{sch}/{es}，{fun}；{run} | [源测试]({url(r["repo"],r["commit"],r["path"],r["start"],r["end"])}) |'
        table.append(entry)
        for r,t,cl in rows0:
            case_dest[r['case']]=pg+'#'+anc
            caseproof.append((r['case'],anc,r['guard'],r['testbed_blob'],r['ConvProblemShape_blob'],r['main_A_B_acc'],r['epilogue_C_D'],r['tile_cluster_stage_schedule'],r['optional_fusion'],r['TestAllConv_calls'],r['exact_body_tokens_sha256']))
    patch(pg,[('r16-conv-configuration','### 按卷积方向、输入与写回选择实际存在的 3.x 测试\n\n先选操作方向和主循环的 A/B，再看独立 epilogue 的计算类型、C/D、元素对齐与测试调用。表中每对 tile/cluster 均来自同一测试体。自动 stage 会先扣除该 epilogue 的 shared-storage 大小。TestAllConv 的未传实参沿该版驱动默认值；动态 preferred/fallback cluster、额外 α/β 和误差限分别列在实际调用中。重复 typedef 本身不会改变最终进入 adapter 的参数。\n\n<details>\n<summary>查看各特化的原输入与编译用例</summary>\n\n'+'\n'.join(table)+'\n\n</details>')])
    ref={r['member']:r for r in records('r16_scope_max1_member_refinements.tsv')}
    for z in records('r16_scope_max1_members.tsv.gz'):
        i=z['member'];prop=z['proposed_role'];fid=z['fact'];case=z['case_or_scope'];kind=z['source_kind']
        if case in case_dest:
            if '无消费者' in prop:st=ROLE;dst=known['conv-types'];why='完整测试体中该标量别名无消费边，相应实际 C/D 槽已另核。'
            elif fid=='conv-shape' or i in ref and ref[i]['fact']=='conv-shape':st=ROLE;dst=known['conv-shape'];why='同一 op、维数与 adapter 构造的别名；完整测试及实际运算槽保留独立还原。'
            elif kind=='测试/运行检验片段':st=READ;dst=case_dest[case];why='同一 test body 中最后执行的 TestAllConv、传参、比较方式和版本化 testbed。'
            elif kind in ('编译期类型绑定','编译期类型门类'):st=READ;dst=case_dest[case];why='按完整测试的实际 builder 实参和消费路径解析，保留 A/B/accumulator 与独立 C/D、计算、fusion、schedule 和 driver。'
            else:continue
        elif fid in known and fid not in ('vector-default','lane-api'):
            st=ROLE if fid in ('ctad','fp-class','thrust-retag') else READ;dst=known[fid];why=prop+'；'+z['detail']
        elif fid=='lane-api':
            tag='lane-active' if i in ref else 'lane-api';st=READ if i in ref else ROLE;dst=known[tag];why=(ref.get(i) or {}).get('refined_role',prop)
        else:continue
        witness.append((i,st,dst,z['repo'],z['commit'],z['path'],z['blob'],z['start'],z['end'],kind,case,why))
    dump('r16_b2_cases_conv.tsv.gz','case destination native_guard testbed_blob convshape_blob main_slots epilogue_slots tile_cluster_stage_schedule fusion driver body_fingerprint',caseproof)
    dump('r16_b2_scope_members.tsv.gz','member status primary repo revision path blob start end member_role case_or_scope reason',witness)
    print('3.x cases',len(caseproof),'visible variants',len(targets),'native claims',len(witness),'cross-owner',sum(v[3].split('/')[-1] not in ('cutlass','cccl') for v in witness))
if __name__=='__main__':run()
