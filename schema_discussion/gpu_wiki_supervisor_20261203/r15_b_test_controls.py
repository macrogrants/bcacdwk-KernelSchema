from r15_b_common import *
from r15_b_assert import source,url,area,explain
from r15_b_calls import cpp_call
from r03_b_source import valid_license
def run():
 pending={r['member']for _,r in rows('r15_b_test_bodies.tsv.gz')if not r['primary']};gr=defaultdict(list);out={};pgs=defaultdict(dict)
 for _,r in rows('r15_b_members.tsv.gz'):
  if r['member'] in pending:gr[r['blob'],r['path'],int(r['line'])].append((r['member'],r['repo'],r['scope'],r['normalized']))
 for (bl,path,n),rs in gr.items():
  repo=rs[0][1];scope=rs[0][2];tname=rs[0][3].removeprefix('测试实例 ').split('；')[0];ls=source(repo,bl);body=[];level=0;hit=False
  for ix,l in enumerate(ls[n-1:n+500]):
   line=l.split('//')[0].strip()
   if ix and not hit and re.match(r'(?:TYPED_TEST|TEST|CUTLASS_TEST_L\d)',line):break
   body.append(line);level+=line.count('{')-line.count('}');hit|='{' in line
   if hit and level<=0:break
  txt=' '.join(' '.join(body).split());ms=[]
  if ('FakeReal' in txt or 'FakeComplex' in txt) or ('test/gtest' in path and 'VRAM_SEG' not in txt and re.search(r'DRAM_SEG|OBJ_SEG|FILE_SEG|std::tuple|mock',txt)) or re.search(r'test_level|cutlass_unit_test\.h',path):
   for i,*_ in rs:out[i]=('排除：此测试体只覆盖通用 C++ 可扩展数类型、无 GPU 存储的测试传输或测试框架开关，实际设备合同另证','')
   continue
  if m:=re.search(r'emit_test\s*<\s*(\d+)\s*>',txt):ms.append('VectorArrayConverterTest 将向量长度设为 '+m[1]+' 个元素，并用同一 fixture 的 Source/Destination 组合驱动转换；不能把该长度当成对所有 dtype 的实测向量宽度。')
  if m:=re.search(r'Functional_(\w+)_f16xN\s*<\s*(\d+)\s*>',txt):ms.append('该半精度向量测试在 '+m[2]+' 个元素上检查 '+code(m[1])+'，可用非向量宽度整数倍的长度检验尾部处理。')
  shape=re.findall(r'\b(?:int|Index|size_t|constexpr int)\s+(row|column|n_size|h_size|w_size|c_size|[A-Za-z_]\w*(?:[Ss]ize|[Cc]ount))\s*=\s*(\d+)\s*;',txt)
  if shape:ms.append('固定输入 '+', '.join(code(k)+'='+b for k,b in shape)+'。')
  if 'run_and_validate' in txt:
   dt=list(dict.fromkeys(re.findall(r'run_and_validate\s*<\s*([\w:]+)\s*>',txt)));layout=re.findall(r'(?:Shape|Stride)\s*<([^<>]{1,60})>',txt);ms.append('以 '+', '.join(code(v)for v in dt)+' 在 shared/global 布局间执行并验证；源例的维度或步幅为 '+', '.join(code(v)for v in dict.fromkeys(layout))+'。')
  if 'make_layout' in txt and 'compact_' in txt:ms.append('CuTe 对该维度树求紧凑 stride。长度为一的 mode 可不改变偏移，实际 mode 与嵌套结构按下面各个断言比较。')
  if 'composition' in txt and 'make_layout' in txt:ms.append('组合两份 CuTe 布局后按原 domain 检查坐标到偏移的映射。')
  if 'complement' in txt and 'layout' in txt.lower():ms.append('用补布局填入原映射未覆盖的坐标；检查与原布局组合后的覆盖与有无重叠。')
  if 'inverse' in txt and 'layout' in txt.lower():ms.append('逆映射在该例选择的 domain 内必须与原布局相容，分别核左、右复合的方向。')
  conds=[]
  for ix,l in enumerate(body):
   for fn in ('static_assert','CUTE_STATIC_ASSERT_V','EXPECT_EQ','EXPECT_NE','EXPECT_TRUE','EXPECT_FALSE','EXPECT_NEAR','ASSERT_EQ','assert'):
    if fn not in l:continue
    call=cpp_call(body,ix+1,fn)
    if call and call[0]:
     aa=call[0]
     if fn in ('static_assert','CUTE_STATIC_ASSERT_V','assert','EXPECT_TRUE','EXPECT_FALSE'):
      exp=aa[0]
      if len(exp)<140 and exp not in ('true','false','pass','passed'):
       cond=explain(exp) or ('要求 '+code(exp)+' 成立' if fn!='EXPECT_FALSE' else '要求 '+code(exp)+' 为假')
       conds.append(cond)
     elif len(aa)>=2 and max(len(v)for v in aa)<100:conds.append(('允许绝对误差 '+code(aa[2])+' 比较 ' if fn=='EXPECT_NEAR' and len(aa)>2 else '核两值不相等 ' if fn=='EXPECT_NE' else '核两值相等 ')+code(aa[0])+' 和 '+code(aa[1]))
  if conds:ms.append('该测试的具体谓词为 '+'；'.join(dict.fromkeys(conds))+'。')
  if not ms:
   us=' '.join(body[1:]);calls=re.findall(r'\b((?:\w+::)*[\w]*(?:[Tt]est|[Vv]alidate|[Rr]un)[\w]*)\s*<\s*([\w:,<> \-]+?)>\s*\(',us)
   if calls:ms.append('驱动针对下列实参分别实例化：'+'；'.join(code(a)+' 取 '+code(b)for a,b in calls)+'。')
  if not ms:
   for i,*_ in rs:out[i]=('待核：这份测试体仍缺可独立回答的输入及判定，不以名称代替','')
   continue
  arch,cat=area(path,repo);key=(tname,' '.join(ms),bl,path,n);pgs[arch,cat].setdefault(key,[]).extend((i,rp)for i,rp,*_ in rs)
 for (arch,cat),gg in pgs.items():
  par=CUDA+'#validation'
  for j,items in enumerate(chunks(sorted(gg.items()),70),1):
   pg='programming/cuda-cpp/'+arch+'-'+cat+'-test-controls'+('-'+str(j) if len(gg)>70 else '')+'.md';o=[]
   for (name,msg,bl,p,n),rs in items:
    sid='check-'+sh(bl+p+str(n)+msg)[:15];o.append(region(pg,sid)+' **'+code(name)+'**。'+msg+' [固定测试及预期]('+url(rs[0][1],p,n)+')')
    for i,repo in rs:out[i]=('已写：由真实测试体复核具体输入与谓词/数值转换',pg+'#'+sid)
   page(pg,arch.upper()+' '+cat+' · 验证的输入与具体预期'+('（'+str(j)+'）'if len(gg)>70 else ''),'这些是原库的测试定义。静态检查、host 测试和设备执行日志分开解释；不把测试名所含参数当作实测。','\n\n'.join(o),par);sub(par,link(par,pg,real_title(pg))+'。')
 dump('r15_b_test_controls.tsv.gz','member disposition primary',([i,*v]for i,v in sorted(out.items(),key=lambda z:int(z[0]))))
if __name__=='__main__':run()
