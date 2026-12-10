"""For each non-collective fixture, resolve the real template arguments against its own commit's formal parameters."""
from r16_b2_collective import *
from r16_b2_templates import tdb
registry=tdb()
families={
 'gemm/device':('programming/cuda-cpp/device-gemm-input-contracts.md','CUTLASS device 层 GEMM、三角与对称运算的实际测试输入'),
 'conv':('programming/cute-cpp/implicit-conv-test-inputs.md','隐式 GEMM 卷积实际选择哪些迭代器、格式和验证条件'),
 'gemm/warp':('programming/cute-cpp/warp-mma-test-inputs.md','warp MMA 的数据布局和测试 tile'),
 'gemm/threadblock':('programming/cute-cpp/threadblock-mma-test-inputs.md','threadblock MMA 的计算形状、线程组织与核验输入'),
 'epilogue':('programming/cute-cpp/epilogue-test-inputs.md','epilogue 的输出向量宽度、分区与测试输入')}
@lru_cache(8000)
def find(repo,qname,count):
    bits=qname.split('::');name=bits[-1];zone='/'.join(bits[1:-1]) if bits[0]=='cutlass' else '/'.join(bits[:-1]);out=[]
    if not zone:return None
    for row in registry.execute('select * from defn where repo=? and symbol=?',(repo,name)):
        if '/'+zone+'/' not in '/'+row['path']:continue
        params=json.loads(row['params'])
        if len(params)<count:continue
        if any(not r[1] for r in params[count:]):continue
        out.append((row,params))
    if not out:return None
    # Duplicate declarations with different remaining defaults can change the selected specialization.
    if len({repr(p) for _,p in out})!=1:return None
    return out[0]
def fmt(v):
    v=small(v)
    if re.fullmatch(r'(?:\w+::)*(?:Gemm)?Shape<[_\d,]+>',v):return v[v.index('<')+1:-1].replace('_','').replace(',','×')
    for name,ab in [('layout::RowMajor','RowMajor'),('layout::ColumnMajor','ColumnMajor')]:v=v.replace(name,ab)
    return v
