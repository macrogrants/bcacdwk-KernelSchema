Amap={(r['old_path'],r['old_fragment']):r for r in read('opt03_a_mapping.tsv.gz')} if (D/'opt03_a_mapping.tsv.gz').exists() else {}
Atitles={r['path']:r['title'] for r in read('opt02_a_entries.tsv')}
crosslocal=defaultdict(dict);crosslog=[]
for r in read('opt02_b_crosslinks.tsv'):
 p=r['source'];of=r['old_fragment'];op=r['old_target']
 if p not in lines_by_file:continue
 if op=='README.md':
  crosslog.append([p,r['source_lines'],op,of,'navigation','README.md',of,'旧页末返回链接由本层 README 与新关系承担。']);continue
 if op in lines_by_file or not op.startswith(('hardware/','microbench/')):continue
 ar=Amap.get((op,of),r)
 if ar['action']=='remove':crosslog.append([p,r['source_lines'],op,of,'remove','','',ar.get('reason','编辑回查键。')]);continue
 dest,af=ar['new_path'],ar['new_fragment'];title=Atitles.get(dest,Path(dest).stem)
 ap=P/dest
 if af and ap.is_file():
  body=ap.read_text()
  if 'id="'+af+'"' not in body:raise ValueError(('A cross',dest,af))
 for position in r['source_lines'].split(','):
  i=int(position);n=primary[p]
  for j in range(i-1,-1,-1):
   ff=A.findall(lines_by_file[p][j])
   if not ff:continue
   n=next((dec[p,f][0] for f in ff if (p,f) in dec and dec[p,f][0]),None) or primary_or_anchor(p,ff[0]);break
  where=dest+('#'+af if af else '')
  if where not in crosslocal[n]:crosslocal[n][where]=(title,af)
  crosslog.append([p,str(i),op,of,'migrate',dest,af,'同一问题的硬件字段或独立测窗，从 '+E[n]['id']+' 进入。'])
write_table(D/'opt03_b_cross_domain.tsv',['old_source','source_line','old_target','old_fragment','decision','new_target','new_fragment','reason'],crosslog)

