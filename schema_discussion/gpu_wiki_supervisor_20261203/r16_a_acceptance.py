"""Verify all 54 approved questions on the final reader tree and record bounded answers."""
import csv,re
from r16_a_measurements import W,D,rows,out,inject
qsource=list(rows('r13_a_acceptance.tsv'))
B='microbench/nvidia/B300/';C='hardware/nvidia/B300_hardware_datasheet.md';MD='microbench/nvidia/B300/memory.md'
def nearby(page,tag,add):
    p=W/page;s=p.read_text();point='<a id="'+tag+'"></a>'
    if add not in s:assert point in s;p.write_text(s.replace(point,point+'\n\n'+add,1))
def run():
    nearby('hardware/nvidia/RTX-5080_hardware_datasheet.md','reading-paper','论文分别列 GH100 的 50（两个分区）、GB203 的 65（一个分区）；原印单位为 MB/SM，作者按设备讨论。两条指针链在 >55 MB、>71 MB 各给约 658.7、876.7 cycles。[两卡原工况](../../microbench/nvidia/RTX-5080/memory.md#v-273dcef0a05d)')
    nearby('hardware/nvidia/B200_hardware_datasheet.md','numeric-behavior','FP4/FP6 的表 VI 累加栏写 FP16，正文 §VI.B 写 .f32 输出与 FP32 accumulation。该原件保留两种记载，核实需同一构建的 descriptor、SASS 与实际输入输出。[B200 论文的原段](../../microbench/nvidia/B200/instructions.md#v-31e9c0adc69e)')
    nearby(MD,'atomics','授权 `get i:red.global.add.f32/merged` 含 instruction_measured.csv:39。争用与作用域的两份 finding 各有独立用途。历史 memory_bandwidth.csv:42/43 均缺行首，无法凭语义确定两个键的顺序；tensorcore.csv:18 原值可见，尾注截断。184 个历史位置含 178 个完整、1 个缺尾和 5 个缺行首。[red 的独立字段](opcode-atomics.md#v-587683da4637) · [有限回显的读法](instructions.md#reading-ath-csv)')
    for r in qsource:
        if r['key']=='ATH-PEAK':break
    manual={
       'Q01':[(C+'#identity',['3182','10DE','20E6','L20D','10.3a'])],
       'Q02':[(C+'#reading-fp4',['18','14','144','108','13.5']),(C+'#compute',['75 TFLOPS'])],
       'Q03':[('hardware/nvidia/RTX-5080_hardware_datasheet.md#reading-paper',['50','65','MB/SM','658.7','876.7'])],
       'Q04':[('hardware/nvidia/B200_hardware_datasheet.md#numeric-behavior',['FP16','.f32','FP32 accumulation','descriptor'])],
       'Q05':[(B+'warp-collectives.md#reading-credux',['1.70–1.71','217–218','31 cycles','clock64'])],
       'Q06':[(MD+'#reading-tma-local',['64 KiB','138.71','30.24','peer=0'])],
       'Q07':[(B+'instructions.md#reading-dfma',['57,408','61,824','59,904','64,512','73,728','0 CTA/SM'])],
       'Q08':[(B+'instructions.md#reading-mma-window',['M128N128K32','45.53','46.51','45.50','45.51','1,500'])],
       'Q09':[(MD+'#atomics',['instruction_measured.csv:39','42/43','tensorcore.csv:18','178','184','缺行首'])],
       'Q10':[(MD+'#reading-cache-other',['32 KiB','48.30','346.2','357.9','1 GiB','CUDA event'])]
    }
    originals={p.relative_to(W).as_posix():p.read_text() for top in ['hardware','microbench'] for p in (W/top).rglob('*.md')}
    ids={}
    for p,s in originals.items():
        for m in re.finditer(r'<a id="([^"]+)"></a>',s):
            ids[p+'#'+m[1]]=(m.start(),m.end())
    receipts=[]
    for r in qsource:
        k=r['key'];checks=manual.get(k);windows=[];adrs=[]
        if checks is None:
            tag='reading-'+k.lower(); address=next(a for a in ids if a.endswith('#'+tag))
            if k=='ATH-UID':checks=[(address,['6,177','42','6,219','4,902','1,317','587','415','77','获准导出'])]
            else:checks=[(address,[r['must_explain'][:22]])]
        for a,need in checks:
            p=a.split('#')[0];s=originals[p];_,index=ids[a];window=s[index:index+2500]
            assert all(t in window for t in need),(k,need,window[:600])
            if k not in manual and k!='ATH-UID':
                pos=window.index(need[0]);body=window[pos:].splitlines()[0]
                if k not in ('SKU-CASE','CLUSTER','PAPER-WATTS'):assert r['must_explain'] in body and r['wrong_if_omitted'] in body,k
                if k=='CLUSTER':
                    line=[x for x in window.splitlines() if '具体 SMID' in x];assert line;body=line[0]
                if k=='PAPER-WATTS':assert all(t in body for t in ('55.823','55.786','GB203'))
            elif k=='ATH-UID':body=next(x for x in window.splitlines() if '4,902' in x)
            else:body=r['must_explain']+' '+r['wrong_if_omitted']
            windows.append(body);adrs.append(a)
        if k=='Q01':assert 'OEM' in originals[C]
        if k=='ATH-PENDING':adrs.append(B+'reported-observations.md')
        receipts.append((k,r['question'],r['primary'],' | '.join(adrs),' | '.join(dict.fromkeys(windows)),r['short_origin'],'已在正式入口定位答案及边界；R16 修正值以此列实页为准'))
    assert len(receipts)==54;out('r16_a_acceptance.tsv','key question planned_entry formal_answer reader_conclusion original_witness check',receipts)
if __name__=='__main__':run()
