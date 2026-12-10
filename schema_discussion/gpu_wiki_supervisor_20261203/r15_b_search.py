"""技术问题驱动的正式 ATH search/get；不存受限原文。"""
import subprocess,json,csv,gzip,hashlib,shlex
from pathlib import Path
D=Path(__file__).parent; query=Path.home()/'athanor/b300kb/tools/query.sh'
def ask(args):
 b=subprocess.check_output(['bash',str(query),*args]);return json.loads(b),hashlib.sha256(b).hexdigest()
def wr(path,header):
 f=open(D/path,'w');w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(header.split());return f,w
with gzip.open(D/'r14_a_ath_union.tsv.gz','rt') as s: seen={r['uid'] for r in csv.DictReader(s,delimiter='\t')}
f,w=wr('r15_b_ath_queries.tsv','reader_question verb returned total_hits new hash');g,x=wr('r15_b_ath_delta.tsv','uid topic kind exact_search get_sha256 citation confidence value unit condition_fields')
h='sha256'
qs=[
('warp 在单一 barrier 等待与高发射并发时占用有何差别','mbarrier try_wait','sync','cell'),('更改 UMMA 依赖链和 accumulator 数怎样影响发射率','umma accumulators dependent','compute','cell'),
('可以把 shared → tensor memory 的 copy 完成等待当作 MMA 完成吗','tcgen05 commit wait','sync','quantity'),
('两 CTA 共同启动的 grid 怎样影响末波利用率','cluster tail imbalance','sync','cell'),
('用什么静态指令判定源内的 packed scale 格式','packed block scale','formats','quantity'),
('活跃 warp 和 active CTAs 的采集分母是否相同','warp scheduler active','compute','quantity'),
('共享同一个 warpgroup 的相互独立运算是否竞争单元','concurrent warp schedulers','compute','cell'),
('warp-group 使用共享寄存器或多累加器时的延迟差别','dependent independent accumulators','compute','cell'),
('测量生产者与消费者在同 CTA 的等待和到达开销','producer consumer arrive wait','sync','cell'),
('能否从 NCU 时钟推出同一 warp 发射吞吐','instruction issue active warp','compute','quantity'),
('tcgen05 共享内存取数的阶段数和信用数','mma queue credit depth','sync','quantity'),
('缓冲区能否使用窄于一字节的输入','payload fp6 packed','formats','quantity')]
for question,term,topic,kind in qs:
 args=['search',term,'--kind',kind,'--topic',topic,'--limit','100'];result,searchhash=ask(args)
 fresh=[m for m in result['results'] if m['id'] not in seen]
 w.writerow([question,shlex.join(args),len(result['results']),result.get('total_matches'),len(fresh),searchhash]);f.flush()
 for m in fresh:
  uid=m['id'];v,digest=ask(['get',uid]);assert v['found'] and v['id']==uid
  c={}; raw=v['claim']
  if raw.startswith('{'):
   try:
    d=json.loads(raw);c={k:value for k,value in d.items() if k not in ('provenance','source','argv','notes','note') and (k.startswith(('U','G','m','F','S','T','I','B','C','L','P')))}
   except ValueError:pass
  x.writerow([uid,topic,kind,shlex.join(args),digest,v.get('citation'),v.get('confidence'),v.get('value'),v.get('unit'),json.dumps(c,ensure_ascii=False,separators=(',',':'))]);g.flush();seen.add(uid)
f.close();g.close()
