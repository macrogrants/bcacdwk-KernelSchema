"""Resolve a source call/type occurrence to its local consumer, real formal signature and source-effect boundary."""
from r16_b2_workset import jobsdb
from r16_b2_callees import cindex
from r16_b2_calls import *
from r16_b2_templates import tdb
from r16_b2_guard import htmlcode
from r16_b2_progress import settled
import html
CI=cindex();RI=tdb()
pages={'CUDA':'runtime-status-and-buffer-calls','CCCL':'cccl-scope-and-call-arguments','迭代器':'iterator-overload-arguments','CUTLASS':'library-call-and-template-inputs','校验':'fixture-call-inputs','标准':'standard-type-projections'}
titles={'CUDA':'CUDA 错误、资源与事件调用的实际输入','CCCL':'CCCL 原生对象的作用域、原子与队列参数','迭代器':'迭代器构造与并行算法的实际重载','CUTLASS':'CUTLASS 工具与原生算法的输入和返回','校验':'固定 fixture 的调用方式与控制输入','标准':'常用 C++ 类型在 CUDA 调用处如何使用'}
runtime={
'cudaGetLastError':'取并清除调用宿主线程的最后错误，可能反映先前异步错误；该调用自身不同步 kernel。','cudaPeekAtLastError':'读取最后一个错误并保留其状态，不完成设备工作。','cudaGetErrorString':'将给定 cudaError_t 转成人可读信息；只做诊断，不把失败变为成功。','cudaMalloc':'通过指针输出设备存储，大小为字节，检查 cudaError_t。','cudaMallocAsync':'分配与指定 stream 和内存池顺序相关；存储生命周期相对于相应 stream 排序。','cudaFree':'释放 CUDA 分配的对象。cudaFree(0) 的初始化惯用法不传入可用工作区，不当作 kernel 计时。','cudaFreeAsync':'对指定 stream 排序释放，使用该存储的其他 stream 需建立依赖。','cudaGetDevice':'输出当前 host thread 选中的设备 ordinal，区分产品名或 GPU UUID。','cudaSetDevice':'按 ordinal 选择当前 host 线程后续 CUDA 调用所用设备。','cudaGetDeviceProperties':'从指定 ordinal 取得实际设备属性，不单凭另一个设备的标识套用。','cudaEventRecord':'在所给 stream 中记录事件标记，读取时间前须等待正确的终止事件。','cudaEventElapsedTime':'同一对计时事件给以毫秒表示的 elapsed time；用户应核事件、stream 与迭代数。','cudaEventCreate':'创建事件；是否禁用计时与后续 flag/实际创建 API 有关。','cudaEventCreateWithFlags':'显式 flags 决定事件的等待/计时性质。','cudaEventDestroy':'销毁事件对象，该语句自身没有已测 duration。','cudaEventSynchronize':'等待指定事件已完成，是读取 elapsed time 的常用前置。','cudaStreamWaitEvent':'在消费 stream 中排入对已记录事件的等待，随后工作才受该依赖。','cudaDeviceSynchronize':'等待此前设备工作并返回状态；不返回运行时长。','cudaStreamSynchronize':'等待选定 stream 之前的排队工作。','cudaStreamCreate':'创建一个 CUDA stream，成功与否从返回状态核。','cudaStreamCreateWithFlags':'用指定 flags 建立 stream，是否 nonblocking 决定与默认流的相互排序。','cudaStreamDestroy':'销毁 stream handle；不应从销毁调用本身取得 kernel-only 时长。','cudaMemcpy':'按字节数和给定方向复制，分别核 src、dst 与 kind。','cudaMemcpyAsync':'复制在给定 stream 中排序，host buffer 类型与其他 stream 依赖决定能否重叠。','cudaMemset':'按字节重复写入低 8 位，不能把 value=1 解释为 float 1.0。','cudaMemsetAsync':'以字节值填充目标区，在给定 stream 中排序。','cudaFuncSetAttribute':'设置指定函数对象的属性；例如显式 opt-in dynamic shared 配额不表示每次 launch 都申请相同字节。','cudaOccupancyMaxActiveBlocksPerMultiprocessor':'输出给定函数与 launch 资源配置每 SM 的理论驻留 block 上限。','cudaGetDeviceCount':'查询当前可见设备数量；不验证其中每一张卡都能执行某个专用 kernel。'}
cc_sem={
'atomic':'atomic<T, Scope> 同时选择标量类型与原子参与范围；操作的 memory order 是另一项输入。','atomic_ref':'atomic_ref 以已有、满足所需对齐的 T 对象为引用；没有替该对象创建独立值。Scope 决定互相参与的线程集合。','atomic_init':'初始化给定原子对象为传入值；它不替代跨线程或跨 block 的发布/获取协议。','barrier':'barrier 的模板 scope、初始 expected count 与每个 phase 的到达共同决定何时可继续；等待者须使用对应阶段。','latch':'latch 根据参与者倒计数，一次到零后开放；一把 latch 不能当作可无限循环重用的分阶段 barrier。','DoubleBuffer':'CUB DoubleBuffer 同时保留当前和备用存储，selector 标明当前缓冲。排序或切换完成后应读实际 Current()，不要固定假定输入地址就是输出。','annotated_ptr':'annotated_ptr 把指针与访问属性结合。拷贝包装对象不移动指向的数据，cache 属性也不测量实际命中率。','copy_bytes':'传输对象与字节数用于描述被拷贝的实际区间，执行方式和同步依本调用配置。','counting_iterator':'逻辑输入由初值与迭代距离产生，不需先为所有计数分配一个数组。','constant_iterator':'每个逻辑位置提供同一值；迭代距离仍界定算法输入长度。','discard_iterator':'discard iterator 接受输出位置推进而丢弃写入，不能从它的存在推断写出了一个完整数组。','zip_iterator':'把多个底层迭代器的当前位置作为一组引用/值；配对长度需由调用者保证。','transform_iterator':'解引用时对底层输入应用 functor。构造 iterator 本身不等于对整个范围提交 kernel。','transform_output_iterator':'写入经过输出 functor，必须检验被写对象及其副作用。','maximum':'作为二元运算或规约 functor 时选两个候选中的较大者，相关类型与浮点特殊值语义仍沿实际实现。','minimum':'作为二元运算或规约 functor 时选两个候选中的较小者。','arch_traits':'按给定架构标签获得静态特征；特征表和本次设备实测是独立证据。','TensorRef':'引用组合数据指针及坐标映射；创建一个 TensorRef 不分配、不移动底层 tensor。','TensorView':'视图在数据和布局之外保留逻辑 extent；只有调用者显式采用边界检查或 predication 才能据此保证访问有效。','Tensor':'CuTe tensor 由 engine 与 layout 组成。复制 view 可共用存储，真正的数据搬运需目标布局和 copy 协议。','TensorDescription':'描述数据类型、布局和对齐给选择/注册过程；对象构造本身不提交 CUDA kernel。','make_Coord':'按参数的逻辑次序组成坐标。N/P/Q/K 的排列来自真实调用者，不因元素总数相等而可互换。','Conv2dProblemSize':'输入激活、滤波、padding、stride、dilation、mode 与分组共同确定卷积问题。空间轴的输出长度为 floor((输入+两侧padding−dilation×(核−1)−1)/stride)+1；以实际重载中的输出 extent 核对。','Conv3dProblemSize':'3D 卷积在 D/H/W 各轴分别应用 padding、stride、dilation，再核 channel、group 及 mode。不同轴的 padding 和 dilation 不能由总元素数互换。','cuda_safe_call':'该包装检查传入 CUDA 调用的状态，错误处理依本版函数/宏。记录错误不等于重复执行原 kernel。','get_cutlass_status':'转换底层 cuBLAS/cuDNN 等错误状态为 CUTLASS 表示；不同失败值须按原 switch/return 分支解释。','range':'NVBench range 描述 sweep 的轴/取值范围，属于基准计划；实际性能要取运行记录。'}
def canonical_sub(k,s):
    if k=='H1':s=re.split(r'\s*←|；',s)[0].removeprefix('调用 ').strip()
    return s.strip().removesuffix('{}')
