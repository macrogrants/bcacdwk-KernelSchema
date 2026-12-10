"""Reverse-check every previous A page from its original fields and present actual text."""
import csv,gzip,io,re,tarfile,html
from pathlib import Path
from collections import defaultdict,Counter
from r15_a_common import D,W,RAW,BY,tab,out,slug
BUNDLE=D/'r15_a_before_reader_review.tar.gz'
def packed(t,name):
    s=t.extractfile(name)
    if name.endswith('.gz'):s=gzip.GzipFile(fileobj=s)
    return list(csv.DictReader(io.TextIOWrapper(s),delimiter='\t'))
def tokens_line(t):
    return re.sub(r'<[^>]+>',' ',html.unescape(t)).replace('\\|','|')
def compact(s,n=490):return re.sub(r'\s+',' ',str(s)).strip()[:n]
def run(root=W):
    with tarfile.open(BUNDLE) as tar:
        orig={x['page']:x for x in packed(tar,'r15_a_pages.tsv')};earlier=packed(tar,'r15_a_positions.tsv.gz')
    current={x['row_id']:x for x in tab('r15_a_positions.tsv.gz')};manifest={x['page']:x for x in tab('r15_a_pages.tsv')}
    assert len(orig)==219 and len(earlier)==len(current)==58628
    members=defaultdict(list);edits=defaultdict(Counter)
    for old in earlier:
        op=old['primary'].partition('#')[0];now=current[old['row_id']];dest=now['primary'].partition('#')[0]
        if op in orig:members[op].append(old['row_id']);edits[op][dest]+=1
    htmlrow={};chapter={}
    for p in manifest:
        lines=(root/p).read_text().splitlines();sect=''
        for i,line in enumerate(lines):
            if line.startswith(('# ','## ','### ')):sect=line.strip('# ')
            for f in re.findall(r'<a id="([^"]+)"',line):
                htmlrow[p+'#'+f]=tokens_line(line if line.startswith('|') else '\n'.join(lines[i:i+11]));chapter[p+'#'+f]=sect
    def probe(rid):
        x=RAW[rid];now=current[rid];a=now['primary'];line=htmlrow.get(a,'');v=x.get('view','');code=x.get('operation') or x.get('field') or x.get('key')
        val=x.get('value',x.get('source_value',''));unit=x.get('unit',x.get('original_unit',''))
        cond=x.get('geometry') or x.get('conditions','');key=x.get('key') or x.get('source_coordinate','');metric=x.get('metric') or x.get('field','');question='';extra=x.get('clock_window','')
        if v in ('measurement','additional_measure','measurement_r6','sweep_point','counter'):
            if x['value'] in ('','null','[]','{}'):return
            question=f"{code} 的 {metric} 在 {key} 所给工况是多少，采用哪个分母？"
        elif v=='finding':question=f"选 {x['family']} 的实现时，{key} 用什么方法得到哪项条件化结论？"
        elif v=='projection':question=f"{code} 的 {metric} 属实测还是判词，原单位是什么？";val=val.removesuffix(' '+unit);extra=x['role']
        elif v=='historical_csv':question=f"同一 {code} 的 {metric} 在 {x['physical_source']} 怎样归入变体？"
        elif v=='published_model_coordinate':question=f"在 {code} 的该模型分支，{metric} 的发布值及证据等级是什么？";extra=x['evidence']
        elif v=='registered_source':
            question=f"什么具体模型字段引用 {key}，登记可以支持怎样的判断？";val=key;extra=x['evidence'];unit=''
        elif v=='moral_sample':return
        elif v=='moral_group':
            question=f"{code} 在 {key} 所给形状的 {metric} 的量纲和结果是什么？"
            if metric not in ('sample_sd','author_selected_DRAM_to_useful_ratio','author_twoSM_to_oneSM_total_work_rate_ratio'):return
        elif v in ('quantity','alternate_source','derive','derive_request','family_aggregate'):
            if val in ('','null','[]','{}'):return
            if len(val)>100:return
            question=f"从 {code} 的 {metric} 能取得哪个量，原条件或证据等级如何？";extra=x['evidence']
        elif v in ('napkin_run','napkin_gemm_shape','nvbandwidth','flash_record','tma_corrected','wave','registry_observation','published_observation','moral_scaling_power'):
            if x['value'] in ('','null','[]','{}','N/A') or len(val)>100:return
            question=f"对 {code} 的 {metric}，应选哪一个运行、窗口和单位？";extra=x['clock_window'] or x['role']
        elif v:
            if v in ('case','explicit_null','variant','section_locator','napkin_round'):return
            question=f"在 {code} 的原卡与原版本上，{metric} 可以确认什么？";extra=x['evidence']
        else:
            if val in ('','null','[]','{}','—','原格未给','组件节点','原组件图的入出边','只保留字段定位') or len(val)>160:return
            question=f"{x['original_subject']} 的 {metric} 该取什么值，属哪种来源？";extra=x['evidence']
        if not val or val not in line:return
        return question,compact(val+((' '+unit) if unit and not unit.startswith(('原格','原字段','∅')) and not val.endswith(unit) else '')+'；'+(extra or x.get('role',''))),compact(cond),rid,key,a,compact(line)
    audit=[];unseen=[]
    prior=Counter()
    rank={'measurement':1,'finding':1,'projection':1,'published_model_coordinate':1,'registered_source':1,'napkin_gemm_shape':1,'moral_group':2,'quantity':3,'tma_corrected':1,'flash_record':2}
    for p,m in sorted(orig.items()):
        rx=members[p];chosen=None;oldstem=Path(p).stem
        for rid in sorted(rx,key=lambda z:(rank.get(RAW[z].get('view'),4),len(RAW[z].get('value',''))>100)):
            chosen=probe(rid)
            if chosen:break
        if not chosen:
            if oldstem=='instructions' and '/B300/' in p:
                a=p+'#dfma-launch-gate';line=(root/p).read_text();assert '73,728' in line and '57,408' in line;chosen=('DFMA 的 138 regs/thread×416 threads 明明只有 57,408，为什么会出现 0 CTA/SM？','原机报告失败，离线资源模型按 warp 与分区向上取整到 73,728 > 65,536，原错码未给。','sm_103，416 threads，64 accumulators','R12 DFMA','get c:compute_units_ext/862ec067',a,'对应准入算式和原机状态')
            elif oldstem=='calibrated-sweep-points':
                a=next(k for k,v in htmlrow.items() if k.startswith(p+'#') and '45.8' in v and 'in_flight' in v);chosen=('首个 MMA back_to_back 周期投影为 45.8，能指定是几条在途吗？','原索引有该值，in_flight 档位没有获得。','原曲线索引 0','r06_b_curves.tsv:2','get q:arch/issue_cost.mma.default.back_to_back_cyc.curve[0]',a,compact(htmlrow[a]))
            elif oldstem=='source-conditions':
                vals=[r for r in tab('r15_a_h3.tsv') if r['primary'].startswith(p+'#')];r=next(q for q in vals if q['primary'] in htmlrow);a=r['primary'];chosen=('据相应的来源，操作条件与版次的界限是什么？',r['condition'],r['locator'],r['field'],r['source_id'],a,compact(htmlrow[a]))
            elif oldstem in ('copy-campaigns','umma-campaigns'):
                z=next(m for m in tab('r14_a_moral_measures.tsv') if ('ldgsts' if oldstem=='copy-campaigns' else 'umma_2sm')==m['method']);a=p+'#'+slug(z['primary']);chosen=('同列三轮中位的平均值和单位是什么？',z['mean_of_three']+' '+z['primary_unit'],z['basis'],z['primary'],z['published_analysis_row'],a,compact(htmlrow[a]))
            else:unseen.append((p,len(rx)));continue
        q,answer,condition,rid,key,a,visible=chosen;dp=a.partition('#')[0]
        if dp not in manifest:unseen.append((p,a));continue
        note=('原指令和族内独立探针在同一技术页，分列计时、SASS 与判词' if oldstem.startswith(('opcode-','method-')) else '按原输入、测法和正式来源核实；重复统计和执行旁证依实际维度归类')
        rowsout=' | '.join(k+' ('+str(n)+')' for k,n in edits[p].most_common() if n)
        audit.append((p,m['rows'],m['bytes'],rowsout,q,answer,condition,rid,key,a,visible,note))
        prior[dp]+=1
    out('r15_a_reader_page_audit.tsv','original_page original_anchors original_bytes physical_rows_by_new_page reader_question answer_from_original source_condition field_id original_witness actual_reader_row observed_text review',audit)
    if unseen:print('未归入实际读者题',unseen);raise SystemExit(1)
    trials=tab('r15_a_reader_source_trials.tsv')
    testmap=defaultdict(set)
    for q in trials:
        for ad in q['reader_rows'].split(' | '):
            assert ad in htmlrow,ad
            testmap[ad.split('#')[0]].add(q['question'])
    assert set(prior)|set(testmap)==set(manifest),(set(manifest)-set(prior)-set(testmap))
    out('r15_a_reader_verified_pages.tsv','current_page original_page_questions independent_engineering_questions',((p,prior[p],' | '.join(sorted(testmap[p]))) for p in sorted(manifest)))
    print('修订前 219 页均已从源字段出题；增加独立原件试题后覆盖修订后的全部',len(manifest),'页。')
if __name__=='__main__':
    import sys
    run(Path(sys.argv[1]) if len(sys.argv)>1 else W)
