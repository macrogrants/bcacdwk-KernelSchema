from r16_b2_core import *
from r16_b2_client_transport import href
from r16_b2_collective import outpage
from r16_b2_old2_review import cj
from r09_b_common import rows as physical_rows
import itertools
pg='programming/cuda-cpp/attention-library-interfaces-and-author-results.md'
def short(x):return ' '.join(x.split())
def markdownstrip(x):return re.sub(r'<[^>]+>','',x).replace('**','').replace('`','').strip()
specific={
13:'构建开关改变实际生成的翻译单元；默认未构建的 extension 不能靠运行时环境变量重新生成。',
16:'SM80 dense fallback 还要求 q/k/v 的 head_dim 对称、forward 按 32 整除。',
23:'数值 scope_id 区间 0–255 与最多 255 个独立字符串名称是原作者的两个不同约束。',
35:'交换 A/B 后真正的 M 仍必须按 64 整除，N 受 atom_layout_n×8 约束。前向 tile_m=num_wg×64，SdP 例自然 M=80 不能直接作为指令 M；3 WG、hdimv=128 的另例用 tile_n=96，约 212K shared。',
44:'训练 README 的 norm 例写 hidden dim 可被 8 整除且≤6144；独立 layer_norm 扩展当前页写≤8192，两条版本/入口不能混写。2.7B 是文中模型规模，8 卡 A100 的训练吞吐不能当每 GPU inference 吞吐。',
52:'量化/benchmark 中 --k 须可被 32 整除是对应 routine 的列数合同。使用 FP8 Q 时还须显式给出受支持的 --out_dtype。样例 fa3 警告跳过 compute capability 10.0 的特定 routine。',
62:'mxfp8_grouped_quantize 还需文中所指的 cuTile backend、SM100+ 与可选依赖；原 API 导出表不能替其实际配置作证。',
63:'增量调优先读既有文件，以新实测覆盖同键后再保存；启用 tuning 时命中可跳过重复 profiling，具体命中/缓存版本按文中规则。',
65:'固定 EP=1 扫描的 winner 在 512–1024 token 间翻转；t=1 两候选约差 4 μs，在噪声内。EP=16 的错误基准用全局 0…255 ID 配 16 个本地专家、offset=0，跳过许多 token；改成本地 routing 的 MVP 仍不代表跨 rank 的真实 wide-EP。legacy 与 unified、候选重计时与 selector 自选时长分开，不能把跳过计算计为带宽。',
69:'恢复图中 captured 但尚未 flush 的记录不会凭空保存所有原张量；session.jsonl 与每个 metadata.jsonl 各有自己的状态。',
70:'const 轴如 hidden_size 或 head_dim 决定 definition 名；没有解或检查不匹配时原 wrapper 的 fallback 行为按本版本处理。一个目录不能用两个可应用解偷偷覆盖同一 definition。',
72:'ragged mask 按 query 主轴、KV 次轴 flatten。每个请求的 mask 区间长度是该请求 Q_len×KV_len，不能照抄 kv_indptr 作为 mask_indptr。',
79:'对 f64 容器进行数值 cast 与按位取出两个 f32 分量不同。文中 proposed 与已进入 tuned path 的 smem 表示按章节区别。',
85:'用户 epilogue_args 的 NamedTuple 与 lowered ParamsBase 不是同一构造入口，new_from_mlir_values 应按每个动态字段消耗的 MLIR 项数切片。',
86:'以 total_m=256、L=3 为例，新上界 ceil(256/128)+2=4，而 floor(256/128)+3=5；若 total_m=257 二式都为 5。'}
def extras(i):
    return specific.get(i,'')
