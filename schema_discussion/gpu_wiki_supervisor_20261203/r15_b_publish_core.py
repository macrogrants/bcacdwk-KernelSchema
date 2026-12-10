"""Build the reader edition from reviewed technical sections. The generated source inventory stays in discussion."""
import os
from pathlib import Path
D=Path(__file__).resolve().parent
os.environ['R15_B_RENDER_ROOT']=str(D/'r15_stage/gpu_wiki')
from r15_b_common import *
from r15_b_profile import table
from r15_b_assert import url
from r03_b_source import POOL,g
import shutil
EV=D/'r15_b_evidence_pages/gpu_wiki'
GP='programming/cuda-cpp/grouped-and-quantized-gemm.md';AT='programming/cuda-cpp/attention-cache-contracts.md';MO='programming/cuda-cpp/moe-routing-and-combine.md';RE='programming/cuda-cpp/recurrent-state-contracts.md';FQ='programming/cute-dsl/operator-entry-points.md'
def add(pg,an,title,payload):
 return region(pg,an)+'\n\n### '+title+'\n\n'+payload
def orig(repo,p,a,b,title):return '['+title+']('+url(repo,p,a,b)+')'
def fresh_base():
 init()
 from r15_b_nav import run
 run()
def authored():
 for name,parent in [
  ('programming/cute-cpp/blackwell-fmha-paths.md',CUTEOPS+'#atom'),('programming/cute-cpp/blockwise-scale-granularity.md',CPP+'#scale-layout'),('programming/cuda-cpp/grouped-tile-scheduling.md',CUDA+'#geometry'),('programming/cuda-cpp/sm-specific-library-preconditions.md',KERN+'#libraries')]:
  text_=(EV/name).read_text();put(name,text_);sub(parent,link(parent,name,real_title(name))+'。')
def half():
 p='programming/cuda-cpp/half-conversion.md';r='reference-projects/cutlass';f='include/cutlass/half.h'
 head='CUDA device 编译且 __CUDA_ARCH__ 至少为 530 时，CUTLASS 的 half_t 数值转换走硬件 intrinsic。host 编译没有这个设备宏。改动调用参数的类型会改变选中的 intrinsic 或回退路径；仅看到源码中反复出现 530 无法判断实际调用的是哪一个。'
 body=[add(p,'conversion-path','选择转换方向和输入类型',table(['调用方向','SM 5.3 及以上的设备路径','其他编译路径'],[
 ('float → half_t','__float2half_rn，舍入至最近偶数','host 启用 F16C 时可用最近舍入指令，否则由软件按符号、指数与尾数转换。'),
 ('带符号 int → half_t','__int2half_rn','先转为 float 再走浮点转换。'),
 ('unsigned → half_t','__uint2half_rn','先转为 float 再走浮点转换。'),
 ('half_t → float','__half2float，扩展已有半精度表示','host 可用 F16C，其他路径从半精度位型构造 FP32。')])+'\n\n同一版本其他依赖半精度比较/算术的算子也可能检查 530；这些是另外的操作。上述四行只回答 convert 的方向与舍入。'+orig(r,f,195,269,'浮点缩窄与舍入')+' · '+orig(r,f,274,345,'整数与扩展路径')),
 add(p,'ties','如何检测错误的截断、次正规或有符号零','在 1 附近，FP16 相邻两个数之差为 2⁻¹⁰。输入 1+2⁻¹¹ 恰在中点，输出应回到最低保留位为偶数的 1；将尾数往上移一个刻度，中点会向上取到第二个邻数。以下是按固定头在 host C++17 下执行得到的原始 16 位编码。\n\n'+table(['FP32 输入','应得 FP16 位型','检验目的'],[('1 + 2⁻¹¹','0x3c00','偶端在下'),('1 + 3·2⁻¹¹','0x3c02','偶端在上'),('2⁻²⁴ / 2⁻²⁵','0x0001 / 0x0000','最小次正规与到零的中点'),('65504 / 65520','0x7bff / 0x7c00','最大有限值与溢出边界'),('−0.0','0x8000','零的符号')])+'\n\n可在包含 CUTLASS 头的主机程序中复验：\n\n~~~cpp\n#include <cassert>\n#include <cmath>\n#include "cutlass/half.h"\nint main() {\n  float midpoint = 1.0f + std::ldexp(1.0f, -11);\n  assert(cutlass::half_t(midpoint).raw() == 0x3c00);\n  assert(cutlass::half_t(2049).raw() == 0x6800);\n  assert(cutlass::half_t(2051u).raw() == 0x6802);\n}\n~~~\n\n要检查自己 kernel 的设备路径，分别保留编译参数、PTX/cubin 和实际输出。host 边界测试能验证这里的位型预期，不能替代目标卡计时。')]
 page(p,'CUTLASS half_t · 何时使用原生转换，边界怎样验',head,'\n\n'.join(body),CUDA+'#types');sub(CUDA+'#types',link(CUDA,p+'#conversion-path','按 float、int、unsigned 与反向转换选择路径')+' · '+link(CUDA,p+'#ties','用七个边界值检验 FP16 舍入')+'。')
