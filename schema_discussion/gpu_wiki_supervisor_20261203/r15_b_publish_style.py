from r15_b_publish_core import *
def run():
 # Technical data remains at its question. Shared provenance has one expanded explanation, with a short link from each suite.
 s=(W/BF).read_text();intro='CycleScope 的 500 个作者参考结果来自同一套登记环境：B300 SXM6 AC、nvcc 13.2.78、driver 580.159.03、NCU 2026.1.1.0 build 37634170，cache-control all、clock-control none。每次取最忙 SM 的 active cycles，再在三个独立重复间取中位/范围。作者原参考行不含每次 Session 或原始 rep；未知的跨采集地址对应不能从这里重建。'
 if intro not in s:sub(BF+'#active-cycles',intro)
 root=W/'profile/nsight-compute/nvidia-sm103/2026.1.1.0'
 for p in root.glob('*.md'):
  pg=p.relative_to(W).as_posix();s=p.read_text();s=re.sub(r'作者环境是 B300 SXM6 AC、NCU 2026\.1\.1\.0 build 37634170.*?形状按固定 (\[工况 manifest\]\([^)]+\))。',lambda m:'本页按 '+m[1]+' 的实际数值和原参考 ordinal 对齐。计数口径与原环境见 '+link(pg,BF+'#active-cycles','active.max 的计量条件')+'。',s,flags=re.S);p.write_text(s)
 intros={'cuda-cpp':'修改旧 CUDA kernel 时，先核源卡的寄存器与 shared 配额、实际 dtype 及生产计时窗。下面的经验按原工作负载保留；单次 kernel 和服务级 graph 的结果各自解释。','cute-dsl':'同一 CuTe DSL 源在另一发行版或另一 tile 上可能选到不同的 copy atom、线程覆盖和 stage。下面把能改变输出或调度的原观察与其卡、版本和工作负载放在一起。','ptx':'迁移旧 PTX 时，先确认参与者、对齐与地址空间，再核这一版是否真的产生了对应机器指令。下面各条属于原作者列出的架构和工况。'}
 for st,txt in intros.items():
  p=W/'programming'/st/'historical-techniques.md';s=p.read_text();s=re.sub(r'每行保留原作者工作负载。.*?按该行证据解释。',txt,s,count=1);p.write_text(s)
 x=W/PR;s=x.read_text();s='\n'.join(l for l in s.splitlines() if not l.startswith('同一算子可按该题原 case CSV 回查同树计时。'));x.write_text(re.sub('\n{4,}','\n\n\n',s)+'\n')
 shared='原授权软件模型按下列关系组织问题；分类或候选并不自动构成某次运行使用它的证据。'
 for path in [W/ISA,W/SASS,W/OPT,W/MX]:
  if not path.exists():continue
  s=path.read_text()
  if shared in s:s=s.replace(shared,'',s.count(shared)-1)
  if s.count('；以此筛同类 PC，实测延迟要核同一指令变体与依赖链。')>1:
   s=s.replace('；以此筛同类 PC，实测延迟要核同一指令变体与依赖链。','');s=s.replace('### SASS 名在模型中如何归类','### SASS 名在模型中如何归类\n\n按这些类别筛选同类 PC。若要比较实测延迟，另核同一指令变体与依赖链。')
  if s.count('；这是该软件模型的标记，真实读写寄存器应看同一函数的操作数与数据依赖。')>1:
   s=s.replace('；这是该软件模型的标记，真实读写寄存器应看同一函数的操作数与数据依赖。','');s=s.replace('### 模型怎样标记寄存器目的','### 模型怎样标记寄存器目的\n\n这是软件模型的标记。实际读写寄存器须回同一函数的操作数和数据依赖。')
  path.write_text(re.sub('\n{4,}','\n\n\n',s))
if __name__=='__main__':run()
