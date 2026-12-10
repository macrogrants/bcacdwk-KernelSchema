from r15_b_publish_core import *
from r15_b_assert import source
from r03_b_source import valid_license
def run():
 p='programming/cute-cpp/partition-and-stage-checks.md';dst=CUTEOPS+'#stages';c='reference-projects/cutlass';ss='include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp';rs='include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp';it='include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h';cp='include/cute/algorithm/cooperative_copy.hpp'
 text_=[add(p,'matching-mnk','在 Hopper 的分区断言中，哪两轴必须等长','SS 的主循环在 warpgroup 的 MMA 分区中把 A 写成 (MMA, MMA_M, MMA_K, PIPE)，B 对应 (MMA, MMA_N, MMA_K, PIPE)。accumulator 的 M 对 A 的第 1 轴，N 对 B 的第 1 轴；两边的第 2 轴都是本次规约的 K。保持 A/B 的总元素数相同并不保证这些逐轴条件成立。例如把 A 的 M 分片从 2 个子块减到 1 个，同时加倍 K，逻辑总数可不变，accumulator 的 M 和 B 的 K 两项检查都会暴露问题。RS 还需把 A 从 shared 重切为寄存器输入，检查 source/destination 对应的 CPY_M 与 CPY_K。'+orig(c,ss,445,469,'SS 的四个分区 mode')+' · '+orig(c,rs,554,578,'RS 的 A 重切与 MMA_M、MMA_N、K')),
 add(p,'pipe','两个张量的 PIPE 一样大就能安全重用 stage 吗','A/B 分片的第 3 轴是 PIPE，这里的大小必须相同，因为 consumer 用同一 read_stage 为这次 GMMA 选两侧数据。政策指定的 stage 数还要与各自未分区的 shared view 一致。形状相符后，再检查 producer 复用 buffer 前是否等到了空槽；consumer 必须等当前 phase 的满屏障，使用完成后再 release。改变流水深度除了改变索引模数，也会改变共享存储与潜在驻留。'+link(p,KERN+'#sm90-ss-pipe','array SS 特化中同一问题的反例')+' · '+orig(c,rs,563,581,'在 RS 特化中的配对检查')),
 add(p,'iterator','为什么把 C 当作 multiplicand 或把 OpDelta 改成 2 会失败','在本头的 warp 级 MmaTensorOpMultiplicandTileIterator 中，kOperand 是 A/B 的选择器。该 iterator 专为乘数访问设计，C 的累加布局应用相应的 accumulator 访问器。以 32-lane、64 位 congruous 特化为例，K 分区和 LDSM 的基本 tile 决定连续/跨步维须整分；它还明确要求 kOpDelta==1，后者的单位是 MMA operation 间隔。仅想选择另一个输入 tile 时不能把 OpDelta 改为 2 应付坐标误差，应该从原 iterator 支持的 tile offset 进入。'+orig(c,it,99,165,'具体特化、A/B 与 LDSM 几何')+' · '+orig(c,it,165,197,'迭代步长的静态门槛')),
 add(p,'cooperative-copy','合作搬运能顺便做类型转换吗','在固定版 cooperative_copy 的通路，源和目的 value_type 必须相同，两个引擎各自要位于 global 或 shared。就算两个元素都是 16 位，half 与 BF16 也不是相同类型；cast 指针并不能替数据做数值转换。函数随后依据两端布局与线程数选共同可向量化宽度。若目标是改变元素表示，显式选数值转换步骤后再安排分片，不能只改一个 D tensor 的别名。'+orig(c,cp,115,156,'两端类型和存储空间的实际检查'))]
 page(p,'CuTe 分区 · M/N/K、stage、访问器和数据类型怎样配对','从实际 producer/consumer 的两个视图读 mode 的角色。相同的 C++ 表达式在不同算法里可能指不同语义，因此这里以限定的 SM90 collective、warp iterator 或 cooperative_copy 为单位。','\n\n'.join(text_),dst);sub(dst,link(dst,p+'#matching-mnk','为什么等元素数仍不满足 Hopper 的 MMA 分区')+' · '+link(dst,p+'#pipe','等长的 PIPE 之外还要等哪个 phase')+'。');sub(CUTEOPS+'#layout',link(CUTEOPS,p+'#cooperative-copy','同位宽不同 value_type 时能否直接合作搬运')+'。')
 dest=WRAP+'#overload-width';sub(WRAP+'#ld',region(WRAP,'overload-width')+' **b16/b32/b64/b128 与 C++ 对象大小。** 在 CCCL 这些具名包装器中，若固定头写 sizeof(_B32)==4，实际模板对象必须正好四字节；B16/B64/B128 的同类断言分别要求 2/8/16 字节。sizeof 只判表示宽度，不保证指针对齐、地址空间或 memory order。例：大小四字节的结构可以通过这个宽度检查，但若要当成 shared 目标还应走相应 space 标签并检查地址。固定实现用 bit cast 或等宽约束传寄存器；实机转换和舍入需使用 cvt 或数值类型转换。')
 # Attach an original wrapper example, rather than using a generated width table.
 ccc='reference-projects/flashinfer/3rdparty/cccl';raw=allrows('r03_b_cccl_ptx.tsv.gz')
 example=next(x for x in raw if x['wrapper_symbol']=='tcgen05_st_16x64b' and x['header_path']) if any(x['wrapper_symbol']=='tcgen05_st_16x64b' for x in raw) else next(x for x in raw if 'tcgen05_st' in x['wrapper_symbol'])
 sub(WRAP+'#overload-width',orig(ccc,example['header_path'],int(example['wrapper_definition_lines'].split(',')[0]),int(example['wrapper_definition_lines'].split(',')[0])+18,'一个实际的 B32 寄存器签名和条件')+'。')
 # Record exact scope + predicate; old captures under excluded parents never become eligible by similarity.
 eligible={(r['repo'],r['path']):r['license']for _,r in rows('r11_a_source_files.tsv.gz')};out=[]
 for _,r in rows('r15_b_members.tsv.gz'):
  if not r['primary'] or r['kind']!='compile assertion' or not r['line'].isdigit():continue
  rep,path,bl,n=r['repo'],r['path'],r['blob'],int(r['line']);val=r['normalized'].removeprefix('该实例通过编译的必要断言 ');a=''
  if not valid_license(eligible.get((rep,path),''))or '/prs/'in path:continue
  if 'include/cutlass/gemm/collective/sm90_mma_' in path and 'gmma' in path:
   if not ('size<' in val and '==' in val):continue
   line=source(rep,bl)[n-1];comment=line.split('//',1)[-1].strip().upper() if '//'in line else ''
   if comment in ('M','N','K','MMA_M','MMA_N','MMA_K','CPY_M','CPY_K') and re.search(r'(tCsA|tCrA|tCsB|tCrB|accum|copy_view)',val):a=p+'#matching-mnk'
   elif comment in ('PIPE','STAGE','STAGES') and all(s in val for s in ('size<3>','tCsA','tCsB')):a=p+'#pipe'
  elif path.endswith('/mma_tensor_op_tile_iterator.h') and re.sub(r'\s','',val)in ('kOperand==Operand::kA||kOperand==Operand::kB','kOpDelta==1'):a=p+'#iterator'
  elif path.endswith('/algorithm/cooperative_copy.hpp') and ('value_type' in val or re.search('is_(?:s|g)mem<(?:Src|Dst)Engine>',val)):a=p+'#cooperative-copy'
  elif 'libcudacxx/include/cuda/__ptx/instructions/generated/' in path:
   if m:=re.fullmatch(r'\(?sizeof\s*\(\s*_?B(16|32|64|128)\s*\)\s*==\s*(2|4|8|16)\)?',val):
    if int(m[1])==8*int(m[2]):a=dest
  if a:out.append((r['member'],rep,path,bl,n,val,a))
 dump('r15_b_release_partition_members.tsv.gz','member repo path blob line predicate primary',out)
if __name__=='__main__':run()
