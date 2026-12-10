"""Review native migration fields and actual old text. Keep independently verified additions and open editorial findings separate."""
from r15_b_publish_core import *
from r03_b_source import Objects,LIVE,g
from collections import defaultdict,Counter
from pathlib import Path
import json
OPEN='① 已确认可写未写'
ROLE='② 已证实仅来源角色'
UNSURE='③ 证据未定'
READ='正文已有具名结论'
SCOPE='原范围排除'
# Each item is an actual independently useful proposition that does not yet have its own reader answer.
known=[
 (254,5,13,'固定工作量的 Amdahl 上界受串行比率限制，不能代替弱扩展模型','以 P=0.9 和不同 N 演算固定工作量和上限。'),
 (300,96,118,'B200 MXFP8 128×128 量化例的 512 B SF 可先在 shared 排成目标顺序再整块写出；32 个逻辑行一组交错','用原 shape/stride 算第 1、32 行的目标地址并核 512 B 写回边界。'),
 (356,62,78,'旧 DSL 的 producer 与 consumer 初相位不同，advance 跨循环槽后翻相位','对定版 pipeline helper 用两级四步同时列 index 与 phase。'),
 (360,48,66,'隐式卷积 fprop 的 GEMM M/N/K 为 NPQ、输出通道 K、RSC，旧页提供空间坐标的正反映射','用非方形 P/Q 与非方形 R/S 逐点验证打平和还原。'),
 (360,295,306,'Wgrad 的规约轴为 NPQ，沿空间拆分得到须合并的权重梯度部分和','构造两个空间位置的非相等部分和，区分串行与工作区规约。'),
 (362,374,387,'SplitTreeVisitor 可以把共同输入树的片段给多个辅助输出并把另一分支返回为主输出','用 Aux=Z、D=activation(Z) 的有符号输入核两个出口。'),
 (366,235,249,'旧 grouped ProblemVisitor 的全局 tile idx 按 gridDim.x 前进，用各问题 tile 前缀找局部 tile','用不等长的三个 GEMM 和跨问题边界的两个索引手算。'),
 (369,286,287,'QuACK epilogue 的 N 元 row bias 沿 M 广播，M 元 col bias 沿 N 广播','到实际库核 RowVecLoad、ColVecLoad 的步幅并用 2×3 输出区分。'),
 (370,235,246,'交叉熵的目标类梯度与非目标类相差 1，前向 LSE 和可选 dx 的中间量需求不同','用两个不同 logit 与 target，验证 loss 与 dx，另核该版 online 分派。'),
]
# Only match fragments whose ENTIRE contents at these coordinates were independently checked in the reader sections.
covered={
  290:[(269,274,'lora-partner-storage'),(278,278,'lora-partner-storage'),(305,305,'lora-partner-storage'),(308,314,'lora-partner-storage')],
  264:[(56,56,'pdl-whole-a'),(87,87,'pdl-whole-a')],
}
def packed(obj):return json.dumps(obj,sort_keys=True,ensure_ascii=False,separators=(',',':'))
def fp(obj):return sh(packed(obj))
def code_excerpt(s):return bool(re.search(r'^\s*(?:`{3}[^\s]+|~~~)',s,re.M))
def content_lines(lines):
    return [x.strip()for x in lines if x.strip() and not re.fullmatch(r'(?:#{1,6}\s+.*|-{3,}|[| :\-]+|`{3}[\w+-]*|~~~[\w+-]*)',x.strip())]
def is_navigation(lines):
    vals=content_lines(lines)
    return not vals or all(re.fullmatch(r'(?:[-*]\s*)?(?:\[[^]]+\]\([^)]+\)\s*(?:[·,.;|]|\s)*)+',s)for s in vals)
