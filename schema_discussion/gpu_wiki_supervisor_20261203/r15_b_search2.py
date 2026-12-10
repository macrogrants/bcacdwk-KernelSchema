import subprocess,pathlib,json,hashlib,shlex
from r15_b_common import D,rows,dump
Q=pathlib.Path.home()/'athanor/b300kb/tools/query.sh'
seen={r['uid'] for _,r in rows('r14_a_ath_union.tsv.gz')}|{r['uid'] for _,r in rows('r15_b_ath_delta.tsv')}
a=set()
for f in D.glob('r15_a_ath_new*.tsv'):
 for _,r in rows(f.name):
  if r.get('uid'):a.add(r['uid'])
qs=[('SM103 MMA 输入布局的双 CTA 组能把发射率当单 SM 吞吐吗','2CTA group throughput active SM','compute','quantity'),('共享内存布局冲突会影响 128-bit 向量读所在单元吗','shared bank conflict vector','compute','cell'),('相同 bytes/sector 的读数是否对应相同在飞访存量','bytes per sector load request','compute','quantity'),('如何用源级 acquire 或 relaxed 区分 mbarrier 的有依赖等待','try_wait parity acquire','sync','cell'),('N=160 候选的 Tensor Memory scale 实际占几列','block scale columns footprint','compute','quantity'),('SM103 的 warp-specialized 形式对 B collector 的最后使用如何测','collector lastuse discard','compute','quantity'),('CTA 数相同但工作量偏斜时最慢 CTA 对 wall 的贡献','single straggler grid wall','sync','cell'),('两个不同类型的运算管线共存是否会改变发射','FFMA IADD coexist','compute','cell'),('warp 数量下降后为什么 long scoreboard 增大','scoreboard dependency warp latency','compute','quantity'),('int4 逻辑乘数和 FP8 共享 packed 载荷比例是多少','int4 payload bytes','formats','quantity')]
qrows=[];delta=[]
for why,term,topic,kind in qs:
 args=['search',term,'--topic',topic,'--kind',kind,'--limit','60'];b=subprocess.check_output(['bash',str(Q),*args]);v=json.loads(b);dig=hashlib.sha256(b).hexdigest();new=[]
 for k,m in enumerate(v['results'],1):
  uid=m['id']
  if uid in seen:continue
  seen.add(uid);new.append(uid);c=subprocess.check_output(['bash',str(Q),'get',uid]);g=json.loads(c)
  scope='已在 A 轮获名' if uid in a else '另见字段需交 A'
  delta.append([uid,topic,kind,shlex.join(args),k,g.get('value'),g.get('unit'),g.get('confidence'),g.get('citation'),hashlib.sha256(c).hexdigest(),dig,scope])
 qrows.append([why,shlex.join(args),v['count'],v['total_matches'],len(new),dig])
dump('r15_b_ath_queries2.tsv','question verb returned matches new_R14B_baseline hash',qrows);dump('r15_b_ath_delta2.tsv','uid topic kind exact_search position value unit confidence citation get_sha256 search_sha256 scope',delta)
