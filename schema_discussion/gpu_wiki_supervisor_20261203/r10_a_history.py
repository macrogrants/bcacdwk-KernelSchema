"""从锁定 Git 对象反查历史表及迁移 JSON，解析行、列、跨章引用和错列。"""
from r10_a_common import *
from r09_b_h1_semantics import cards

F='r03_a_hardware_source_cells.tsv'; G='r03_a_hardware_records.tsv'
PAGE={'mi300x':'MI300X','mi308x':'MI308X','mi355x':'MI355X','generic':'MI300X','ampere':'A100-SXM-80GB','sm120':'RTX-PRO-6000-Blackwell-Workstation','b300':'B300','b200':'B200','hopper':'H100-SXM'}
TOKEN={'mi300x':'CDNA3 / gfx942','mi308x':'CDNA3 / gfx942','mi355x':'CDNA4 / gfx950','generic':'CDNA3 / CDNA4 / RDNA4','ampere':'Ampere / sm_80','sm120':'GB202 / SM120','b300':'Blackwell Ultra / SM103','b200':'Blackwell / SM100','hopper':'Hopper / SM90'}
OFF={25:'H12',26:'H06',27:'H12',28:'H10',29:'H09',30:'H07',31:'H12',37:'H13',39:'H13',41:'H13',42:'H05',43:'H20',44:'H18',45:'H18',52:'H17',70:'H13',71:'H07',72:'H07',73:'H10',74:'H09',75:'H12',76:'H06',77:'H12',78:'H18',79:'H13',80:'H20',81:'H02',95:'H02',96:'H23',100:'H24',101:'H24',109:'H07',110:'H12',111:'H06',112:'H13',113:'H18',124:'H24',128:'H13'}
REMARK={25:'历史整机均摊 1.25，HGX 单卡原表合列 FP64/FP64 Tensor Core 1.2 TFLOPS。',26:'600÷8 的历史均摊；HGX 单 GPU 另有 75 TFLOPS。',30:'原表本行用 TOPS；同一前史比较表改用 TFLOPS，厂商单卡列 18/14 PFLOPS，平台 dense 108÷8=13.5。',31:'3 POPS÷8 的 sparse 375、再半为 187.5 TOPS；HGX 单 GPU sparse 307 TOPS。',37:'HGX 单 GPU 270 GB、DGX 指南 8×288 GB、实例的 CUDA bytes 分开。',38:'历史 4096-bit；Moral 公开实例 global_memory_bus_width 字段为 7680。',39:'历史模型用 8.0 TB/s；HGX 单 GPU 额定 7.7 TB/s。',40:'旧 MB 与 132644864 B 的设备字段单位不同；后者为 126.5 MiB。',43:'历史液冷断言遇到 DGX B300 的 10 RU 风冷系统，对应板型须另证。',51:'8 GPC 在 ATH 另有原键；外部公开实例未以 GPC 字段给出启用数。',52:'160 是整系列最高值；Moral 及 gpu004 报 148。',53:'按 160×128 的上限模型；ATH 记录 18944，具体启用卡据设备。',54:'640 来自 160×4 的架构配置，非实跑枚举。',61:'旧档未给可用 SMEM；回 CC 表和实例的 default/opt-in/per-SM 三个字段。',80:'原比较行对液冷作了普遍化推断；DGX 标准系统资料明确风冷。',102:'旧稿只给运行查询建议；具名实例和 CC 上限在各自主行。',128:'旧模型容量与带宽各按对应产品列、设备实报核对。'}
PEAKS={'mi300x':range(21,28),'mi308x':[25,26,27,28,29,30,119,120],'mi355x':range(17,26),'generic':[22],'ampere':range(13,18),'sm120':range(23,30),'b300':range(25,32),'b200':range(25,32),'hopper':range(21,27)}
RES={'mi300x':{'capacity_gb':33,'sm_count':41,'cuda_cores':42,'tensor_cores':43},'mi308x':{'capacity_gb':36,'sm_count':45,'cuda_cores':46},
     'hopper':dict(zip('capacity_gb sm_count cuda_cores tensor_cores shared_memory_kb_per_sm'.split(),[32,40,41,42,46]))}
for arch,lines in {'sm120':[35,39,47,49,50,51,52,53,56,57,58,59,60,62],'b300':[37,40,51,52,53,54,55,56,57,58,59,60,61,62],'b200':[37,39,49,50,51,52,53,54,57,58,59,60,62,63]}.items():
    RES[arch]=dict(zip('capacity_gb l2_cache_mb gpcs sm_count cuda_cores tensor_cores rt_cores texture_units cuda_cores_per_sm tensor_cores_per_sm rt_cores_per_sm register_file_kb_per_sm shared_memory_kb_per_sm register_file_kb_total'.split(),lines))
