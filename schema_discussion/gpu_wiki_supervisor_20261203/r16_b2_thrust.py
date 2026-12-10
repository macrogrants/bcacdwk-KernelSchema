from r16_b2_calls import *
from r16_b2_release_helpers import gitref,tree
from r16_b2_templates import arglist
cc='reference-projects/flashinfer/3rdparty/cccl';rv=roots()[cc];pg='programming/cuda-cpp/iterator-arguments-and-policy.md'
groups={
'copy':('copy copy_n copy_if uninitialized_copy uninitialized_copy_n','copy.h','复制的长度取 [first,last) 或 n；copy_if 另用 predicate 或 stencil 压缩输出，有效尾端取算法返回值。uninitialized 形式涉及目标对象的构造。'),
'fill':('fill fill_n generate generate_n sequence tabulate','fill.h','fill 写固定值，generate 调生成器，sequence 按初值与步长生成。带 n 的重载以元素个数为长度。'),
'ordering':('sort stable_sort sort_by_key stable_sort_by_key is_sorted is_sorted_until','sort.h','sort 对所给范围重排，stable 形式保持比较等价元素的相对顺序。by_key 同步重排对应 value，比较器作用于 key。'),
'scan':('inclusive_scan exclusive_scan inclusive_scan_by_key exclusive_scan_by_key transform_inclusive_scan transform_exclusive_scan','scan.h','inclusive 输出含本元素，exclusive 输出此前前缀并从显式或默认初值出发。by_key 以相邻键段为单位，transform 先将输入映到累加域。以 [2,3] 加法为例，inclusive=[2,5]，初值零的 exclusive=[0,2]。'),
'reduce':('reduce reduce_by_key transform_reduce inner_product','reduce.h','reduce 产一个归约，reduce_by_key 对相邻等价键分段并分别返回两个输出尾端；键 [A,B,A] 可产生三段。transform_reduce 先应用一元函数再归约，inner_product 使用成对输入。'),
'partition':('partition stable_partition partition_copy stable_partition_copy is_partitioned partition_point','partition.h','分区按谓词区分真/假；原地版本返回分界，copy 版本写两份输出。只有 stable 形式保证每侧内部原相对序。'),
'comparison':('equal mismatch adjacent_find find find_if find_if_not count count_if all_of any_of none_of','equal.h','区分返回布尔、元素计数或位置的算法。find/adjacent_find 要把未找到的尾迭代器和有效位置区别；mismatch 返回第一对不匹配位置。'),
'search':('lower_bound upper_bound binary_search equal_range','binary_search.h','在按相同比较器排序的输入上，lower_bound 取首个不小于查询值的位置，upper_bound 取首个大于的位置。binary_search 给存在性；批量重载则为各个查询写输出。'),
'pointwise':('transform transform_if for_each for_each_n adjacent_difference','transform.h','按一元/二元重载区分输入和输出。transform_if 只在谓词通过时应用 functor；adjacent_difference 将首项与后续相邻差分分别处理。'),
'gather':('gather gather_if scatter scatter_if','gather.h','gather 用 map 选择源，scatter 用 map 选择目的。顺序与重复目的会改变可推断结果，if 形式还按 stencil/predicate 决定是否读取或写入。'),
'compaction':('remove remove_if remove_copy remove_copy_if unique unique_copy unique_by_key unique_by_key_copy','remove.h','删除/去重改变逻辑尾端，检查返回的 iterator；unique 对相邻等价项合并。copy 变体从输入写到另一输出。'),
'combine':('merge merge_by_key set_union set_intersection set_difference set_symmetric_difference set_intersection_by_key set_difference_by_key set_union_by_key set_symmetric_difference_by_key','merge.h','比较器定义有序输入及等价关系。归并或集合运算各自决定保留谁，by_key 还保持被选 key 和对应 value 配对。'),
'iterator':('raw_pointer_cast device_pointer_cast make_zip_iterator zip_iterator make_discard_iterator discard_iterator make_counting_iterator counting_iterator make_transform_iterator transform_iterator make_constant_iterator constant_iterator make_permutation_iterator permutation_iterator make_reverse_iterator reverse_iterator make_transform_output_iterator transform_output_iterator make_transform_input_output_iterator transform_input_output_iterator','iterator/iterator_traits.h','构造 iterator 表达访问或写入方式。它自身不执行整段算法、不证明发生分配或复制；根指针、索引/步长与解引用时的 functor 分别检查。'),
'policy':('execution_policy device_execution_policy host_execution_policy system_tag tag retag reinterpret_tag','execution_policy.h','显式策略或 iterator 标签参与重载分派。模板中的 Derived/tag 只是类型契约；应核实际传入的对象，尤其是真实 stream 策略或用于检查分派的自定义 sentinel。'),
'functional':('plus minus multiplies divides negate modulus equal_to not_equal_to greater less greater_equal less_equal logical_and logical_or maximum minimum bit_and bit_or bit_xor identity square project1st project2nd','functional.h','这是传给具体算法的运算/比较类型；构造 functor 不自行发出 kernel。排序比较、前缀运算、规约组合或逐元素变换按实际消费者取义。'),
'math':('complex conj real imag abs arg norm polar pow sqrt exp log sin cos tan sinh cosh tanh','complex.h','复数元素的实部、虚部、共轭以及平方模会给不同结果；conj 改虚部符号，norm 返回平方模，abs 返回模。实际计算类型与所选模板决定舍入。'),
'ranges':('distance advance next prev swap swap_ranges reverse reverse_copy rotate rotate_copy min_element max_element minmax_element make_pair pair make_tuple tuple get make_tuple_of_iterator_references','tuple.h','返回或修改的是迭代器位置、元素引用或成组结果。范围半开，多个输入/输出的先后和实际重载以原声明为准。')}
funcs={op:(cat,header,desc) for cat,(ops,header,desc) in groups.items() for op in ops.split()}
special_headers={'raw_pointer_cast':'detail/raw_pointer_cast.h','device_pointer_cast':'device_ptr.h','execution_policy':'execution_policy.h','retag':'iterator/retag.h','equal':'equal.h','mismatch':'mismatch.h','count':'count.h','partition_point':'partition.h','make_pair':'pair.h','sequence':'sequence.h','generate':'generate.h','inner_product':'inner_product.h','transform_reduce':'transform_reduce.h','adjacent_difference':'adjacent_difference.h','unique':'unique.h','stable_sort_by_key':'sort.h','scatter':'scatter.h','find':'find.h','max_element':'extrema.h','get':'tuple.h'}
@lru_cache(None)
def header(op,default):
    files=tree(cc);names=[special_headers.get(op,''),op+'.h']
    if op.startswith('make_') and 'iterator' in op:names.append('iterator/'+op.removeprefix('make_')+'.h')
    if 'iterator' in op:names.append('iterator/'+op+'.h')
    if 'by_key' in op:names.append(op.split('_by_key')[0]+'.h')
    names.append(default)
    for h in dict.fromkeys(names):
        p='thrust/thrust/'+h
        if p not in files:continue
        ls=lines(cc,files[p]);mask=data(clean('\n'.join(ls).encode(),True)).splitlines()
        for i,x in enumerate(mask):
            if re.search(r'\b'+re.escape(op)+r'\s*(?:\(|[{:<;]|$)',x) and not x.lstrip().startswith('#'):
                return p,i+1,min(len(ls),i+8)
    return None
