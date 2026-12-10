from r15_b_common import *
from r15_b_assert import source,url
from collections import defaultdict
def run():
 parent=CUTEOPS+'#atom';p='programming/cute-cpp/blackwell-fmha-paths.md';q='programming/cute-cpp/blockwise-scale-granularity.md';s='programming/cuda-cpp/grouped-tile-scheduling.md';lock='reference-projects/cutlass';fm='examples/77_blackwell_fmha/README.md';bw='examples/81_blackwell_gemm_blockwise/README.md';gr='media/docs/cpp/grouped_scheduler.md'
 def src(path,start,end):return ' [定版文档第 '+str(start)+'–'+str(end)+' 行]('+url(lock,path,start,end)+')'
 page(p,'Blackwell FMHA · 选 context、生成或反向路径','先决定本次 query 的角色、KV 页大小与 head dimension，再决定搬运方式。以下是 CUTLASS 的例 77；历史 L20D 的 task 名与这一独立示例的 ABI 和输入不能互相代替。',
 '\n\n'.join([region(p,'forward')+'\n\n## Context 与 generation 的 tile\n\nContext 把 M 当作 query 序列维，取 M=256、N=128，靠 TMA 载入。generation 将 M 改作 query 分组维，tile M=128，实际组数最多 32，N（KV 长度块）可取 64/128/256，改用 cp.async 以适配不规则读取。总体前向介绍列 head_dim 32、64、128 及 FP8/FP16/BF16；4.1.0 勘误单独限定 fmha_gen 的 head_dim=128。给 head_dim=64 的 context 与同宽 generation 应先查不同入口。每 CTA 分得两个 tile，在矩阵乘与 softmax 阶段交替工作。'+src(fm,3,18)+src(fm,64,72),
 region(p,'varlen')+'\n\n## 可变长度与融合时验哪一块内存\n\n这版要求首个输出 batch 前留一块有效但未消费的 padding；输入 tensor 不需同样 padding，但须排除 NaN/Inf，并按 problem_shape 设置 total_length。只测试全满序列会错过这个输出边界。若分数变换只依赖逻辑坐标和第一次 GEMM 的 accumulator，可从 apply_mask 进入。变换若需要额外读取 global 数据，则要修改 mainloop collective 并安排加载与完成。'+src(fm,9,23)+src(fm,66,72),
 region(p,'backward')+'\n\n## 反向为什么不能只计一个 kernel\n\n常规反向列 head_dim 64/128、FP8/FP16/BF16，query/KV 序列分块皆为 128，以 TMA 读入并支持 causal mask。分开辨认预先从 O/dO 得到行归约的 FmhaKernelBwdSumOdO、主 Sm100FmhaBwdKernelTmaWarpSpecialized、最后将 FP32 dQ 转成目标精度的 FmhaKernelBwdConvert。要计完整反向，对同一请求求三段相应时间。MLA 反向的例子另外显式给 d=192、d_vo=128。'+src(fm,25,44),
 region(p,'mla')+'\n\n## 64-token 页和 128-token 页可用同一 MLA 数据路径吗\n\n权重吸收的推理例使用 latent 维 512、RoPE 维 64 和双 SM 矩阵运算。无分页或页大小 128 时可考虑 TMA；cp.async 路径允许不超过 128 的 2 的幂页大小。因此 64 可走后一条，96 不满足该页大小合同。支持 FP16/BF16/FP8 输入输出，分页时可变长度。旧描述同时提到免 softmax 的 B2B 基准，4.1.0 变更说明已关闭该模式；4.4.0 的变更列 SM103 支持。这些是例程的版本说明，当前请求仍须实际验输出。'+src(fm,46,72)]),parent);sub(parent,link(parent,p,'例 77 的 forward、generation、backward 与 MLA 分支')+'。')
 page(q,'Blockwise GEMM · scale 的 M/N/K 粒度与转置','例 81 使用软件对 accumulator 精度的缩放。它与 native blockscaled MMA 的硬件 scale 编码是两份独立合同，比较两者时必须先对上实际展开的值。',
 '\n\n'.join([region(q,'broadcast')+'\n\n## 如何由逻辑位置取 SFA 和 SFB\n\n对 A 的 (m,k)，scale 由该 M 块和 K 块选择；对 B 的 (n,k) 改用 N 块与 K 块。CuTe 嵌套 shape 的块内 stride 为 0，同一分组中的多个逻辑坐标会访问同一个 scale。例如 scale 粒度 (64,1,128)，A 的 (63,127) 和 (0,0) 仍共享 SFA；A 的 (64,127) 进入下一行组，B 的 n 每加 1 即进入另一 N 组。传 Torch 存储时要匹配实际 stride/major；Sm100BlockwiseScaleConfig 默认 M/N-major，可独立把 SFA 改作 K-major 而让 SFB 维持 N-major。'+src(bw,9,49),
 region(q,'profiler')+'\n\n## 从 profiler 名字找回实际配置\n\n原示例 8192³ 将 scale_vec_size_m/n/k 设为 1/128/128，并显式关闭验证。单有时长不能据以判正确。另一个名字中的 64x128f32xe4m3 和 1x128f32xe4m3 分别描述 A、B 的 FP32 scale 及其二维粒度、E4M3 payload。其 epilogue 以 FP32 计算，C/D 为 FP16；MMA tile 64×128×128、cluster 1×1×1、1SM，A/B/C/D 皆列主序，major mode 对齐 16 个元素。无需 beta*C 时可选择 C=void。'+src(bw,58,89),
 region(q,'transpose')+'\n\n## M 很小时怎样避免空算\n\n若所选矩阵指令最小 M 为 64，而该路径有更窄的 N，考虑改算转置问题 Dᵀ=α BᵀAᵀ+β Cᵀ。除了交换 M/N 和矩阵角色，也必须交换两个 scale 的 M/N 粒度。原 A 行主、B 列主、D 行主的例子，转置后左矩阵仍为行主、右矩阵列主、输出变成列主。原 scale M=1、N=128 要随之改成 M=128、N=1。取不对称 scale 的合成输入验证，否则误交换很难在均匀数据中暴露。'+src(bw,91,104)]),CPP+'#scale-layout');sub(CPP+'#scale-layout',link(CPP,q,'区分软件缩放的广播轴、profile 命名与转置')+'。')
 page(s,'分组 GEMM · 将全局 tile 还原到 expert 和局部坐标','持久化 grouped kernel 用少于总 tile 数的 CTA 在一个 launch 中处理多个问题。工作量取决于各问题的 tile 数及每 tile 的 K 规约长度；只看有几组不足以估尾波。',
 '\n\n'.join([region(s,'round-robin')+'\n\n## 用前缀和查某个 block 取哪个 tile\n\n将各组的 tile 平铺到一个全局一维区间，CTA 使用自己的 block id 起步，每处理一次加 gridDim.x。例：三组各有 2、0、3 个 tile，前缀为 0、2、2、5。gridDim.x=2 时，CTA 0 取全局 0、2、4，即第一组局部 0、第三组局部 0、2；第二组没有有效工作。局部坐标再按该组 M/N 排布解码，不能拿总网格 M 代入。'+src(gr,26,91),
 region(s,'triangle')+'\n\n## 对称 rank-2k 如何避免无效三角区\n\n普通矩形 round-robin 会让部分 CTA 反复取到不用计算的上/下半区。下三角的方块可为第 i 行累计 i+1 个活动 tile；先由三角数确定工作编号 t 落入哪一行，再用 t 减去该行起点求列。3×3 的活动项顺序为 (0,0)、(1,0)、(1,1)、(2,0)、(2,1)、(2,2)。上三角交换宏观 i、j。非方形及不能整分的网格要核超出实际问题或三角区的 tile，不能把方阵简单推广。'+src(gr,92,248),
 region(s,'visitor')+'\n\n## 哪些输入值得让 host 预先计算调度\n\n默认 kDeviceOnly 由 warp 内每 lane 取一个问题，算它包含的 tile 数，再以 warp 前缀和建立各问题覆盖区间；命中当前全局 tile 的 lane 广播 problem_idx 和起始 tile。kHostPrecompute 预先为每个 block 保存一串 (problem_idx, problem_starting_tile)。当形状当前只在设备上可见，回传和预计算可能抵消收益；当 host 已有问题列表且可与其他 kernel 重叠，则可单独测这笔成本。各组 K 长度差异很大时，即使 tile 个数均分，CTA 的实际计算时间也会不同。按 K 排序后应核整批时长，短组与长组的新分配、调度开销和输出的组次序分别验。'+src(gr,249,387)]),CUDA+'#geometry');sub(CUDA+'#geometry',link(CUDA,s,'分组与三角 tile 的调度、空分段和 host 预计算')+'。')
 # Map only claims explicitly treated above; don't transfer unrelated text because it shares the file.
 pending={r['member'] for _,r in rows('r15_b_reconciliation.tsv.gz') if r['state']=='需继续判读'};ft=dict(rows('r03_b_final_units.tsv.gz'));out=[]
 for _,r in rows('r15_b_members.tsv.gz'):
  i=r['member']
  if i not in pending:continue
  z=ft.get(int(r['physical'])) if r['input']=='r03_b_final_units.tsv.gz' else None;f=r['path'] or (z.get('source','') if z else '');bl=r['blob'];n=r['line'] or (z.get('start','')if z else '');end=(z.get('end',n)if z else r['end']or n)
  if not f or not n.isdigit():continue
  if re.search(r'(?:^|/)(?:ATTRIBUTIONS(?:-Python)?|LICENSE(?:S)?|COPYING|THIRD_PARTY_NOTICES)(?:[./_-]|$)',f,re.I):
   out.append([i,'排除：此固定资产为第三方许可条款、归属或再发布条件；已作为权源，不含所问 GPU 实现/计数命题','']);continue
  if '/tirx_guide/' in '/'+f or f.startswith('tirx_guide/'):
   out.append([i,'排除：TIRx 编译前端的实际教程/实现，不作为五栈原编程材料；独立厂家规范另证','']);continue
  if r['repo']=='.' and f.startswith(('src/aka/resources/prompts/','docs/session-capture-')):
   out.append([i,'排除：代理提示或对话采集工程的规则和吞吐，不属于 GPU 编程和 NCU','']);continue
  if f not in (fm,bw,gr,'media/docs/grouped_scheduler.md'):continue
  if not bl:continue
  real=source(r['repo'],bl);raw=' '.join(s.strip()for s in real[int(n)-1:int(end)]).lower();dest=''
  if any(x in raw for x in ('copyright','redistribution','disclaimer','conditions and the following','copyright holder','liability','software, even if','in binary form','merchantability')):out.append([i,'排除：该行是该文件许可/版权声明，无单独技术合同','']);continue
  if f==fm:
   if re.search('mla|absorbed|power.of.two|paging|latent head|b2b mode',raw):dest=p+'#mla' if 'backward' not in raw else p+'#backward'
   elif re.search(r'backward|dq |odo|d_vo',raw):dest=p+'#backward'
   elif re.search('padding|nan|apply_mask|fusion|mask.*accumulator|total_length',raw):dest=p+'#varlen'
   elif re.search('head.?dim|generation|context|two tiles|pingpong|sm103',raw):dest=p+'#forward'
  elif f==bw:
   if re.search('swapp|transpos|smallest|small dimension',raw):dest=q+'#transpose'
   elif re.search('profiler|kernel naming|alignment|can be void|64x128f32',raw):dest=q+'#profiler'
   elif re.search('scale factor tensors|software scaling|scalegranularity|broadcast|0 element stride|frameworks like torch|major the m/n',raw):dest=q+'#broadcast'
  elif f.endswith('grouped_scheduler.md'):
   if re.search('triang|swap.*macro|rank2k',raw):dest=s+'#triangle'
   elif re.search('precomput|host.side|deviceonly|prefix sum|balance|sorting problem',raw):dest=s+'#visitor'
   elif re.search('tile_idx|round.robin|next_tile|one or more tiles|problem visitor|persistent kernel|global.*tile',raw):dest=s+'#round-robin'
  if dest:out.append([i,'已写：原主题、算法和具体输入与该读者段核对',dest])
 dump('r15_b_reviewed_docs.tsv.gz','member disposition primary',out)
if __name__=='__main__':run()
