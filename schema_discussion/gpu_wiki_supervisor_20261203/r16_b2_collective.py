from r16_b2_casegraph import *
from r16_b2_templates import arglist
pg='programming/cute-cpp/collective-test-inputs.md'
cut='reference-projects/cutlass'
def outpage(page,title,lead,blocks):
    f=W/page
    with (D/'r16_b2_publish.lock').open('a+') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        body='# '+title+'\n\n'+lead+'\n\n'+blocks.strip()+'\n'
        if f.exists() and not f.read_text().startswith('# '+title+'\n'):raise ValueError(page)
        f.write_text(body)
def esc(s):return str(s).replace('|','&#124;').replace('\n',' ')
def small(s):
    s=re.sub(r'\b(?:cutlass|cute)::','',s);s=s.replace('::template ','::').replace('typename ','')
    for prefix in ('gemm::collective::','epilogue::collective::','epilogue::fusion::','epilogue::thread::','gemm::kernel::','gemm::device::','conv::kernel::','arch::','layout::','test::gemm::device::'):
        s=s.replace(prefix,'')
    return re.sub(r'\s+','',s)
def resolver(defs,skip=()):
    @lru_cache(None)
    def sub(name):
        if name not in defs or name in skip or defs[name][0]=='namespace':return name
        if name in track:return name
        track.add(name)
        out=re.sub(r'(?<!:)\b[A-Za-z_]\w*\b',lambda m:sub(m[0]) if m[0]!=name else name,defs[name][1])
        track.remove(name);return out
    track=set()
    return lambda src:re.sub(r'(?<!:)\b[A-Za-z_]\w*\b',lambda m:sub(m[0]),src)
def included_driver(repo,revision,path,bl,protocol):
    # Resolve the real test protocol via local include graph. Keep all definition and overload sites and their digests.
    return driver_files(repo,revision,path,bl).get(protocol,())
@lru_cache(5000)
def driver_files(repo,revision,path,bl):
    from r16_b_duplicates import tree
    loc=tree(repo);out=defaultdict(list);seen=set();todo=[(path,bl,0)]
    while todo:
        p,b,level=todo.pop()
        if p in seen:continue
        seen.add(p);ss=lines(repo,b)
        if level:
            for i,l in enumerate(ss):
                m=re.search(r'\b(?:bool|void|int)\s+(TestAll\w*|TestSmall\w*|run_all|run_and_verify|run_and_validate|run|verify|verification)\s*\(',l)
                if not m and l.strip() in ('bool','void','int') and i+1<len(ss):m=re.match(r'\s*(TestAll\w*|TestSmall\w*|run_all|run_and_verify|run_and_validate|run|verify|verification)\s*\(',ss[i+1])
                if m:out[m[1]].append((p,b,i+1))
        if level<8:
            from posixpath import dirname,normpath,join
            for inc in include_rx.findall('\n'.join(ss)):
                cp=normpath(join(dirname(p),inc))
                if cp in loc and cp.startswith('test/') and cp not in seen:todo.append((cp,loc[cp],level+1))
    return out
def targetp(typ):
    return {'TestAllEVT':'epilogue 的 host reference 与设备输出','TestSmallFusion':'融合回调、设备标量、K 选择和相对比较','TestSmall':'选定 K 的相对/精确比较','TestAll':'所选形状、分解与 epilogue 的设备参考比较','TestAllBiasElementwise':'bias/elementwise 的实际数值对照'}.get(typ,'所选实例的输出与原驱动的检查')
