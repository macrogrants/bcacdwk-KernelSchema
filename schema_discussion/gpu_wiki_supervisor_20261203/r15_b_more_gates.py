from r15_b_common import *
from r15_b_assert import source,url,explain,area
from r15_b_syntax import cpp,enclosing,tx
from r03_b_source import valid_license
from bs4 import BeautifulSoup
import functools
def leaf(s):
 s=re.sub(r'/\*.*?\*/','',s).strip();known=explain(s)
 if known:return known
 x=s.replace('::cuda::std::','').replace('cuda::std::','').replace('cute::','')
 pred=re.fullmatch(r'(?:[\w:]+::)?([\w]+?)(?:_v)?\s*<(.*)>\s*(?:::value|\(\)|\{\})?',x)
 if pred:
  k,param=pred.groups()
  if param.count('>')!=param.count('<') or '||' in param or '&&' in param:return None
  meanings={'is_constant':'模板的类型与编译期常量须通过匹配测试','is_unsigned':'要求无符号整数','is_signed':'要求有符号类型','is_sparse_ptr':'迭代器须采用所需的稀疏指针表示','is_congruent':'两个层级形状的 mode 必须相容','is_empty':'类型没有实例数据成员','is_base_of':'前者必须是后者的基类型','is_same':'两个类型必须相同','same_as':'两个类型必须相同','is_convertible':'前者必须可转换到后者','is_default_constructible':'须有可用的默认构造','is_trivially_copyable':'类型须能按字节作平凡复制','is_trivially_copy_constructible':'须可平凡复制构造','is_integral':'要求整数类型','HasIterCategory':'迭代器须公开类别','IsDefaultFusionOp':'要求默认融合算子','__always_false':'该模板分支在实例化时直接拒绝','__has_random_access_traversal':'迭代器须支持随机访问','is_matching_buffer':'要求输入和缓冲区匹配','is_variable_length':'采用变长表示','is_floating_point':'要求浮点类型','is_default_fusion':'要求默认融合策略'}
  if k in meanings:return meanings[k]+'；实际模板参数 '+code(param)
  return '编译期类型判定 '+code(k)+' 必须对 '+code(param)+' 成立'
 fn=re.fullmatch(r'(?:[\w:]+::)?([\w]+)\s*\((.*)\)',x)
 if fn:
  k,param=fn.groups();means={'compatible':'维度可以按该方向对应','ispow2':'取值须是 2 的幂','uses_universal_transposition':'选择通用转置模式','noexcept':'该表达式须保证不抛出异常','is_auto_instr_selection_policy':'选择自动指令策略','is_matching_buffer':'缓冲区和输入必须相容','is_single_bit':'只允许一个二进制位为一','is_f4f6f8_input':'输入属于 FP4/FP6/FP8 混合家族','is_non_f4f6f8_input':'输入属于其他家族'}
  if k in ('test','test_evil','test_all','run_test'):return None
  return (means.get(k) or ('调用判定 '+code(k)+' 的结果须为真'))+('；判定实参 '+code(param) if param else '')
 return None
def readnode(n):
 raw=tx(n)
 if n.type=='parenthesized_expression' and len(n.named_children)==1:return readnode(n.named_children[0])
 if n.type=='string_literal':return '此断言仅把非空字符串作为布尔条件，字符串地址转为真；其中的诊断文字本身没有阻止实例化'
 if n.type=='unary_expression':
  z=n.child_by_field_name('argument') or (n.named_children[-1] if n.named_children else None)
  if z and n.children[0].text in (b'!',b'not'):
   val=readnode(z)
   return ('排除以下情形（'+val+'）') if val else None
 if n.type=='binary_expression':
  l=n.child_by_field_name('left');r=n.child_by_field_name('right');op=n.child_by_field_name('operator')
  if l and r and op:
   opr=tx(op)
   if opr in ('&&','and','||','or','^'):
    a,b=readnode(l),readnode(r)
    if a and b:return ('（'+a+'）'+({'&&':'且','and':'且','||':'或','or':'或','^':'与此项恰有一项成立：'}[opr])+'（'+b+'）')
   if opr in ('==','!=','>','<','>=','<='):
    return code(tx(l))+{'==':' 取值等于 ','!=':' 取值不同于 ','>':' 取值大于 ','<':' 取值小于 ','>=':' 取值至少为 ','<=':' 取值至多为 '}[opr]+code(tx(r))
 if n.type=='fold_expression':return '参数包中的元素按折叠运算逐项检查 '+code(raw)
 return leaf(raw)
