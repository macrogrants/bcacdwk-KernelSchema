from r15_b_publish_core import *
import ast
from collections import defaultdict
def run():
 p='programming/cute-dsl/copy-and-completion.md';s='flashinfer/cute_dsl/attention/gqa_decode.py';p2='flashinfer/cute_dsl/attention/gqa_decode_paged.py';k='cula/ops/kda_fully_fused_sm100_wip.py';h='quack/transform/hadamard.py';fi='reference-projects/flashinfer';cu='reference-projects/cuLA';qu='reference-projects/quack'
 o=[add(p,'ordinary-async','普通 cp.async 与 TMA 可以共用一个完成信号吗','在 paged GQA 中，长度、页表下标这类 Int32 标量用 32-bit CopyG2SOp，从 global 送到 shared；越界页不去读，而是写 −1。此处 warp 同步并提交普通 cp.async 的组。紧接着 Q 的 tile 由 TMA 读取，显式把 q_load_mbar 交给 TMA atom；K/V 则使用本次 kv_handle.index 和 kv_handle.barrier，不能把 Q 或上一阶段的 barrier 代入。另一份非分页 reduction 中，32-bit Float32 的普通 cp.async 搬运各 split 的 max/sum，等待组完成后才用这些量按 exp2(max_partial−max_final) 校准并相加。两者都曾拼为 cute.copy，却不能用同一个 wait 完成消费者交接。'+orig(fi,p2,630,658,'32-bit 元数据加载')+' · '+orig(fi,p2,1027,1083,'页表提交、Q barrier 与 K stage')+' · '+orig(fi,s,1910,1957,'split 统计量的提交、等待与归并')),
 add(p,'store-output','Q/K/V 都是 TMA 时，写 O 为什么仍是另一类调用','paged GQA 的 O 使用从 shared 写到 global 的 TMA atom。先等负责产出最终 sO 的参与者进入 sO_final_nbar，再发起输出搬运。它与反向的 Q/K/V 载入方向、tensor map 以及完成/重用协议不同；以 full barrier 等到生产者写完，不能代替异步 store 完成后对源缓冲复用的判断。'+orig(fi,p2,1164,1206,'V 阶段与 O 输出')),
 add(p,'kda-retiling','局部名称 A_tiled_copy 能证明它按 MMA 的 A 坐标排列吗','不能从变量名判断。cuLA 此版 SM100 的 KDA WIP 源在相同局部实现中让 A_tiled_copy、C_tiled_copy 通过 make_tiled_copy_B 对齐 B 的分片，D_tiled_copy 则取 make_tiled_copy_A；输出按 make_tiled_copy_C。要检查读到哪块数据，应从定义追到所选 tiled MMA、转置 atom、thread slice 和 partition_S/D。半尺寸路径把逻辑 K 从 128 分成 64 一半，寄存器分片由 16×8×16 的 warp MMA 组织。原位显示三组不同命名的 copy 也不能据此多算三次独立访存限制。这里是源码中的分工，不把 WIP 变体说成已验证的产线速度。'+orig(cu,k,2258,2278,'半尺寸分片与 warp MMA')+' · '+orig(cu,k,5024,5097,'局部命名与实际 A/B/C 分片')),
 add(p,'kda-stages','KDA 中从 Tensor Memory 读部分积后，何时能写下一个 stage','在这个 chunkwise 例里，G/Q/K/V 的 TMA 各取对应 producer handle 的共享 stage，MMA 产生的中间值再沿 TMEM→寄存器的分片读回。向 shared 写入 pseudo-V 后要按该生产者的 handle 提交；消费 gate 或 K/Q 时使用其自己的 wait_and_advance 取得的 index。比如把 K 的 stage index 替给刚就绪的 G，即使两个 shared view 一样大，数据仍不是同一轮。后段读取已求出的 KK 逆矩阵与 QK 时，分别采用 inverse_dtype、io_dtype 的 atom。'+orig(cu,k,1568,1633,'四个输入的独立 TMA stage')+' · '+orig(cu,k,2634,2690,'部分积和 pseudo-V 的交接')+' · '+orig(cu,k,2848,2890,'G/K 的消费阶段')+' · '+orig(cu,k,3408,3416,'KK 与 QK 的实际元素类型')),
 add(p,'predicated-tail','向量化写回在尾块上要屏蔽哪一项','QuACK Hadamard 的 direct tail-store 先把每线程的寄存器值重排，并乘 scale 后转输出元素类型。CopyUniversalOp 的宽度是 copy_vecsize × dtype.width；将线程/值布局与真正的 global 目的分区配对。row_is_valid 先排除无效行：整 N 可直接写，非整 N 则从 identity tensor 取出每个目的坐标，再由有效 N 的谓词屏蔽末向量。只屏蔽行而遗漏列仍可能越界。'+orig(qu,h,642,666,'如何建立向量宽度和 TV 布局')+' · '+orig(qu,h,773,800,'两步边界检查及写回'))]
 append(p,'\n\n'.join(o))
 original=EV/'programming/cute-dsl/call-cute-copy-7.md';recs=[];tasks={'tiled_copy_t2r_kv','tiled_copy_t2r_pv','tiled_copy_t2r_sq','tiled_r2s_KK','tiled_r2s_P','tiled_r2s_pseudo_v','tiled_s2r_g','tiled_s2r_g_bf16','tiled_s2r_k','tiled_s2r_q','tiled_copy_r2s_o'}
 for l in original.read_text().splitlines():
  if not (m:=re.match(r'<a id="([^"]+)"></a>',l)):continue
  u=re.search(r'https://github.com/[^/]+/[^/]+/blob/([^/]+)/([^#]+)#L(\d+)',l);rev,path,ln=u[1],u[2],int(u[3]);repo=next(x['repo']for x in allrows('r09_b_h1_locks.tsv') if x['rev']==rev);blob=g(POOL/repo,'rev-parse',rev+':'+path).decode().strip()
  if (rev,path) not in cache:cache[rev,path]=ast.parse(g(POOL/repo,'show',rev+':'+path))
  F=next(nd for nd in ast.walk(cache[rev,path]) if isinstance(nd,ast.Call) and nd.lineno==ln and ast.unparse(nd.func)=='cute.copy')
  atom=ast.unparse(F.args[0]if F.args else next(k.value for k in F.keywords if k.arg in ('atom','copy_atom')))
  if path==s:frag='tmem-read' if atom.startswith('tmem_load') else 'peer' if atom=='dsmem_store_atom_r'else 'ordinary-async'
  elif path==p2:frag='ordinary-async'if atom in ('cpasync_atom','tma_atom_q','tma_atom_v','tma_atom_k')else 'store-output'if atom=='tma_atom_o'else 'tmem-read'
  elif path==h:frag='predicated-tail'
  elif path==k:frag='kda-stages' if atom in tasks or atom.startswith('tma_') or atom in ('tiled_load_kk','tiled_load_qk')else 'kda-retiling'
  else:raise ValueError(path)
  recs.append([m[1],repo,rev,path,blob,ln,atom,p+'#'+frag])
 assert len(recs)==65;dump('r15_b_release_copy_case_witness.tsv','old_fragment repo rev path blob line actual_atom primary',recs)
cache={}
if __name__=='__main__':run()