def label_evidence(r,ss):
    s=short(r['text']);a=int(r['first']);b=int(r['last']);lab=r['input_role'];key=r['key']
    if s.startswith('|'):
        h=a-1
        while h>0 and ss[h-1].lstrip().startswith('|'):h-=1
        header=ss[h].strip() if h<len(ss) else '';hs=[markdownstrip(k) for k in header.strip('|').split('|')];vs=[markdownstrip(k) for k in s.strip('|').split('|')]
        if len(vs)==len(hs) and hs!=vs:
            return '原表行','；'.join((w or '项目')+'='+v for w,v in zip(hs,vs) if v)
        return '原表行',' / '.join(vs)
    # Keep the exact active interface, flag/threshold or formula; do not dump source paragraphs in the reader page.
    codes=re.findall(r'`{1,2}([^`\n]{1,140})`{1,2}',s);lits=re.findall(r'\b(?:[0-9]+(?:[.,][0-9]+)?(?:\s*(?:%|[x×]|TB/s|GB/s|TFlops|TFLOPS|GiB|MB|KB|μs|µs|ms|bytes|warps|tokens|GPU[s]?))|(?:SM|sm_?)[0-9]+[af]?)\b',s,re.I)
    ns=re.findall(r'\b(?:CUDA|PyTorch|Python|CUTLASS|NCCL|cuDNN)\s*[><=~]*\s*[0-9]+(?:\.[0-9]+)*',s,re.I);refs=[t for t in re.split(r'\s+\+\s+|\s*及\s*',lab) if t and t not in ('原成员','原选题')]
    data=list(dict.fromkeys(refs+ns+codes+lits))
    if s.startswith(('export ','pip ','pip3 ','nvcc ','python ','torch.cuda.','torch.compile(','@cute.','def ','from ','return ')) and len(s)<250:data.insert(0,s)
    if not data:return '', ''
    return ('版本/原例参数' if refs or ns else '源中实参或量值'), '、'.join(data[:16])
