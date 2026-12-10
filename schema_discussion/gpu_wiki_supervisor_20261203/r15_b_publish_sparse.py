from r15_b_publish_core import *
from r15_b_assert import source
from r03_b_source import valid_license
def run():
 c='reference-projects/cutlass';p='programming/cute-cpp/sparse-mma-and-stride-contracts.md';par=CUTEOPS+'#atom';s100='include/cute/atom/mma_traits_sm100.hpp';s120='include/cute/atom/mma_traits_sm120_sparse.hpp';stride='tools/util/include/cutlass/util/packed_stride.hpp';complex_='include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h';des='include/cute/arch/mma_sm100_desc.hpp'
 blocks=[add(p,'sparse-metadata','SM100 的稀疏 metadata 和 SM120 的 E fragment 是同一接口吗','在 SM100 的 TF32、F16/BF16、整数、F8F6F4 的具名 SS 稀疏 mma_unpack 路径中，.with(...) 要使 sparse_args 成为恰含一个 uint32_t 的 tuple；D/C 为 TMEM，A/B 在 rmem 中持有 shared descriptor。该值是指向 TMEM metadata 的编码：取最低位作为 id2，再清除该位得到对齐的 metadata 地址。不能把一个普通二维稀疏 mask 指针或两项参数直接塞进 tuple。SM120 的 warp 稀疏接口在 A 端先 unzip 出 tA、tE，再分别重解释为 RegTypeA、RegTypeE 的寄存器数组。对照源必须区分这两种 metadata 所在位置与传递形式。'+orig(c,s100,1756,1795,'SM100 的空间、单项 tuple 和最低位')+' · '+orig(c,s120,148,181,'SM120 的 A/E 拆包和按寄存器检查')),
 add(p,'recast','大小检查应该数逻辑元素还是 recast 后的寄存器字','MMA unpack 先用 atom 的 ARegisters/BRegisters/CRegisters（适用时还有 D/E）取得元素类型和数组 extent，再 recast 原分片。size(rA)==RegNumA 检的是此时的寄存器项数；若 FP16 两元素打包为一个 uint32_t，四个逻辑半精度元素只有两个接口字。反例是直接把逻辑元素数当 RegNumA，既有可能拒绝合法包，也有可能让错误的布局掩盖在相等的总元素数里。'+orig(c,s120,148,180,'recast 和各 operand 的数组 extent')+' · '+link(p,'programming/cute-cpp/hopper-mma-operands.md#accumulator','同一 N 因累加精度不同而改变字数')),
 add(p,'packed-stride','packed stride 为什么要求动态字段为整型','固定帮助函数在 (M,K,L) 上有两种密排方式：当第二个轴固定为 1，动态的第 0 轴填 K；若第 0 轴固定为 1，动态的第 1 轴填 M。批维 L>1 时第三步长设为 M×K，L≤1 时设为 0。取 M=3、K=5、L=2，得到 (5,1,15) 或 (1,3,15)；把 L 改成 1，最后一项都变成 0。这些特化以 std::is_integral_v<IntT> 要求可写的动态 stride 类型是整型。固定的 cute::Int<1> 表达单位步长，不能随意用它替需要赋值的 IntT。源中 M、K 来自 int 形状，超大矩阵应检查乘积在实际计算类型内可表示；最后再转 int64 并不能修复先前的溢出。'+orig(c,stride,45,109,'两类 major 和 batch=1/多 batch 的赋值')+' · '+orig(c,'include/cutlass/detail/collective/moe_stride_utils.hpp',40,75,'MoE 内部两种对应路径')),
 add(p,'complex-warp','SM80 的“至少两个 warp”是否只见于实数 FP64 的那个例子','还有另一族明确给同样下限：SM80 complex multistage core 的相应特化先以 CTA 的 M/N/K 分别除 warp tile 求 WarpCount，再检查 M、N 的整除与 WarpCount::kCount>1。固定头含 complex<double> 和其他具名 complex 实例。这里核的是该选中 core 的 warp 数，不是所有 SM80 kernel 的设备下限。做一一对应的源码抽核时，需核该特化的 A/B 类型和布局。实数 FP64 的 (64,32,16) 对 (32,32,16) 编译对照有单独物证。'+orig(c,complex_,94,141,'complex<double> 单个特化的计算、整除和下限')+' · '+link(p,KERN+'#sm80-fp64-warp-count','独立实数 FP64 编译对照')),
 add(p,'format-code','为 scale 选 descriptor 枚举时，为什么遇到 sizeof(T)==0','SM100 descriptor 中 ScaleFormat 将 UE4M3 和 UE8M0 编成两个不同字段值（顺序为 0、1），调用端的 scale 元素类型必须匹配。to_MXF4Format 的具名分支只把 float_e2m1_t 映到 E2M1。对于未识别的 T，若选到 sizeof(T)==0 的 dependent fallback，实例化会失败。这里不是要求申请一个零字节硬件对象，错误说明应该改选输入表示或真正支持该类型的分支。不同 kind 的格式字段分别核。'+orig(c,des,207,238,'MXF4 与 scale 枚举的两个独立选择'))]
 page(p,'稀疏 MMA 与矩阵布局 · metadata、寄存器数和 packed stride 的适用域','先确定被选中的类型/架构与存储空间；相似的 is_integral、sizeof 或 size 谓词可以服务于不同问题。下面每个判断均从执行它的特化追到实际使用者。','\n\n'.join(blocks),par);sub(par,link(par,p+'#sparse-metadata','SM100 稀疏 metadata 地址与 SM120 寄存器 E 的区别')+'。');sub(CUTEOPS+'#layout',link(CUTEOPS,p+'#packed-stride','L=1 时密排 stride 的第三项为何为 0')+'。')
 rights={(r['repo'],r['path']):r['license']for _,r in rows('r11_a_source_files.tsv.gz')};gather=defaultdict(list);out=[]
 for _,r in rows('r15_b_members.tsv.gz'):
  if r['kind']!='compile assertion' or not r['primary']or not r['line'].isdigit()or not valid_license(rights.get((r['repo'],r['path']),''))or '/prs/'in r['path']:continue
  x=re.sub(r'\s+','',r['normalized'].removeprefix('该实例通过编译的必要断言 '))
  if not any(z in x for z in ('is_integral_v<IntT>','WarpCount::kCount>1','sizeof(T)==0','tuple<sparse_args','RegNum','is_tmem<T','is_rmem<T')):continue
  gather[r['repo'],r['path'],r['blob']].append((r['member'],int(r['line']),x))
 for (repo,pa,bl),rs in gather.items():
  ls=source(repo,bl)
  for i,n,x in rs:
   near=' '.join(z.strip()for z in ls[max(0,n-15):min(len(ls),n+15)]);target=''
   if (pa.endswith('/packed_stride.hpp')or pa.endswith('/moe_stride_utils.hpp'))and x=='std::is_integral_v<IntT>' and 'Stride must have an integral type' in near:target='packed-stride'
   elif pa.endswith('/default_multistage_mma_complex_core_sm80.h')and x=='WarpCount::kCount>1'and 'WarpShape::kM' in near and 'at least two warps' in near:target='complex-warp'
   elif pa.endswith('/mma_sm100_desc.hpp') and x=='sizeof(T)==0' and 'Unknown type for' in near:target='format-code'
   elif pa.endswith('/mma_traits_sm100.hpp') and 'sparse_args' in near and 'tmem_e' in near and ('tuple<sparse_args' in x or re.fullmatch(r'is_(?:tmem|rmem)<T[ABCD]>::value',x)):target='sparse-metadata'
   elif 'mma_traits' in pa and re.fullmatch(r'size\(r([ABCDE])\)==Int<RegNum\1>\{\}',x) and 'recast<' in near:target='recast'
   if target:out.append((i,repo,pa,bl,n,x,p+'#'+target))
 dump('r15_b_release_sparse_members.tsv.gz','member repo path blob line verified_predicate primary',out);print(len(out))
if __name__=='__main__':run()
