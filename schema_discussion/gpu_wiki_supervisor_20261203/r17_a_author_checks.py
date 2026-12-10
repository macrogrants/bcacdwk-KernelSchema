"""Exercise root routes, technical fields and verified original objects as the editor."""
from collections import defaultdict,deque,Counter
from html.parser import HTMLParser
import json,re,subprocess
from urllib.parse import urlsplit
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from bs4 import BeautifulSoup
import mistune
from r17_a_edit import W,D,B300,MB,CYSHA,CYROOT,Path,LINK,AID,baseline,digest,rows,write,dest,sourcejoin
class Visible(HTMLParser):
    def __init__(self):super().__init__();self.words=[];self.href=[];self.ids=[]
    def handle_starttag(self,n,atts):
        a=dict(atts)
        if 'id' in a:self.ids.append(a['id'])
        if n=='a' and 'href' in a:self.href.append(a['href'])
    def handle_data(self,s):self.words.append(s)
def parse(data):
    name,s=data;p=Visible()
    p.feed(mistune.create_markdown(escape=False,plugins=['table'])(s))
    return name,p.href,p.ids,len(re.sub(r'\s','',''.join(p.words)))
def graph(links):
    g=defaultdict(dict);route={'README.md':[]};q=deque(['README.md'])
    for p,ls in links.items():
        for u in ls:
            t=dest(p,u)
            if t and t.partition('#')[0] in links:g[p].setdefault(t.partition('#')[0],t)
    while q:
        p=q.popleft()
        for k,ref in g[p].items():
            if k not in route:route[k]=[*route[p],ref];q.append(k)
    return route