def op_leaf(s):
    v=re.sub(r'<[^;()]+>','',s);m=re.search(r'([A-Za-z_]\w*)\s*$',v);return m[1] if m else ''
@lru_cache(50000)
def resolve_func(repo,p,name,who,arity):
    f=op_leaf(name)
    if not f:return []
    candidates=[dict(r) for r in CI.execute("select * from defs where repo=? and name=? and req<=? and maximum>=?",(repo,f,arity,arity))]
    if not candidates:return []
    quals=[t for t in name.lstrip(':').split('::')[:-1] if t];low=who.split(' / ');filtered=[]
    for q in candidates:
        par=q['owner'];parts=par.split('::') if par else [];src=q['path'];mark=q['qualifier'];score=0
        if q['path']==p:score+=7
        if quals:
            prefix='::'.join(quals)
            if par==prefix or par.endswith('::'+prefix):score+=9
            elif par and par.split('::')[-1]==quals[-1] and all(x in par or x in mark.lower() for x in quals):score+=7
            elif len(quals)==1 and ((quals[0]=='thrust' and mark=='THRUST_NAMESPACE_BEGIN') or (quals[0]=='cub' and mark=='CUB_NAMESPACE_BEGIN') or quals[0] in ('cutlass','cute') and (src.startswith('include/'+quals[0]+'/') and par.split('::')[0]==quals[0])):score+=5
            elif len(quals)>=1 and 'cuda' in quals and ((quals[-1]=='std' and 'STD' in mark) or quals[-1] in par):score+=4
            elif q['path']!=p:continue
        else:
            stem=Path(p).parent.as_posix()
            if src.startswith(stem+'/') or low[-1] and par and par in who:score+=4
            if q['path']!=p and score==0 and not re.search(r'^(?:make_gemm_|make_block_scaled|get_cutlass_status|cuda_safe_call)',f):continue
        filtered.append((score,q))
    if not filtered:return []
    best=max(s for s,q in filtered);refs=[q for s,q in filtered if s==best]
    return refs
