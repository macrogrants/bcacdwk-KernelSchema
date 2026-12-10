from r18_fix_b_selectors import *
def run():
 fixed=list(entries(D/'r18_fix_b_selector_rows.tsv'));idx={r['anchor']:r for r in fixed}
 orig=[r for r in entries(D/'r16_b_mma_facts.tsv.gz') if '#select-' in r['primary']]
 data={};roots_seen=set();receipts=[]
 for r in orig:
  key=r['repo'],r['revision'],r['path'],r['blob']
  if key not in roots_seen:
   repo,rev,p,blob=key;root=POOL/repo
   oid=subprocess.check_output(['git','-C',str(root),'rev-parse',rev+':'+p],text=True).strip();assert oid==blob
   if blob not in data:
    ls=subprocess.check_output(['git','-C',str(root),'cat-file','blob',blob]).decode().splitlines()
    data[blob]=(ls,analyze(rev,(p,ls)))
   roots_seen.add(key)
  ls,by=data[r['blob']];a=r['primary'].split('#')[-1];v=idx[a]
  key0=v['selector'],v['accumulator'],v['A'],v['B']
  routes=by[key0];assert routes,(key,key0)
  n=int(r['line']);assert 'static_assert' in ls[n-1]
  relevant=[c for c in routes if n in [ii for ii,_ in c[4]] or 'Tile_N' in ls[n-1] or 'static_assert' in ls[n-1] and ('Major' in ls[n-1] or 'size<2>' in ls[n-1])]
  assert relevant,(r,ls[n-1])
  expected=() if '不受' in v['effective_K_major'] else tuple(v['effective_K_major'].split('、'))
  assert all(g[1]==expected and g[2]==int(v['K_divisor']) for g in routes),(key,v['anchor'],expected,routes[0][:4])
  w=routes[0][4];receipts.append((r['member'],a,*key,n,sha(ls[n-1].encode()),','.join(str(i) for i,_ in w),v['effective_K_major'],v['K_divisor']))
 write('selector_source_members.tsv.gz','member final_anchor repo revision path blob original_line source_line_sha256 inherited_lines total_K_major K_divisor',receipts)
 print(len(orig),len(idx),len(roots_seen),len(data))
if __name__=='__main__':run()