def run():
    old=baseline();new={r['page']:(W/r['page']).read_text() for r in rows('r17_a_section_pages.tsv')}
    actual={'README.md':(W/'README.md').read_text(),**new}
    path=Path.home()/'athanor';q=path/'b300kb/tools/query.sh';sha='4b36474c3b9525e96d13427d5a241792c306bb60'
    assert subprocess.check_output(['git','-C',str(path),'rev-parse','HEAD'],text=True).strip()==sha
    original='ebce3d754c46287d8008352c0a012b12f4f0651c'
    queries={
     'c:async_occupancy/009e5be7':{'m1_probe_baseline_cyc':57,'m2_probe_peak_cyc':278.99,'m6_issue_window_cyc':195,'m7_completion_window_cyc':459,'A4_scale.burst_n':4,'A4_scale.grid_ctas':148},
     'c:compute_units_ext/013be9c2':{'U5_conc.nthreads':64,'U4_ilp_accumulators':64,'m1_throughput_op_per_cyc_sm':50.524,'m8_sass.loop_instr_total':68,'m8_sass.target_opcode_in_backedge':64},
     'c:compute_units_ext/1920e6bc':{'U5_conc.nthreads':32,'U4_ilp_accumulators':8,'m1c_useful_lane_op_per_cyc_sm':1.008},
     'q:l2/gpu.copy_engine.h2d_bandwidth_gbps':55.8,'q:l2/gpu.copy_engine.d2h_bandwidth_gbps':57.4,
     'q:l2/gpu.copy_engine.tau_memcpy_h2d_pinned_us':10.33,
     'q:l2/gpu.gpc.tpc.intra_tpc_network.cta_pair_2sm%2Emeasured_speedup_b300':1.18,
     'q:l2/gpu.gpc.tpc.intra_tpc_network.cta_pair_2sm%2Etraffic_l2read_ratio_2sm_over_1sm':0.78,
     'q:l2/gpu.gpc.tpc.intra_tpc_network.cta_pair_2sm%2Etraffic_reduction_factor_square':1.33}
    def get(record):
        name,criteria=record;b=subprocess.check_output(['bash',str(q),'get',name]);j=json.loads(b);assert j['found'] and j['id']==name
        if isinstance(criteria,dict):
            claim=json.loads(j['claim'])
            for k,v in criteria.items():
                z=claim
                for key in k.split('.'):z=z[key]
                assert z==v,(name,k,z,v)
        else:assert j['value']==criteria,(name,j['value'],criteria)
        return (name,sha,j['citation'],digest(b),len(criteria) if isinstance(criteria,dict) else 1)
    with ThreadPoolExecutor(max_workers=2) as pool:receipt=list(pool.map(get,queries.items()))
    write('r17_a_ath_rechecks.tsv','authorized_get_uid version citation bounded_reply_sha256 selected_field_checks',receipt)
    with ProcessPoolExecutor(max_workers=3) as pool:
        nparsed=list(pool.map(parse,actual.items()));oparsed=list(pool.map(parse,old.items()))
    urls={p:l for p,l,_,_ in nparsed};going=graph(urls)
    atexts={p:s for p,_,_,s in nparsed};otexts={p:s for p,_,_,s in oparsed};assert set(new)<=set(going)
    original_urls={u for p,links,_,_ in oparsed for u in links if urlsplit(u).scheme}
    new_urls={u for p,links,_,_ in nparsed if p!='README.md' for u in links if urlsplit(u).scheme}
    delta=[];paper={}
    for v in ('2507.10789v2','2512.02189v3'):
        src=Path.home()/f'gpu_wiki_collect_20261203/h1/arxiv/{v}/{v}.html'
        paper[v]=BeautifulSoup(src.read_bytes(),'html.parser'),digest(src.read_bytes())
    for u in sorted(new_urls-original_urls):
        parsed=urlsplit(u)
        if parsed.netloc=='arxiv.org':
            ver=parsed.path.split('/')[-1];bs,obj=paper[ver]
            node=bs.find(id=parsed.fragment);assert node and node.name in ('td','th')
            delta.append((u,obj,'论文原 HTML 的物理格',node.get_text(' ',strip=True)))
        else:
            match=re.fullmatch(r'/CycleScope-project/CycleScope/blob/'+CYSHA+r'/configs/mechanism_tree/blackwell/(.+)',parsed.path)
            assert match,u;bp=CYROOT/match[1];bs=bp.read_bytes();n=int(parsed.fragment[1:]);l=bs.decode().splitlines()[n-1]
            assert '"fields": {' in l,(u,l)
            delta.append((u,digest(bs),'固定 JSON 的守卫或操作字段对象',str(n)))
    removed=[]
    for u in sorted(original_urls-new_urls):
        children=sorted(v for v in new_urls-original_urls if v.startswith(u+'.'))
        assert children and urlsplit(u).netloc=='arxiv.org',u
        removed.append((u,len(children),' | '.join(children)))
    write('r17_a_old_external_replacements.tsv','original_url n_more_precise_cell_urls verified_cell_urls',removed)
    write('r17_a_external_balance.tsv','prior_unique same_url replaced_table_urls current_unique new_precise_urls',[(len(original_urls),len(original_urls&new_urls),len(removed),len(new_urls),len(delta))])
    write('r17_a_new_external_locators.tsv','url source_sha256 kind exact_locator',delta)
    write('r17_a_reader_size.tsv','page old_visible_nonspace new_visible_nonspace old_bytes new_bytes',((p,otexts.get(p,0),atexts[p],len(old.get(p,'').encode()),len(new[p].encode())) for p in sorted(new)))
    refs=[
      ('四连发 tcgen05.cp 的探针峰值、发射/完成窗如何区分？',MB+'probe-async-occupancy.md#v-35f02e23d1f9',['57.0','278.99','195.0'], '原稿将每个指标和单位塞入同一单元格，完成窗另在旁证表。','开头给出受阻、发射、完成三种解释，直接链接两条物理行。','c:async_occupancy/009e5be7'),
      ('64 线程独立 FFMA 的吞吐和回边包含哪些量？',MB+'probe-compute-units-ext-ffma.md#v-cdf789ae8df5',['50.524','64'],'每个工况都列出全部字段名，并交错共存、依赖与分歧实验。','按实验阶段查表，op/cyc/SM、elem/cyc/SM 与每 warp 的分母列在表头。','c:compute_units_ext/013be9c2'),
      ('四路分歧的有效 lane 吞吐如何辨认？',MB+'probe-compute-units-ext-ffma.md#v-349d54d886e4',['1.008','branch-divergent 4-way'],'查相同 FFMA 字符串会连带命中依赖和共存工况。','在同页分歧段依据有效 lane 的列和原键查。','c:compute_units_ext/1920e6bc'),
      ('H2D 与 D2H 的方向、读数与小包开销在哪区分？',MB+'instance-memory-and-links.md#instance-copy-engine-h2d-bandwidth-gbps',['55.8','64GB'],'拷贝引擎行位于长卡档的实例字段中。','卡页直接接路径模型。页首三条具体链接区分两方向及小包。','q:l2/gpu.copy_engine.h2d_bandwidth_gbps'),
      ('双 SM 的加速、读流量比和模型折算使用同一单位吗？',MB+'tensor-and-sm-models.md#v-ce134c205d7f',['1.18','measured'],'同一受限 q 键在两张表各打印一遍。','三项在同一专题中各有原键和证据类型；模型折算与另两项分列。','q:l2/gpu.gpc.tpc.intra_tpc_network.cta_pair_2sm%2Emeasured_speedup_b300'),
      ('LDTM、STTM 的 x2 守卫返回哪些模型周期？',MB+'model-instruction-service.md#v-60ac3002ae9f',['x2','L6163','L13647'],'每行逐字段重复来源登记，整份 JSON 从页首打开。','原 guard 的两份字段对象分别可点；三种周期按独立列阅读。','CycleScope '+CYSHA+' leaves/instruction.service.json L6163/L13647'),
      ('H100 PCIe 的 FP32 与 FP64 每 SM 数量怎样核实？','hardware/nvidia/H100-PCIe_hardware_datasheet.md#v-a1c0db81178d',['128','S3.T1'],'首次出现的论文表行缺数字，同一物理格还出现在另一表。','一条带卡、数值和原 HTML 单元格的主行；首段给出 FP64 对照。','arXiv 2507.10789v2 S3.T1.2.4.2 / S3.T1.2.6.2'),
      ('H100 SXM 的 TF32 dense 与 2:4 分母如何核？','hardware/nvidia/H100-SXM_hardware_datasheet.md#v-8174845f98e5',['494.7','989.4','FP32 (Tensor Core / TF32)'],'历史表拆错名称中的斜杠，JSON 各有 dense 与 sparse 行。','原设备、执行单元、两列峰值并读；同卡 JSON 的精度、engine 和源行随行可查。',original+':gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md:L22'),
      ('B200 4–16 GB STREAM Triad 的指标和 H200 对照是什么？','microbench/nvidia/B200/instructions.md#aaron-jarmus-c4b60eb3aa4f',['4.14','TB/s','H200'],'汇总字段为空，读者还需自行对照另一表的 4 和 16 GB 两个点。','保留汇总行的作者带宽、工作集、H200 缺项与精确原格。','arXiv 2512.02189v3 S7.T10.2.7.3'),
    ]
    rs=[]
    for ask,target,vals,prior,now,proof in refs:
        p,_,a=target.partition('#');ls=new[p].splitlines()
        n,line=next((i,l) for i,l in enumerate(ls,1) if f'id="{a}"' in l)
        assert all(v in line for v in vals),(target,line,vals)
        if 'probe-async-occupancy' in p:trail=['README.md#by-instruction', MB+'memory.md',target]
        elif 'probe-compute-units-ext-ffma' in p:trail=['README.md#by-instruction',MB+'instructions.md',MB+'probe-compute-units-ext-ffma.md#v-cdf789ae8df5',target]
        elif 'model-instruction-service' in p:trail=['README.md#by-instruction',MB+'instructions.md',target]
        elif 'instance-memory-and-links' in p:trail=['README.md#by-card',B300+'#memory',p+'#details-memory',target]
        elif 'tensor-and-sm-models' in p:trail=['README.md#by-card',B300+'#tensor-core',p+'#details-tensor-core',target]
        elif p.startswith('hardware/'):trail=['README.md#by-card',p,target]
        else:trail=['README.md#by-instruction',p,target]
        route=['README.md']
        for step in trail:
            if step==route[-1]:continue
            prev=route[-1].partition('#')[0];dp,_,da=step.partition('#')
            clickable={dest(prev,u) for u in urls[prev]}
            if step not in clickable:
                assert prev==dp and da and f'id="{da}"' in actual[dp],(prev,step)
            route.append(step)
        rs.append((ask,' → '.join(dict.fromkeys(route)),target,n,prior,now,proof,digest(line.encode())))
    history='gpu-wiki/docs/nvidia/hopper/hardware-specs/hardware_specs_hopper.md'
    raw=subprocess.check_output(['git','-C',str(Path.home()/'atrex-kernel-agent'),'show',original+':'+history])
    assert b'494.7' in raw.splitlines()[21] and b'989.4' in raw.splitlines()[21]
    write('r17_a_author_queries.tsv','question from_root primary line before_edit reader_change original_check line_sha256',rs)
    print('A reach',len(new),'new external verified',len(delta),'checked queries',len(rs),'bounded ATH gets',len(receipt))
if __name__=='__main__':run()
