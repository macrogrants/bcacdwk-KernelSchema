from r16_b2_casegraph import *
from r16_b2_guard import htmlcode
from r16_b2_collective import outpage,small
from r16_b2_progress import settled
notes={'local_tile':('分块','以 tiler、坐标和可选 Step 沿实际张量轴选局部 tile；下划线保留剩余的逻辑 mode。'),
'tile_to_shape':('铺设布局','按目标 shape 重复基础 atom，可选 Step/顺序控制如何先铺哪个轴。检查各轴整除，尤其是 K/PIPE。'),
'logical_divide':('分层划分','按 tiler 对相应模式作逻辑切分，生成组内坐标和余下坐标。'),
'zipped_divide':('分层划分','切分后把 tile 内部与剩余 modes 成组；后续选择 mode 时保留这个嵌套层次。'),
'local_partition':('分块','依据指定 tiler 与参与者索引取得子张量。参与者编号须与构造用布局所用编号域一致。'),
'tma_partition':('TMA 分区','用实际 TMA atom、CTA 坐标/布局和 shared/global 视图取得匹配的划分；分区自身不产生事务完成。'),
'make_tma_atom':('TMA 分区','根据 copy 方向、gmem tensor、smem 布局与 tiler 构造 TMA atom；调用时再给出实际 stage 的 barrier/完成协议。'),
'make_tiled_mma':('矩阵线程分区','把 MMA atom 与线程/值和可选 tile 排布组成 TiledMMA；所选 atom 决定 warp、warpgroup 或 CTA 操作。'),
'make_tiled_copy':('拷贝线程分区','组合 copy atom 与线程/值布局，后续 get_slice/partition_S/D 才得到每名参与者的源/目的视图。'),
'make_tiled_copy_impl':('拷贝线程分区','底层构造复用指定的 atom、线程/值映射和 tiler；形状相同不证明映射相同。'),
'warpgroup_arrive':('GMMA 完成','对应 wgmma.fence.sync.aligned，为后续 warpgroup MMA 建立寄存器操作数顺序；不等于 mbarrier 的事务完成。'),
'warpgroup_wait':('GMMA 完成','等待已提交的 warpgroup MMA 组，N 是允许仍在途的组数，0 表示等到没有未完组；固定头将 N 限为 0…7。'),
'cp_async_wait':('异步拷贝完成','SM80 helper 的 N=0 发 cp.async.wait_all，N>0 发 cp.async.wait_group N。其他线程消费 shared 还要满足 kernel 自己的到达/同步协议。'),
'tma_store_wait':('异步拷贝完成','SM90 TMA store helper 发 cp.async.bulk.wait_group.read Count；按 read 的源读取进度判断 shared 源何时可复用。')}
for k in ('A','B','C','D','E','S'):
    notes['make_tiled_copy_'+k]=('拷贝线程分区','保留 '+k+' 的既有线程/值分区来构造复制；须与传入 TiledMMA 或 TiledCopy 的来源匹配。')
    notes['partition_'+k]=('按操作数分区','用当前线程/切片对象对 '+k+' 操作数取分区。调用对象决定线程映射；结果是视图，数据传输与同步由消费者决定。')
notes['make_tiled_copy_C_atom']=('拷贝线程分区','从累加器 C 的 atom 构造 copy 分区，保持每线程累加元素布局。')
pg='programming/cute-cpp/tile-and-copy-recipes.md';syncpage='programming/cute-cpp/async-ownership-and-waits.md'
event=re.compile(r'\b(?:[A-Za-z_][\w:]*[.>])?(?:producer_(?:acquire|commit|tail|get_barrier)|consumer_(?:wait|release|try_wait|tail)|warpgroup_(?:arrive|commit_batch|wait)|cp_async_(?:fence|wait)|tma_store_(?:arrive|wait)|arrive_and_expect_tx|arrive|wait|fence|copy|gemm|__syncthreads|__syncwarp)\s*(?:<[^;()]{0,120}>)?\s*\(')
@lru_cache(300)
def file0(repo,bl):
    ls=lines(repo,bl);raw='\n'.join(ls).encode();mask=clean(raw,True);cl=clean(raw);br=pair(mask);starts=[0,*[m.end() for m in re.finditer(b'\n',raw)]];dct=defaultdict(list)
    ops=re.compile(rb'\b(' + b'|'.join(re.escape(s.encode()) for s in notes)+rb')\s*(?=(?:<|\())')
    for g in ops.finditer(mask):
        j=g.end()
        if mask[j:j+1]==b'<':
            depth=1;j+=1
            while j<len(mask) and depth and j-g.end()<700:
                depth+=(mask[j:j+1]==b'<')-(mask[j:j+1]==b'>');j+=1
            if depth:continue
            q=j
            while j<len(mask) and chr(mask[j]).isspace():j+=1
        else:q=j
        if mask[j:j+1]!=b'(' or j not in br:continue
        a=bisect.bisect_right(starts,g.start());b=bisect.bisect_right(starts,br[j]);template=flat(data(cl[g.end():q]));values=flat(data(cl[j+1:br[j]]));before=data(cl[max(starts[a-1],g.start()-200):g.start()]);outvar=re.search(r'(?:\bauto(?:\s+const)?\s+)?([\w]+|\[[^\]]+\])\s*=\s*(?:[\w:]+)?$',before)
        receiver=re.search(r'([\w.]+)(?:\.|->)\s*$',before);dct[a,data(g[1])].append((a,b,template,values,outvar[1] if outvar else '',receiver[1] if receiver else ''))
    return ls,dct
