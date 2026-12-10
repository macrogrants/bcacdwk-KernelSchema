from r15_a_common import *
from r15_a_ath_pages import iv,cell,findings,newer,peer_measurements
from r15_a_join_ath import verify_peer
import fcntl
from r15_a_public import models,moral,observations
from r15_a_editor import interpret,variant_intro,static_example
from r15_a_cards import hardware,h1,prepare_account,label
CINTRO={
'MI300X':'CDNA3 的峰值要同时选精度和执行单元。FP64 vector 与 matrix、结构稀疏和 dense 各有原列。估算 roofline 时将该列的 FLOP/s 除以同卡 byte/s。',
'MI308X':'读 MI308X 的原卡列时区分矩阵算力、显存带宽和 FLOP/byte 脊点。迁移数据曾将若干备注和带宽列写入 sparse 字段，下面按原作者物理列判读。',
'MI355X':'在 CDNA4 上选 MFMA 时，要分别核输入/累加精度、CU 数和本卡显存带宽。对照表保留原作者为 MI355X 指定的列。',
'A100-SXM-80GB':'先选 80 GB SXM 的原卡列，再查看精度、Tensor Core 稀疏性和带宽。调度器为其他 target tag 设置的共享内存、线程数和寄存器只对该软件版本生效。',
'B200':'确定 CGA 和 TCGEN05 的执行组织时，先看 SM100 原架构条件。论文作者的设备与库里的 CC 容量预设另列。',
'H100-PCIe':'Jarmusch 等使用 GH100 PCIe 与 GB203 对照；原作者的功耗、缓存工作集和测量方法各有对应的 GPU 列。',
'H100-SXM':'计算利用率时需选 SXM 分母；这里区分原卡硬件说明、工作负载和代码中内建的 roofline 峰值。',
'H100':'此处资料的作者只标 H100 或 SM90。共享内存、warp 数据交换和教材假设按各自原机读。',
'H200':'估算 H200 时保留 Hopper 精度、封装、容量和各自的来源。论文的执行时延另按其方法和目标读。',
'H20':'下列信息来自固定的选型或历史卡档，保留 H20 对应的原列、软件修订和带宽口径。',
'H800-SXM5':'H800 SXM5 项目的工作负载估算依赖它的实际时钟与运行形状。频率改变时应重算依赖该时钟的上界。',
'L20':'这里的 L20 来自具名工作负载预算。用于移植前应核原精度、运算和代码所用分母。',
'RTX-4090':'按原案例的精度与矩阵路径读 RTX 4090 的估算分母。',
'RTX-5080':'GB203 的数据来自 Jarmusch 等报告的 RTX GeForce 5080。片上容量、独立链吞吐和测量时钟各有自己的原表或采样区间。',
'RTX-5090':'本页各量按作者给出的 RTX 5090 原设备和功能条件收录。选 launch 与片上存储预算时先检查字段的分母。',
'RTX-PRO-5000-Blackwell':'此处采用 RTX PRO 5000 Blackwell 对应的原列。软件支持和历史卡档分别按原修订读。',
'RTX-PRO-6000-Blackwell-Max-Q':'预算适用 Max-Q 版。每项保留原列及其限定，功耗与时钟应依据相同的版本和运行条件。',
'RTX-PRO-6000-Blackwell-Workstation':'选 Workstation 版的原列计算预算。涉及其他版本的架构比较保留原型号和列标题。',
'PPU001':'确定是否发生共享内存 bank conflict 时，按 PPU001 的 32 个 bank 与每 bank 4 B 映射地址。PPU0015 的项目路径限制单独标注。'}
MICRO={'instructions':'按操作、输入或计时窗口选择结果。依赖链指令延迟、独立链发射率和全设备吞吐分别使用各自的分母。','memory':'按数据源、目的层、工作集和并行度找工况。比较带宽时对齐逻辑载荷口径，比较指针链时对齐实际依赖访问数。','warp-collectives':'按原操作、warp 内参与形式及独立链数选择同步、交换或归约的结果。'}
def preface(p):
    card=Path(p).stem.split('_hardware')[0] if p.startswith('hardware') else p.split('/')[2]
    b=Path(p).stem; txt=CINTRO.get(card,'') if p.startswith('hardware') else MICRO.get(b,'')
    return '# '+(card+' 硬件与适用口径' if p.startswith('hardware/') else card+' · '+{'instructions':'指令与计时','memory':'访存工况','warp-collectives':'warp 集合操作'}.get(b,b))+'\n\n'+txt+' '+link(p,'README.md','Wiki 入口')+'\n'
