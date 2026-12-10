"""Publish case-specific operator semantics, the interim ATH delta, and two full target contracts."""
import difflib,json,re,subprocess,os
from collections import defaultdict,Counter
from r17_a_edit import D,W,Path,MB,AID,LINK,rows,write,digest,table
from r18_fix_a_apply import ROOT,freeze
official=Path.home()/'athanor'
repo_sha='4b36474c3b9525e96d13427d5a241792c306bb60'
refs={r['path']:r['sha256'] for r in rows('r17_final_path_sha256.tsv')}
def base(p):
    f=ROOT/p
    if not f.exists():
        f.parent.mkdir(exist_ok=True,parents=True);bs=(W/p).read_bytes();assert digest(bs)==refs[p],p;f.write_bytes(bs)
    return f.read_text()
def call(uid):
    b=subprocess.check_output(['bash',official/'b300kb/tools/query.sh','get',uid]);v=json.loads(b)
    assert v['found'] and v['id']==uid
    return v,digest(b)
def top(text,paragraph):
    a,b,c=text.partition('\n\n');return a+b+paragraph+'\n\n'+c
def original_git(r,rv,path,n):
    q=Path.home()/'gpu_wiki_collect_20261203/h1/aka/e09aea9a1c888171d188559398e9d9ebe5b9eadf'/r
    raw=subprocess.check_output(['git','-C',q,'show',rv+':'+path]).decode().splitlines()[n-1];return raw,digest(raw.encode())
