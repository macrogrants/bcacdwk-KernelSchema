from r15_b_publish_core import *
from r15_b_assert import source
from r03_b_source import valid_license
def run():
 p='programming/cuda-cpp/stream-event-and-validation.md';par=CUDA+'#validation';cut='reference-projects/cutlass';conv='examples/09_turing_tensorop_conv2dfprop/turing_tensorop_conv2dfprop.cu'
 o=[add(p,'events','两个事件量的是一次 kernel 还是整个迭代区间','cudaEventRecord 将事件排在指定 stream 当前已有工作之后；单独创建事件不会开始计时。默认可计时事件从同一 stream 记录 start、发出 R 次工作、记录 stop。同步 stop 后，cudaEventElapsedTime 返回两时间戳间的毫秒，除以 R 才是这份配方的每次均值。例 09 的 Turing 卷积先选实现，再将两事件夹住迭代循环；作者计算 GFLOP/s 前又把毫秒除以 1,000。不同 stream 若没有显式依赖，另一流的独立工作不在这个起止关系中。\n\n~~~cpp\ncudaEventRecord(start, stream);\nfor (int i = 0; i < repetitions; ++i) run_conv(stream);\ncudaEventRecord(stop, stream);\ncudaEventSynchronize(stop);\nfloat total_ms;\ncudaEventElapsedTime(&total_ms, start, stop);\nfloat microseconds_per_call = 1000.0f * total_ms / repetitions;\n~~~\n\nstart/stop 要预先成功创建且允许计时，repetitions 要大于零。需要同时捕捉先前的异步失败时保留每个 API 的返回码。cudaStreamWaitEvent 是让消费流等待的顺序边，不使 CPU 等整台设备。cudaStreamSynchronize 等指定流，cudaDeviceSynchronize 的可观察范围更宽；混用会改变对主机或多流工作的归因。'+orig(cut,conv,613,671,'真实循环、两事件和单位换算')),
 add(p,'rounding','寄存器乘积没超 65,536，为什么模型仍不给一个 CTA','SM103 的离线 occupancy 模型示例中，138 regs/thread×416 或 448 threads 分别只有 57,408 / 61,824 个寄存器。按实际分配粒度，每 warp 却要 4,608 个，warp 组向上取整到 16 warp，给 73,728，超过每 SM 65,536。这一版模型给两组 0 CTA/SM；降到 128 regs/thread 或把 138-reg 配置改为 384 threads 都能让模型给出 1 CTA。不要把“count × threads”当作充分条件。ATH 原失败格没有对应的 CUDA error code，不能据模型替当时的失败补写原因。实际排查先对上函数、目标、block、动态 shared 和 launch 返回状态。'+link(p,'hardware/nvidia/B300_hardware_datasheet.md#execution-limits','设备上限与真实单位')+' · '+link(p,BF+'#occupancy','同一采集的理论资源限制')),
 add(p,'hash-oracle','找到已有 D 哈希，可以免验不同的卷积参数吗','这些 CUTLASS 缓存行把 operation、problem/layout、类型组和 A/B/C 三个输入摘要一起作为查找条件，另保存参考 D 摘要。固定 SIMT conv2d 的相邻两行形状和数据类型相同，均为 padding 1、stride 1、dilation 1、alpha=1、beta=0；一个关键字是 corr，另一个是 conv。卷积核是否翻转会改变实际运算，不能用其中一行给另一行做缓存命中。该文件记录的是参考工件，即使查到 D 也不能证明用户当前候选在该板卡已运行或通过。'+orig(cut,'test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt',1,3,'相邻运算模式的真实缓存键')),
 add(p,'zero-fill','怎样初始化零，怎样检验输出槽未被意外写入','cudaMemset[Async] 的 count 是字节，值按 byte 重复。清零四个 float 需要 16 B；用字节 1 填它们得到 0x01010101，不能据此构造四个 1.0f。测试原位输出时可以先按目的 dtype 写入能区分未写区域的哨兵；异步初始化和消费若分属不同流，先建立事件依赖。masked grouped GEMM 尤其需要检查每个 expert 的无效行仍保持哨兵。'+link(p,GP,'用空 expert 与未满平面验证原位写回'))]
 page(p,'CUDA C++ · 定清计时区间、资源可行性和输出参考', '同一个 API 可以只是创建事件、插入依赖或取一项观测。只有当输入、实际发射、统计窗与单位都匹配时才把它记录为某个 kernel 的结果。','\n\n'.join(o),par);sub(par,link(par,p+'#hash-oracle','参考哈希的有效条件以及未写区域的反例')+'。');sub(CUDA+'#synchronization',link(CUDA,p+'#events','host 等待、流间依赖和 event 计时的区别')+'。');sub(CUDA+'#resources',link(CUDA,p+'#rounding','寄存器总乘积足够但因分配粒度不能驻留的一组控制')+'。')
 versions=defaultdict(list)
 for _,r in rows('r03_b_correctness_cache_versions.tsv'):
  if r['repo'].split('/')[-1]=='cutlass' and not re.search(r'(?:triton|tilelang|actlize|sail|tvm|FlyDSL)',r['repo'],re.I):versions[r['blob']].append(r)
 out=[]
 for i,r in rows('r03_b_correctness_cache.tsv.gz'):
  if r['blob'] not in versions:continue
  v=min(versions[r['blob']],key=lambda x:(x['repo']!=cut,len(x['repo'])));line=source(v['repo'],r['blob'])[int(r['source_line'])-1].split()
  if len(line)!=7 or line[0]!=r['operation']or line[1]!=r['problem_and_layout_key']or line[2]!=r['datatype_key']or not all(z.isdigit()for z in line[3:]):continue
  out.append((i,r['operation'],r['problem_and_layout_key'],r['datatype_key'],v['repo'],v['rev'],r['blob'],r['source_line'],p+'#hash-oracle','原参数组合与四个摘要逐项回原；缓存行本身不是一个设备执行观察'))
 dump('r15_b_release_cache.tsv.gz','R3_line op shape_layout dtype repo rev blob line primary disposition',out)
if __name__=='__main__':run()
