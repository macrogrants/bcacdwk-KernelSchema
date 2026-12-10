from r15_b_publish_core import *
def run():
 raw={r['history_id']:r for r in allrows('r11_a_history.tsv')};clusters=defaultdict(list);result=[];groups=defaultdict(lambda:defaultdict(list));incoming=defaultdict(set)
 for ln,r in rows('r13_b_history.tsv.gz'):
  if not r['primary']:result.append((r['id'],ln,r['record'],r['original_path'],r['line_interval'],'排除/限原索引',r['disposition'],''));continue
  z=raw[r['id']];clusters[r['original_scope'],z['selfwritten_reading']].append((ln,r))
 for (scope,note),srcs in clusters.items():
  candidates=Counter(r['primary'] for _,r in srcs);prime=sorted(candidates,key=lambda k:(-candidates[k],k))[0];p,tag=prime.split('#');sid='history-'+sh(scope+note)[:14];represent=min(srcs,key=lambda x:(len(x[1]['original_path']),x[1]['original_path'],int(re.match(r'\d+',x[1]['line_interval'])[0]) if re.match(r'\d+',x[1]['line_interval'])else 0))[1]
  actual=p+'#'+sid
  for i,r in srcs:
   result.append((r['id'],i,r['record'],r['original_path'],r['line_interval'],'同原范围的具体旧知识',note,actual))
   if r['primary']!=prime:incoming[r['primary']].add(actual)
  ar=scope.split('/');device=ar[2] if len(ar)>2 and ar[2]!='any' else ar[1] if len(ar)>1 else scope;names=represent['original_path'].rsplit('/',1)[-1].removesuffix('.md');key=represent['original_rev'][:8]+':'+represent['original_path']+'@'+represent['line_interval'];groups[p][tag].append((sid,device,names,note,key,len(srcs)))
 headers={'correctness':'哪些变更必须重验数值和状态','memory':'访存或布局改动何时会反而变慢','scheduling':'哪些工作可以重叠，哪些必须等','implementation':'选实现时先核哪个接口或目标'}
 for p,sections in groups.items():
  if p.startswith('profile/'):
   for tag,items in sections.items():
    txt='\n\n'.join(region(p,k)+' **'+dev+' / '+name+'**。'+msg+' 原位置 '+code(key)+'。' for k,dev,name,msg,key,_ in items);sub(p+'#'+tag,txt)
   continue
  stack=p.split('/')[1];out=[]
  for tag,heading in headers.items():
   entries=sections.get(tag,[]);out += [region(p,tag),'## '+heading];rows0=[]
   for sid,dev,name,note,key,cnt in sorted(entries,key=lambda x:(x[1],x[2],x[3])):
    rows0.append([region(p,sid)+esc(dev)+' · '+esc(name),esc(note),code(key.split(':',1)[1].split('/')[-1])])
   if rows0:out.append(table(['原目标与工作负载','观察、约束或失败条件','原文及行'],rows0))
   refs=incoming.get(p+'#'+tag,set())
   if refs:
    # Limit mere navigation by grouping identical destination pages, rather than emitting one link per source position.
    destinations=defaultdict(list)
    for d in sorted(refs):destinations[d.split('#')[0]].append(d)
    out.append('同一原观察若同时涉及本题与其他题，可从 '+ ' · '.join(link(p,ds[0],real_title(pg) if (W/pg).exists() else Path(pg).stem) for pg,ds in destinations.items())+' 交叉阅读。')
  put(p,'# '+{'cuda-cpp':'CUDA C++','cute-dsl':'CuTe DSL','ptx':'PTX'}[stack]+' · 旧卡上的设计取舍\n\n每行保留原作者工作负载。比如把单次 copy 换 TMA 时，吞吐需与这次替换增加的等待、共享内存和驻留代价一起评估。相同原卡、相同约束和同一层结论只写一次；源码、实机运行和文档建议按该行证据解释。\n\n这些内部旧记录回到 atre﻿x-kernel-agent 历史树 `ebce3d754c46287d8008352c0a012b12f4f0651c`。末列给文件名及行；以 `git ls-tree -r --name-only <rev>` 定位全路径，再用 `git show <rev>:<path>` 打开。若同名，按本行目标/工作负载与目录核对。\n\n'.replace('atre﻿x','atrex')+'\n\n'.join(out)+'\n\n'+link(p,'README.md#by-problem','返回编程问题'))
 dump('r15_b_release_history.tsv','history_id R13_row record original_path line_interval status semantic_basis primary',sorted(result));assert len(result)==851
if __name__=='__main__':run()