def main():
    freeze()
    assert subprocess.check_output(['git','-C',official,'rev-parse','HEAD'],text=True).strip()==repo_sha
    sources=list(rows('r18_fix_a_probe_sources.tsv.gz'));groups=defaultdict(list)
    for r in sources:groups[r['tested']].append(r)
    assert (len(sources),len(groups))==(392,35)
    op_to_example={
     'MUFU.RCP_NOFTZ':('b072b480','无 FTZ 倒数复合探针','单链每步执行普通 MUFU.RCP，并伴随两次 FMUL、两次 FSEL 及两条浮点比较。42.0 cyc/op 是这段复合操作的依赖链拟合斜率。'),
     'MUFU.COS':('9ff87203','余弦复合探针','该链每次余弦同时执行 FMUL.RZ。24.0 cyc/op 是两种操作构成的探针链斜率。'),
     'MUFU.SIN':('06a72d90','正弦复合探针','该链每次正弦同时执行 FMUL.RZ。24.0 cyc/op 是两种操作构成的探针链斜率。'),
     'CVT_RT_BF16':('2fbfaeb6','BF16 往返转换探针','24.0 cyc/op 按往返过程的一步拟合，回边还有整数运算。'),
     'CVT_RT_F16':('a0292345','F16 往返转换探针','10.0 cyc/op 按往返的一步拟合；此链包含 F2FP.F16.F32.PACK_AB 和 HADD2.F32。'),
     'CVT_RT_S32':('b4f2f76b','S32 往返转换探针','24.0 cyc/op 包含从浮点到整数的 F2I.NTZ 和返回浮点的 I2FP.F32.S32。'),
     'CVT_CTL_XOR':('1338232d','XOR 控制探针','XOR 对照用于衡量控制序列开销；下面的目标 SASS 是 LOP3.LUT。'),
     'UNIFORM_XOR_ADD (xor+add on warp-uniform values)':('9c5dc74d','warp 一致值上的 XOR 加法探针','该工况用 LOP3.LUT 和 VIADD 实现 XOR 与加法，其他展开长度还可能出现 IADD3。warp 内值一致本身无法判定机器指令的执行管线。'),
     'CVT_BF16X2':('04a6e899','BF16 成对打包','原标签命名被测转换，回边含打包指令和消费结果的指令。'),
     'CVT_E2M1X2':('e9ee1b52','E2M1 成对打包','原标签命名被测转换，回边另含打包辅助与结果消费。'),
     'CVT_E4M3X2':('74f8e768','E4M3 成对打包','原标签命名被测转换，回边另含打包辅助与结果消费。'),
     'CVT_E5M2X2':('03dbea8b','E5M2 成对打包','原标签命名被测转换，回边另含打包辅助与结果消费。'),
     'LD_GLOBAL_V4':('13c0bdf9','向量全局读取探针','此例的加载是 LDG.E.128.CONSTANT；回边含地址运算和 FADD 消费，整段循环时间包括这些指令。'),
     'LD_SHARED_V4':('2e3e8844','向量共享内存读取探针','此例的加载是 LDS.128；回边含地址运算和 FADD 消费，整段循环时间包括这些指令。'),
     'BFADD2':('45fa814c','BF16 双元素加法','BFADD2 是原探针标签，此例的具体 SASS 为 HADD2.BF16_V2。'),
     'BFFMA2':('8af4dc5b','BF16 双元素乘加','BFFMA2 是原探针标签，此例确认 HFMA2.BF16_V2，同时出现另一条 HFMA2。'),
    }
    mods={};affected=[];where={}
    for op,(sid,name,meaning) in op_to_example.items():
        rr=groups[op];e=next(r for r in rr if r['uid'].endswith('/'+sid));p=e['page'];a=e['reader_anchor'];where[op]=(p,a)
        h=json.loads(e['loop_hist']);inst=', '.join(k+' ×'+str(n) for k,n in h.items() if k not in ('BRA.U','UIADD3','UISETP.NE.U32.AND'))
        memo=meaning+' 该工况的静态回边为 '+e['loop_total']+' 条，其中包括 `'+inst+'`。'+ '[测量行](#'+a+')'
        s=base(p)
        if op=='MUFU.RCP_NOFTZ':
            assert all(json.loads(r['loop_hist'])['FMUL']==json.loads(r['loop_hist'])['FSEL']==2*int(r['target']) for r in rr)
            assert all(json.loads(r['loop_hist'])['FSETP.GEU.AND']==json.loads(r['loop_hist'])['FSETP.GT.AND']==json.loads(r['loop_hist'])['MUFU.RCP']==int(r['target']) for r in rr)
            s=s.replace('# 各发射条件下的 MUFU.RCP_NOFTZ','# B300 无 FTZ 倒数复合探针（MUFU.RCP_NOFTZ）')
            memo+=' 另三格采用独立操作，四格目标 RCP / 回边总指令数分别为 '+ '、'.join(r['target']+'/'+r['loop_total']+'（'+r['uid'].split('/')[1]+'）' for r in rr)+'。普通倒数的另一种测法将 RCP 与 FFMA 交替后扣除 FFMA，得到约 20.04 cyc/op。[普通倒数的差分窗口](instructions.md#rcp-approx-f32)'
            s=s.replace('<a id="'+a+'"></a>MUFU.RCP_NOFTZ','<a id="'+a+'"></a>无 FTZ 倒数复合依赖链（MUFU.RCP_NOFTZ）')
        mods[p]=top(s,memo);affected.append((op,len(rr),p,a,e['uid'],e['loop_total'],e['loop_hist'],e['stdout_sha256']))
    p=MB+'arithmetic-parameters.md';ls=base(p).splitlines()
    for i,l in enumerate(ls):
        m=re.search(r'per_instruction\.([\w]+)\.(dep_latency_cyc|peak_op_per_cyc_sm|single_warp_issue_cyc_per_warp_instr)',l)
        if not m:continue
        key=m[1]
        op=next((k for k in where if k.replace('.','_').split(' (')[0]==key),None)
        if not op:continue
        label=op_to_example[op][1];pg,a=where[op]
        scope={'dep_latency_cyc':'此探针依赖链的拟合量','peak_op_per_cyc_sm':'按此探针定义的操作/SM','single_warp_issue_cyc_per_warp_instr':'独立探针操作的单 warp 发起斜率'}[m[2]]
        l=l.replace('依赖链结果延迟',scope).replace('每 SM 的峰值操作率',scope).replace('单 warp 独立发起的边际周期/warp 指令',scope)
        ls[i]=l.rstrip(' |')+' [具体 SASS 与'+label+']('+Path(pg).name+'#'+a+') |'
    mods[p]='\n'.join(ls)+'\n'
    args={r['uid']:r for r in rows('r16_a_ath_final.tsv.gz')};assert len(args)==4902
    new={k for row in rows('r18_a_queries.tsv') for k in row['ids'].split('|') if k} -set(args)
    assert len(new)==7,new
    coord={};newdata=[];gdata=None;receipts=[]
    for uid in sorted(new):
        v,h=call(uid);assert v['confidence']=='measured'
        a='ath-'+uid.split('/')[1]
        if uid.startswith('c:grid_sched/'):
            j=json.loads(v['source_text']['text']);pg=MB+'probe-grid-sched.md';gdata=(uid,a,j)
        else:
            j=json.loads(v['claim']);assert j['U2_instr']=='MUFU.RCP' and j['U4_ilp_accumulators']==8 and 'with IMAD' in j['U7_coexist']
            pg=MB+'probe-compute-units-ext-mufu-rcp.md'
            newdata.append((uid,a,j))
        coord[uid]=pg+'#'+a;receipts.append((uid,'sync' if uid.startswith('c:grid') else 'compute','cell','measured',v['citation'],h,coord[uid]))
    uid,a,g=gdata;pg=MB+'probe-grid-sched.md'
    assert [g.get(k) for k in ['G2_ncta','m_globaltimer_min_delta_ns','m_globaltimer_med_delta_ns','m_globaltimer_skew_span_ns']]==[148,32,0,256]
    mods[pg]=top(base(pg),'<a id="'+a+'"></a>\n\nGPU5 的 `gtres` 用 148 个 CTA 自检 globaltimer。原记录给最小 delta 32 ns、中位 delta 0 ns、skew span 256 ns。此窗观测计时器的分辨率和偏斜；估计 grid.sync 延迟另选实际执行 barrier 的工况。授权查询为 `get '+uid+'`。')
    pg=MB+'probe-compute-units-ext-mufu-rcp.md'
    head='### 普通 RCP 与 IMAD 共跑时，调度器重叠多少？'
    txt='原实验均为 FP32、每 warp 8 个独立累加器；下表逐格保留被记录一侧的 active mask 和放置标签，A/B 表示同次运行的两组。solo 与 coex 分别为单跑和共跑。degradation / neutral 衡量扣除匹配对照后的相对变化。该批的 SASS 字段未提供逐格核实的回边计数；它引用同操作的独立吞吐格。寄存器按 32-bit、每 CTA 上限 65,536 个统计，spill 按 B。'
    hds=['放置','线程 / 活跃 mask','活跃 warp / 调度器','单跑 → 共跑 op/cyc/SM','单跑 → 共跑 cyc/unit','共跑 / 单跑','中性对照 / 相对中性对照','窗口重叠 / summed_vs_best_solo','寄存器每线程 / 已用 / spill B','授权查询']
    vv=[]
    for uid,a,j in newdata:
        c=j['U5_conc'];d=j['m5_coexist_degradation']
        vv.append(['<a id="'+a+'"></a>'+j['U7_coexist'],str(c['nthreads'])+' / `'+c['mask']+'`',str(c['warps'])+' / '+str(c['schedulers']),str(d['solo_op_per_cyc_sm'])+' → '+str(d['coex_op_per_cyc_sm']),str(d['solo_cyc_per_unit'])+' → '+str(d['coex_cyc_per_unit']),str(d['degradation_x']),str(d['neutral_control_x'])+' / '+str(d['over_control_x']),str(d['window_overlap'])+' / '+str(d['summed_vs_best_solo']),str(j['m6_occupancy_gate']['regs_per_thread'])+' / '+str(j['m6_occupancy_gate']['regs_used_of_65536'])+' / '+str(j['m6_occupancy_gate']['spill_bytes']),'`get '+uid+'`'])
    control=next(r for r in groups['MUFU.RCP'] if r['uid'].endswith('a1df3ab9'))
    ref,rsha=call('f:activation_math/M023');assert '20.04' in str(ref)
    intro='普通 RCP 的 4 个独立累加器工况，回边为 4 条 MUFU.RCP 加 3 条循环控制；独立发起和串行依赖应分别取窗。[独立发起](#'+control['reader_anchor']+') · [约 20.04 cyc/op 的差分探针](instructions.md#rcp-approx-f32) · [无 FTZ 复合路径](probe-compute-units-ext-mufu-rcp-noftz.md#v-12d8cb26ceba)'
    mods[pg]=top(base(pg),intro)+'\n'+head+'\n\n'+txt+'\n\n'+'\n'.join(table(hds,vv))+'\n'
    pg=MB+'instructions.md';s=base(pg).replace('已由正式 verb 返回 4,902 个不同 UID；尚有 1,317 个身份未定','已由正式 verb 返回 4,909 个不同 UID；尚有 1,310 个身份未定').replace('compute/cell 587','compute/cell 581').replace('sync/cell 415','sync/cell 414')
    s=s.replace('各发射条件下的 MUFU.RCP_NOFTZ](probe-compute-units-ext-mufu-rcp-noftz.md#missing-53bf5b49c1ed)','无 FTZ 倒数复合探针与回边 SASS](probe-compute-units-ext-mufu-rcp-noftz.md#v-12d8cb26ceba)')
    mods[pg]=s
    fixes=[
        ('hardware/amd/MI300X_hardware_datasheet.md','v-e69f3b7818ab','reference-projects/FlyDSL','5cb28f6c9056389d6d32d98541618f5fd515d836','CLAUDE.md',172,'gfx1250 / MI450 的 FlyDSL kernel','该项目把 MI450 列为 wave32、320 KB LDS，列举 FP8/FP4 GEMM、MoE 与异步/TDM 拷贝。在这份修订，`is_rdna_arch(\'gfx1250\')` 返回 False，`get_warp_size` 返回 64，该目标 kernel 自行固定 `WAVE_SIZE = 32`。','项目对照目标 gfx1250；MI300X 本卡为 gfx942/CDNA3。',['is_rdna_arch','get_warp_size','320KB','WAVE_SIZE = 32']),
        ('hardware/amd/MI355X_hardware_datasheet.md','v-f1de06f1afee','reference-projects/aiter','6d0304e8ce88bddef4ec875bdd844804fd631089','aiter/ops/opus/README.md',69,'OPUS 的 gfx950 准入','这版 OPUS 使用 gfx950 的 MFMA-32x32x16、`ds_read_b64_tr` 和 160 KiB LDS 预算，文档将该路径限定在 gfx950（MI350 系列）。','固定项目实现条件；具体对象的 LDS/WG 另按其资源记录。',['ds_read_b64_tr','160 KiB','gfx950'])]
    card_proofs=[]
    for pg,a,repo,rev,fp,n,name,fact,scope,need in fixes:
        txt,h=original_git(repo,rev,fp,n);assert all(v in txt for v in need);s=base(pg);before=next(l for l in s.splitlines() if f'id="{a}"' in l);src=LINK.findall(before)[-1]
        after='| <a id="'+a+'"></a>'+name+' | '+fact+' | '+scope+' | ['+src[0]+']('+src[1]+') |'
        mods[pg]=s.replace(before,after);card_proofs.append((pg,a,repo,rev,fp,n,h))
    previous={r['page']:r['after_sha256'] for r in rows('r18_fix_a_followup_pages.tsv')} if (D/'r18_fix_a_followup_pages.tsv').is_file() else {}
    changed=[];diff=[]
    for pg,s in mods.items():
        old=base(pg);assert digest((W/pg).read_bytes()) in (digest(old.encode()),digest(s.encode()),previous.get(pg)),pg
        assert set(AID.findall(old))<=set(AID.findall(s));assert len(AID.findall(s))==len(set(AID.findall(s)))
        changed.append((pg,refs[pg],digest(s.encode())));diff.extend(difflib.unified_diff(old.splitlines(True),s.splitlines(True),'R17/'+pg,'R18/'+pg))
    for pg,s in mods.items():
        off=W/pg;fl=off.parent/('.'+off.name+'.r18');fl.write_text(s);os.replace(fl,off)
    write('r18_fix_a_followup_pages.tsv','page before_sha256 after_sha256',sorted(changed))
    write('r18_fix_a_compound_cases.tsv','source_label cells published_page primary example_uid loop_total example_hist bounded_get_sha256',affected)
    write('r18_fix_a_amd_targets.tsv','page anchor repository revision path line source_line_sha256',card_proofs)
    write('r18_fix_a_new_ath.tsv','uid topic kind grade original_citation bounded_get_sha256 published',receipts)
    write('r18_fix_a_reciprocal_control.tsv','uid original_citation bounded_get_sha256',[(ref['id'],ref['citation'],rsha)])
    (D/'r18_fix_a_followup.diff').write_text(''.join(diff))
    routes={r['r16']:r['r17'] for r in rows('r17_a_anchor_map.tsv.gz')}
    routes.update({r['R16_primary']:r['R17_primary'] for r in rows('r17_b_anchor_map.tsv.gz')})
    answers=[]
    for uid,r in args.items():
        fix=lambda v:' | '.join(routes.get(y.strip(),y.strip()) for y in v.split('|'))
        answers.append((uid,fix(r['A_route']),fix(r['B_route']),r['grade'],r['original_citation'],r['reason'],'R16'))
    for uid,topic,k,grade,orig,h,primary in receipts:answers.append((uid,primary,primary,grade,orig,'','R18'))
    assert len(answers)==len({r[0] for r in answers})==4909
    write('r18_fix_a_ath_union.tsv.gz','uid A_final B_final grade original_citation reason first_freeze',sorted(answers))
    print('modified',len(changed),'cases',len(affected),'new UID',len(receipts),'union',len(answers))
if __name__=='__main__':main()
