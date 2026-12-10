"""H1 原字段、软件模型、论文和候选逐项对原卡页或其它主项。"""
from bs4 import BeautifulSoup
from r10_a_common import *
from r10_a_history import F
def anycard(s):
    for src,c in [('MI308X','MI308X'),('MI300X','MI300X'),('MI355X','MI355X'),('H100 SXM','H100-SXM'),('H800','H800-SXM5'),('H200','H200'),('H20','H20'),('A100','A100-SXM-80GB'),('B300','B300'),('B200','B200'),('RTX 5090','RTX-5090'),('RTX 4090','RTX-4090'),('L20','L20'),('H100','H100'),('gfx950','MI355X'),('gfx942','MI300X')]:
        if src in s:return c
    return ''
def main():
    supplement=[];lookup={};seen={};refs=defaultdict(list);index={}
    def add(f,i,r,eid,sub,field,val,u,kind,why,anchor,act='可写',primary='',cond=None,rights=None):
        coord=r['commit']+':'+r['repository']+'/'+r['path']+':'+r.get('line',r.get('locator',''));s=row(eid,gid(f,i),coord,sub,sub,field,val,u,cond or r.get('conditions',''),kind,why,anchor,act,primary,rights or r.get('rights',r.get('license','见锁定项目原件，按文件核权')))
        supplement.append(s);index[gid(f,i)]=eid;refs[r['repository'],r['path'],r.get('line',r.get('locator',''))].append(eid);return s
    sf='r03_a_supplement.tsv'
    for i,r in read(sf):
        sub=r['original_subject'];k=r['field'];c=anycard(sub);e=f'SUP-{i-1}';sect=section(k);a=r['disposition'];main='';w=use(sect)
        if '工具' in a or '同字段' in a:
            sect='roofline-model';w='这是 AKA 利用率计算器随附的分母；实卡额定、dense/sparse 和负载执行管线需另核。';key=(sub,k,r['value'],r['unit'])
            if key in seen:main=seen[key];a='并入同一工具参数'
            else:seen[key]=e
        if sub.startswith('CC '):
            sect='library-capacity';c='B200' if sub=='CC 100' else 'H100-SXM' if sub=='CC 90' else 'A100-SXM-80GB';w='只表示此版 CUTLASS SharedMemPerCC 的选型预算；源 CC 与本卡的关联看原键，同型号上限另查。';key=(sub,k,r['value'],r['unit'])
            if key in seen:main=seen[key];a='并入相同库预设（版本各留）'
            else:seen[key]=e
        if sub.startswith('AMD LDS'):c='MI300X';sect='lds-bank-groups';w='原例以 wave64 中确定 lane 子组检查同组 bank 冲突，读与写的分组不同。'
        if sub=='L20':w='这份 HGEMM 用 L20 作 FP16 Tensor 理论分母；其卡名与本任务的 L20D 不同。'
        if sub=='H800 SXM5':w='这份 MLA 预算以 3.35 TB/s、990 TFLOP/s 为标称输入，作者在降频约 1600 MHz 下按约 865 TFLOP/s 重估。'
        anchor=(route(c,sect) if c else 'hardware/t-head/PPU001_hardware_datasheet.md#shared-memory' if 'ppu' in sub else 'microbench/nvidia/B300/memory.md#measurement-methods')
        add(sf,i,r,e,sub,k,r['value'],r['unit'],r['disposition'],w,anchor,a,main)
    dm='r03_a_device_and_microbench.tsv'
    for i,r in read(dm):
        sub=r['original_device'];c=anycard(sub);e=f'DEV-{i-1}';k=r['item'];kk=r['evidence'];a='可写';sec=section(k);dest=r['destination'];main=''
        if any(z in kk for z in ('模型','设备观测','第三方设备','架构分析')):
            anchor=route(c or 'B200',sec);w='采用原模型/作者查询的层级和分母；实卡持续值与指令依赖延迟另据测量。'
        else:
            anchor=dest if '#' in dest and ' ' not in dest else ('microbench/nvidia/'+(c or 'B300')+'/memory.md#measurement-methods')
            if '卡型' in r['disposition']:anchor='';a='缺原卡';w='该篇本小节未给板型，不能归到 B300。'
            else:a='R10B 计量主文';w='按同原卡、输入与测量窗回微测原行；卡页只交叉引用。'
        if '合并' in r['disposition']:
            origin=next((s for s in supplement if s[0].startswith('DEV-') and s[3]==sub and s[5]==k and s[6]==r['value']),None)
            if origin:main=origin[0];a='并入同一结果'
        add(dm,i,r,e,sub,k,r['value'],r['unit'],kk,w,anchor,a,main)
    tm='r03_a_target_models.tsv'
    for i,r in read(tm):
        sub=r['original_target'];k=r['field'];v=r['value'];eid=f'MODEL-{i-1}';key=(sub,k,v,r['unit'])
        if 'tile' in r['disposition'] or (r['unit']=='tile dimensions'):
            a='排除 tile 枚举';w='库为算子选择的形状，无独立架构资源或实机支持证据。';main='';anchor=''
        else:
            main=seen.get(('target',key),'');a='并入相同目标/参数/值' if main else '比较模型可写';seen.setdefault(('target',key),eid)
            # One comparison section per architecture family includes original target tags rather than giving hundreds of preset-only models formal datasheets.
            anchor=route('MI300X' if sub.startswith('gfx') else 'A100-SXM-80GB','software-target-presets')
            w='固定仓的编译目标预设，供解释软件的资源选择；同名 GPU 的实机 query 和产品规格独立。'
        add(tm,i,r,eid,sub,k,v,r['unit'],'软件目标注册表',w,anchor,a,main)
    for fn in ['r03_a_implicit_constants.tsv','r03_a_candidate_review.tsv']:
        for i,r in read(fn):
            implicit='implicit' in fn;e=('CONST-' if implicit else 'HIT-')+str(i-1);disp=r['disposition'];dest=r.get('destination',r.get('canonical_or_reason',''));sub=r.get('explicit_context') or r['repository'];f=r.get('topic') or r.get('matched_key_prefix') or '扫描命中';v=r.get('extracted_quantity','');anchor='';main='';a=disp
            if implicit:
                if disp.startswith(('排除','仅定位')):v='查原定位；不登记为资源数'
                else:
                    l=blob(ROOT/r['repository'],r['commit'],r['path']).splitlines()[int(r['line'])-1]
                    # Read the complete integer token, not R3's matched prefix (e.g. *warp_size = 4* can be 4, 40, or a different expression).
                    mt=re.search(r'(?i)\b([A-Za-z_]*warp_size|[A-Za-z_]*sm_count|[A-Za-z_]*num_sms|[A-Za-z_]*wave_size|[A-Za-z_]*subgroup_size)\b["\x27]?\s*[:=]\s*(0x[\da-f]+|\d+)\b',l)
                    v=(mt[1]+'='+mt[2] if mt else '具名赋值／分支见原行；无已证明的设备属性')
            exacts=refs.get((r['repository'],r['path'],r['line']),[]);cross=re.findall(r'r03_a_\w+\.tsv:\d+',dest)
            if '并' in disp and (exacts or any(s in index for s in cross)):main=next((index[s] for s in cross if s in index),exacts[0] if exacts else ''); a='合并至原行'
            if disp=='并入硬件记录':
                rec=next(((ii,x) for ii,x in read('r03_a_hardware_records.tsv') if x['record']+'#'+x['pointer']==dest),None)
                assert rec;main='AKA-'+str(rec[0]-1).zfill(3);a='合并至原行'
            if not implicit and '合并·相同原行' in disp:
                match=next((rr for rr in read(fn) if rr[1]['id']==dest),None)
                if match:main=f'HIT-{match[0]-1}';a='合并至原行'
            if main:
                prior=next((z for z in supplement if z[0]==main),None);anchor=prior[11] if prior else ''
            if any(z in disp for z in ['代码所用','库目标','硬件陈述','目标模型','分 phase','整段解析估计','线程组或调度','显式配置','PPU 后端','fallback','清单生成器','采用的 roofline','NCU 工作负载','特定 kernel','有效与实传']):
                if implicit and ('线程组或调度' in disp or '配置条件' in disp):a='转 R11 实现配置';anchor='';dest+='；原函数/分支有意义，缺设备属性依据。'
                elif implicit and 'PPU' in disp:anchor='hardware/t-head/PPU001_hardware_datasheet.md#software-target-presets'
                elif not implicit and any(z in disp for z in ('NCU','有效与实传')):a='转 R11 计数解释';anchor='microbench/nvidia/H100/memory.md#coalescing'
                else:
                    card=anycard(sub+' '+r['path']);anchor=route(card,'source-assumptions') if card else '';a='原卡／条件已知才引用' if not card else disp
            if disp.startswith(('排除','仅定位')):anchor='';main=''
            add(fn,i,r,e,sub,f,v or '条件或关系，按原定位读取',display_unit(v,'',f),'命中复核／软件实现',dest,anchor,a,main,cond=sub,rights=r.get('rights') or '见该 fixed SHA 按路径的 r09_b_h1_paths 及原许可证；仅自写事实')
    from r10_a_adjust import apply
    dump('secondary',HEAD,apply(supplement))
    notes=[]
    for i,r in read(F):
        tag=r['record'].split('.')[-1];l=int(r['line']);cols={int(z['column']) for _,z in read(F) if z['path']==r['path'] and z['line']==r['line']};col=int(r['column'])
        if col!=min(cols):continue
        raw=blob(ROOT,r['commit'],r['path']).splitlines();members=[z.strip().replace('**','').replace('`','') for z in raw[l-1].strip().strip('|').split('|')]
        for missing,t in enumerate(members,1):
            if missing<=1 or missing in cols:continue
            hid=f'OLD-{tag}-{l}-{col}';h=next(z for _,z in read('r10_a_historical.tsv') if z['id']==hid)
            notes.append(row(f'NOTE-{tag}-{l}-{missing}',gid(F,i),r['commit']+':'+r['path']+f':{l} col {missing}',h['original_subject'],h['scope'],r['row_key'],t,display_unit(t,'',r['row_key']),r['section'],'前史说明列补读','此格限定主字段的推导/用途。'+('MI308X 此列为 Notes。行 25 给 CU/频率假设；26/30 给相对倍率；29 提醒部署复核。' if tag=='mi308x' and 25<=l<=30 else ''),h['main_anchor'],'并入前史同行',hid,r['rights']))
    dump('historical_notes',HEAD,notes)
    paper=[];tname='r03_a_paper_cells.tsv';v='2507.10789v2';bs=BeautifulSoup((C/'h1/arxiv'/v/(v+'.html')).read_bytes(),'html.parser')
    for element in ('S3.T1','S3.T2','S5.T4'):
        tbl=bs.find(id=element).select('table tr'); rows=[[c.get_text(' ',strip=True) for c in tr.find_all(['th','td'],recursive=False)] for tr in tbl];header=rows[0]
        for ln,values in enumerate(rows[1:],2):
            for c,datum in enumerate(values[1:],2):
                gpub='H100-PCIe' if 'GH100' in header[c-1] else 'RTX-5080';field=values[0];key=f'PAPER-{element}-{ln}-{c}'
                matches=[gid(tname,i) for i,r in read(tname) if r['version']==v and r['element']==element and r['tr_1based']==str(ln) and r['td_1based']==str(c)]
                stmt=use(section(field));a='可写';units=display_unit(field,'',field)
                if field.startswith('L2 Cache'):stmt='原作者字段写 MB/SM；数值与分区说明同列。该表不足以确立每 SM 各有一份，勿乘以 SM 数。';a='保留原量纲冲突'
                if datum=='(unified)':stmt='只有 unified，未给独立数值。';a='缺值'
                if element=='S5.T4' and 'tcgen05' in datum:stmt='原表列 tcgen05，caption 又写尚未支持 sm_120a；保留冲突，不用表格证明可编译。';a='保留表注冲突'
                paper.append(row(key,'；'.join(matches) or 'R10 重读 HTML，R3 未单独纳入表头误分的行',f'https://arxiv.org/html/{v}#{element} tr {ln} td {c}',header[c-1],gpub,field,datum,units,'Jarmusch 等；'+header[c-1], '论文作者卡档或支持表',stmt,route(gpub,section(field)),a,rights='作者原论文 CC BY 4.0；需作者、修订、出处'))
    dump('paper_hardware',HEAD,paper)
    prows=[]
    for i,r in read(tname):
        k=(r['version'],r['element']);tag=r['disposition'];nums=r['tr_1based']+'/'+r['td_1based'];main=''
        if k[0]==v and k[1] in ('S3.T1','S3.T2','S5.T4'):
            if r['td_1based']!='1':main='PAPER-'+r['element']+'-'+r['tr_1based']+'-'+r['td_1based']
            else:main='PAPER-'+r['element']+'-'+r['tr_1based']+'-2'
            tag='并入原卡字段及表头'
        elif tag.startswith('排除'):main='';tag+='；无独立卡资源字段'
        else:main=gid(tname,i);tag+='；R10B 计量或 R11 指令，不作卡级额定。'
        prows.append([i,r['version'],r['authors'],r['original_devices'],r['element'],nums,r['column_or_rowkey'],tag,main,r['license']])
    dump('paper_routes','row version author original_board element original_cell field action main_id rights'.split(),prows)
if __name__=='__main__':main()