def copies():
 p='programming/cute-dsl/copy-and-completion.md';ref='python/CuTeDSL/cutlass/cute/algorithm.py';repo='reference-projects/cutlass';fi='flashinfer/cute_dsl/attention/gqa_decode.py';d='reference-projects/flashinfer'
 b=[add(p,'partition','两边的元素总数一样，可以直接 copy 吗','先按同一个 CopyAtom 的线程/值布局分区。固定版的接口对主 tensor 核元素位宽、rank 和相应 mode 的大小；分片的通常形状是 (V, Rest...)，mode 1 的 size 必须相同。若一侧逻辑 shape 为 (4,8)，另一侧为 (8,4)，两边都是 32 个元素，但 Rest 分别为 8 与 4，不能因此匹配。使用 pred 时，其 profile 要与 atom 消费 V 后余下的 mode 相容；该实现把 V 的嵌套 rank 限为至多 2。\n\n快速检查可对已经分区的对象运行下列两项，然后按 atom 验证方向、地址空间和位宽。\n\n~~~python\nassert cute.rank(src_part) == cute.rank(dst_part)\nassert cute.size(src_part, mode=[1]) == cute.size(dst_part, mode=[1])\n~~~\n\n'+orig(repo,ref,486,561,'CopyAtom 接口与限制')),
 add(p,'tma','TMA 的多播参数和普通 pred 有什么区别','TMA 从 global 将 tile 写到 shared 时，producer 要有该组 tensor map、目标 stage 和跟踪完成字节的 mbarrier；向多个 CTA 广播时还需指定目的 rank 的 mask。pred 决定哪些逻辑位置参与，mcast_mask 决定哪些 CTA 收到 tile，二者作用不同。在此版 CuTe 的 TMA 调用面，atom 可接收 tma_bar_ptr、mcast_mask、cache_policy。由原 atom 管单线程发起的情形不要另在外部任意缩窄选举范围。反向 TMA store 的完成用其 bulk group 协议。'+orig(repo,ref,529,560,'TMA 变体与谓词')+' · '+link(p,PTXC+'#memory','按搬运方向核完成机制')),
 add(p,'tmem-read','为什么从 TMEM 读回后要区分 producer 与 consumer 的到达','FlashInfer 固定 GQA decode 中，colsum_load 先等待本 phase 的 producer 屏障，从该 phase 的 TMEM 分片读到新建的 Float32 寄存器 tensor，再执行 fence_view_async_tmem_load，通知 consumer 后才返回寄存器值。初始化 O/colsum 用相反方向的 TMEM store atom，最后执行 store 侧 fence。把另一段局部变量硬套进来会混淆源、目的、屏障和 phase；真正决定选择的是这四项。'+orig(d,fi,1390,1414,'读回和初始化的两个方向')),
 add(p,'peer','同一个 peer store 能给 max 和 sum 共用一把屏障吗','在同一 decoder 的 cluster 蝶形归约中，第 i 步取 peer rank = 当前 split id XOR (1 << i)，仅处理该掩码小于 kv_splits 的步。目的 shared 指针和到达用的 mbarrier 都映射到这个 peer。发送后先作 CTA acquire-release fence，再在本 CTA 等配对的本地 barrier，读取收到的值。前一轮对 score 取 max，后一轮对 colsum 做加法；它们使用不同缓冲片及屏障段，后一段的索引在 max_reduction_iters 后开始。把这两处合成“copy 到 shared”会丢失屏障身份和归约操作。'+orig(d,fi,1739,1758,'max 的 peer 地址与本地等待')+' · '+orig(d,fi,1774,1792,'colsum 的第二段屏障'))]
 page(p,'CuTe DSL copy · 先选分片，再选完成协议','cute.copy 的调用拼写相同。要决定下一条读能否开始，先写下 atom、源与目的空间、谁发起、由哪个事件证明完成。V/Rest 形状不合法时在生成阶段就应处理，绕过等待则是另一类错误。','\n\n'.join(b),DSLOPS+'#stages');sub(DSLOPS+'#stages',link(DSLOPS,p+'#tmem-read','在实际 decoder 中区分 TMEM 读回、写入与 peer 完成')+'。');sub(DSLOPS+'#layout',link(DSLOPS,p+'#partition','总元素数相等但分片不能 copy 的反例')+'。')
def bridge_A():
 base=D/'r15_a_cross_sections'
 for f in sorted(base.rglob('*.fragment')):
  path,tag=f.relative_to(base).as_posix().removesuffix('.fragment').split('.md--');s=f.read_text();s=s.replace('按实际源文件核对调用条件。归约子组、库内部缺省 SM 数、工作负载资源估算与真实设备查询分别使用。工程注释和源码分支各保留自身证据层。','')
  sub(path+'.md#'+tag,s)
if __name__=='__main__':fresh_base();authored();half();copies();bridge_A()
