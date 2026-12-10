from r15_b_common import *
from r15_b_assert import url,source,area
from r15_b_bindings import RROLE,format_value
from r03_b_source import valid_license
from collections import defaultdict
import bisect
def run():
 good={(r['repo'],r['path']):r['license'] for _,r in rows('r11_a_source_files.tsv.gz')};named={};g=defaultdict(list);out={}
 for i,r in rows('r03_b_sm103_tests.tsv'):named[r['path'],r['start']]=i-1
 for _,r in rows('r15_b_members.tsv.gz'):
  if r['kind']!='test declaration' or not r['primary']:continue
  i=r['member'];p=r['path'];ln=r['line'];loc=(r['repo'],p)
  if not ln.isdigit() or not valid_license(good.get(loc,'')):out[i]=('待核：无逐文件权源或记录位置','');continue
  if '/prs/' in p:out[i]=('排除第三方 PR 摘录原载','');continue
  if (p,ln) in named and r['repo']=='reference-projects/cutlass':out[i]=('同一 SM103 测试体、实参/runner 已写',CPP.replace('b300-blockscaled-gemm-layout','sm103-unit-test-configurations')+'#test-'+str(named[p,ln]));continue
  g[(p,r['blob'])].append((i,r['repo'],int(ln),r['normalized']))
 packs=defaultdict(list)
 for (path,bl),rr in g.items():
  first=rr[0];repo=first[1];ll=source(repo,bl);unique=defaultdict(list)
  for i,ri,n,v in rr:unique[n].append((i,ri,v))
  ss=sorted(unique);arch,cat=area(path,repo)
  for j,n in enumerate(ss):
   items=unique[n];loc=ll[n-1];term=items[0][2].split('；')[0].removeprefix('测试实例 ').strip()
   if not re.search(r'\b(?:TEST\w*|TYPED_TEST\w*|CUTLASS_TEST_\w+|CUB_TEST\w*|void\s+test_\w+|def\s+test_\w+)\s*\(',loc):
    for i,_,v in items:out[i]=('待核：归档行含测试名字但未恢复被选中的测试体','')
    continue
   end=ss[j+1]-1 if j+1<len(ss) else len(ll);end=min(n+420,end)
   lines=[];level=0;hit=False
   for l in ll[n-1:end]:
    l=re.sub(r'//.*$','',l)
    if not l.strip():continue
    lines.append(l);level+=l.count('{')-l.count('}');hit|='{' in l
    if hit and level<=0:break
   body=' '.join(' '.join(lines).split());is_std=('/libcudacxx/std/' in path or path.startswith('libcudacxx/include/cuda/std/'))
   if is_std and not re.search(r'(?:__CUDA_ARCH__|__shared__|thread_scope|threadIdx|atomic_ref|cudaMalloc|__global__|__syncthreads)',body):
    for i,*_ in items:out[i]=('排除：此测试体只定义标准库语言/类型一致性，未给 GPU 专属形状、存储空间或执行条件','')
    continue
   numerals=[]
   for name,ex in re.findall(r'\b(?:using\s+|constexpr\s+(?:int|auto)\s+)([a-zA-Z_]\w*)\s*=\s*([^;]+);',body):
    key=RROLE.get(name)
    if name.startswith(('Align','kAlign')):key=name+' 的元素对齐'
    if not key or len(ex)>120 or ex.strip().startswith(('typename','decltype','cutlass::gemm::kernel::GemmUniversal<')):continue
    numerals.append(key+' '+format_value(ex))
   paths=re.findall(r'\b(?:test::[\w:]+::)?(TestAll\w*|TestSmall\w*|Testbed\w*::run\w*|testbed\.run\w*|test_bed\.run\w*|test\.run\w*)\s*(?:<([\w:, <:>]+?)>)?\s*\(([^();]{0,160})\)',body)
   asserts=re.findall(r'\b(EXPECT_TRUE|ASSERT_TRUE|EXPECT_FALSE|EXPECT_EQ|EXPECT_NEAR|ASSERT_EQ|ASSERT_NEAR|CUTE_STATIC_ASSERT_V)\s*\(',body)
   if not paths and not numerals:
    for i,*_ in items:out[i]=('待核：测试含独立检查，尚需还原本体输入/预期或识别为通用宿主','')
    continue
   runinfo='；'.join(code(x)+((' 以 '+code(y)+' 实例化') if y else '')+('，实参 '+code(z) if z else '') for x,y,z in dict.fromkeys(paths))
   yes=bool(re.search(r'EXPECT_TRUE\s*\(\s*(?:pass|testbed\.run|test_bed\.run|test::|test\.run)',body))
   actual='；'.join(dict.fromkeys(numerals))+'。' if numerals else ''
   if runinfo:actual+=' 测试调用 '+runinfo+'。'
   if yes:actual+=' 驱动的布尔结果必须为真。'
   elif asserts:actual+=' 使用的检查操作为 '+', '.join(dict.fromkeys(asserts))+'。'
   if not actual.strip('.。 '):continue
   packs[arch,cat].append((term,n,actual,bl,path,repo,items))
 for (arch,cat),gs in packs.items():
  parent=CUDA+'#validation';groups=defaultdict(list)
  for term,n,txt,bl,path,repo,its in gs:groups[term,txt,path,bl,n].extend((i,ri,n) for i,ri,_ in its)
  batches=sorted(groups)
  for j,batch in enumerate(chunks(batches,100),1):
   pg='programming/cuda-cpp/'+arch+'-'+cat+'-test-inputs'+('-'+str(j) if len(batches)>100 else '')+'.md';o=[]
   for k in batch:
    term,txt,path,bl,n=k;its=groups[k];i,ri,_=its[0];a='case-'+sh('|'.join(map(str,k)))[:13]
    o.append(region(pg,a)+' **'+code(term)+'**。'+txt+' [输入及测试体]('+url(ri,path,n)+')')
    for i,_,_ in its:out[i]=('原测试体的类型/形状、驱动或校验；不作为目标机已执行',pg+'#'+a)
   page(pg,arch.upper()+' '+cat+' · 测试定义要求哪些输入'+('（'+str(j)+'）' if len(batches)>100 else ''),'测试名称只用于找到原件，参数从测试体的类型或初始化恢复。遇到失败先对同一个实例的输入、布局、阶段数和驱动。以下是测试定义，运行状态须由同版本测试日志另证。','\n\n'.join(o),parent);sub(parent,link(parent,pg,arch.upper()+' '+cat+' 测试参数'+('（'+str(j)+'）' if len(batches)>100 else ''))+'。')
 dump('r15_b_test_cases.tsv.gz','member disposition primary',([i,*r] for i,r in sorted(out.items(),key=lambda x:int(x[0]))))
if __name__=='__main__':run()
