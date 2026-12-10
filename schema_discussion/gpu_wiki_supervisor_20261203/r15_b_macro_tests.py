from r15_b_common import *
from r15_b_assert import url,source,area
from r15_b_bindings import format_value
def run():
 ids={r['member'] for _,r in rows('r15_b_reconciliation.tsv.gz') if r['state']=='需继续判读'};g=defaultdict(list);out={}
 for _,r in rows('r15_b_members.tsv.gz'):
  i=r['member']
  if i in ids and r['kind']=='测试/运行检验片段' and r['normalized'].startswith(('CUTLASS_TEST_', 'TYPED_TEST', 'TEST_P', 'TEST_F')) and r['line'].isdigit():g[r['blob'],r['path']].append((i,r['repo'],int(r['line']),r['normalized'].split('；')[-1].split(', {')[0].strip()))
 packs=defaultdict(dict)
 for (bl,p),rr in g.items():
  repo=rr[0][1];ll=source(repo,bl);unique=defaultdict(list)
  for i,r,n,t in rr:unique[n,t].append((i,r))
  for (n,t),items in unique.items():
   ss=[];level=0;start=False
   for l in ll[n-1:n+600]:
    if start and re.match(r'^\s*(?:TEST|TYPED_TEST|CUTLASS_TEST_L\d+)\s*\(',l) and level<=1:break
    l=l.split('//')[0].strip();ss.append(l);level+=l.count('{')-l.count('}');start|='{' in l
    if start and level<=0:break
   txt=' '.join(' '.join(ss).split());msgs=[];shape=list(dict.fromkeys(re.findall(r'(?:GemmShape|Shape)\s*<\s*(\d+\s*,\s*\d+\s*,\s*\d+)\s*>',txt)))
   aliases=dict(re.findall(r'\busing\s+(\w+)\s*=\s*([\w:]+)\s*;',txt));nums=[(a,b) for a,b in re.findall(r'\b(?:int\s+const|const\s+int|constexpr\s+(?:int|auto)|static\s+int\s+const)\s+(\w+)\s*=\s*([^;]+?)\s*;',txt) if len(b)<60]
   if 'Source' in aliases and 'Destination' in aliases:msgs.append('数值转换从 '+format_value(aliases['Source'])+' 到 '+format_value(aliases['Destination'])+'，由转换测试驱动在目标元素类型上比较')
   if shape:msgs.append('模板实例中的 M/N/K 形状为 '+', '.join(sh.replace(', ','×').replace(',','×') for sh in shape)+'（按源码出现顺序）')
   lay=list(dict.fromkeys(re.findall(r'cutlass::layout::(RowMajor\w*|ColumnMajor\w*|TensorN\w+)',txt)))
   if lay:msgs.append('参与的存储布局包括 '+', '.join(code(k) for k in lay))
   types=list(dict.fromkeys(re.findall(r'(?:cutlass::)?(?<![\w:])(float_e\dm\d_t|float_ue\dm\d_t|half_t|bfloat16_t|tfloat32_t|u?int(?:4b|8|16|32|64)_t|float|double)\b',txt)))
   if types and len(types)<13:msgs.append('测试体实际使用的元素/中间表示为 '+', '.join(code(k) for k in types))
   if nums:msgs.append('固定的参数 '+', '.join(code(a)+'='+format_value(b) for a,b in nums))
   if (m:=re.search(r'\b(?:problem_size|problem_shape|problem)\s*[({]([\d\s,]+)[)}]',txt)):msgs.append('送入驱动的问题形状为 '+code(m[1]))
   fns=list(dict.fromkeys(re.findall(r'\b((?:[\w:]+::)?(?:run_test|TestAll\w*|TestSmall\w*|\w+_kernel_test|test_[\w]+|run))\s*(?:<|\()',txt)));cls=list(dict.fromkeys(re.findall(r'\b(?:[\w:]+::)?(Testbed\w*|DefaultMmaCore|BatchedGemmCoord|NumericConverter\w*|MmaTensorOp\w*)\s*<',txt)))
   checks=list(dict.fromkeys(re.findall(r'(?:EXPECT_|ASSERT_)(?:EQ|NEAR|TRUE|FALSE|GT|LE|NE)\b',txt)))
   if cls:msgs.append('使用的专门测试/构造类型为 '+', '.join(code(x) for x in cls))
   if fns:msgs.append('以 '+', '.join(code(x) for x in fns if x!='run')+' 驱动比较' if any(x!='run' for x in fns) else '实例通过 run() 启动测试驱动')
   if checks:msgs.append('检查方式为 '+', '.join(code(x) for x in checks))
   if len(msgs)<2:
    if all(x in txt for x in ['using','EXPECT_TRUE']) and 'sm' not in p:out.update({i:('待核：未还原真实 GPU 输入和结果性质','') for i,_ in items})
    else:out.update({i:('待核：定义必须沿测试输入、预期及被调对象进一步检查','') for i,_ in items})
    continue
   arch,cat=area(p,repo);packs[arch,cat].setdefault((t,'；'.join(msgs),bl,p,n),[]).extend(items)
 for (arch,cat),gg in packs.items():
  par=CUDA+'#validation'
  for j,batch in enumerate(chunks(sorted(gg.items()),85),1):
   pg='programming/cuda-cpp/'+arch+'-'+cat+'-macro-test-cases'+('-'+str(j) if len(gg)>85 else '')+'.md';o=[]
   for (term,msg,bl,p,n),items in batch:
    sid='test-'+sh(bl+p+str(n))[:14];o.append(region(pg,sid)+' **'+code(term)+'**。'+msg+'。 [原测试体]('+url(items[0][1],p,n)+')')
    for i,r in items:out[i]=('已写：实际测试体的形状、类型、驱动及预期',pg+'#'+sid)
   page(pg,arch.upper()+' '+cat+' · 测试驱动与形状'+('（'+str(j)+'）' if len(gg)>85 else ''),'先确认测试驱动的形状、布局和类型。合成参数证明本体要求怎样调用与比较；实际在卡上跑通需要同版日志。','\n\n'.join(o),par);sub(par,link(par,pg,arch.upper()+' '+cat+' 测试驱动'+('（'+str(j)+'）' if len(gg)>85 else ''))+'。')
 dump('r15_b_macro_tests.tsv.gz','member disposition primary',([i,*v]for i,v in sorted(out.items(),key=lambda z:int(z[0]))))
if __name__=='__main__':run()