def designation(tag,r,n):
    c,s,key=r['original_column'],r['section'],r['row_key']; line=int(r['line'])
    if c in ('Delta','Optimization Implication','Ratio'):
        return (s, '原作者双边比较；保留同行两套条件', PAGE[tag],'comparison')
    if tag=='sm120' and c.startswith('SM100 / SM103'):return (c,'同一列同时覆盖 SM100 / SM103，限架构对照',PAGE[tag],'architecture-comparison')
    if tag=='b200' and c.startswith('SM120 ('):return (c,'客户端家族，未指明板卡',PAGE[tag],'architecture-comparison')
    if (r['section'].startswith('Roofline') or 'Ridge Points' in r['section'] or r['section']=='Dense Roofline Ridge Points'):
        card=n if n else (cards(key) or [PAGE[tag]])[0]
        if tag=='sm120' and '6000 Workstation' in key:card=PAGE[tag]
        return (card,'同行精度／带宽；原作者算术折算',card,'roofline')
    if n:return n,'原列或本节明确的型号',n,section(key)
    if tag=='generic':return c,'原列给架构，无具体板型',PAGE[tag],'architecture-comparison'
    if 'Key Differences' in s:return c,'原架构比较列',PAGE[tag],'architecture-comparison'
    return TOKEN[tag],'原家族级，具体 SKU 另核',PAGE[tag],section(key)