def tpl(p,bl,n,leafn):
    ss,buf,cl,m,br,starts=fdata(cc,bl);start=starts[n-1];end=starts[n] if n<len(ss) else len(buf);found=[]
    for z in re.finditer(rb'(?<!\w)'+leafn.encode()+rb'\s*<',m[start:end]):
        lo=start+z.end()-1;lev=1;j=lo+1
        while j<len(m) and lev and j<lo+1800:lev+=(m[j:j+1]==b'<')-(m[j:j+1]==b'>');j+=1
        if lev:continue
        found.append((n,bisect.bisect_right(starts,j-1),flat(data(cl[lo+1:j-1])),flat(data(cl[j:min(len(buf),j+130)]))))
    return found
def run():
    c=sql();done=settled();details=defaultdict(list);out=[];raw=[];open_=Counter()
    for r in c.execute("select c.*,s.statement,s.before,s.control,s.test,u.a ua,u.b ub from corpus c join sites s on s.i=c.i left join units u on s.uid=u.uid where c.repo=? and c.kind in ('C++ 调用的实参','模板选取/显式参数') order by c.blob,c.i",(cc,)):
        if r['i'] in done:continue
        name=r['phrase'].split(' ← ')[0];z=re.fullmatch(r'(?:::)?thrust::(\w+)',name)
        if not z or z[1] not in funcs:continue
        op=z[1];group,h,desc=funcs[op];n=int(r['lo']);p=r['path'];bl=r['blob'];args=[];temp='';default_header=header(op,h)
        if not default_header:open_['header resolution required']+=1;continue
        if r['kind']=='C++ 调用的实参':
            ms=direct(cc,bl,n,op)
            if len(ms)>1:
                cand=r['phrase'].partition(' ← (')[2].removesuffix(')');ms=[q for q in ms if re.sub(r'\s+','',q[3])==re.sub(r'\s+','',cand)] or ms
            if len(ms)!=1:open_['ambiguous call']+=1;continue
            a,b,temp,actual,*_=ms[0];args=angle_fields(actual) if actual else []
        else:
            ms=tpl(p,bl,n,op)
            if len(ms)!=1:open_['multiple template positions']+=1;continue
            a,b,temp,tail=ms[0];args=[];actual=''
        ss=lines(cc,bl);ua=r['ua'] or max(1,n-50);ub=r['ub'] or min(len(ss),n+50)
        active=r['test'] or r['before'] or r['scope'];bound=definition_sources(cc,bl,ua,a,[v for v in args if re.fullmatch(r'\w+',v)])
        # Identify an explicit CUDA stream policy separately from generic sys or inferred iterator dispatch.
        first=args[0] if args else '';policy='由迭代器/类型推导或按该固定重载'
        if re.search(r'\.on\(|\bpar(?:_nosync)?\b',first):policy='显式策略 '+first
        elif re.search(r'thrust::(?:host|device|seq|cuda::)',first):policy='显式策略 '+first
        elif re.fullmatch(r'(?i)(?:sys(?:tem)?|policy|exec)',first):
            pp=' '.join(ss[max(0,ua-1):min(n,ua+15)])+' '+' '.join(ss[max(0,n-10):n]);policy='传入 '+first+('（测试自定义分派）' if 'my_system' in pp else '（实际类型由 caller 决定）')
        templateonly=r['kind']=='模板选取/显式参数'
        producer='thrust::'+op;dest=pg+'#thrust-'+op.replace('_','-')
        # Isolating iterator/functor construction is legitimate only when no nested transformation/special policy is hidden.
        form='类型选择，原用途见完整声明' if templateonly else ('策略或 iterator 构造' if group in ('iterator','policy','functional') else '实际算法调用')
        if templateonly or group in ('iterator','policy','functional'):
            status=ROLE
        else:status=READ
        # Preserve the concrete variant when modifying an iterator base/stream/comparator would change the result.
        # Repeated .begin()/.end() access is a named, witnessed range, with the full local operands retained in the dossier.
        sig=(policy,tuple(a for a in args if not re.fullmatch(r'\w+(?:\.(?:c?begin|c?end)\(\))?|(?:thrust::)?(?:host|device)',a)),len(args),temp,form)
        details[op].append((sig,r['repo'],p,bl,n,b,args,temp,active,bound,r['control'],default_header))
        out.append((r['i'],status,dest,cc,rv,p,bl,n,b,op,form,policy,repr(args),temp,active,repr(bound),r['control'],'实际原表达式按该原始算法/迭代器/策略的功能和选取方式核，作用域保留真实输入与消费者。'))
    body=['[实际向量构造与 FindIf](stream-event-and-validation.md#r16-vector-findif) · [Wiki 入口](../../README.md#by-problem)']
    for op,xs in sorted(details.items()):
        cat,h,d=funcs[op];headersrc=xs[0][-1];plans=defaultdict(list)
        for q in xs:plans[q[0]].append(q)
        author='[原接口]('+url(cc,rv,headersrc[0],headersrc[1],headersrc[2])+')'
        rows0=[]
        for sig,vs in plans.items():
            policy,nontrivial,arity,tp,form=sig;z=vs[0];orig=url(cc,rv,z[2],z[4],z[5]);vals=', '.join(z[6]);role=htmlcode(tp) if tp else ('；'.join(htmlcode(a) for a in nontrivial) if nontrivial else '标准容器、局部对象或首尾迭代器')
            rows0.append('| '+form+' | '+htmlcode(policy)+' | '+str(arity)+' | '+role+' | ['+Path(z[2]).name+']('+orig+') |')
        body+=['<a id="thrust-'+op.replace('_','-')+'"></a>','### thrust::'+op,d+' '+author,'<details>\n<summary>按显式策略、实参数与可改变该组检查的对象查看</summary>\n','| 原位置功能 | 执行策略 | 函数实参数 | 特定参数或模板元素 | 对照调用 |\n|---|---|---:|---|---|\n'+'\n'.join(rows0),'</details>']
    outpage(pg,'Thrust 的执行策略、迭代器和结果范围怎样区分','在 CCCL 3.3.2 的固定源码上先辨传的是策略、容器视图，还是实际算法；原始范围、操作对象、显式流与返回值决定测试题的答案。持有同一指针的不同 iterator tag 可以选择不同后端，带副作用的自定义 dispatch 测试还须看本地重载。','\n\n'.join(body))
    patch('programming/cuda-cpp/launch-and-data-movement.md',[('r16-thrust-ranges','### 同一组迭代器传入哪个算法，如何核结果边界\n\n显式策略、按 key 分段、稳定性和返回的尾迭代器会改变判断。 [查 Thrust 的范围与参数](iterator-arguments-and-policy.md)')])
    dump('r16_b2_thrust_members.tsv.gz','member status primary repo revision path blob first last actual_symbol role policy native_arguments template_arguments caller bound_operands control reason',out);print('thrust',len(out),len(details),open_)
if __name__=='__main__':run()