def run():
    inv=list(records('r16_b2_docs_fixed_inventory.tsv.gz'));files=defaultdict(list);sets=defaultdict(list)
    for z in inv:files[z['repo'],z['path']].append(z);sets[z['axis'],z['key']].append(z)
    pairs=sorted(files);catalog={};topics=[]
    for r in records('r16_b2_docs_conditions.tsv'):
        keys=list(map(int,r['files'].split(',')));topics.append((keys,r))
        for i in keys:assert i not in catalog;catalog[i]=r
    assert set(catalog)==set(range(1,len(files)+1)),set(range(1,len(files)+1))-set(catalog)
    dkeys={pair:i+1 for i,pair in enumerate(pairs)};read=defaultdict(list);proof=[];h=[];q=[];info=defaultdict(list);coords=defaultdict(set)
    for (ax,ky),xs in sets.items():
        x=xs[0];pair=x['repo'],x['path'];i=dkeys[pair];spec=catalog[i];tt=spec['title'];rv,p,bl=x['revision'],x['path'],x['blob'];ss=lines(pair[0],bl);a,b=map(int,spec['context_first_last'].split('-'));a=min(a,len(ss));b=min(b,len(ss));assert 1<=a<=b
        refs=[];facts=[];role=False
        if ax=='q' and x['table']=='r11_a_project_docs.tsv':
            # Record one inspected substantive source window in addition to every original annotated locator, including title-only entries.
            section={'repo':pair[0],'revision':rv,'path':p,'blob':bl,'first':str(a),'last':str(b),'input_role':'正文补读','span_sha256':hash_text('\n'.join(ss[a-1:b]))};coords[i].add((a,b))
        else:section=None
        for z in xs+([section] if section else []):
            a1=int(z['first']);b1=int(z['last']);s='\n'.join(ss[a1-1:b1]);sha=hash_text(s);assert z['span_sha256']==sha
            refs.append((a1,b1,sha));proof.append((ax,ky,x['table'],x['physical'],pair[0],rv,p,bl,a1,b1,z['input_role'],sha))
            if z is not section:
                typ,ar=label_evidence(z,ss)
                if typ and ar:facts.append((typ,ar))
        if i in (3,43) or ax=='h' and (i in (30,42,43,45,50,67) or re.search('Acknowledgements|Related|References',x['section'])):role=True
        if ax=='q' and x['table']=='r11_a_last_facts.tsv.gz':role=False
        merged=tuple(dict.fromkeys(facts));tag='doc-decision-'+hash_text(repr((pair,tt,merged,tuple((v[0],v[1]) for v in refs))))[:13]
        dest=pg+'#'+tag;reason='原成员/选择器和固定原章逐行回查；额外版本/API 坐标与实际正文窗口单独给范围 SHA。'+('文件仅承担入口、采集或作用域身份。' if role else '读者条件：'+tt)
        bound=tuple(dict.fromkeys((a,b,sha) for a,b,sha in refs));primary=href(pair[0],rv,p,bound[0][0],bound[0][1])
        info[i].append((tag,role,merged,bound,primary))
        if ax=='h':
            z=xs[0];h.append((ky,ROLE if role else READ,dest,reason,pair[0],rv,p,bl,z['first'],z['last'],z['span_sha256']))
        else:
            q.append((x['table'],x['physical'],'catalog' if role else 'read',dest,reason,pair[0],rv,p,bl,','.join(str(a) if a==b else f'{a}-{b}' for a,b,sha in bound),' | '.join(sha for a,b,sha in bound)))
    blocks=['[编程首页](launch-and-data-movement.md) · [GPU Wiki](../../README.md#by-problem)']
    for ids,spec in topics:
        blocks+=['### '+spec['title'],spec['answer']];opts=[]
        for i in ids:
            rp,p=pairs[i-1];z=files[rp,p][0];ss=lines(rp,z['blob']);a,b=map(int,spec['context_first_last'].split('-'));a=min(a,len(ss));b=min(b,len(ss));opts.append('['+Path(p).name+' L'+str(a)+'–'+str(b)+']('+href(rp,z['revision'],p,a,b)+')')
            if extras(i):blocks.append(extras(i))
        blocks.append(' · '.join(opts))
        combined=defaultdict(lambda: [[],[],set()]);aliases=set()
        for i in ids:
            rp,p=pairs[i-1];z=files[rp,p][0]
            for tag,role,params,spans1,src in info[i]:
                key=(str(i) if not params else '',tuple(params),role)
                if tag not in aliases:combined[key][0].append(tag);aliases.add(tag)
                combined[key][1].append((rp,z['revision'],p,spans1));combined[key][2].add(src)
        rows0=['| 接口、版本、参数或作者值 | 适用证据 |','|---|---|']
        for (_,params,role),(tags,places,uris) in combined.items():
            label='；'.join(cj(x) for _,x in params) or ('来源定位、工况或导航' if role else '本段的限定条件')
            links=[];seen=set()
            for rp,rv,p,sp in places:
                for a,b,sha in sp:
                    u=href(rp,rv,p,a,b)
                    if u in seen:continue
                    seen.add(u);links.append('[L'+str(a)+(('–'+str(b)) if a!=b else '')+']('+u+')')
            rows0.append('| '+''.join('<a id="'+t+'"></a>' for t in tags)+label+' | '+' · '.join(links)+' |')
        blocks+=['<details>\n<summary>逐项参数和固定来源</summary>\n','\n'.join(rows0),'</details>']
    outpage(pg,'注意力与量化库的接口、作者基准和版本边界','同一字段在算法说明、作者测试与运行时 API 中承担不同作用。各节标出受影响的设备、分支和观测口径，表列原输入及固定源码。','\n\n'.join(blocks));patch('programming/cuda-cpp/launch-and-data-movement.md',[('project-doc-specific-results','### 作者手册给出的版本、形状与采集窗口怎样核对\n\n[FlashAttention、FlashInfer、cuLA、ffpa 与 QuACK 的分项条件](attention-library-interfaces-and-author-results.md)')])
    dump('r16_b2_docs_A_native.tsv.gz','member status primary reason repo revision path blob first last source_sha256',sorted(h));dump('r16_b2_docs_A_R11.tsv.gz','table physical status primary reason repo revision path blob original_and_reviewed_ranges sha256_per_range',sorted(q));dump('r16_b2_docs_coordinate_proofs.tsv.gz','axis key table physical repo revision path blob first last role span_sha256',proof)
    assert len(h)==313 and len(q)==95;print(len(h),len(q),len(proof),len(catalog),len(topics))
if __name__=='__main__':run()
