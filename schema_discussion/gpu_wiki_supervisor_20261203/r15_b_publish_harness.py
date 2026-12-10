from r15_b_publish_core import *
from r15_b_assert import source
from r03_b_source import valid_license
from r13_b_routes import excluded
def run():
 p=BF.replace('b300-bf16-gemm','b300-capture-and-replay');parent=BF+'#replay-controls';a='src/aka/evaluation/ncu_profile.py';d='scripts/run_ncu_mega_moe.sh';rope='benchmarks/bench_rope_quantize_fp8_append_cache.py';fi='reference-projects/flashinfer';dg='reference-projects/DeepGEMM'
 o=[add(p,'range','同名 kernel 有多次调用，怎样只取得目标那一遍','先从指定输入的一次普通运行确认 kernel 名、发生顺序、grid/block 和校验状态。限定 NVTX 范围与 kernel 过滤后，launch-skip 只对匹配项计数，launch-skip-before-match 则对全部 launch 计数。Moral 原 BF16 在预热后仅取范围内一次普通 launch；与另窗的 graph 多次计时要分开。若范围里出现两次同名函数，不能把第一次性能计数与第二次 duration 相除。'+link(p,BF+'#one-launch','公开 B300 的一次普通 launch')+' · [2025.4 过滤语义](https://archive.docs.nvidia.com/nsight-compute/2025.4/NsightComputeCli/index.html#profile)'),
 add(p,'single','benchmark 的 --ncu-single 与 graph 均值是同一结果吗','FlashInfer 的 RoPE/FP8 cache 示例表明两者走不同控制流。single-run 仅执行一次 execute()，在 NVTX range 弹出前同步 GPU，随后直接返回五个空的计时结果；普通路径才进入 CUDA graph 计时。该选项使外部采集器容易选择一次调用，并不自行产生 graph 均值。其他脚本若只有命令示例，先核实际执行的入口与开关，不给示例命令补填 collector 或计数值。'+orig(fi,rope,200,214,'单次与 graph 分支')+' · '+orig(fi,rope,276,298,'实际入口选项')),
 add(p,'checks','开 source counters 或省掉参考后，怎样仍然验证结果','固定 AKA launcher 需要 launch-skip≥0、launch-count≥1，使用匹配名、跳过数和计数选择采集。清除旧同名文件后须确认新 rep 已生成，导入后逐个核 action。默认 full、以及可能传入的 --kill yes，会影响目标进程能否运行结尾的验证；应先用相同输入单独取得正确性结果。CuTe 示例中的 --skip_ref_check（或项目自己的同义选项）只改变验证动作。--iterations、--warmup_iterations 是应用调用次数，不等于 NCU 为同一 action 重放了多少 pass。'+orig('.',a,223,281,'AKA 参数检查、输出与采集')),
 add(p,'cross-rank','多 rank 配方在别的 GPU 上能复用哪些部分','DeepGEMM 的原脚本先暖 JIT 缓存，随后用 application replay、PmSampling 和 SourceCounters，按实际多 rank 参与者设置通信器与锁步，并筛一个具名 SM100 kernel。profile-only 分支和正确性运行分别存在。迁到其他卡先重新解析实际函数、参与 rank 数、可用 section 与是否需要 lineinfo，再确认每一遍重放稳定命中同一调用。不要把原脚本的 SM100 过滤名倒推成 B300 的实测。'+orig(dg,d,48,86,'多进程过滤和采集集合')),
 add(p,'raw','为什么 helper 的 0 与原字段缺失不是一回事','在宽 CSV 先读字段行、单位行和属于同一 launch 的值。AKA 解析器在能读取明确的 DRAM 总字节时优先使用；若拆成读写，必须两侧同时有值才能相加。若 L2 已给 byte，不应再把另一列 sector 乘 32 后叠加。原 helper 的回退可选 range 0/action 0，因此请求的 kernel 未命中时须再比 action.name()。对可加计数检查总量，比例或均值不在来源不同的样本间直接相加。'+orig('.',a,32,158,'读表及数据归并')+' · '+link(p,BF.replace('b300-bf16-gemm','b300-resource-and-rollup-checks')+'#structure','真实报告的字段结构与可用分母'))]
 page(p,'NCU · 将外部 benchmark 限定为可比的采集窗口','这里以 2025.4.0.0 的公开 B300 捕获为目标条件，再看不同项目的 harness 改了哪些输入。项目代码说明采集方法，不能替代这台卡的报告。','\n\n'.join(o),parent);sub(parent,link(parent,p+'#range','同名 kernel 的选择、单次与多轮重放')+' · '+link(parent,p+'#single','独立的 profile-only 与 graph 分支')+'。')
 table0=dict(rows('r11_b_tools.tsv.gz'));paths=[];seen={};groups=Counter()
 for i,r in table0.items():
  repo,path,bl=r['repo'],r['path'],r['blob'];ns=list(unpack(r['matching_lines'])) if r['matching_lines'] else [];d='';status='';why=''
  if r['main_question']=='history':status='来源登记';why='迁移索引不是独立工具观测；实际历史命题另核'
  elif not valid_license(r['file_license']) or '/prs/'in path:status='范围/限定位';why='该资产权源不足或仅为第三方附件定位'
  elif path.endswith('txl_fa_profile.ncu-rep'):status='原报告事实';d=H100+'#same-launch';why='有真实原 Session，设备和缺失键与正式主文核对'
  elif excluded(repo,path):status='待判';why='排除前端中的独立工具方法必须回其确切工具与范围，不能当五栈实现'
  elif repo=='.' and path==a:status='原实现方法';d=p+'#raw';why='原解析、选取与采集参数'
  elif repo=='.' and path.endswith('/ncu_classification.py'):status='原实现方法';d=BF.replace('b300-bf16-gemm','b300-classifier-decisions');why='有界 CPU 阈值与缺值控制'
  elif repo==dg and path=='scripts/run_ncu_mega_moe.sh':status='原实现方法';d=p+'#cross-rank';why='固定多 rank 实际脚本'
  elif repo==fi and path==rope:status='原实现方法';d=p+'#single';why='实际单次和 graph 互斥的代码分支'
  elif ns:
   ls=source(repo,bl);ranges={j for n in ns for j in range(max(1,n-3),min(len(ls),n+6)+1)};parts='\n'.join(ls[n-1]for n in sorted(ranges));m0='\n'.join(ls[n-1]for n in ns)
   if (r['main_question'] in ('launch','window') and re.search(r'(?:--skip[_-]ref[_-]check|--warmup[_-]iterations|--iterations\b)',parts) and re.search(r'\bncu\b|nsight\s+compute',parts,re.I)):
    status='来源登记';d=p+'#checks';why='具体例子只列应用迭代/验证与外部 profiler 入口，未提供独立采集结果；保留完整命令与版本在原位'
   elif re.search(r'--launch-(?:skip|count)|--kernel-name',parts) and re.search(r'\bncu\b|nsight\s+compute',parts,re.I):
    status='来源登记';d=p+'#range';why='原工具的同类过滤项；目标调用、阈值仍按原脚本参数，未作为此次报告实测'
   elif (path.endswith(('.cmake','.toml','.yaml','.yml','.json')) or 'CMakeLists' in path) and not re.search(r'--(?:metrics|section|kernel-name|launch-count)|\b(?:smsp|dram|launch)__',parts):
    status='范围/限定位';why='该文件只登记工程工具/包/依赖，未给独立 profiling 合同'
   elif not re.search(r'--[\w-]+|\b(?:dram|sm|smsp|l1tex|launch)__|\d\s*(?:ns|ms|us|GB/s|cycles)|replay|warmup|start|stop|capture|profiling range',m0,re.I) and re.search(r'(?:[.]ncu-rep|\bncu\b|\bprofiler\b|nsight)',m0,re.I):
    status='范围/限定位';why='实际命中只给工具或文件名，没有可归属的 schema、参数、计数或独立时间窗'
  if status:paths.append([i,repo,path,bl,status,d,why])
 dump('r15_b_release_tool_methods.tsv','R11_line repo path blob status primary basis',paths);print(Counter(z[4]for z in paths))
if __name__=='__main__':run()