def choose_scope(s):return ' / '.join(p.split('(')[0] for p in s.split(' / ') if p not in ('cutlass','cute','detail')) or s
def run():
    c=sql();done=settled();groups=defaultdict(list);roles=[];miss=Counter()
    for r in c.execute("select c.*,s.before,s.control,s.lexical_guard,u.a ua,u.b ub from corpus c join sites s on s.i=c.i left join units u on u.uid=s.uid where c.kind='CuTe partition/copy' order by c.blob,c.i"):
        if r['i'] in done:continue
        op=r['phrase'].split('；')[0];ls,index=file0(r['repo'],r['blob'])
        if not str(r['lo']).isdigit() or op not in notes:miss['external/other']+=1;continue
        n=int(r['lo']);hits=index[n,op]
        if len(hits)!=1:
            if ls[n-1].lstrip().startswith(('//','*','/*')):
                roles.append((r['i'],ROLE,'',r['repo'],r['revision'],r['path'],r['blob'],n,n,op,'','','','','','仅在说明文本中出现操作名，没有实际分区或提交。'));continue
            miss['ambiguous or expression missing']+=1;continue
        a,b,temp,args,dst,recv=hits[0];ua=r['ua'] or a;ub=r['ub'] or b;owner=choose_scope(r['before']) or r['scope'] or Path(r['path']).stem
        # Definition, not a call, is a source locator for the underlying operation.
        ctx=flat(' '.join(ls[max(a-2,0):min(b+1,len(ls))]))
        formal=bool(re.match(r'\s*\{',(' '.join(ls[b:b+1])).strip()) and re.search(r'\b(?:void|auto|Tensor|Layout)\s+(?:[\w:]+::)?'+re.escape(op)+r'\s*\(',ctx))
        if formal:roles.append((r['i'],ROLE,'',r['repo'],r['revision'],r['path'],r['blob'],a,b,op,temp,args,owner,'','','该行定义原语；真正调用的实参、线程持有的视图和完成协议另查其实际 caller。'));continue
        if len(args)>1500:miss['overlong expression']+=1;continue
        sync=op in ('warpgroup_arrive','warpgroup_wait','cp_async_wait','tma_store_wait')
        prior=after='';control=r['control']
        if sync:
            previous=[(j,flat(ls[j-1])) for j in range(max(ua,a-35),a) if event.search(ls[j-1]) and not ls[j-1].lstrip().startswith('//')]
            later=[(j,flat(ls[j-1])) for j in range(b+1,min(ub,b+35,len(ls))+1) if event.search(ls[j-1]) and not ls[j-1].lstrip().startswith('//')]
            prior=previous[-1][1] if previous else '';after=later[0][1] if later else ''
        # Resolve direct input/output names to their definitions/uses when present. These coordinates are retained with the concrete recipe.
        names=re.findall(r'\b[A-Za-z_]\w*\b',args);defs=[]
        for nm in dict.fromkeys(names):
            if nm in ('cute','cutlass','std','get','Int','make_coord','make_shape','Step','X','_','shape','layout','size') or nm.startswith('_'):continue
            rx=re.compile(r'\b'+re.escape(nm)+r'\s*=|\b(?:[A-Za-z_:]\w*\s+|[>&]\s*)'+re.escape(nm)+r'\s*(?:[,);{])')
            for ln in range(a-1,max(ua-1,a-140),-1):
                if rx.search(ls[ln-1]) and not ls[ln-1].lstrip().startswith('//'):
                    defs.append((nm,ln,flat(ls[ln-1])));break
        actual=(op,temp,args,recv)
        if sync:k=(notes[op][0],op,temp,args,owner,control,prior,after)
        else:k=(notes[op][0],op,temp,args,recv,'','','')
        groups[k].append((dict(r),actual,dst,owner,repr(defs),prior,after,a,b))
    d=defaultdict(lambda:defaultdict(list));out=roles[:]
    for key,records0 in sorted(groups.items()):
        grp,op,temp,args,rc,cond,prev,nxt=key;sync=op in ('warpgroup_arrive','warpgroup_wait','cp_async_wait','tma_store_wait');page=syncpage if sync else pg;tag='op-'+hash_text(repr(key))[:13];rr=sorted(records0,key=lambda s:s[0]['repo']!='reference-projects/cutlass')[0]
        r,_,dst,owner,deff,pr,af,a,b=rr;ref=url(r['repo'],r['revision'],r['path'],a,b);typ,meaning=notes[op]
        if sync:
            ctx=htmlcode(owner)+(('；控制 '+htmlcode(cond)) if cond else '')
            d[page][grp].append('| <a id="'+tag+'"></a>'+htmlcode(op+temp+'('+args+')')+' | '+ctx+' | '+ (htmlcode(prev) if prev else '未在此前紧邻位置见组操作')+' | '+(htmlcode(nxt) if nxt else '未在后续紧邻位置见组操作')+' | [调用]('+ref+') |')
        else:
            d[page][grp].append('| <a id="'+tag+'"></a>'+htmlcode(op+temp)+' | '+(htmlcode(rc) if rc else '自由函数')+' | '+htmlcode(args)+' | '+(htmlcode(dst) if dst else '由此处的外层表达式消费')+' | [实际调用]('+ref+') |')
        out.extend((s['i'],READ,page+'#'+tag,s['repo'],s['revision'],s['path'],s['blob'],aa,bb,op,template,arg,wh,defc,repr((s['control'],s['lexical_guard'],bef,aft)),meaning) for s,(op0,template,arg,receiver),dst,wh,defc,bef,aft,aa,bb in records0)
    for page,topics in d.items():
        sb=page==syncpage;blks=['[回到分区与流水](layout-and-pipelines.md) · [GPU Wiki](../../README.md#by-problem)']
        for topic,rs in sorted(topics.items()):
            distinct={key[1] for key in groups if key[0]==topic}
            blks+=['## '+topic,'\n\n'.join(htmlcode(o)+'　'+notes[o][1] for o in sorted(distinct)),'<details>\n<summary>按实际参数和调用上下文查看</summary>\n',('| 等待/到达 | 调用者与控制 | 在原源码之前的邻近操作 | 原源码之后的邻近操作 | 出处 |' if sb else '| 操作 | 调用对象 | 完整实参 | 一个源结果变量 | 出处 |')+'\n|---|---|---|---|---|\n'+'\n'.join(sorted(rs)),'</details>']
        title='从原调用核 warpgroup、cp.async 与 TMA 资源何时可以复用' if sb else '从原调用还原 CuTe 的视图、分区与 copy atom'
        lead='先识别实际等待对象、模板参数和进入该语句的条件。相邻操作按固定源码顺序列出，分支或循环可能使其在运行中不相邻，须回对应 control 和 stage。到达、发起、组提交与已完成不同。' if sb else '这里给出命名原语的真正实参，而不是根据局部变量名猜测空间。一个 view 变换可以有多个消费者。判断数据是否已经可读，要另看 copy 的实际方向、执行者和相应 barrier 或 group。'
        outpage(page,title,lead,'\n\n'.join(blks))
    patch('programming/cute-cpp/layout-and-pipelines.md',[('r16-cute-call-recipes','### 只看 copy 或 wait 的拼写能判断分片可以复用吗\n\n先核形状如何得到，再核发起者与完成对象。 [原始分区实参](tile-and-copy-recipes.md) · [warpgroup、cp.async、TMA 的不同等待](async-ownership-and-waits.md)')])
    dump('r16_b2_flow_members.tsv.gz','member status primary repo revision path blob first last op template_arguments arguments caller actual_input_definitions context_and_neighbors reason',out);print('view/ownership',len(out),len(groups),miss)
if __name__=='__main__':run()
