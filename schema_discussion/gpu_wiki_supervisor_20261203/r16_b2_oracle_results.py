from r16_b2_condense_results import *
def run():
    n='validation-predicates-and-expected-results';old=preserve(n);rs=defaultdict(list)
    for r in records('r16_b2_check_members.tsv.gz'):
        if r['primary']:rs[r['primary'].partition('#')[2]].append(r)
    proof=[];counts=Counter()
    def block(m):
        source=m[0].splitlines();start=next(i for i,x in enumerate(source) if x.startswith('| '));head=source[:start];detail=defaultdict(list);out=[]
        for line in source[start+2:]:
            mm=row_id.match(line)
            if not mm:continue
            a=mm[2];cols=line.split(' | ');args=ast.literal_eval(rs[a][0]['operands']);macro=rs[a][0]['macro'];vals=' '.join(args);syms=set(re.findall(r'\b\w+\b',vals));te=html.unescape(re.sub('<[^>]*>','',cols[2]))
            if macro in ('ASSERT_EQUAL','ASSERT_EQUAL_QUIET','ASSERT_EQ','EXPECT_EQ') and len(args)==2 and 'discard_iterator' in te and any('result' in x for x in args):
                form='所验证的是 discard_iterator 推进后的逻辑位置；discard 输出不保留逐元素结果。'
            elif macro in ('EXPECT_EQ','ASSERT_EQ','ASSERT_EQUAL','CUDAX_REQUIRE','assert','EXPECT_TRUE') and ('cudaSuccess' in vals or 'cutlass::Status::kSuccess' in vals):
                form='比较提交或运行函数返回的状态；该条件没有比较输出 tensor 的值。'
            elif macro in ('EXPECT_TRUE','ASSERT_TRUE') and len(args)==1 and re.search(r'Test(All|Small)',vals):
                form='要求具体 Test 驱动返回真；驱动可实现性、资源跳过与数值 oracle 必须沿它的实现区分。'
            elif 'NEAR' in macro and len(args)==3:
                form='绝对容差由第三个实参给出；比较的值和容差同列保留。'
            elif macro in ('ASSERT_EQUAL','ASSERT_EQUAL_QUIET','ASSERT_EQ','EXPECT_EQ') and len(args)==2 and any(re.search(r'\.end\(\)|\.begin\(\)',x) for x in args):
                form='比较返回迭代器与给定端点或偏移。即便位置正确，数据内容也要另作检查。'
            elif macro in ('static_assert','CUTE_STATIC_ASSERT_V','CUTE_STATIC_ASSERT') and re.search(r'is_same(?:_v)?\s*<',vals):
                form='固定实例的类型相等断言在编译期求值；实例化失败会在设备执行之前被发现。'
            elif len(args)==2 and {args[0],args[1]} in ({'h_result','d_result'},{'h_data','d_data'},{'h_output','d_output'}):
                form='比较宿主侧和设备侧的对应结果；是元素数组、标量或返回迭代器，要按下面写出的生产者和类型判别。'
            else:form=''
            if form:counts[form]+=1;proof.append((a,macro,repr(args),form,len(rs[a])))
            detail[form,cols[2]].append(a);out.append((a,cols,form))
        shared={};pieces=[]
        for (form,ctx),names in detail.items():
            if len(names)>2 and len(ctx)>115:
                tag='expect-setup-'+hash_text(ctx+form+out[0][0])[:14];shared[form,ctx]=tag
                pieces.append('<a id="'+tag+'"></a>\n\n'+ctx)
        phrases={f:'oracle-'+hash_text(f)[:12] for f in dict.fromkeys(x[2] for x in out) if f}
        for f,t in phrases.items():
            # Same general distinction may occur in several test categories. Anchor within this conditional table only.
            phrases[f]=t+'-'+hash_text(out[0][0])[:5];head+=['<a id="'+phrases[f]+'"></a>\n\n'+f,'']
        tab=['| 检查 | 预期的值或谓词 | 生效条件、输入与所验证的结果 | 原件 |','|---|---|---|---|']
        for a,c,f in out:
            if (f,c[2]) in shared:c[2]='[同一输入与控制条件](#'+shared[f,c[2]]+')'
            if f:c[2]+=' · [验收含义](#'+phrases[f]+')'
            tab.append(' | '.join(c))
        return '\n'.join(head+tab+['']+pieces+['','</details>'])
    updated=re.sub(r'<details>.*?</details>',block,old,flags=re.S);write(n,updated)
    dump('r16_b2_oracle_result_controls.tsv.gz','anchor macro original_operands reader_result physical_witnesses',proof)
    print('distinct scoped oracles',len(proof),len(counts),len(old.encode()),len(updated.encode()))
if __name__=='__main__':run()
