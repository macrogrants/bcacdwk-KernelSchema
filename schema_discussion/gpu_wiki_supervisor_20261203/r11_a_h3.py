from collections import defaultdict,Counter
from pathlib import Path
import hashlib,re
from r09_b_common import D,C,rows,dump
from r11_a_source import spans
N=[
'线性 global→shared 用 complete_tx::bytes，shared→global 的 bulk group 由发起线程提交、等待。','tensor map 的坐标、方向与 completion 配对；multicast mask 指各目的 CTA rank，目的 shared 偏移相同。','bulk copy 的变体会按 dtype 与 op 归约到目的区域；方向和适用类型查该语法行。','转换以 rounding、饱和和 pack 说明操作；区分 RN、RP 与 stochastic 及各自目标。','discard.global.L2 指定地址范围与尺寸；无对应写回或 fence 保证可据此推断。','st.async 的 cluster shared 写向指定 mbarrier 完成记账，检查源目 CTA 及 phase。','add.f32x2 对两个 FP32 lane 各自相加。','fma.rn.f32x2 对两个 lane 分别融合乘加，显式 rounding。','max 支持所列 scalar/变体；实测 max.f32x2 四版 ptxas 均报类型错误。','mul.f32x2 两个 FP32 lane 各自相乘。','sub.f32x2 在本工具链可映射为输入取负的 FADD2。','atom 返回旧值再作指定的原子读改写；空间/类型与 scope 匹配，red 没有相同返回合同。','barrier.red 的 popc 对参与 CTA 线程的谓词计数；barrier 的编号、线程数和一致参与由语法限定。','cluster arrive 和 wait 在多个 CTA 间建立同步；单次 wait 不能替代匹配到达。','从 try_cancel 响应读取取消是否成功，根据该结果取被取消的 CTA id。','try_cancel 尝试领取还未开始的 cluster 工作；写回响应并据 mbarrier 完成，不能预设每次成功。','arrive 作用在指定 barrier 的当前 phase，期望到达数与 transaction completion 独立记账。','phase 完成取决于 pending arrivals 与待完成 transaction；parity 随 phase 翻转。','对内存序和 scope 区分 CTA、cluster、GPU 或 system；fence 不能替代线程会合。','warp 参与 mask 相同；f32 类型列 min/max，整数 add 是另一变体。','commit 让 mbarrier 跟踪该 issuing thread 同组的先前异步 tcgen 操作。','M128、group1 时 D 的逻辑坐标由 TMEM 的 lane/列映射；不能把地址直接解释成普通二维 global buffer。','TMEM 分配列数是 [32,512] 的 2 的幂，释放之前完成 D 的使用。group2 两侧按规范参与。','tcgen05.cp 使用 shared descriptor 与 TMEM 地址；按 shape 指定跨 datapath 的复制。','tcgen05.ld 将 TMEM 数据拉到 warp 寄存器；访问形状、repeat 和 pack 决定返回量。','独立 shift 按 32-byte 单元下移 TMEM；与 MMA 融合 .ashift 有不同形参和发出指令。','区分 wait::ld 与 wait::st；对空队列的独立探针不能替代真实有依赖 load/store。','descriptor 表 42 中 D dtype 使用 bits 4–5；同 mnemonic 下两个 D 表示须从位和读回一起判断。','MMA、资源申请/释放与 TMEM load/store 的发起主体不同；表 46 及安全/非安全双 CTA 释放顺序表 47–48。','kind、CTA group、MNK 与 scale size 要取同一形状表行；某一 tile K 不能当单条指令 K。','base MMA 要分 SS/TS、blockscaled/non-blockscaled；.ashift 的 A 是 TMEM。','warp-specialized 语法按 group::1、B collector 与 kind 选择；.ws.ashift 负控未通过。','K96、block32 分别需 M×3 和 3×N 的 SFA/SFB；block16 分别是 M×6 和 6×N。','16-bit D 元素可位于 32-bit TMEM word 的低半，内存中的 D packing 与 ALU 精度分开。','before_thread_sync/after_thread_sync 对应不同侧的排序，不能彼此替换或充当完整 barrier。','同 warpgroup 内四个 warp 的可读 TMEM lanes 分别对应连续的 32 行范围。','pack::16b 将两个 16-bit chunk 组合到返回的 32-bit 寄存器；查看 emitted LDTM 的修饰。','ldmatrix 以 warp 协作从 shared 装载寄存器片段，形状、x 数与 trans 决定映射。','mma.sync 的 shape、布局、dtype 和各 lane fragment 共同选变体。INT8/二值 warp MMA 不等于 tcgen05.kind::i8。','movmatrix 在 warp 提供的寄存器片段之间作选定的矩阵变换。','stmatrix 令 warp 按所选 shape/x 数将寄存器 tile 写入 shared。']
def main():
 dirs=C/'h3/local/r8-sm103';groups=defaultdict(list);archive={};spec=[];cross=[]
 for i,r in rows('r08_a_manual.tsv'):spec.append(['PTX ISA 9.1',r['anchor'],N[i-2],r['fixed_url'],r['original_chapter'],'r08_a_manual.tsv:'+str(i)])
 assert len(spec)==len(N)
 for i,r in rows('r08_a_sass_manual.tsv'):spec.append(['Binary Utilities 13.1.1',r['opcode'],r['short_interpretation'],r['url'],'表 8 行 '+r['tr_including_headers']+'；该节写 CC10.0/12.0，10.3 后缀按 cubin 实证','r08_a_sass_manual.tsv:'+str(i)])
 for tab in ['r08_a_builds.tsv','r08_a_version_builds.tsv']:
  for i,r in rows(tab):
   b=dirs/r['archive_relative_to_local_r8_sm103'];v=r.get('toolkit','13.1.1');isa=r.get('isa','9.1');checked=[]
   for fname,key in [('probe.ptx','ptx_sha256'),('probe.cubin','cubin_sha256'),('probe.sass','disassembly_sha256')]:
    if r[key]:assert hashlib.sha256((b/fname).read_bytes()).hexdigest()==r[key],(b,fname);checked.append(fname)
   assert bool(r['cubin_sha256'])==(r['ptxas_rc']=='0')
   source=' '.join((b/'probe.ptx').read_text().splitlines()[:6]);pc=r['selected_relative_pcs_see_full_sass'];group=(r['form'],v,isa,r['condition'],r['manual_anchor']);groups[group].append((r['target'],r['ptxas_rc'],pc,tab+':'+str(i)))
 for (form,v,isa,condition,anchor),s in groups.items():
  assert {x[0] for x in s}=={'sm_103','sm_103f','sm_103a'}
  ok=[x[0] for x in s if x[1]=='0'];bad=[x[0] for x in s if x[1]!='0'];obs=' | '.join(x[0]+' '+x[2].split(';')[0][:160] for x in s if x[1]=='0')
  cross.append([form,v,isa,condition,', '.join(ok),', '.join(bad),obs,anchor,', '.join(x[3] for x in s),'逐输入和成功输出散列已重读；实际 PC 与该实例绑定，拒绝看同版诊断。'])
 dump('r11_a_manual.tsv','authority anchor_or_opcode reading fixed_source coordinate R8_original',spec)
 dump('r11_a_build_matrix.tsv','form toolkit PTX_ISA operands_or_condition targets_with_cubin rejected_targets first_selected_site_by_target authority_anchor source_records scope',cross)
 links=[]
 for n in ['r10_a_secondary.tsv','r10_a_b300.tsv','r10_b_h1.tsv.gz','r10_a_ath.tsv','r10_a_historical.tsv','r10_a_records.tsv']:
  for i,r in rows(n):
   a=r.get('action',r.get('disposition',''));anchor=r.get('main_anchor',r.get('anchor',''))
   if 'R11' not in a and not anchor.startswith('programming/'):continue
   claim=r.get('reader_use',r.get('interpretation',''));quality=r.get('evidence','');role=r.get('field',r.get('metric',''));value=r.get('source_value',r.get('value',''));cond=r.get('conditions','');loc=r.get('source_coordinate',r.get('physical_source',''))
   links.append([n+':'+str(i),r['id'],r.get('main_id',r.get('primary','')),r.get('original_subject',r.get('original_device','')),role,value,cond,claim,quality,loc,anchor,a,'原卡、软件配置、作者观察按源层级，不补造目标运行'])
 dump('r11_a_cross_r10.tsv','R10_record id R10_primary subject field source_fact condition reader_use evidence coordinate anchor action boundary',links)
if __name__=='__main__':main()