def main():
    cs=db();c=appdb();revmap=roots();known={}
    for r in records('r16_b_blackwell_cases.tsv.gz'):
        known[r['repo'],r['blob'],int(r['call_start'])]=r['primary']
    groups=defaultdict(list);out=[];witness=[];fail=Counter();labels=Counter()
    members_by={int(r['i']):r for r in c.execute("select * from corpus where path like 'test/unit/%'")}
    for r in cs.execute("select * from cases where other='[]' and family like '%CollectiveBuilder%' and protocol!='TestAllConv'"):
        defs=json.loads(r['decl']);used=set(json.loads(r['reachable']));acts=json.loads(r['acts']);ds={name:arglist(v[1]) for name,v in defs.items() if name in used}
        found=[(k,comp) for k,comp in ds.items() if comp and comp[0].endswith('CollectiveBuilder')];mainop=[(k,x) for k,x in found if 'gemm::collective::' in x[0] and len(x[1])==13];epi=[(k,x) for k,x in found if 'epilogue::collective::' in x[0] and len(x[1]) in (14,15)]
        if len(mainop)!=1 or len(epi)!=1:fail['not unique builder pair']+=1;continue
        mk,mdef=mainop[0];ek,edef=epi[0];keykernel=next((k for k,x in ds.items() if x and x[0].endswith('GemmUniversal') and len(x[1]) in (3,4) and mk in x[1] and ek in x[1]),None)
        if not keykernel:fail['unresolved mainloop/epilogue into kernel']+=1;continue
        solver=resolver(defs,skip={ek,mk,keykernel,'Gemm'});get=lambda x:small(solver(x));mq=[get(v) for v in mdef[1]];eq=[get(v) for v in edef[1]]
        if mq[:2]!=eq[:2] or mq[9:11]!=eq[2:4] or mq[8]!=eq[5]:fail['different selectors or acc']+=1;continue
        # Source aliases alone do not set an argument: TileScheduler, ElementOut or a local value may not reach the selected adapter.
        shape,cl=mq[9:11];arch,op=mq[:2];inputs=tuple(mq[2:9]);epileaf=tuple(eq[4:14]);fusion=eq[14] if len(eq)==15 else '默认';stage=mq[11].replace(ek,'本epilogue');schedule=mq[12];kargs=ds[keykernel][1];shape_type=get(kargs[0]);sched_arg=get(kargs[3]) if len(kargs)==4 else '默认'
        protocol=r['protocol'];drivers=[]
        for name in protocol.split(','):
            if name not in ('run','verify','run_all','verification'):
                for stmt in [v for v,_,_ in acts]+[defs[k][1] for k in used if defs[k][0]=='value']:
                    m=re.search(r'\b'+name+r'\s*<',stmt)
                    if m:
                        raw=stmt[m.start():].removesuffix(';')
                        if stmt.startswith(('EXPECT_','ASSERT_')):raw=raw.removesuffix(')')
                        drivers.append(small(raw))
        if not drivers:fail['unresolved terminal arguments']+=1;continue
        # Collapse no call across changes in host verification inputs; retain complete definition identities in the evidence.
        drivers=tuple(dict.fromkeys(drivers));repo=r['repo'];rv=revmap[repo]
        dh=tuple((n,tuple(included_driver(repo,rv,r['path'],r['blob'],n))) for n in protocol.split(','))
        if not all(d[1] for d in dh):fail['missing original test driver definition']+=1;continue
        bits={'half_t':16,'bfloat16_t':16,'float':32,'double':64,'int32_t':32,'int8_t':8,'uint8_t':8,'float_e4m3_t':8,'float_e5m2_t':8,'float_e2m1_t':4}
        def align(f):
            f=re.sub(r'128/sizeof_bits(?:_v)?<([a-z0-9_]+)>(?:::value)?',lambda m:str(128//bits[m[1]]) if m[1] in bits else m[0],f)
            q=re.fullmatch(r'is_same_v<([^,]+),void>\?([^:]+):(.+)',f)
            return (q[2] if q[1]=='void' else q[3]) if q else f
        inputs=(*inputs[:2],align(inputs[2]),*inputs[3:5],align(inputs[5]),inputs[6])
        epileaf=(*epileaf[:5],align(epileaf[5]),*epileaf[6:8],align(epileaf[8]),epileaf[9])
        guard=r['guard'];key=(arch,op,inputs,epileaf,fusion,stage,schedule,shape_type,sched_arg,protocol,drivers,'每份驱动各自可追',guard)
        # Test-only registration/reporting does not imply B300 support or a device run.
        gs=cs.execute('select i,kind,slot,precise from assign where k=?',(r['k'],)).fetchall()
        if not gs:continue
        prev=known.get((repo,r['blob'],r['lo']))
        groups[key].append((dict(r),shape,cl,gs,used,defs,ek,mk,keykernel,dh,prev));labels[arch]+=1
    docs=defaultdict(list);nnew=0
    for key,items in groups.items():
        arch,op,inputs,epileaf,fu,stage,schedule,shape_type,sched_arg,prot,drivers,dhkey,guard=key
        tag='cfg-'+hash_text(repr(key))[:13];dest=pg+'#'+tag
        r0=sorted(items,key=lambda x:x[0]['repo']!=cut)[0][0];repo=r0['repo'];rv=revmap[repo]
        geo='、'.join(a.replace('Shape','')+' → '+b.replace('Shape','') for a,b in sorted({(z[1],z[2]) for z in items}))
        readable=lambda a:' / '.join(esc(t) for t in a)
        fmt=f'A {readable(inputs[:3])}；B {readable(inputs[3:6])}；累加 {inputs[6]}'
        ep=f'计算 {epileaf[2]}；C {readable(epileaf[3:6])}；D {readable(epileaf[6:9])}'
        sched=f'{esc(stage)}，{esc(schedule)} / {esc(epileaf[9])}；epilogue tile {esc(epileaf[0])}；{esc(fu)}'
        driver='、'.join(esc(v) for v in drivers);refs=url(repo,rv,r0['path'],r0['lo'],r0['hi']);df=items[0][9][0][1][0]
        src=url(items[0][0]['repo'],revmap[items[0][0]['repo']],df[0],df[2],df[2]+7)
        drv={}
        for rr,sh,cluster,gg,uu,dd,ek,mk,ker,dhh,prevv in items:
            for nn,refs0 in dhh:
                pp,bb,aa=refs0[0];drv.setdefault((nn,bb),(rr['repo'],pp,aa))
        dlinks=' · '.join('['+revmap[rp][:8]+' '+nn+']('+url(rp,revmap[rp],pp,aa,aa+5)+')' for (nn,bb),(rp,pp,aa) in drv.items())
        if any(not v[-1] for v in items):
            docs[arch,op].append(f'| <a id="{tag}"></a>{fmt} | {ep} | {esc(geo)} | {sched} | {esc(shape_type)}，scheduler {esc(sched_arg)}；{driver} | [用例]({refs}) · [driver]({src}) |');nnew+=1
        for r,shape,cl,gs,used,defs,ek,mk,ker,dh,prev in items:
            real=prev or dest
            witness.append((r['k'],r['repo'],revmap[r['repo']],r['path'],r['blob'],r['lo'],r['hi'],r['nslo'],r['nshi'],r['name'],guard,repr((inputs,epileaf,fu,shape,cl,stage,schedule)),repr((shape_type,sched_arg)),repr(drivers),repr(dh),real))
            for i,k,slot,precise in gs:
                x=members_by[i];kind=x['kind']
                if k=='definition' and slot not in used:
                    if defs[slot][0]=='alias' and re.fullmatch(r'(?:(?:cutlass|cute|cuda|std|arch|gemm)::)*(?:float|double|bool|u?int\d+_t|half_t|bfloat16_t|PersistentScheduler|EpilogueTileAuto|Sm\d+)',defs[slot][1]):
                        out.append((i,ROLE,real,r['k'],'完整测试/命名空间给出局部无副作用标量或调度标签声明，展开所选适配器、实际主循环/epilogue 及调用没有这个变量的消费边。'))
                    continue
                if k=='terminal' or k=='definition' and precise and slot in used:
                    st=ROLE if kind in ('编译期类型门类','模板选取/显式参数') or slot in (ek,mk,ker,'Gemm') else READ
                    out.append((i,st,real,r['k'],'实际模板配置和终端 '+prot+' 已解析到具名用例；此成员对应 '+(slot[:160] or '验证调用')+'，测试结果须另有运行原件。'))
                elif k=='registration':out.append((i,ROLE,real,r['k'],'登记该实际测试，源码中完整驱动与参数已另核。'))
    body=['[集合选择入口](selecting-a-collective.md#test-name) · [GPU Wiki](../../README.md#by-problem)']
    for (arch,op),rows0 in sorted(docs.items()):
        body+=['## '+arch+' · '+op,'<details>\n<summary>按 A/B 输入、C/D 写回和验证调用查看配置</summary>\n','| 输入 / 布局 / 元素对齐 | 输出 / 计算 | MMA tile → cluster | 两侧调度、stage 与融合 | 问题形状类型、scheduler、测试实参 | 原件 |\n|---|---|---|---|---|---|\n'+'\n'.join(sorted(rows0)),'</details>']
    outpage(pg,'CUTLASS 集合式 GEMM 单测如何选实际输入和写回','从主循环、独立 epilogue、GemmUniversal 和 adapter 顺序重建。A/B/C/D 的对齐以相应元素数计；含 void 的 C 与测试实际 beta 要配对。相同类型组合可用不同 tile/cluster，表格只列同一测试实际取过的配对。默认 scheduler、显式 scheduler，以及传给 TEST 的非默认 K、融合 reference 或误差模式按原签名读取。看到源码中的单测不能据此记作目标卡验数。','\n\n'.join(body))
    patch('programming/cute-cpp/selecting-a-collective.md',[('r16-collective-fixture','### 两个 CollectiveBuilder 在同一单测里各自决定什么\n\nmainloop 决定乘数、对齐、MMA tile 和 stage。epilogue 另给计算类型、C/D 格式与对齐、融合和写回 schedule。最终 kernel 还会选择问题 shape 表示和可选 scheduler。按具体 case 检查三层输入及运行实参，可以区分一个局部类型声明和真正交给 adapter 的类型。[按目标、精度与 epilogue 核实](collective-test-inputs.md)')])
    dump('r16_b2_collective_witness.tsv.gz','case_id repo revision path blob first last namespace_first namespace_last native_test enclosing_guard actual_input_output_pipeline kernel_shape_scheduler runtime_inputs harness_definition primary',witness)
    dump('r16_b2_collective_members.tsv.gz','member status primary source_case reason',out)
    print('cases',len(witness),'rows',nnew,'members',len(out),Counter(r[1] for r in out),'failed',fail)
if __name__=='__main__':main()