def main():
    records=[]; cells=[]; hist={}; keys={}; old=read('r09_b_h1_board_cells.tsv')
    for (i,r),(_,xref) in zip(read(F),old,strict=True):
        tag=r['record'].split('.')[-1]; l=int(r['line']);col=int(r['column']);k=r['row_key'];h=r['original_column'];v=r['value']
        line=blob(ROOT,r['commit'],r['path']).splitlines()[l-1];norm=lambda s:s.replace('**','').replace('`','').strip()
        assert norm(line.strip().strip('|').split('|')[col-1])==norm(v) and xref['source_evidence']==gid(F,i)
        subj,scope,card,sect=designation(tag,r,xref['named_cards'] if ' | ' not in xref['named_cards'] else '')
        cid=f'OLD-{tag}-{l}-{col}';hist[tag,l,col]=cid
        act='可写'; link=cid; why=use(sect);kind='AKA 前史具名表；作者归纳'
        if sect=='roofline':kind='原作者的峰值／带宽商';why='原算式给定两项输入；生产负载的算术强度另算。'
        if sect in ['comparison','architecture-comparison']:kind='作者条件比较';why='两边按同期原列读；比值不具备任一边单卡规格的意义。'
        if tag=='b300' and (card=='B300' and scope!='原作者双边比较；保留同行两套条件'):
            why=REMARK.get(l,why)
            if 165<=l<=169:why='该旧脊点固定用 8.0 TB/s。HGX 单卡 7.7 TB/s 的派生值在 ROOF 行。'
            if l in OFF and v not in ['—','-'] and h!='Precision':
                a='H'+OFF[l][1:];why+=' 规格或系统对照见 '+a+'。'
                if l in [27,28,29,44,45,76,81,95,96,100,101,111]:act='并入额定／条件见原表';link=a
                if l in [25,30,31,37,39,43,70,71,75,77,80,109,110,112,128]:act='分歧／分母另列'
        if tag=='mi308x' or subj=='MI308X':why+=' 作者据未获公开规格佐证的 MI308X 参考配置编表。'
        if tag=='mi355x' and l in (34,35):act='前端设置移交或排除';why='源行 45–52 明示 Triton 编译流程或库选择；不当作该芯片物理限制。'
        if tag=='sm120' and l==129:kind='作者报告 D2D memcpy 上界';why='可作该仓设备拷贝参照，访存操作、计时记录须按本卡部署查证。'
        if ('待核·原表空值' in xref['decision'] or v in ('N/A','—','-')):act='缺值';why='原格是空记号；不作零、实测或支持性判断。';link=cid
        if 'Programming Tips' in r['section'] and act=='可写':kind='作者路径说明';why='作为原架构实现入口；具体目标、可编译性和指令先核编程原件。'
        if tag=='b300' and h=='Delta' and l==80:act='历史断言有反例';why=REMARK[80]
        sect_key={'Peak TFLOPS / TOPS':'dense','Peak TFLOPS':'dense','Dense peak':'dense','With Sparsity':'sparse','With 2:4 Sparsity':'sparse'}.get(h,h)
        dedup=(subj,scope,k.casefold(),sect_key,v.replace(',','').strip(),sect)
        if act=='可写' and dedup in keys:act='并入同字段同条件';link=keys[dedup]
        else:keys.setdefault(dedup,link)
        u=display_unit(v,h,k)
        if h=='With Sparsity' and tag=='mi300x' and k.startswith('INT8'):u='列头 Peak TFLOPS；INT8 行按整数运算解读，见原行'
        cells.append(row(cid,gid(F,i),r['commit']+':'+r['path']+f':{l} col {col}',subj,scope,k+' / '+h,v,u,r['section']+'；'+h,kind,why,route(card,sect),act,link,r['rights']+'；只用技术事实及自写解释'))
    from r10_a_legacy_merge import apply
    dump('historical',HEAD,apply(cells))
    for i,r in read(G):
        oid='AKA-'+str(i-1).zfill(3); tag=r['record'].split('.')[-1];p=r['pointer'];fld=r['field'];spec='.spec-sheet.' in r['record'];v=r['value'];card=PAGE[tag] if spec else 'B200'; scope=r['conditions'];sect=section(fld);a='可写';main_id=oid;kind=r['evidence'];why=use(sect)
        j=json.loads(blob(ROOT,r['commit'],r['path']));x=j
        for seg in p[1:].split('/'):x=x[int(seg)] if isinstance(x,list) else x[seg]
        if spec and p.startswith('/facts/peak_compute/'):
            n=int(p.split('/')[3]);sparse=p.endswith('/sparse_2to4');ln=PEAKS[tag][n];col=3 if sparse else 2
            if tag=='mi355x':col=2
            if tag=='generic':col=3 if sparse else 2
            if tag=='mi308x' and (sparse or n>=6) or tag=='generic':
                a='排除迁移错列';why=('原表第 22 行是三型号 BF16 脊点，原数为 FLOPs/Byte。' if tag=='generic' else
                   ('原第 '+str(ln)+' 行 Notes 含 '+{0:'80 CUs',1:'2× FP64 vector',4:'板号 MI308X',5:'2× BF16 ratio'}.get(n,'')+'；此表无稀疏峰值列。' if n<6 else
                    '原表第 '+str(ln)+' 行的 206/412 是矩阵吞吐，5.3 是 TB/s 的带宽；行用于计算脊点。'))
                main_id=hist[tag,ln,col] if (tag,ln,col) in hist else hist[tag,ln,2]
            else:
                main_id=hist[tag,ln,col];a='并入原卡原精度行'
                why='当前 JSON 的 '+fld+' 源自 '+main_id+'，使用该原行的单元、原列和脚注。'
            if tag in ['mi300x','mi308x','mi355x']:why+=' JSON 的 CUDA/Tensor 分类是迁移字段；AMD 按原文 Vector/Matrix/MFMA。'
            if tag=='sm120':why+=' 溯源为 Workstation 章节；其他 GB202 板不继承此值。'
            if tag=='hopper':why+=' 原卡 H100 SXM；H20/H200 各自的原表另行给出。'
            if tag=='b300' and ln in REMARK:why+=' '+REMARK[ln]
        elif spec and fld in RES.get(tag,{}):
            main_id=hist[tag,RES[tag][fld],2];a='并入原卡资源行';why='来源 '+main_id+'；保留原卡计数对象及单位。'
            if x is None or '/unavailable/' in p:a='源字段缺值';why='按原件查部署或编程指南；JSON 未给共享内存容量。'
            if tag in ('mi300x','mi308x') and fld in ('sm_count','cuda_cores','tensor_cores'):why+=' 原列分别采用 CU、stream processors、matrix cores/MFMA，不把 JSON 名当 NVIDIA 硬件。'
        elif '/identity/' in p or fld=='availability':
            v=rawv(x);a='身份／条件' if x is not None else '源字段缺值';why='作为同一记录其他字段的适用范围。'+(' 原 identity 此键为 null。' if x is None else '')
            sect='identity'
        elif not spec:
            sect='numeric-behavior' if tag in ('nvfp4','cvt-rn') else 'synchronization' if tag in ('mbarrier','pdl-gdc','clc','clusterlaunchcontrol-try-cancel','tcgen05-fence-after-thread-sync') else 'on-chip-memory' if any(z in tag for z in ['tma','tmem','ld','st','alloc','async','tcgen05-cp']) else 'execution-limits'
            if fld.startswith('related_instructions') or fld in ('feature','isa','mnemonic'):a='检索关系';why='原分析的相关键；组合词及函数别名不作同构建 SASS 关系。'
            if fld.startswith('syntax'):a='作者示例待词法复核';why='作为该 SM100 原稿检索线索，未经同目标 PTX/工具验证。'
            if tag=='tma' and fld in ('parameters.max_transfer_size','parameters.format_conversion','parameters.swizzle_modes'):
                a='概括过宽，按 API 重判';why='对照 P21 的 tensorMap dtype、boxDim 与具体 swizzle/数据类型组合。旧稿的笼统上限及任意转换不能作为通用合同。'
            if fld=='why_it_matters':v=rawv(x);why='源作者解释该机制的使用目的，与同记录 what 同读。'
        if fld=='summary' or fld=='usage_notes':v=rawv(x);why='将原主体、单位与用途限定在本记录的原产品/架构。'
        rec=row(oid,gid(G,i),r['commit']+':'+r['path']+':'+r['line_start']+'–'+r['line_end']+'#'+p,r['original_subject'],scope,fld,v,r['unit'],scope,kind,why,route(card,sect),a,main_id,r['rights']);records.append(rec)
    dump('records',HEAD,records)
if __name__=='__main__':main()