regions={'gemm/device':('Gemm','GemmUniversal','SparseGemm','GemmComplex','GemmBatched','EllGemm','GemmArray','Trmm','Symm','RankK','Rank2K','GemmSplitKParallel','GemmPlanarComplex','GemmGrouped','GemmUniversalWithBroadcast','GemmUniversalWithAbsMax','GemmWithKReduction','GemmWithBroadcast','GemmUniversalStreamk'),
'conv':('DefaultConv2dFprop','DefaultConv2dDgrad','DefaultConv2dWgrad','DefaultConv3dFprop','DefaultConv3dDgrad','DefaultConv3dWgrad','DefaultConv2dFpropWithBroadcast','DefaultConv2dFpropWithAbsmax','DefaultConv2dDgradWithBroadcast','DefaultConv3dFpropWithBroadcast','DefaultConv3dDgradWithBroadcast','DefaultDepthwiseDirect2dConvFprop','DefaultConv2dFpropFusion'),
'gemm/threadblock':('DefaultMmaCore','DefaultSparseMmaCore','DefaultMmaCoreSm80','DefaultMmaCoreSimt','DefaultMma','DefaultMmaCoreWithAccessSize','DefaultGemvCore'),
'gemm/warp':('DefaultMmaTensorOp','DefaultSparseMmaTensorOp','MmaVoltaTensorOp','MmaSimt','MmaTensorOpWmma','MmaTensorOp','MmaSparseTensorOp'),
'epilogue':('DefaultEpilogueTensorOp','DefaultEpilogueVoltaTensorOp','DefaultEpilogueWmmaTensorOp','DefaultEpilogueSimt','DefaultInterleavedEpilogueTensorOp','DefaultEpilogueDirectConv','DefaultMmaTensorOp','MmaVoltaTensorOp','MmaSimt')}
keys_geometry=('ThreadblockShape','WarpShape','InstructionShape','ThreadBlockShape','WarpShape_','Shape','ShapeMma','WarpMmaShape','ThreadblockShape_','ThreadShape')
def run():
    cs=db();c=appdb();revmap=roots()
    inold={r['member']:r['primary'] for t in ['r16_b2_collective_members.tsv.gz','r16_b2_scope_members.tsv.gz'] for r in records(t)}
    mem={x['i']:x for x in c.execute("select * from corpus where path like 'test/unit/%'")};w=[];ws=[];grouped=defaultdict(list);fails=Counter()
    for r in cs.execute("select * from cases where other='[]' and protocol!=''"):
        memberlist=[v for v in cs.execute('select * from assign where k=?',(r['k'],)) if str(v['i']) not in inold]
        if not memberlist:continue
        path=r['path'];zone=next((k for k in families if '/'+k+'/' in '/'+path),None)
        if not zone:continue
        defs=json.loads(r['decl']);used=set(json.loads(r['reachable']));act=json.loads(r['acts']);chosen={}
        for nm,v in defs.items():
            if nm not in used or v[0]!='alias':continue
            arg=arglist(v[1]);typ=arg[0] if arg else '';shortname=typ.split('::')[-1]
            if shortname not in regions[zone]:continue
            ans=find(r['repo'],typ,len(arg[1]))
            if ans:chosen[nm]=(typ,arg[1],ans)
        if not chosen:fails['no exact formal declaration']+=1;continue
        if zone!='epilogue' and len(chosen)>1:fails['more than one primary operation']+=1;continue
        if zone=='epilogue' and not any('Epilogue' in q[0] for q in chosen.values()):continue
        # Preserve true compile target and real validation call separately.
        parse=resolver(defs,skip=set(chosen));allfields=[];geos=[];where=[];visible=[]
        for nm,(qname,args,(decl,params)) in sorted(chosen.items()):
            slots=[];ge=[];module=qname.split('::')[-1]
            for value,(formal,default,_) in zip(args,params):
                val=fmt(parse(value));f=formal.strip('_')
                if len(val)>900:break
                if f in {k.strip('_') for k in keys_geometry} and re.fullmatch(r'[0-9]+×[0-9]+×[0-9]+',val):ge.append((f,val))
                else:slots.append((f,val))
            else:
                allfields.append((module,tuple(slots)));geos.append((module,tuple(ge)));where.append((r['repo'],decl['path'],decl['blob'],decl['first'],decl['last'],tuple(x[:2] for x in params)));continue
            break
        if len(allfields)!=len(chosen):fails['long composite expression']+=1;continue
        # Preserve every runtime leaf that can alter the input/expected results. Lower local aliases to the primary native type name, not the entire template body again.
        substitution={k:v.copy() for k,v in defs.items()}
        for k,(qname,args,_) in chosen.items():substitution[k]=['alias',qname.split('::')[-1],defs[k][2],defs[k][3],defs[k][4]]
        sresolve=resolver(substitution)
        terms=[fmt(sresolve(raw)) for raw,_,_ in act]
        # C++ namespace-qualified members with the same leaf name remain fully scoped.
        if any(len(t)>1900 for t in terms):fails['large runtime graph']+=1;continue
        for name in used:
            if name in chosen:continue
            val=defs[name]
            if val[0]=='namespace':continue
            if val[0]=='value' and any(z in val[1] for z in ('TestAll','TestSmall','testbed.')):continue
            if val[0] in ('value','object'):
                if not any(t in val[1] for t in ('.run','Testbed','TestAll','TestSmall')):visible.append((name,fmt(sresolve(val[1]))))
        dh=tuple((n,tuple(included_driver(r['repo'],revmap[r['repo']],path,r['blob'],n))) for n in r['protocol'].split(','))
        if not all(s for n,s in dh):fails['driver definition unidentified']+=1;continue
        # Separate static configuration from oracle differences. A source fingerprint protects local harness versions.
        key=(zone,tuple(allfields),r['protocol'],tuple(terms),tuple(sorted(visible)),'每份驱动各自可追',r['guard'])
        grouped[key].append((dict(r),tuple(geos),where,dh,memberlist,used,defs))
    byzone=defaultdict(lambda:defaultdict(list))
    for key,xs in grouped.items():
        zone,fields,prot,terms,cfg,dhk,g=key;page,title=families[zone];anchor='test-'+hash_text(repr(key))[:14];dest=page+'#'+anchor
        r0,geo0,where,dh,*_=sorted(xs,key=lambda z:z[0]['repo']!=cut)[0];rv=revmap[r0['repo']]
        leaves=[]
        for module,ff in fields:
            for name,val in ff:leaves.append((module,name,val))
        # Group the facts into parameter roles with dimensional names taken from the original template declaration.
        columns=defaultdict(list)
        for mod,n,v in leaves:
            cat='类型与布局' if re.search(r'Element|Layout|Transform|Scalar|Complex|DataType',n) else '调度与数学' if re.search(r'Arch|Operator|Swizzle|Mode|Stage|Policy|Schedule|Align|Split|Gather|Scatter|Permute',n) else '其他'
            columns[cat].append(n+'='+v)
        separator='；'
        shapes='；'.join(' / '.join(mod+' '+','.join(n+'='+v for n,v in axes) for mod,axes in combo if axes) for combo in sorted({x[1] for x in xs}))
        formula=separator.join(terms)
        need=separator.join(n+'='+v for n,v in cfg if n+'='+v not in formula)
        url0=url(r0['repo'],rv,r0['path'],r0['lo'],r0['hi']);p,b,a=dh[0][1][0]
        orig=url(r0['repo'],rv,p,a,a+4)
        drivers_by={}
        for dr,gs,wh,dorig,*_ in xs:
            for nm,ref0 in dorig:
                p0,b0,a0=ref0[0];drivers_by.setdefault((nm,b0),(dr['repo'],p0,a0))
        driverlinks=' · '.join('['+revs+' '+nm+']('+url(rp,revmap[rp],p0,a0,a0+4)+')' for (nm,b0),(rp,p0,a0) in drivers_by.items() for revs in [revmap[rp][:8]])
        txt='| <a id="'+anchor+'"></a>'+esc(separator.join(columns['类型与布局']))+' | '+esc(separator.join(columns['调度与数学']+columns['其他']))+' | '+esc(shapes or '按该模板默认')+' | '+esc(formula)+(('；'+esc(need)) if need else '')+' | [用例]('+url0+') · '+driverlinks+' |'
        byzone[zone][', '.join(x[0] for x in fields)].append(txt)
        for r,ge,where,dh,items,used,defs in xs:
            ws.append((r['k'],r['repo'],revmap[r['repo']],r['path'],r['blob'],r['lo'],r['hi'],r['name'],r['guard'],repr(fields),repr(ge),repr(where),repr(terms),repr(cfg),repr(dh),dest))
            for a in items:
                i=a['i'];native=mem[i];kind=native['kind'];slot=a['slot']
                if a['kind']=='definition' and not a['precise']:
                    if defs[slot][0]=='alias' and re.fullmatch(r'(?:cutlass::)?(?:float|double|bool|u?int\d+_t|half_t|bfloat16_t)',defs[slot][1]):w.append((i,ROLE,dest,r['k'],'完整测试中的局部标量别名在实际调用的依赖图中无消费处。'))
                elif a['kind'] in ('definition','terminal') and a['precise']:
                    stat=ROLE if native['kind'] in ('编译期类型门类','模板选取/显式参数') else READ
                    w.append((i,stat,dest,r['k'],'实参已沿完整局部定义接入本版本的原生模板形参或测试终端；参数、形状和驱动分别核实。'))
                elif a['kind']=='registration':w.append((i,ROLE,dest,r['k'],'只为已解析真实配置的 fixture 登记。'))
    descriptions={
      'gemm/device':'选择 GEMM、SYMM、TRMM、rank-k 或 sparse device 算子时，先核数学形式与三角区、side、变换及 A/B/C 的各自布局，再看 tile。共同参数由该 revision 的类模板定义解释；测试调用的模板输入与实际参数按原驱动保留。',
      'gemm/warp':'warp 级 Testbed 直接测试 warp MMA 的分片和乘法，比较的是给定 warp tile 在选定布局下的结果。传给 Testbed 的较大参考 tile 与单条 InstructionShape 分开。检查 layout 的位宽和 crosswise/congruous 选择后才改共享内存排布。',
      'gemm/threadblock':'threadblock 测试实例化 MmaCore，再把实际 problem_size、alpha/beta、grid 和 block 交给对应 Testbed.run。warp tile 和线程块维度不是同一个量。相同 CTA tile 下，稀疏测试另取 metadata，sliced K 或 multistage 的驱动各按固定头解释。',
      'epilogue':'这里从被测 epilogue 回溯 warp MMA、输出类型、每次访问的元素数、K partition、OutputOp 与 run_all。输出为低位宽时一条向量访问覆盖的元素数可能增加；核输入累加类型、输出变换与参考写回，不用寄存器总数猜那个值。',
      'conv':'固定卷积 kernel 的 Fprop、Dgrad、Wgrad 角色取决于所选类和 iterator algorithm。对齐按模板元素个数读取，含 stride、dilation 或分组时还应核用例实际调用的 testbed；shape 用例是编译/运行输入的来源。'}
    for zone,opdict in byzone.items():
        page,title=families[zone];body=['[返回集合操作](../cute-cpp/selecting-a-collective.md#r16-unit-levels) · [GPU Wiki](../../README.md#by-problem)']
        for op,rows0 in sorted(opdict.items()):body+=['## '+op,'<details>\n<summary>查看原类型、分层 tile、调度及测试调用</summary>\n','| 类型、布局与转换 | 数学模式、对齐及其余形参 | 对应层级的 tile | 实际终端与输入 | 固定原件 |\n|---|---|---|---|---|\n'+'\n'.join(sorted(rows0)),'</details>']
        outpage(page,title,descriptions[zone]+' 这里给出原代码的选取与核验条件，测试源码不构成一次目标设备成功记录。','\n\n'.join(body))
    links=' · '.join('['+families[k][1]+'](../'+families[k][0].split('/',1)[1]+')' for k in sorted(byzone))
    patch('programming/cute-cpp/selecting-a-collective.md',[('r16-unit-levels','### 测试是在核 warp、CTA，还是完整 device 运算\n\n先看终端传给 Testbed 或 device TestAll 系列的对象。warp 级与 threadblock 级分别限制 fragment 或网格，device 层还检查数学布局和 epilogue。按实际消费者找对应输入。 '+links)])
    dump('r16_b2_native_test_witness.tsv.gz','case repo revision path blob first last test guard native_parameters actual_geometry formal_declarations runtime_operands other_parameters driver_sites primary',ws)
    dump('r16_b2_native_test_members.tsv.gz','member status primary source_case reason',w)
    print('native cases',len(ws),'semantic rows',len(grouped),'members',len(w),Counter(v[1] for v in w),'zones',dict((k,sum(len(y) for y in x.values())) for k,x in byzone.items()),'exceptions',fails)
if __name__=='__main__':run()
