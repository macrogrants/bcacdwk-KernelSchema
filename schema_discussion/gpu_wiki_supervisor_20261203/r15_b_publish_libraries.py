from r15_b_publish_core import *
from collections import defaultdict
def run():
 p='programming/cute-cpp/selecting-a-collective.md';dest=CUTEOPS+'#atom';repo='reference-projects/cutlass';example='examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu';recs=allrows('r03_b_sm103_tests.tsv');classified=defaultdict(list)
 for i,r in enumerate(recs,2):
  c=r['mainloop_schedule'];mm=re.fullmatch(r'Kernel(PtrArray)?TmaWarpSpecialized([12])SmBlockScaledMxNvf4UltraVs(16|32)Sm103',c);assert mm,c;sz=mm[2]+' SM';vec=int(mm[3]);dispatch='指针数组' if mm[1] else '普通矩阵'
  vals=r['operand_and_scale'];cluster=r['actual_mainloop_tile_and_cluster'];classified[dispatch,sz,vec,vals,r['test_runner']].append((i,r,cluster))
 cases=[];index=[]
 for (dispatch,sm,vec,types,runner),rr in sorted(classified.items()):
  sid='schedule-'+('array-' if dispatch=='指针数组' else 'dense-')+slug(sm)+'-vs'+str(vec)+'-'+sh(types+runner)[:6];geometry=defaultdict(set)
  for i,r,x in rr:
   tile,cluster=x.split(',');geometry[tile].add(cluster);index.append((i,r['path'],r['blob'],r['start'],r['end'],r['mainloop_schedule'],x,types,runner,p+'#'+sid))
  u=rr[0][1];cases.append([region(p,sid)+dispatch+' · '+sm+' · VS'+str(vec),code(types.split(',')[0])+' / '+code(types.split(',')[-1]),'；'.join(code(tile)+' → '+', '.join(code(z)for z in sorted(cl))for tile,cl in sorted(geometry.items())),code(runner),orig(repo,u['path'],int(u['start']),int(u['end']),'原实例')])
 para=[add(p,'align','16 字节对齐究竟对应多少个元素','CUTLASS builder 在多个 A/B/C/D 参数位置用元素个数表达对齐。若该具体路径写的是 128 / sizeof_bits<Element>::value，它的物理粒度是 128 bit = 16 B：BF16 对应 8 个元素，FP8 对应 16 个，FP4 对应 32 个。不能把“对齐 16 个元素”一律翻成 16 B。还须检查基址和每行有效 stride；第一个 tile 起址对齐不保证下一行对齐。例 89 的输入、scale、输出分别有自己的类型和布局。'+orig(repo,example,83,112,'例 89 的元素、对齐和两组 tile')),
 add(p,'stages','为什么改 epilogue 会改变可用的 mainloop stage 数','先建立 CollectiveEpilogue，再选 CollectiveMainloop。例 89 的 1SM 和 2SM 路径各把自己的 sizeof(CollectiveEpilogue::SharedStorage) 作为 StageCountAutoCarveout 的参数；编译器据此在剩余共享空间内选 mainloop 级数。不能在换融合回写、C/D 元素或 cluster 后强行复用旧深度。一个仅作预算的例子：若可分配 96 KiB，每级需要 20 KiB，epilogue 从 16 KiB 增为 36 KiB，忽略对齐/屏障的上界由 4 级降为 3 级。实际 builder 还要计内部布局、屏障和其他存储。'+orig(repo,example,113,151,'两份 epilogue 与各自的 carveout')),
 add(p,'test-name','测试名中的 256×256 就是实际的主循环 tile 吗','同一冻结树内，SM103 的 39 个测试记录按普通矩阵/指针数组、有效参与 SM 数、scale vector、A/B 数值表示和实际驱动整理。每格列出真正实例化的 MMA tile，并把与它配对的 cluster 放在箭头之后；不要把列中各值做笛卡尔积。以首个 VS32 1SM 测试为例，名字有 256×256×768，但模板实际为 128×128×768、cluster 2×2×1。TestSmall(1.0,0.0) 检查的是 alpha=1、beta=0 的配置，不能用于证明带旧 C 的回写合同。\n\n'+table(['mainloop','A/B：元素与 scale 表示','已配对的 MMA tile → cluster','检查驱动','示例'],cases)+'\n\nVS16/VS32 是预期 scale 分组数；只有与该测试自己的 scale 表示配对才有意义。不同于公开例 89 默认的 UE4M3，某些 VS16 测试使用 UE8M0。通过表中形状条件是定义层的事实，实际目标上执行仍需另有结果。'),
 add(p,'layout','为什么 padding 的 buffer 应按 cosize 而非 size 分配','CuTe 的 shape 表示可访问的逻辑点，stride 指定每个轴单位步长对应的元素偏移。二维 shape (2,3)、stride (1,4) 有六个逻辑元素，最大偏移为 1+2×4=9，连续 backing store 因此要容纳十个元素。只分配六个会在逻辑坐标 (0,2) 访问偏移 8 时越界。给出带静态形状/步幅的 host 反例：\n\n~~~cpp\n#include <cute/layout.hpp>\nconstexpr auto l = cute::make_layout(cute::make_shape(cute::Int<2>{},cute::Int<3>{}),\n                                     cute::make_stride(cute::Int<1>{},cute::Int<4>{}));\nstatic_assert(cute::size(l) == 6);\nstatic_assert(cute::cosize(l) == 10);\nstatic_assert(l(1,2) == 9);\n~~~\n\n对 group、分区和 swizzle 后的 view 仍按最终映射核可达偏移。整数等长不能证明地址空间、数据类型、CopyAtom 与访问间隔全部匹配。'+link(p,'programming/cute-dsl/copy-and-completion.md#partition','DSL 两个同元素数分片的反例'))]
 page(p,'CUTLASS collective · 配对元素对齐、epilogue、stage 与 tile','实际会被实例化的是传给 builder 的配置。问题 M/N/K、MMA atom、tile 及 cluster 属于四个几何层级。在某个测试文件看过一种 tile，还不足以把它写成所有 kernel 的限制。','\n\n'.join(para),dest);sub(dest,link(dest,p+'#stages','从 epilogue 的共享存储判断 mainloop 的 stage 预算')+'。');sub(CPP+'#atom-selection',link(CPP,p+'#test-name','从 39 个测试区分实际 tile、VS16/32 与执行状态')+'。');sub(CUTEOPS+'#layout',link(CUTEOPS,p+'#layout','带 padding 的 6 个元素为何需要 10 个存储位置')+'。');dump('r15_b_release_sm103_tests.tsv','R3_line path blob start end schedule tile_cluster operand_scale checked_driver primary',index)
 # Select native APIs by the issue the reader can decide, not by how many source sites share the call spelling.
 p='programming/cuda-cpp/attention-and-gemm-dispatch.md';dst=KERN+'#flashinfer-dispatch';fi='reference-projects/flashinfer';fa='reference-projects/FlashMLA';dg='reference-projects/DeepGEMM';fb='flashinfer/gemm/gemm_base.py'
 qrows=defaultdict(dict);src=[]
 for i,r in rows('r03_b_flashinfer_dispatch.tsv'):qrows[r['routine']][r['cc']]=(r['backends'],i,r['benchmarks_README_line'])
 groups=defaultdict(list)
 for api,rr in qrows.items():
  key=tuple((cc,rr[cc][0])for cc in sorted(rr,key=lambda cc:tuple(map(int,cc.split('.')))))
  groups[key].append(api)
 tab=[]
 for k,apis in sorted(groups.items(),key=lambda v:sorted(v[1])[0]):
  sid='support-'+sh(str(k))[:9];bb=defaultdict(list)
  for cc,bt in k:bb[bt].append(cc)
  ex=qrows[apis[0]][k[0][0]];line=int(ex[2]);tab.append([region(p,sid)+'、'.join(code(a)for a in sorted(apis)), '；'.join(', '.join(cc)+' → '+(code(bt) if bt else '该版未列')for bt,cc in bb.items()),orig(fi,'benchmarks/README.md',line,line,'原表行')])
  for api in apis:
   for cc,(bt,i1,l1)in qrows[api].items():src.append((i1,api,cc,bt,p+'#'+sid))
 body=[add(p,'runtime','为什么在 CC 10.3 上，同一张支持表不能证明两个后端都能走专用 GEMM','固定 FlashInfer 0cb2bc9b 的 C++ CUTLASS runner 按 CC 进入 SM103 JIT，已列 M=128、N=128/192/256、K=768，配 FP16/BF16 两种输出，共六项。wrapper 从 packed FP4 宽度还原逻辑 K，分别核 N/K 的整除与输出/scale 形状。DSL 代码虽保留 SM103 tactic 枚举，但这个修订先把 Sm103Kernel 设为 None，而实际分支要求 sm_version==103 且 Sm103Kernel 非空；该专用列表因此不可达。两条源码事实都不证明用户的 wheel 实际选择了哪个 tactic。'+orig(fi,fb,1439,1470,'C++ 后端选择')+' · '+orig(fi,'flashinfer/jit/gemm/core.py',134,155,'JIT 配置')+' · '+orig(fi,fb,5587,5599,'DSL 发行门禁')+' · '+orig(fi,fb,5624,5670,'tactic 的实际条件')),
 add(p,'format','从 SM90 转到 SM100，只换编译目标够吗','DeepGEMM 的 NT 接口表示使用 A、Bᵀ。左右操作数与 scale 有不同布局：该版要求 LHS scale 做转置并达到 TMA 对齐，SM90 读取 FP32 scale，SM100 读取 UE8M0、每四个 scale 打进一个 torch.int。即便两套权重的 FP8 payload 一致，直接把 SM90 的 FP32 scale 指针传给 SM100 仍会错误地解释数据。先对小块做解码对照，再查实际分发与 kernel。'+orig(dg,'README.md',63,73,'DeepGEMM 的两种 scale 合同')),
 add(p,'kv-cache','FlashMLA 的 sparse decode 会怎样解释一行 656 B cache','这版的 dense decode 为 SM90、MQA、BF16；sparse decode 为 SM90/SM100、MQA、FP8；dense prefill 列 SM100/MHA，sparse prefill 列 SM90/SM100/MQA。文档中的 MQA 是 K 维 576、V 维 512 的模式。打开 FP8 cache 时，一行前 512 B 是 512 个 E4M3 的 NoPE 值，随后 16 B 保存四个 FP32 scale，各管连续 128 项，最后 128 B 是 64 个仍为 BF16 的 RoPE 分量。验证时可只改第二个 scale：NoPE 第 128–255 项受影响，最后的 RoPE 区不应改变。'+orig(fa,'README.md',59,70,'实际支持矩阵')+' · '+orig(fa,'README.md',115,125,'cache 字节布局')),
 add(p,'support','按 routine 和 CC 找下一个可试后端','下列分组只合并原版本中逐 CC 的完整后端集合完全相等的 routine。空栏只表示作者的表未给候选。找到候选后仍要过上面的运行时约束；不要用 CC 一列推断 installed wheel 的 JIT 路径。\n\n'+table(['routine（同一支持向量才合并）','原计算能力 → 作者列出的候选','固定表'],tab))]
 page(p,'GEMM 和注意力 · 先核 backend，再核 scale 与 cache ABI','实际库路径由输入编码、例程、工具和可用后端共同决定。下面三个例子使用各自独立的公开修订。','\n\n'.join(body),dst);sub(dst,link(dst,p+'#runtime','从源码区分同一 CC 的 C++ JIT 和被关闭的 DSL 分支')+' · '+link(dst,p+'#support','按 routine 查候选后端')+'。');sub(KERN+'#libraries',link(KERN,p+'#format','从 Hopper 切换 Blackwell 时怎样转换 scale')+' · '+link(KERN,p+'#kv-cache','FlashMLA 的 656 B 量化 cache')+'。');dump('r15_b_release_flashinfer.tsv','R3_line routine CC backend primary',src)
if __name__=='__main__':run()
