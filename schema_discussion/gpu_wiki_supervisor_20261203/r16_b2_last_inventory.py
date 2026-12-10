from r16_b2_core import *
from r16_b2_progress import settled
def main():
 d=settled();c=sql();res=[]
 for r in c.execute("select c.*,s.statement,s.before,s.control,s.lexical_guard,u.a ua,u.b ub from corpus c join sites s on c.i=s.i left join units u on u.uid=s.uid order by c.path,c.lo"):
  if r['i'] in d:continue
  n=int(re.match(r'\d+',str(r['lo']))[0]);ls=lines(r['repo'],r['blob']);e=int(r['hi']) if str(r['hi']).isdigit() else n
  res.append((r['i'],r['repo'],r['revision'],r['path'],r['blob'],n,e,r['kind'],r['phrase'],r['before'],r['statement'],r['control'],r['lexical_guard'],' '.join(v.strip() for v in ls[max(0,n-3):min(len(ls),e+2)])))
 dump('r16_b2_last_inventory.tsv.gz','member repo revision path blob first last kind phrase source_owner selected_statement native_control active_guard native_context',res)
 print(len(res))
if __name__=='__main__':main()
