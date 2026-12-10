"""Identify only real test-input sweeps whose complete executable body is identical after varying named tile dimensions."""
from r15_b_publish_core import *
from r15_b_assert import source
from r03_b_source import valid_license
from bisect import bisect_right
import re
shape_name=r'(?:MmaTileShape(?:_MNK)?|ClusterShape(?:_MNK)?|Thread[Bb]lockShape|WarpShape|TileShape(?:_MNK)?|CtaShape_MNK)'
shape=re.compile(r'\busing\s+('+shape_name+r')\s*=\s*((?:(?:cute|cutlass|gemm)::)*(?:Shape|GemmShape)\s*<\s*_?\d+\s*,\s*_?\d+\s*,\s*_?\d+\s*>\s*);')
test=re.compile(r'^\s*(TEST(?:_F|_P)?|TYPED_TEST(?:_P)?|CUTLASS_TEST_L\d+)\s*\(\s*([A-Za-z0-9_:]+)\s*,\s*([A-Za-z0-9_]+)')
relevant={'编译期类型绑定','配置常量','编译期类型门类','显式特化参数','测试/运行检验片段','test declaration'}
def run():
 rights={(r['repo'],r['path']):r['license'] for _,r in rows('r11_a_source_files.tsv.gz')};pick=defaultdict(list)
 for _,r in rows('r15_b_members.tsv.gz'):
  if r['kind']not in relevant or not r['primary'] or not r['line'].isdigit() or not re.search(r'(?:^|/)test/unit/(?:gemm|conv)/',r['path']) or not valid_license(rights.get((r['repo'],r['path']),''))or '/prs/'in r['path']:continue
  pick[r['blob'],r['path']].append((r['member'],r['repo'],int(r['line']),r['kind'],r['normalized']))
 groups=defaultdict(list);seen=set()
 for (bl,path),rows0 in pick.items():
  repo=rows0[0][1];ls=source(repo,bl);starts=[];cases=[]
  for j,l in enumerate(ls):
   if not (m:=test.match(l)):continue
   # Keep the concrete test suite and driver. Strip only the GoogleTest name and the explicitly captured positive geometry constants.
   body=[];level=0;opened=False
   for k in range(j,min(len(ls),j+420)):
    line=ls[k].split('//')[0];body.append(line);level+=line.count('{')-line.count('}');opened|='{'in line
    if opened and level<=0:break
   if not opened or level!=0:continue
   text0=' '.join(re.sub(r'/\*.*?\*/',' ',' '.join(body),flags=re.S).split())
   if len(text0)>22000 or not re.search(r'(TestSmall|TestAll\w*|[Tt]estbed\w*|run_and_validate)',text0):continue
   matches=list(shape.finditer(text0))
   if not matches or re.search(r'EXPECT_(?:DEATH|THROW)|ASSERT_(?:DEATH|THROW)|EXPECT_FALSE|can_implement\s*\(|cudaError',text0):continue
   vals=tuple((x[1],tuple(map(int,re.findall(r'\d+',x[2]))))for x in matches)
   norm0=re.sub(r'^(TEST(?:_F|_P)?|TYPED_TEST(?:_P)?|CUTLASS_TEST_L\d+)\s*\(\s*([A-Za-z0-9_:]+)\s*,\s*([A-Za-z0-9_]+)',lambda z:z[1]+'('+z[2]+',INSTANCE',text0,count=1)
   norm0=shape.sub(lambda z:'using '+z[1]+'=GEOMETRY<'+z[1]+'>;',norm0)
   signature=sh(norm0);starts.append(j+1);cases.append((j+1,k+1,m[2],m[3],signature,vals))
  for i,ri,n,kind,val in rows0:
   z=bisect_right(starts,n)-1
   if z<0:continue
   lo,hi,suite,nm,signature,vals=cases[z]
   if n>hi:continue
   # A direct assertion, shape-support check, or arbitrary instantiation is not closed by the fixture's name/body normalization.
   if kind=='测试/运行检验片段' and not(val.partition('；')[0] in ('TEST_F','TEST_P','TYPED_TEST','CUTLASS_TEST_L0','CUTLASS_TEST_L1','CUTLASS_TEST_L2')and n==lo):continue
   if kind in ('显式特化参数','配置常量') and not re.search(r'\b(?:constexpr|static\s+int\s+const)',ls[n-1]):continue
   groups[signature].append((i,ri,path,bl,n,kind,val,lo,hi,suite,nm,vals))
 cohorts=[];members=[]
 for sig,rs in groups.items():
  distinct={r[-1]for r in rs};instances={(r[3],r[7],r[-2])for r in rs}
  if len(distinct)<2:continue
  roles={r[5] for r in rs};inputs=next(iter(rs));label=inputs[9]
  for old in rs:
   i,repo,p,bl,n,k,val,lo,hi,suite,nm,geom=old
   members.append([i,sig,repo,p,bl,n,k,val,suite,nm,lo,hi,str(geom),'programming/cute-cpp/selecting-a-collective.md#sweep-fixture'])
  cohorts.append((sig,label,len(instances),len(distinct),len(rs),len(roles)))
 dump('r15_b_release_fixture_members.tsv.gz','member normalized_body_sha repo path blob line kind selected_expression suite case_name start end actual_geometry reader_method',members)
 dump('r15_b_release_fixture_clusters.tsv','control_body_sha suite source_instances distinct_actual_geometries field_locations field_roles',cohorts)
 p='programming/cute-cpp/selecting-a-collective.md';a='sweep-fixture'
 rep=next((rs for sig,rs in sorted(groups.items(),key=lambda z:-len(z[1]))if len({r[-1]for r in rs})>1),None)
 assert rep
 a0=rep[0];b0=next(z for z in rep if z[-1]!=a0[-1])
 show=lambda z:', '.join(nm+'='+('×'.join(map(str,v)))for nm,v in z[-1])
 reading='在同一 suite 内，只有先比较整个测试体才能把登记分成“同一个测试的输入变化”和“确实换了技术合同”。本次对齐时只允许替换 test case 名及显式的 tile/cluster 三元整数；其余源码、元素/布局、调度和 oracle 均须一致。源例 '+code(a0[9])+' 中，'+code(show(a0))+' 与 '+code(show(b0))+' 仍运行同一类验证。两个实例都保留在原位置，不能把它们解读成连续范围内所有尺寸都已通过。若原测试还改了 dtype、epilogue、预期错误、scale vector 或 warp/CTA 参与协议，就不是这项等价关系。'+orig(a0[1],a0[2],a0[7],a0[8],'第一份完整用例')+' · '+orig(b0[1],b0[2],b0[7],b0[8],'对照用例')
 append(p,add(p,a,'改变 tile 后，是换了输入还是换了验证合同',reading));print(len(cohorts),len(members))
if __name__=='__main__':run()
