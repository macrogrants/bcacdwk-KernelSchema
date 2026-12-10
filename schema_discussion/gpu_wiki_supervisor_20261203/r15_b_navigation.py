from r15_b_common import *
from urllib.parse import unquote
def run():
 roots={r['page'] for r in allrows('r13_b_anchors.tsv')}
 pat=re.compile(r'^\[([^\]]+)\]\(([^()#]+\.md)\)。?$')
 topics={
 'compile-constraints':'编译断言与可接受的形状','conditional-types':'复合谓词与特化条件','operand-bindings':'输入、累加、布局和寄存器接口','associated-types':'主循环与回写构件的关联类型','test-inputs':'实际测试几何','test-drivers':'测试驱动、类型和控制','source-conditions':'源码中的配置、输入和验收','source-usage':'调用与架构选择','additional-operands':'算法的实际操作数','target-selector-sites':'编译开关与架构分发','source-forms':'精确指令形式','reference-cases':'参考缓存的键','typed-operands':'PTX 重载的操作数','call-':'具名 API 的实参','api-call-contracts':'库调用的角色与选项','reader-contracts':'具名调用与原始实参','macro-test-cases':'测试驱动的真实实例','source-observations':'旧卡的原始测窗与操作','and-runtime-arguments':'Python 实参与模板生成','body-contracts':'原实现的输入和效果','additional-contracts':'附加的函数和模板合同'}
 mainids={r['page']+'#'+r['anchor'] for r in allrows('r13_b_anchors.tsv')}
 def typ(name):
  for k,v in topics.items():
   if k in name:return v
  return ''
 def data(src):
  lines=(W/src).read_text().splitlines();a=next((l for l in lines if l.startswith('## ') and '·' in l),None)
  factual=[re.sub(r'^<a id="[^"]+"></a>\s*','',l).split('。')[0] for l in lines if re.match(r'<a id="[^"]+"></a>\s+\S+',l)]
  if a and factual and (factual[0].startswith('以下') or factual[0].startswith('同时') or not factual[0].startswith('`')):return a[3:].replace('**','')[:95]
  if factual:
   first=factual[0].replace('**','').strip()[:65];last=factual[-1].replace('**','').strip()[:65]
   return first if len(factual)==1 or first==last else first+' … '+last
  return ''
 for root in sorted(roots):
  p=W/root;lines=p.read_text().splitlines();marker='';groups=defaultdict(dict);new=[];anchors={}
  # A previous run's records are reused for idempotent regeneration when new pages arrive.
  for l in lines:
   for i in re.findall(r'<a id="([^"]+)"></a>',l):
    if root+'#'+i in mainids:marker=i
   m=pat.fullmatch(l.strip())
   if m:
    tgt=(p.parent/m[2]).resolve()
    if tgt.is_relative_to(W) and tgt.exists() and tgt.name==p.stem+'-'+marker+'-guide.md':
     for menurow in tgt.read_text().splitlines():
      old=re.match(r'^- \[([^\]]+)\]\(([^)#]+\.md)\)',menurow)
      if old:
       dest=(tgt.parent/old[2]).resolve()
       if dest.is_relative_to(W) and dest.exists() and (family:=typ(dest.stem)):
        key=dest.relative_to(W).as_posix();groups[marker][key]=(family,old[1])
     anchors.setdefault(marker,len(new));continue
    if tgt.is_relative_to(W) and tgt.exists() and (fam:=typ(tgt.stem)):
     n=tgt.relative_to(W).as_posix();groups[marker][n]=(fam,m[1]);anchors.setdefault(marker,len(new));continue
   new.append(l)
  if not groups:continue
  replacements={}
  for marker,g in groups.items():
   if len(g)<15:
    replacements[marker]='\n\n'.join(link(root,d,label)+'。' for d,(fam,label) in g.items());continue
   par=root+'#'+marker;pr=Path(root);index=pr.with_name(pr.stem+'-'+marker+'-guide.md').as_posix();by=defaultdict(list)
   for d,(fam,label) in g.items():
    name=Path(d).stem;arch=name.split('-')[0];by[fam,(arch.upper() if re.fullmatch('sm\d+|portable|blackwell|hopper|other',arch) else '')].append((d,label))
   menu=[];o=[]
   for (fam,arch),ds in sorted(by.items()):
    sid='category-'+sh(fam+arch)[:9];label=(arch+' ' if arch else '')+fam;menu.append('['+label+'](#'+sid+')')
    o.append(region(index,sid)+'\n\n## '+label)
    def order(t):
     name=Path(t[0]).stem;m=re.search(r'-(\d+)$',name)
     return (re.sub(r'-\d+$','',name),int(m[1]) if m else 0)
    for d,tt in sorted(ds,key=order):
     text1=data(d);tt=tt.split(' 等实例')[0].strip()
     o.append('- '+link(index,d,tt)+('　'+code(text1.replace(chr(96),'').replace('<','〈').replace('>','〉')) if text1 else ''))
    for d,tt in ds:
     back=link(d,index+'#'+sid,'在同架构和问题中切换分册')
     s=(W/d).read_text()
     if back not in s:append(d,back)
   introduction='按所选目标和手头的问题进入分册。每个分册列出实际模板、操作数、测法或测试输入；可用页内搜索找完整函数、特化或事件名。\n\n'+' · '.join(menu)
   page(index,real_title(root)+' · 专题分册',introduction,'\n\n'.join(o),par)
   replacements[marker]=link(root,index,'按架构、操作和条件进入专题分册')+'。'
  for marker,pos in sorted(anchors.items(),key=lambda z:-z[1]):
   new.insert(pos,replacements[marker])
  put(root,re.sub(r'\n{4,}','\n\n\n','\n'.join(new)))
if __name__=='__main__':run()