def item(repo,bl,n):
 t,ls=cpp(repo,bl);line=ls[n-1];regex=re.search(rb'(?:static_assert|CUTE_STATIC_ASSERT(?:_V)?|_CCCL_STATIC_ASSERT)\s*\(',line)
 if not regex:return None,None
 col=regex.start();node=t.root_node.descendant_for_point_range((n-1,col),(n-1,col))
 for _ in range(12):
  if not node:return None,None
  if node.type=='static_assert_declaration':break
  if node.type=='call_expression' and node.child_by_field_name('function') is not None and 'ASSERT' in tx(node.child_by_field_name('function')):break
  node=node.parent
 else:return None,None
 arg=node.child_by_field_name('condition')
 if arg is None:
  args=node.child_by_field_name('arguments')
  if args is not None and args.named_children:arg=args.named_children[0]
 return (arg,readnode(arg)) if arg is not None else (None,None)
def run():
 mappings={};dox=dict(rows('r03_b_doxygen_facts.tsv.gz'));aux=defaultdict(list)
 for _,r in rows('r15_b_members.tsv.gz'):
  if r['input']=='r03_b_doxygen_facts.tsv.gz':mappings[r['member']]=dox[int(r['physical'])]
 old=list(rows('r15_b_assertions.tsv.gz'));out={};cases=defaultdict(dict)
 for _,r in old:
  if '待核' not in r['disposition']:continue
  i=r['member'];p=r['path'];repo=r['repo'];bl=r['blob'];ln=r['line']
  if not p and i in mappings:
   z=mappings[i];p=z['generated_source_path'];bl=z['doc_blob'];ln=z['source_line_anchor'];x=z['value'].removeprefix('该实例通过编译的必要断言 ');u=url(repo,p,1).split('#')[0]+'#'+ln
   if x=='[complex expression; see original]':
    tag=BeautifulSoup('\n'.join(source(repo,bl)),'html.parser').find(id=ln)
    if tag is not None:x=tag.parent.get_text(' ',strip=True)
   msg=leaf(x);sc=z['conditions'].split(' / ')[0];cond='旧版生成头的源码视图';arch,cat=area(p,repo)
   if not msg:out[i]=('待核：旧 Doxygen 专用表达式缺可验证的重述','');continue
  else:
   if not p or not ln.isdigit():continue
   n=int(ln);arg,msg=item(repo,bl,n);line=' '.join(source(repo,bl)[n-1:n+4]);u=url(repo,p,n)
   if re.search(r'^\s*#\s*define\b',source(repo,bl)[n-1]):
    out[i]=('排除：此行定义断言宏的语法，本行没有选中特定 GPU 实例','');continue
   hosttraits=(re.search(r'(?:iterator|utility|type_traits|concepts|mdspan|span|tuple|execution|functional|algorithms|ranges|optional)',p,re.I) and re.search(r'(?:noexcept|std::|[Ii]ter|constructible|tuple|declval|test\(|test_evil\(|__queryable_with|__is_sender|trivially|sizeof)',line))
   if hosttraits and not re.search(r'threadIdx|__shared__|thread_scope_|__CUDA_ARCH__|cudaMalloc|device_ptr|device_system|global_memory|shared_mem',line):
    out[i]=('排除：具体表达式是迭代器/通用类型、对象构造、异常或 C++ 调度概念一致性；未含设备资源/执行条件','');continue
   if not msg:
    if arg is None:out[i]=('待核：源级宏形式或条件尚未完整解析','');continue
    x=tx(arg)
    if len(x)>110 or any(s in x for s in ('...','[&]','[]','return')):out[i]=('待核：复合谓词需原函数解释，不能仅靠语法宣告技术合同','');continue
    if x in ('test()','test_evil()'):out[i]=('待核：编译期驱动的输入/预期必须回测试函数','');continue
    msg='此特化执行编译期谓词 '+code(x)+'，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数'
   sc,cond=enclosing(repo,bl,n);arch,cat=area(p,repo)
  key=(sc,cond,msg,bl,p,ln);cases[arch,cat].setdefault(key,[u,[]])[1].append(i)
 for (arch,cat),gg in cases.items():
  parent=KERN+'#libraries'
  for j,batch in enumerate(chunks(sorted(gg.items()),70),1):
   p='programming/cuda-cpp/'+arch+'-'+cat+'-conditional-types'+('-'+str(j) if len(gg)>70 else '')+'.md';o=[]
   for (sc,cond,msg,bl,original,ln),(u,items) in batch:
    id_='pred-'+sh(bl+original+str(ln))[:15];o.append(region(p,id_)+' '+code(sc or Path(original).stem)+'。'+(cond+' 生效时，' if cond else '')+msg+'。 [原特化第 '+str(ln)+' 行]('+u+')')
    for i in items:out[i]=('已写：已逐源恢复条件结构及具名类型',p+'#'+id_)
   page(p,arch.upper()+' '+cat+' · 复合类型与条件选择'+('（'+str(j)+'）' if len(gg)>70 else ''),'先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。','\n\n'.join(o),parent);sub(parent,link(parent,p,arch.upper()+' '+cat+' 复合门禁'+('（'+str(j)+'）' if len(gg)>70 else ''))+'。')
 dump('r15_b_additional_assertions.tsv.gz','member disposition primary',([i,*v] for i,v in sorted(out.items(),key=lambda z:int(z[0]))))
if __name__=='__main__':run()