def safe_text(s):
    s=re.sub(r'\$HOME/gpu_wiki_collect_20261203/h3/local/r8-sm103','${PROBE_ARCHIVE:?请设为独立汇编留存目录}',s)
    s=s.replace('$HOME/athanor/b300kb/tools/query.sh','${ATHANOR_ROOT:?请设为获准的 athanor 工作树}/b300kb/tools/query.sh')
    s=re.sub(r'(?:/home/shaohanyong\.shy/|~/)gpu_wiki_collect_20261203/','原证包/',s)
    s=s.replace('/home/shaohanyong.shy/','~/')
    s=re.sub(r'(?<![A-Za-z0-9])r(?:0[1-9]|1[0-5])_[ab]_[\w.-]+\.tsv(?:\.gz)?(?::[0-9,–—-]+)?', '原字段复核',s)
    s=s.replace('原归档 `h3/local/r8-sm103` 中同目录','独立汇编留存集的同一目标目录')
    return s
from r15_a_refine import common_table as group_table,short_param_sections
from r15_a_ath_pages import VAR
def gen():
    b_new,b_receipts=verify_peer()
    iv();cell();findings();models();moral();observations();h1();prepare_account();hardware();interpret();delta=newer();delta.update(peer_measurements(b_new))
    # Merge same-baseline fields across jobs via the precise case list provided by B.
    dbase={r['case']:r['primary'] for r in tab('r15_b_release_cyclescope.tsv')} if (D/'r15_b_cyclescope.tsv').exists() else {}
    cross_exact={r['id']:r for r in tab('r15_a_cross_published.tsv')}
    b_ath={r['uid']:r['primary'] for r in tab('r15_b_release_ath.tsv')}
    b_reports={r['member']:r['primary'] for r in tab('r15_b_release_reports.tsv')}
    for r in REC:
        if r['row_id'] in routes:continue
        a=r['formal_anchor'];x=RAW[r['row_id']]
        if r['row_id'] in cross_exact:
            crossrow=cross_exact[r['row_id']];track(r,crossrow['primary'],crossrow['disposition']+' · '+r['paragraph_or_table_row'],crossrow['disposition']);continue
        if not a:track(r,'',r['supported_statement_or_reason'],r['role'])
        elif a.startswith(('programming/','profile/')):
            if x.get('view')=='ncu_reference':
                m=re.search(r'([A-Za-z0-9-]+)',x.get('key',''))
                target=dbase.get(x['key']) or dbase.get(m[1] if m else '') or a
            elif x.get('view')=='moral_ncu':target=b_reports[x['key']]
            else:target=b_ath.get(x.get('key','') or x.get('source_coordinate','').removeprefix('b300kb://').split('@')[0],a)
            track(r,target,r['paragraph_or_table_row'],'B 主责：'+r['role'])
        else:raise ValueError(('unclassified',r['source_line'],r['role'],a))
    samplepages={p.relative_to(BASE).as_posix():p.read_text() for top in ('hardware','microbench') for p in (BASE/top).rglob('*.md')}
    samplepages[BW]=static_example(samplepages[BW])
    base_pages={s.split('#')[0] for s in SECTIONS}
    back=defaultdict(set);direct=defaultdict(list)
    for a,targets in nav.items():
        for p,title,cat,rid in targets:
            back[p].add(a);direct[p,rid].append(a)
    cross=groupby(tab('r13_b_cross.tsv'),lambda r:r['A_section'])
    docs={};official=defaultdict(list)
    for group,dd in groups.items():official[group[0]].append((group,dd))
    variant_main={r['formal_anchor']:routes[r['row_id']][0] for r,x in rawrows('r10_b_instruction.tsv.gz') if x['view']=='variant'}
    for p in sorted(set(official)|base_pages):
        primary=p in base_pages;stem=Path(p).stem
        already=set();body=samplepages.get(p,preface(p)) if primary else ''
        if not primary:
            ts=uniq([g[1] for g,rows in official[p]])
            apt=next(iter(sorted(back[p])),BI+'#timing-windows')
            body='# '+(heads.get(stem) or (ts[0] if len(ts)==1 else (ts[0]+' 等实验' if len(ts)<4 else ('设备参数与原测法' if 'parameters-' in stem else '实验条件与原件对照'))))+'\n\n'+guides.get(stem,'以下各项按具名操作、来源修订和出现该结果的工况列出。')+' '+link(p,apt,'返回主题')+' · '+link(p,'README.md','Wiki 入口')+'\n'
            if any(('get ' in str(vals) for _,dd in official[p] for vals in dd.values())):body+='\nATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。\n'
        body=safe_text(body).replace('<a id="compute"></a>\n<a id="tensor-core"></a>','<a id="compute"></a>\n\nHGX B300 的 FP32 CUDA 峰值为 75 TFLOPS；矩阵运算需另选输入精度、稀疏条件与操作数来源。[单 GPU 原列][hgxpdf]\n\n<a id="tensor-core"></a>').replace('<a id="mma-issue"></a>\n<a id="tcgen05"></a>','<a id="mma-issue"></a>\n\n一次 commit/wait 包含发起和等待；连续发射并在最后等待时，可用总周期除以 MMA 条数估算热发射节奏。\n\n<a id="tcgen05"></a>')
        existing=set(re.findall(r'<a id="([^"]+)"',body))
        if primary:
            sections=[a for a in SECTIONS if a.startswith(p+'#')]
            sections+=sorted(a for a in nav if a.startswith(p+'#') and a not in sections)
            additions=[];catalog=[]
            for a in sections:
                f=a.split('#')[1];source=SECTIONS.get(a,{});assigned=nav.get(a,set());selfids={aid for dest,t,c,aid in assigned if dest==p and a==sorted(direct[p,aid],key=lambda s:(s!=a,s))[0]}
                variant=next((v for v in VAR.values() if v['anchor']==a),None)
                if variant and f not in existing and a not in minor and a not in cross:
                    who=variant_main.get(a)
                    if who:
                        vals=variant['fields'].replace('/measured/','').replace('/verdict/','判词 ').replace(' [单位 ',' [')
                        links=[link(p,who,'原测窗口与静态条件')]
                        for dp,tt,cc,rid in sorted(assigned):
                            if dp not in (p,who.split('#')[0]) and not any('('+relative(p,dp+'#') in prior for prior in links):links.append(link(p,dp+'#'+rid,tt))
                        catalog.append('| <a id="'+f+'"></a>'+code(variant['original_mnemonic'])+' | '+md(variant['author_sass'] or '作者未给')+' | '+md(vals)+' | '+' · '.join(links)+' |')
                        continue
                if f not in existing:
                    additions.append('\n<a id="'+f+'"></a>\n\n### '+(label(f) if not re.fullmatch(r'[a-z0-9-]+',label(f)) else '如何读 '+label(f))+'\n')
                    if f.startswith('software-target-presets-') and assigned:
                        dest,title0,cat0,rid=sorted(assigned)[0]
                        additions.append('按 target 在同版完整参数表中定位 '+code(f.removeprefix('software-target-presets-').replace('-','_'))+'。不同 target 只有在各列完全相同时才共用一行。'+link(p,dest+'#'+rid,'查看具名配置'))
                    if f.startswith('model-'):
                        additions.append('按 '+code(f[6:])+' 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。')
                elif assigned or a in cross:
                    df='details-'+f
                    additions.append('\n<a id="'+df+'"></a>\n\n### '+label(f)+' · '+link(p,a,'正文')+'\n')
                    needle='<a id="'+f+'"></a>\n'
                    body=re.sub(r'(?m)^'+re.escape(needle),lambda m:m[0]+'\n'+link(p,p+'#'+df,'查看此题的其他工况与出处')+'\n',body,count=1)

                vi=variant_intro(a,p)
                if vi and f not in existing:additions.append(vi)
                if minor.get(a):
                    question={
                        'hardware/amd/MI300X_hardware_datasheet.md#roofline':'FP16 稠密峰值除以哪一列带宽，原表的脊点才能以 FLOP/byte 计？',
                        'hardware/amd/MI308X_hardware_datasheet.md#roofline':'要从 MI308X 原表选择算力分母，应如何辨认迁移时读错的 Notes 和 Bandwidth 列？',
                        'hardware/nvidia/H100_hardware_datasheet.md#on-chip-memory':'如何将具名 H100 的每 SM 容量与跨架构教材里的范围区分开？',
                        'hardware/nvidia/RTX-5080_hardware_datasheet.md#on-chip-memory':'论文写 MB/SM 的 L2 数字能否再乘 SM 数？',
                        'microbench/nvidia/B200/instructions.md#paper-s6-t4':'若论文只给映射或图、没有配套 cubin 与原表，应将实证限定在哪一步？',
                        'microbench/nvidia/B300/instructions.md#instruction-windows':'单链依赖、调度器发射间隔与循环回边包含哪些不同成本？',
                        'microbench/nvidia/B300/memory.md#tmem-load-issue':'TMEM 连发 1、4、16、64 条时，整窗周期应如何换算成每条均摊？',
                        'microbench/nvidia/RTX-5080/instructions.md#paper-s5-t6':'论文给出的五种输入分别消耗多少瓦，原作者用哪一段解释了该表？',
                    }.get(a)
                    if question and f not in existing:additions.append(question)
                    for txt,sc,tag in dict.fromkeys(minor[a]): additions.append('<a id="'+tag+'"></a>\n\n'+md(txt)+' '+md(sc))
                if a in cross:
                    additions.append(' · '.join(link(p,x['B_section'],x['relation']) for x in cross[a]))
                for g,dd in official.get(p,[]):
                    rr=[(rid,v) for rid,v in dd.items() if rid in selfids and rid not in already]
                    if not rr:continue
                    already.update(rid for rid,v in rr);text=('\n'+g[4]+'\n' if g[4] else '')+group_table(g[3],rr)
                    if len(rr)>8:
                        additions.append('\n<details>\n<summary>'+g[2]+'（'+str(len(rr))+' 组）</summary>\n'+text+'\n</details>\n')
                    else:additions.append('\n**'+g[2]+'**\n'+text)
                others=defaultdict(list)
                for dest,t,cat,rid in sorted(assigned):
                    if dest!=p:others[dest,t,cat].append(rid)
                if others:
                    bydest=defaultdict(list)
                    for (dest,t,cat),rids in others.items():bydest[dest].append((t,cat,rids))
                    refs=[]
                    for dest,arr in bydest.items():
                        t,cat,rr=arr[0]; allr=uniq(z for t,c,vv in arr for z in vv)
                        # A mnemonic and a single hardware quantity always open the precise fact row.
                        title=(t if t!=label(f) else cat)
                        example=next((dd[allr[0]] for group,dd in official[dest] if allr[0] in dd),None)
                        if len(allr)==1 and example:
                            lbl=re.sub(r'<[^>]+>|\[([^]]+)\]\([^)]*\)',lambda m:m[1] if m.lastindex else '',str(example[0])).replace('`','')[:80].strip()
                            if lbl:title=lbl
                        refs.append(link(p,dest+'#'+allr[0],title))
                    additions.append(' · '.join(refs))
                if f not in existing and not others and not selfids:
                    short=source.get('worked_answer_or_field','')
                    if short:additions.append(md(pretty(short)))
                    else:
                        al=next(iter(sorted(assigned)) ,None)
                        if al:additions.append(link(p,al[0]+'#'+al[3],'查看对应的字段和条件'))
            if catalog:
                body+='\n## 按原拼法查指令\n\n| 指令或特定变体 | 作者 SASS | 原返回的字段与单位 | 工况与回证 |\n|---|---|---|---|\n'+'\n'.join(catalog)+'\n'
            body+='\n'+'\n\n'.join(additions)
            if p==CARD:body=short_param_sections(body)
        else:
            for (dest,title,cat,cols,sc),dd in official[p]:
                body+='\n## '+(title+' · ' if len({g[1] for g,_ in official[p]})>1 else '')+cat+'\n'
                if sc:body+='\n'+sc+'\n'
                body+=group_table(cols,dd.items())
                already.update(dd)
        for g,dd in official.get(p,[]):
            missing=[(rid,v) for rid,v in dd.items() if rid not in already]
            if missing:body+='\n### '+g[1]+' · '+g[2]+'\n'+group_table(g[3],missing)
        docs[p]=safe_text(body.rstrip()+'\n')
    for top in ('hardware','microbench'):
        for prev in (W/top).rglob('*.md'):
            if prev.relative_to(W).as_posix() not in docs:prev.unlink()
    for p,body in docs.items():
        f=W/p;f.parent.mkdir(parents=True,exist_ok=True)
        if not f.is_file() or f.read_text()!=body:
            with staged_output(f) as tmp:tmp.write_text(body)
    out('r15_a_positions.tsv.gz','row_id R13_physical source R13_anchor disposition primary specific source_proof rights',((r['row_id'],i,r['source_line'],r['formal_anchor'],routes[r['row_id']][2],routes[r['row_id']][0],routes[r['row_id']][1],r['short_evidence'],r['rights']) for i,r in enumerate(REC,2)))
    union=tab('r14_a_ath_union.tsv.gz');new=tab('r15_a_ath_new.tsv')+list(b_new.values())
    for v in new:
        ad=delta[v['uid']];union.append(dict(uid=v['uid'],first_baseline=('R15 B 第'+str(b_new[v['uid']]['peer_batch'])+'批' if v['uid'] in b_new else 'R15'),A_route=ad,B_route=ad,grade=v['confidence'],citation=v['citation']))
    legacy=tab('r13_a_upstream.tsv.gz')
    lookup={x['key']:x for x in legacy if x['source_line'].startswith('r10_b_h2_coverage.tsv.gz:')}
    old={x['uid']:x for x in tab('r14_a_ath_union.tsv.gz')}
    b_extra=b_receipts
    assert set(b_extra)<=set(delta)|set(old)
    priority={}
    for x in tab('r14_a_fp4_models.tsv'):
        if x['exact_verb'].startswith('get '):priority[x['exact_verb'][4:]]=x['actual_anchor']
    for r in union:
        u=r['uid'];targets=ids_by_uid.get(u,[])
        if r['first_baseline']=='R13':
            source=lookup[u];physical=source['primary_key_or_evidence'].split(' @ ')[0];rr=routes.get(physical)
            if u in b_ath:r['A_route']=r['B_route']=b_ath[u]
            elif u in priority:r['A_route']=r['B_route']=priority[u]
            elif u.startswith('pr:') and targets:r['A_route']=r['B_route']=targets[0]
            elif rr and rr[0] and rr[0].startswith(('hardware/','microbench/')):r['A_route']=r['B_route']=rr[0]
            elif targets and r['A_route'].startswith(('hardware/','microbench/')):r['A_route']=r['B_route']=targets[0]
        r['joined_B']=('B 第'+str(b_new[u]['peer_batch'])+'批正式回执、A 复核' if u in b_new else 'B 正式回执独立同见') if u in b_extra else ''
        r['baseline_A']=old.get(u,{}).get('A_route','');r['baseline_B']=old.get(u,{}).get('B_route','')
        r['reason_if_no_body']=lookup.get(u,{}).get('usable_statement_or_disposition','') if not r['A_route'] else ''
    keys='uid first_baseline A_route B_route grade citation joined_B baseline_A baseline_B reason_if_no_body'
    out('r15_a_ath_union.tsv.gz',keys,([r[k] for k in keys.split()] for r in sorted(union,key=lambda r:r['uid'])))
    union_map={r['uid']:r for r in union};h3={int(r['source_line']):r for r in tab('r15_a_h3.tsv')};up_rows=[]
    for z in legacy:
        pos=z['source_line'];idx=int(pos.rsplit(':',1)[-1]);key=z['key'];inst=z['primary_key_or_evidence'].split(' @ ')[0];rte=routes.get(inst)
        if pos.startswith('r10_b_h2_coverage') and key in union_map:a=union_map[key]['A_route'];how='正式返回的原键'
        elif pos.startswith('r09_b_h3_facts') and idx in h3:a=h3[idx]['primary'];how='H3 各自的发布物与选定事实'
        elif pos.startswith('r09_a_primary') and z['formal_anchors'] in minor:
            a=z['formal_anchors'].split('#')[0]+'#result-'+slug(z['key']);how='具名条件与运行窗口'
        elif rte:a=rte[0];how=rte[2]
        else:a=z['formal_anchors'];how='历史来源或限度；用具名原件识别'
        if pos.startswith('r06_a_topic_coverage'):
            a='';how='历史分带快照；R15 原生分母和未实名数量见 r15_a_ath_coverage.tsv'
        up_rows.append((pos,key,a,how,z['usable_statement_or_disposition'],z['scope_or_missing'],z['primary_key_or_evidence']))
    out('r15_a_upstream.tsv.gz','source_line key primary disposition statement original_scope original_evidence',up_rows)
    src_edges=defaultdict(set)
    for rec in REC:
        adr,_,_=routes[rec['row_id']]
        if adr:
            for token in set(re.findall(r'r\d\d_[ab]_[\w.-]+\.tsv(?:\.gz)?:\d+',rec['short_evidence']))|{rec['source_line']}:
                src_edges[token].add(adr)
    vr=[]
    for z in tab('r13_a_corrections.tsv.gz'):
        a=z['relevant_anchor'];decision=z['decision'];p=a.split('#')[0];tag='reading-'+slug(decision)
        if a in minor and tag in {q[2] for q in minor[a]}:judgment=p+'#'+tag
        else:judgment=a
        explicit=sorted(src_edges[z['original']]);samearea=[a2 for a2 in explicit if a2.split('#')[0]==p]
        detail=' | '.join(samearea or explicit);vr.append((z['binding'],z['original'],decision,z['status'],judgment,detail,z['field_statement'],z['applies_to'],z['primary_proof']))
    out('r15_a_corrections.tsv.gz','binding physical decision status reader_judgment exact_related_fields statement scope original_proof',vr)
    counts=Counter((r['native_topic'],r['kind']) for r in new)
    out('r15_a_ath_coverage.tsv','topic kind formal R14 newly_named R15 unnamed',((r['native_topic'],r['kind'],r['formal_count'],r['named_union'],counts[r['native_topic'],r['kind']],int(r['named_union'])+counts[r['native_topic'],r['kind']],int(r['previous_requests_still_unnamed'])-counts[r['native_topic'],r['kind']]) for r in tab('r14_a_ath_coverage.tsv')))
    out('r15_a_pages.tsv','page base_anchors rows body_lines bytes sha256',((p,sum(s.startswith(p+'#') for s in SECTIONS),len(re.findall(r'<a id=',s)),len(s.splitlines()),len(s.encode()),hashlib.sha256(s.encode()).hexdigest()) for p,s in sorted(docs.items())))
    print('pages',len(docs),'routes',len(routes),'union',len(union))
if __name__=='__main__':
    with Path(__file__).open() as coordinator:
        fcntl.flock(coordinator,fcntl.LOCK_EX);gen()
