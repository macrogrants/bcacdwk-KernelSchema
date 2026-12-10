"""Reproducible new questions from the reference findings and reported probe outcomes."""
from r05_b_cells import *
from concurrent.futures import ThreadPoolExecutor
queries=[
('cell','compute','LD_SHARED_V4 register gate CSE', 'p:data/gap_spec_v2.md:311','向量共享读为何在高 ILP 受阻'),
('cell','compute','MUFU.RCP dependency eliminated', 'p:data/gap_spec_v2.md:308','RCP 依赖链能否实际测到'),
('cell','compute','F2FP.PACK_AB_MERGE_C', 'p:data/gap_spec_v2.md:246','FP4/8 转换伴随的寄存器移动'),
('cell','compute','FFMA A1s0_B3s123', 'p:data/gap_spec_v2.md:255','分离调度器时的 FFMA 竞争对照'),
('cell','compute','ld.shared.v4 FP32 coexist', 'p:data/gap_spec_v2.md:255','SMEM 的读取是否拖慢不同调度器上的计算'),
('cell','sync','ld.shared.v4 issuer victim contained','f:tcgen05_ld/M052','被测竞争窗口能否包含并行工作'),
('cell','sync','grid_barrier atomic spin no-barrier', 'p:data/gap_spec_v2.md:484','手写 grid barrier 往返耗时是否已扣除对照'),
('cell','sync','persistent multiwave hot launch', 'p:data/gap_spec_v2.md:508','持久与多波调度怎样比较'),
('cell','sync','mbarrier cluster active slots', 'p:data/gap_spec_v2.md:508','cluster 驻留上限对多波的影响'),
('quantity','memory','operand collector conflicts bank shared access', 'p:data/memory/memory.md:29','描述 SMEM bank 冲突的可复用量'),
('quantity','memory','packed tensor memory port regime active mma', 'f:tcgen05_ld/M056','空闲与并发 MMA 读口的区别'),
('quantity','memory','TensorMap multicast DRAM duplicate sectors','f:cp_async_bulk_tensor/M030','相同源地址的多播是否节省 DRAM 事务'),
('quantity','memory','NVLink peer bisection bidirectional simultaneous copy','p:data/memory/memory.md:305','双向峰值和同 NUMA 范围'),
('quantity','memory','taddr 512 columns allocation lifetime','f:tcgen05_st/M035','物理列上限与分配越界'),
('quantity','memory','sector utilization shared bank double broadcast','p:data/memory/memory.md:31','哪些量能解释广播或 bank 重放'),
('quantity','memory','TLB page walk accessible footprint cliff','p:data/memory/memory.md:341','能否区分页翻译平台和物理 TLB 容量'),
('quantity','memory','GPU copy engine decompression Snappy batch','p:data/memory/memory.md:389','DMA 与按输出字节解压吞吐'),
]
out=[]
for a in queries:
 kind,topic,term,src,why=a
 d=ask('search',term,'--kind',kind,'--topic',topic,'--limit','10')
 for it in d.get('results',[]):
  if it.get('kind')==kind and not it.get('linked_as'):
   out.append([kind,topic,term,src,why,it['id'],d.get('total_matches'),d.get('count')])
emit('semantic_hits',['kind','topic','question_terms','source_trigger','engineering_question','id','total_matches','shown'],out)
print(len(out),len({r[5] for r in out if r[0]=='cell'}-{x['id'] for x in read('r04_b_cell_fields.tsv')}),len({r[5] for r in out if r[0]=='quantity'}-{x['resolved_id'] for x in read('r04_b_support.tsv')}))