@lru_cache(6000)
def type_decl(repo,p,base):
    from r16_b2_templates import tdb
    q=tdb();rows0=q.execute('select * from defn where repo=? and symbol=?',(repo,base)).fetchall();q.close()
    return [dict(r) for r in rows0]
def gettemplate(repo,bl,n,leafname):
    if not re.fullmatch(r'\w+',leafname):return []
    ss,buf,cl,mask,br,starts=fdata(repo,bl);a=starts[n-1];e=starts[n] if n<len(ss) else len(buf);out=[]
    for mm in re.finditer(rb'(?<!\w)'+re.escape(leafname.encode())+rb'\s*<',mask[a:e]):
        i=a+mm.end();lo=i-1;d=1
        while i<len(mask) and i<lo+4000 and d:d+=(mask[i:i+1]==b'<')-(mask[i:i+1]==b'>');i+=1
        if not d:out.append((n,bisect.bisect_right(starts,i-1),flat(data(cl[lo+1:i-1]))))
    return out
def run():
    jobs=jobsdb();done=settled();out=[];rout=[];tasks=[];results=defaultdict(list);pending=Counter();acc=defaultdict(list)
    checked={('r11_a_generated_facts.tsv.gz',r['physical']) for r in records('r16_b2_R11_embedded.tsv.gz')}
    types_h1={'C++ 调用的实参','模板选取/显式参数','具名类型关系','API 参数声明','显式特化参数','逐原件核过的含义'}
    types_r11={'API','具名 API','实参合同','API 参数','声明/函数'}
    for z in jobs.execute('select * from jobs order by blob,n,axis'):
        axis=z['axis'];k=z['k'];p=z['path'];bl=z['blob'];repo=z['repo'];kind=z['kind'];sub=z['subj'];n=z['n'];e=z['e']
        if axis=='H1' and (int(k) in done or kind not in types_h1):continue
        if axis=='R11' and (kind not in types_r11 or (z['table_name'],str(z['physical'])) in checked):continue
        if Path(p).suffix.lower() not in ('.h','.hpp','.cuh','.inl','.cu','.cc','.cpp','.c','.hh','.ipp') or not n:continue
        name=canonical_sub(axis,sub);leaf=op_leaf(name);ss=lines(repo,bl)
        if not leaf or n>len(ss):pending['not a symbol']+=1;continue
        line=ss[n-1];stmt=z['statement'];scope=z['caller'];ua=z['ua'] or n;ub=z['ub'] or n;control=z['control'];grade=READ
        s=direct(repo,bl,n,leaf);template_list=gettemplate(repo,bl,n,leaf)
        if len(s)>1 and axis=='H1':
            v=sub.partition(' ← (')[2].removesuffix(')');exact=[s0 for s0 in s if compact(v)==compact(s0[3])];s=exact or s
        if not s and not template_list:
            lex=data(clean(line.encode(),True))
            if leaf in line and (leaf not in lex or re.match(r'\s*(?://|/\*|\*)',line)):
                record=(axis,k,z['table_name'],z['physical'],n,ROLE,'',repo,z['rev'],p,bl,leaf,'注释或字面提及','','','','','实际词元在注释或字符串内，未形成相应 API 调用。')
                tasks.append(record);acc[(axis,k)].append(record);continue
            if re.search(r'\b(?:#\s*(?:define|if|elif)|NVBENCH_\w+|TEST(_F)?\s*\()',line) and leaf in line and len(line)<850:
                special='预处理或注册';slots=[(n,n,'',line)]
            elif leaf in stmt and re.search(r'\b(?:class|struct|using|typedef|extern|template)\b|\b[A-Za-z_]\w*\s*\([^{};]*\)\s*(?:const)?\s*;',stmt) and len(stmt)<950:
                special='具名声明或模板槽';slots=[(n,z['claim_hi'] or n,'',stmt)]
            else:pending['no verified occurrence']+=1;continue
        elif not s or axis=='H1' and kind in ('模板选取/显式参数','显式特化参数'):
            slots=[(a,b,t,'') for a,b,t in template_list] if template_list else [(a,b,t,actual) for a,b,t,actual,*_ in s];special='模板实参'
        else:special='实参绑定';slots=[(a,b,t,actual) for a,b,t,actual,*_ in s]
        for a,b,tpl,args in slots:
            if max(len(tpl),len(args))>1800:pending['oversized source expression']+=1;continue
            vals=angle_fields(args) if args and special=='实参绑定' else []
            if args and not vals and special=='实参绑定':pending['mixed expression grammar']+=1;continue
            candidates=resolve_func(repo,p,name,scope,len(vals)) if special=='实参绑定' else []
            if len(candidates)>18:pending['overloads need type refinement']+=1;continue
            fixed=runtimes.get(leaf);sem=runtime.get(leaf) or cc_sem.get(leaf)
            if not sem and name.lstrip(':').startswith('thrust::'):
                from r16_b2_thrust import funcs
                if leaf in funcs:sem=funcs[leaf][2]
            what='';seen=defaultdict(list);source_links=[];meta=[]
            for cand in candidates:
                fs=json.loads(cand['formal']);ret=json.loads(cand['source_effect']);types=tuple(x[0] for x in fs);body=''
                if cand['body_end'] and not ret:
                    lss=lines(repo,cand['blob']);bd=flat(' '.join(lss[cand['end']:min(cand['body_end'],cand['end']+60)]))
                    matches=re.findall(r'(?:manifest\.append|\b(?:return\s+)?[\w:]+\.(?:store|load|copy|push_back|insert)|\bcuda[A-Z]\w+|\b(?:__atomic_\w+|[\w:]+::dispatch|[\w:]+::invoke))\s*\([^;]{0,220}\)',bd)
                    body='；'.join(dict.fromkeys(matches[:3]))
                key2=(types,tuple(ret),body);seen[key2].append(cand)
                meta.append((cand['path'],cand['blob'],cand['start'],cand['end'],cand['body_end'],types,ret,body))
            if sem:what=sem
            elif seen:
                if all(not rr and not body0 for _,rr,body0 in seen):
                    what='以原声明的形参位置和实参类型选择可绑定的重载；返回值或设备执行不由单个源码调用点自行证明。'
                else:what='在原实现的相应重载中，输入映到下列返回或动作。若形参有多种兼容类型，各重载单列。'
            elif special in ('具名声明或模板槽','模板实参'):
                chosen=type_decl(repo,p,leaf);qualified=name.split('::')[:-1];pick=[r for r in chosen if tuple(qualified) and '/'.join(qualified).replace('cutlass/','')+'/' in r['path']];chosen=pick or [r for r in chosen if r['path']==p] or (chosen if len(chosen)==1 else [])
                if chosen:
                    meta=[(r['path'],r['blob'],r['first'],r['last'],0,tuple(x[0] for x in json.loads(r['params'])),(), '') for r in chosen[:3]];what='固定模板声明提供有序形参，调用者给出的类型/常量绑定到这些位置；实例化后的执行由正常消费者决定。'
                elif special=='具名声明或模板槽':
                    what='这是源中具名的声明/关联成员，直接读取该完整声明及实际所属作用域。';grade=ROLE
                else:pending['template definition not located']+=1;continue
            elif special=='预处理或注册':what='该处选择宏、注册项或编译输入，保留真实原表达式；不当作运行时算法调用。';grade=ROLE
            else:pending['unresolved callee semantics']+=1;continue
            if leaf in ('raw_pointer_cast','device_pointer_cast','make_zip_iterator','zip_iterator','execution_policy','discard_iterator','make_discard_iterator','constant_iterator','counting_iterator','identity','minimum','maximum') and special in ('模板实参','实参绑定'):
                grade=ROLE
            category='CUDA' if leaf in runtime else '迭代器' if 'thrust::' in name or 'iterator' in leaf else 'CCCL' if repo.endswith('/cccl') and not name.startswith(('std::','::std::')) else '标准' if name.startswith(('std::','::std::')) else '校验' if p.startswith('test/') else 'CUTLASS'
            # Do not promote anti-duplication role into a promise about custom ADL overloads.
            if re.search('Dispatch(?:Explicit|Implicit)|my_system|retag<my_tag>',scope+' '+args):
                sem='自定义执行策略/iterator tag 参与分派；此时局部重载可能只写 sentinel 或标记已进入，不能按标准算法的数值结果解释。';what=sem;grade=ROLE
            # Native overload selection may depend on template/runtime types: preserve the alternatives, not an arbitrary first match.
            desc=[]
            for (types,rr,body0),occ in seen.items():
                if len(types)>20 or sum(map(len,types))>2200:continue
                y=occ[0];desc.append((types,rr if len(rr)<5 else tuple(rr[:4]),body0,y['path'],y['start'],y['end'],y['bodykind']))
            bound=definition_sources(repo,bl,max(1,ua),n,[v for v in vals if re.fullmatch(r'\w+',v)])
            signature=(category,name,what,special,tuple(vals) if special=='实参绑定' else (),tpl if special=='模板实参' else '',args if special in ('具名声明或模板槽','预处理或注册') else '',tuple((types,rr,bd) for types,rr,bd,_,_,_,_ in desc),control)
            tag='call-'+hash_text(repr(signature))[:13];dest='programming/cuda-cpp/'+pages[category]+'.md#'+tag
            results[signature].append((repo,z['rev'],p,bl,a,b,scope,desc,meta,bound,grade))
            rec=(axis,k,z['table_name'],z['physical'],n,grade,dest,repo,z['rev'],p,bl,name,special,repr((tpl,vals or args)),repr(meta),repr(bound),control,what);tasks.append(rec);acc[axis,k].append(rec)
    blocks=defaultdict(lambda:defaultdict(list))
    for sig,xs in sorted(results.items(),key=lambda z:repr(z[0])):
        cat,name,ex,sp,vals,tp,decl,ds,ctrl=sig;tag='call-'+hash_text(repr(sig))[:13];repo,rv,p,bl,a,b,scope,desc,meta,bound,grade=xs[0]
        args='、'.join(htmlcode(v) for v in vals) if vals else htmlcode(tp or decl or '无显式实参')
        alt=[]
        for tys,ret,eff,fp,first,last,bodyk in desc:
            if ret:alt.append('返回 '+htmlcode(' / '.join(ret[:3])))
            elif eff:alt.append('动作 '+htmlcode(eff))
            if not alt and tys:alt.append('形参 '+htmlcode(', '.join(tys)))
        formals='；'.join(dict.fromkeys(alt));src=url(repo,rv,p,a,b)
        if meta:eb=meta[0];src2=' · [定义/声明]('+url(repo,rv,eb[0],eb[2],max(eb[2],eb[3]))+')'
        else:src2=''
        blocks[cat][name].append((tag,sp,args,ctrl,formals,src,src2,ex))
    for cat,syms in blocks.items():
        bdy=['[回到 CUDA 调用与数据移动](launch-and-data-movement.md) · [GPU Wiki](../../README.md#by-problem)']
        for sym,rr in sorted(syms.items()):
            statements=list(dict.fromkeys(e[-1] for e in rr));ls=['| 类型/实际实参 | 上层条件 | 该重载的结果/形参 | 原件 |','|---|---|---|---|']
            for tg,sp,inp,ctl,e,s,u,blurb in rr:ls.append('| <a id="'+tg+'"></a>'+sp+'：'+inp+' | '+(htmlcode(ctl) if ctl else '到达该处')+' | '+(e or '按上文接口语义')+' | [原位置]('+s+')'+u+' |')
            bdy+=['<details>\n<summary>'+html.escape(sym)+'</summary>\n',' '.join(statements),'\n'.join(ls),'</details>']
        outpage('programming/cuda-cpp/'+pages[cat]+'.md',titles[cat],'从实际有序参数和原声明/实现读取输入条件、返回值或副作用。给多个兼容重载时，最终选择还要匹配实际类型。源码构造、指针包装和真实 CUDA 提交分别解释。','\n\n'.join(bdy))
    patch('programming/cuda-cpp/launch-and-data-movement.md',[('r16-native-bounded-arguments','### 从一个实际调用追形参、分派和结果\n\n先核它是执行、构造类型还是仅出现于声明；实参和明确的重载才决定输入和结果。 '+' · '.join('['+titles[k]+']('+pages[k]+'.md)' for k in sorted(blocks)))])
    for rec in tasks:
        axis,k,t,phys,n,grade,pri,*src=rec
        if axis=='H1':out.append((k,grade,pri,*src))
    expected=defaultdict(set)
    for z in jobs.execute("select k,n from jobs where axis='R11'"):expected[z['k']].add(z['n'])
    for (axis,k),rs in acc.items():
        if axis!='R11' or {r[4] for r in rs}!=expected[k]:continue
        tr,phy=rs[0][2],rs[0][3];status='read' if all(r[5]==READ for r in rs) else 'catalog';dest=' | '.join(dict.fromkeys(r[6] for r in rs if r[6]));rout.append((tr,phy,status,dest,'每个原位置分别核该具名重载、真实实参/所属范围或声明角色；没有推认运行结果。'))
    dump('r16_b2_native_api_members.tsv.gz','member status primary repo revision path blob symbol role native_inputs candidate_definitions source_bindings active_control reason',out)
    dump('r16_b2_R11_nativeapi.tsv.gz','table physical status primary reason',rout)
    dump('r16_b2_api_source_receipts.tsv.gz','axis original_key original_table physical native_line status primary repo revision path blob symbol role native_inputs candidate_definitions source_bindings control reason',tasks)
    print('H1',len(out),'R11',len(rout),'all source tasks',len(tasks),'forms',len(results),'exceptions',pending)
def compact(x):return re.sub(r'\s+','',x or '')
if __name__=='__main__':run()
