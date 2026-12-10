"""Read bounded official answers. Keep only original keys, selected quantities, and scope."""
from pathlib import Path
from r12_b_reports import emit,read
from r05_b_cells import get,extract
def main():
    out=[]
    def add(k,keys,decision,checks):
        r=get(k)
        obj,_=extract(r) if 'claim' in r else ({},'')
        body=r.get('claim') or Path(r['claim_file']).read_text()
        assert checks(r,obj,body),k
        out.append([k,r['citation'],keys,decision])
    add('i:redux.sync.max.f32/merged','/measured/latency','31 cyc',lambda r,o,b:r['measured']['latency']=='31 cyc')
    add('f:warp_reduction/M030','/claim,/measured_via','单 warp 依赖链，多次取最小',lambda r,o,b:'31' in b and 'single warp' in r['measured_via'] and 'min-of-many' in r['measured_via'])
    add('c:latency/0427abf3','D4_shape,m5_latency_cyc','32 KiB，48.3 cyc；单链窗',lambda r,o,b:o['D4_shape']['working_set_bytes']==32768 and o['m5_latency_cyc']==48.3)
    add('c:mma_shape_ext/35988d47','m_slope_points,m_slope_cyc','增发一条 MMA 的周期 45.53/46.51/45.50；独立拟合 45.51',lambda r,o,b:o['m_slope_points']==[45.53,46.51,45.5] and o['m_slope_cyc']==45.51)
    for k,val,word in [('105a39bd',138.71,'local'),('a7903131',30.24,'peer')]:
        add('c:nvlink_p2p/'+k,'D1_pair,D4_shape,D8_resid,D9_conc,m2_bw_gbps,provenance','64 KiB、在途一、'+word+' '+str(val)+' GB/s',lambda r,o,b:o['m2_bw_gbps']==val and word in o['D1_pair'].lower() and o['D4_shape']['tilebytes']==65536 and o['D9_conc']['in_flight']==1)
    for k,v in [('25652efd',303104),('11f87788',0)]:
        add('c:cp_async/'+k,'m8_sass/static,m8_sass/measured_bypass_inst','静态有 BYPASS；本格 measured_bypass_inst='+str(v),lambda r,o,b:'LDGSTS.E.BYPASS.128' in o['m8_sass']['static'] and o['m8_sass']['measured_ldgsts_inst']==303104 and o['m8_sass']['measured_bypass_inst']==v)
    for k,marks,decision in [('f:tcgen05_shift/M034',('16384',),'融合路径输出与对照相同'),('f:tcgen05_shift/M035',('twice',),'再加显式 shift，与移两次相符'),('f:tcgen05_mma/M105',('reject','ashift'),'该来源的 base 和 .ws 两种拼写遭拒')]:
        add(k,'claim,原来源版本','ATH 使用条件限原探针；'+decision,lambda r,o,b:all(m in b.lower().replace(',','') for m in marks))
    add('p:data/gap_spec_v2.md','get 的 claim_file 内 E7 三模式','leader 申请释放、双方申请释放、只申请未释放分别 5/5、5/5、0/5；新进程恢复',lambda r,o,b:all(any(tag in x and v in x for x in b.splitlines()) for tag,v in [('MODE 0','5/5'),('MODE 1','5/5'),('MODE 2','0/5'),('fresh','5/5')]))
    add('i:red.global.add.f32/merged','citation,source_text.page,source_text.lines','给 instruction_measured.csv:39；memory_bandwidth.csv:42/43 不可借此配号',lambda r,o,b:r['citation'].endswith('instruction_measured.csv:39') and r['source_text']['lines']=='39-39')
    for k in ('f:atomics/M024','f:atomics/M026'):
        add(k,'citation,claim','并列独立争用/范围 finding，仍不补历史第 42/43 行',lambda r,o,b:'atomics.md:' in r['citation'] and bool(b))
    add('i:tcgen05.mma/merged','source_text.excerpt,lines,chars','跨度 10–18；第 18 行注释尾部未返回',lambda r,o,b:r['source_text'].get('excerpt') and r['source_text']['lines']=='10-18' and len(r['source_text']['text'])<r['source_text']['chars'])
    emit('r12_b_atoms.tsv','official_key citation selected_fields decision',out)
    print('formal readings',len(out))
if __name__=='__main__':main()
