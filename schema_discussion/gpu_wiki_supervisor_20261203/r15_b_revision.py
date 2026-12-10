from r15_b_common import *
def move_events():
 path=W/Path(BF).parent;rep={}
 for src in path.glob('call-*.md'):
  n=src.relative_to(W).as_posix();p='programming/cuda-cpp/'+src.name;txt=src.read_text()
  def cv(m):
   l=m[2];path0,sep,frag=l.partition('#')
   if not path0 or '://' in path0:return m[0]
   dest=(src.parent/path0).resolve().relative_to(W).as_posix()+('#'+frag if sep else '');return link(p,dest,m[1])
  txt=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',cv,txt)
  put(p,txt);src.unlink();rep[n]=p
 if rep:
  s=(W/BF).read_text()
  for n,p in rep.items():s=s.replace(']('+Path(n).name+')',']('+os.path.relpath(p,Path(BF).parent)+')')
  put(BF,s)
  dump('r15_b_calls.tsv.gz.tmp','member disposition primary',[]) if False else None
  data=allrows('r15_b_calls.tsv.gz')
  for r in data:
   pg,sep,frag=r['primary'].partition('#')
   if pg in rep:r['primary']=rep[pg]+sep+frag
  dump('r15_b_calls.tsv.gz','member disposition primary',(r.values() for r in data))
def manual():
 sub(PR+'#kernel-name-decoding','''原权限内可用 ATH 的 `get p:data/knowledge/nvjet-kernel-naming.md` 对照名字。作者示例 `nvjet_sm90_hsh_256x160_64x4_2x1` 的前缀给 SM90、FP16 输入/FP32 累加、M/N tile 256×160、K tile 64、四次迭代以及 2×1 CTA 组。编码表中的 hhh、bsh、qsh、rsh、ish、dsd 分别对应 FP16→FP16、BF16→FP32、FP8→FP32、NVFP4→FP32、INT8→INT32、FP64→FP64。这里的“→”表示输入到累加器类型。公开 B300 BF16 的 nvJet 名使用 `tss`、`tst` 等其他字段；上述旧表未给它们的解释，本次 BF16 类型已由实际调用证实。

若按这种整组发射模型估算边界浪费，先沿 M 取 ceil(M/tile_M)，再把 tile 数向上对齐到 CGA_M 的倍数，N 同理。举例设 M=513、N=160、K 已对齐，tile=(256,160)、CGA=(2,1)，M 向上占四个 tile，覆盖 1024 行，N 正好覆盖一列 tile；名义 tile 工作相对有效问题高约 99.6%。原注记在 GB200 的指定实验报 N≥4096 且对齐时平均 2–3%，N<512 可超过 50%。它还分别标注 FP16 模型约 2,500 TFLOPS、NVFP4 对 BF16 的实测 6.10 倍。将这些数用于 B300 之前需要本型号的函数与输入重测。''')
 sub(KERN+'#libraries','''**SM103 例子。** 在固定 CUTLASS `e8ecfad7` 的 array mainloop，CTA 的 N tile 可取 128、192 或 256。即使 N 维合法，A/B 的 scale 元素类型仍须一致；运行时选型标志也要同时打开或同时关闭。比如 N=192 可以继续核后两项，N=160 会先被这条 tile 谓词拒绝。相同输入概念的非 array collective 有独立源码。 [CTA 与 scale 特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L137-L180)''')
 sub(CUDA+'#types','FP8 与 INT8 的紧凑 payload 均为 **1 B/元素**；给 128 个元素预留 128 B 是裸数据量。额外 scale、对齐和实际内存事务各有分母。'+link(CUDA,'hardware/nvidia/B300_hardware_datasheet.md#payload-fp8','FP8 原授权数值键')+' · '+link(CUDA,'hardware/nvidia/B300_hardware_datasheet.md#payload-int8','INT8 原授权数值键')+'。')
if __name__=='__main__':move_events();manual()
