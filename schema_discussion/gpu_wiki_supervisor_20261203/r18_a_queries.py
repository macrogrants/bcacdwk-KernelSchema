from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import json,csv,gzip,subprocess
D=Path(__file__).resolve().parent
ATH=Path.home()/'athanor'
plans=[
 ('写回前要刷新两个cluster mbarrier的phase时，parity wait有多大波动？','sync','cell','mbarrier wait parity cluster barrier arrive phase test wait cycles'),
 ('Hopper风格的warpgroup四warp在B300异步管道的等待能按队列深度拆开吗？','sync','cell','warpgroup wait group outstanding queue depth serialized cycles'),
 ('全grid到达同一barrier时，CTA前后开工偏斜对尾部延迟的影响？','sync','cell','grid synchronization arrival skew tail work imbalance latest CTA'),
 ('依赖mbarrier的代理可见性与GPU范围fence的差异是哪两种窗？','sync','quantity','proxy fence visibility alias mbarrier tax cycles producer consumer'),
 ('超过32个参与者的同步前后，cluster分组或远程shared的开销如何变？','sync','cell','cluster DSM remote shared wait arrive barrier round trip peer'),
 ('如果warp内只有低8个lane执行，它们的合流开销能与整数吞吐比较吗？','sync','cell','warp divergence reconvergence predication active mask 8 lanes'),
 ('把TMEM累加换成shared后，谁与SFU争调度 slot？','compute','cell','MUFU RCP SFU IMAD coexist co-run same scheduler versus foreign schedulers'),
 ('共享与全局的 vector load 都独立时，算每线程op还是128位载荷？','compute','cell','LD_SHARED_V4 LD_GLOBAL_V4 vector load issue occupancy independent accumulators'),
 ('缩窄LUT的整数换位路径时，PRMT和SHF同波发射吗？','compute','cell','PRMT SHF shuffle funnel shift coissue scheduler same warp'),
 ('单条 FP64 DFMA 有哪些可启动 mask 可作对照？','compute','cell','DFMA 64 accumulators sched 416 threads mask launch failed occupancy gate'),
 ('一个warp跨4个调度器的说法如何用mask反证？','compute','cell','sched subpartition 160 threads warp 4 mask 0x10 float add FFMA'),
 ('带饱和/无FTZ的近似指令多出哪几条机器操作？','compute','quantity','MUFU RCP_NOFTZ FSEL FSETP FMUL approximate reciprocal denormal'),
 ('流水E4M3的计算若从TMEM fetch会不会受供数步长限制？','compute','quantity','TS TMEM fetch bandwidth E4M3 block scale copy throughput pipe limit') ]
with gzip.open(D/'r16_a_ath_final.tsv.gz','rt') as f: seen={r['uid'] for r in csv.DictReader(f,delimiter='\t')}
def query(t):
 q,top,kind,prompt=t
 raw=subprocess.check_output(['bash','b300kb/tools/query.sh','search',prompt,'--topic',top,'--kind',kind,'--limit','15'],cwd=ATH);obj=json.loads(raw); hits=[x['id'] for x in obj.get('results',[])];return (q,top,kind,prompt,len(hits),'|'.join(hits),'|'.join(x for x in hits if x not in seen))
with (D/'r18_a_queries.tsv').open('w') as f, ThreadPoolExecutor(max_workers=3) as ex:
 w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(('question','topic','kind','query','returned','ids','new_to_frozen'))
 for r in ex.map(query,plans):w.writerow(r);print(r[0],r[4],r[-1])