def audit():
    archive=Objects(LIVE)
    base={r['id']:r for r in allrows('r11_b_history_records.tsv.gz')}
    reader=defaultdict(list)
    for r in allrows('r15_b_release_reader_history.tsv'):reader[r['history_id']].append(r)
    targeted={r['id']:r for r in allrows('r15_b_release_target_history.tsv')}
    hist=allrows('r15_b_release_history.tsv')
    hs={r['history_id']:r for r in hist}
    rows851=allrows('r15_b_release_851.tsv.gz');seen=set();out=[];fields=[];oldfiles={};oldranges={};knownitems=[]
    for id_,lo,hi,proposition,action in known:
        hid=f'H{id_:03}'
        if id_ in (300,356,360,369,370) and hid in reader:continue
        r=hs[hid];record=base[r['record']];ls=archive.read(record['old_blob']).splitlines();assert 0<lo<=hi<=len(ls)
        knownitems.append((hid,record['old_revision'],record['old_path'],record['old_blob'],lo,hi,sh('\n'.join(ls[lo-1:hi])),proposition,action))
    dump('r15_b_release_known_history.tsv','history_id origin_commit path blob start end range_sha256 writable_proposition next_check',knownitems)
    for r in rows851:
        h=r['history_id'];k=r['original_kind'];dest=r['reader_primary'];old=base[r['record']]
        assert h not in seen;seen.add(h)
        if not dest or k not in ('doc','technique-card'):continue
        doc=json.loads(archive.read(r['record_blob']));assert doc['id']==r['record'];p=doc['payload'];oid=old['old_blob']
        if oid not in oldfiles:oldfiles[oid]=archive.read(oid).splitlines()
        lines=oldfiles[oid];low,high=map(int,r['original_interval'].split('-'));assert low and high<=len(lines);source=r['path'];linespan=lines[low-1:high]
        additional='|'.join(dict.fromkeys(v['primary'] for v in reader[h]))
        if additional and h not in targeted:
            hr=hs[h];hr['primary']=additional.split('|')[0];hr['status']='逐题复读补具名条件；附属义项见独立子账';hr['semantic_basis']='；'.join(v['question']for v in reader[h]);r['reader_primary']=hr['primary'];r['decision']=hr['semantic_basis'];r['review_state']=hr['status']
        keys=[key for key in ('what','when','caveats','summary','sections','implementation')if p.get(key)]
        payload_points=[]
        # A migrated section gist and an entire original chapter have independent extents.
        certain={('H360','Conv2d/3d to GEMM Mapping'),('H360','Wgrad Optimization: Split-K'),('H356','PipelineState'),('H369','Part 2: Composable Epilogue System'),('H370','4. Cross Entropy'),('H300','5. TMA for Scale Factor Storage'),('H264','Whole-A PDL Handoff'),('H264','C1 Wait-Cache'),('H290','7. The Silent SMEM Budget Bug — LU ÷ cta_group_size'),('H267','Algorithm baseline (one CTA = one (n, hv, v_chunk))')}
        pending_headings={('H254','Parallelization Assessment'),('H362','6. SplitTreeVisitor (DAG Fusion)'),('H366','Grouped GEMM Scheduler')}
        for key in keys:
            raw=p[key]
            def entry(ptr,val,state,detail,route=''):
                fields.append((h,r['record_blob'],r['fixed_origin'],oid,source,r['original_interval'],ptr,fp(val),state,detail,route))
            if key=='when':
                w=p['what'];v=raw.rstrip('…').rstrip();clipped=raw[:-2] if raw.endswith('[…') else v
                # Some source excerpts end within a Markdown link; accept only a literal shared prefix.
                if w.startswith(v) or (len(clipped)>4 and w.startswith(clipped)):
                    entry(key,raw,ROLE,'与本记录 what 完全相同或是同一句的逐字前缀；条件和结论归 what 原段');continue
            if key=='caveats':
                for j,item in enumerate(raw):
                    if item in p.get('what',''):entry(f'caveats/{j}',item,ROLE,'同一限制已在本卡 what 中逐字出现，原始技术限制仍按 what 处置')
                    else:entry(f'caveats/{j}',item,UNSURE,'另列的适用边界；需按原卡及原实现与 what 的控制变量逐项比对')
                continue
            if key=='sections':
                for j,sec in enumerate(raw):
                    name=sec['heading'];gist=sec.get('gist','');feature='原手册具体段 '+name
                    if (h,name) in pending_headings:
                        entry(f'sections/{j}',sec,OPEN,'原章中可写命题逐项见 known_history；本字段仅作该段入口');continue
                    if (h,name) in certain and additional and not gist.startswith('table columns:') and h not in ('H369','H267','H290','H370'):
                        entry(f'sections/{j}',sec,READ,'此处仅登记该小节的主题与具名条件；小节内其他命题继续按原区间账',additional);continue
                    if re.fullmatch(r'(?:File|Source [Ff]ile):\s*[`\w./+-]+',gist):
                        entry(f'sections/{j}',sec,ROLE,'迁移 gist 只给文件位置，原实现另按章审核');continue
                    if gist.startswith('table columns:'):
                        entry(f'sections/{j}',sec,ROLE,'迁移 gist 实际仅列该节表头；各原表行单独在旧区间账，不以此处结清');continue
                    if not gist.strip():
                        entry(f'sections/{j}',sec,ROLE,'该迁移字段只有小节名/定位，无正文；原小节仍在旧区间账');continue
                    if re.fullmatch(r'(?:Related(?: Docs| Documents| Documentation)?|References?|Further Reading|Related Links|Table of Contents)',name.strip(),re.I):
                        entry(f'sections/{j}',sec,UNSURE,feature+'；需开原列表，判断链接注释是否还新增条件');continue
                    entry(f'sections/{j}',sec,UNSURE,feature+'；按相应标题打开固定原章，检查其来源、条件、结论与读者主行，摘要不能代替全节')
                continue
            if key=='implementation':
                entry(key,raw,UNSURE,'迁移代码摘段，须核上下文、实际库版本、源码/示意及真实运行；原章与工件分别计');continue
            if isinstance(raw,str) and re.fullmatch(r'(?:Code pattern:\s*[^\n]+|\*\*Source\*\*:\s*[`\w./_,*() +\-]+)',raw):
                entry(key,raw,ROLE,'该字段逐字核为示例标题或出处串；示例体与 caveat 仍有各自分母');continue
            entry(key,raw,UNSURE,'主旨导航在 851 表；实质原文另核。条件/测量范围不能仅由相同概要推出',additional)
        out.append((h,k,r['record_blob'],r['fixed_origin'],oid,source,r['original_interval'],sh('\n'.join(linespan)),','.join(keys),len(p.get('sections',[])),r['reader_primary'],additional))
    dump('r15_b_release_375_review.tsv.gz','history_id kind record_blob origin_commit old_blob path interval interval_sha256 opened_fields document_sections record_primary additional_specific_primary',out)
    dump('r15_b_release_payload_fields.tsv.gz','history_id record_blob origin_commit original_blob path original_interval field field_sha256 status basis specific_reader_primary',fields)
    assert len(out)==375 and sum(v[9]for v in out)==742 and len(seen)==851
    for name,data in [('r15_b_release_history.tsv',hist),('r15_b_release_851.tsv.gz',rows851)]:
        cols=list(data[0]);dump(name,' '.join(cols),([r[k] for k in cols]for r in data))
    # Only exact old intervals completely inside a checked passage are eligible.
    checks={};byfile=defaultdict(list)
    for h,rev,p,oid,a,b,f,pro,action in knownitems:byfile[p].append((a,b,OPEN,pro,action,''))
    for id_,a,b,_,_ in known:
        hid=f'H{id_:03}'
        if id_ in (300,356,360,369,370) and hid in reader:
            # Coverage only applies to complete old intervals that express the documented fact.
            good={300:[(97,97),(100,106),(111,111)],356:[(68,73),(76,76)],360:[(51,53),(59,65),(297,297)],369:[(286,287)],370:[(241,241),(244,246)]}
            for lo,hi in good[id_]:
                if a<=lo<=hi<=b:
                    byfile[hs[hid]['original_path']].append((lo,hi,READ,'已验证的具体轴、返回式、映射或源代码段；逐片核指纹','',reader[hid][0]['primary']))
    for n,spans in covered.items():
        h=f'H{n:03}';r=hs[h]
        for a,b,tag in spans:
            matches=[z['primary'] for z in reader[h] if z['primary'].endswith('#'+tag)];assert len(matches)==1
            byfile[r['original_path']].append((a,b,READ,'完整旧片段与具名新例的条件或算式对应','',matches[0]))
    for ln,r in rows('r13_b_sections.tsv.gz'):
        if not r['admissible_parents']:continue
        lo,hi=int(r['start']),int(r['end']);p=r['source_path']
        for a,b,status,why,action,d in byfile[p]:
            if a<=lo<=hi<=b:checks[ln]=(status,why,action,d);break
    dump('r15_b_release_old_review.tsv','r13_line status decision next_check primary',[(n,*v) for n,v in sorted(checks.items())])
    archive.close()
    print('375 records',len(out),'field projections',Counter(row[8] for row in fields),'independent known',len(knownitems),'old physical',Counter(v[0]for v in checks.values()))
if __name__=='__main__':audit()
