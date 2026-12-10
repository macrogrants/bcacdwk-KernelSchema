# Apply specific topic reallocations before publishing; do not split rows in the same measured comparison.
def route_heading(p,f,n,title):
 if f in external[n]:return n
 if n>=80000 and n<90000:
  if re.search(r'ld/st/cp|释放 TMEM|TMEM.*释放|tcgen05\.(?:ld|st|alloc|commit)|TMEM load-reduce',title):return 80007
  if re.search(r'addc|lop3|prmt|舍入|投票',title) and n!=80002:return 80006
  if re.search(r'm16n8|mma\.sync|wgmma|WGMMA',title) and '同步' not in title:return 80005
 if n in range(50001,50033):
  if re.search(r'(?:rmsnorm|softmax_v|top_[kp]|sampling_|topk.*_v\d)',title,re.I):return 70010
  if title.startswith(('mla_','paged_latent','dual_cache')):return 50003
  if title in ['从 SM90 转到 SM100，只换编译目标够吗']:return 50007
  if re.search(r'寄存器乘积|寄存器.*CTA|SM 的驻留|驻留预算|cooperative launch|如何分配寄存器',title):return 50012
  if re.search(r'STF、CUDA graph|CUDA graph 的|cudaStream_t|cudaEvent|切换.*设备',title):return 50011
  if title=='环境键怎样进入默认值与覆盖' or 'tuner' in title:return 50029
 if n>=50000 and n<80000:
  if re.fullmatch(r'(?:left_inverse|right_inverse|composition|logical_(?:divide|product)|flat_divide|tiled_(?:product|divide)|zipped_divide|tile_to_shape)',title):return 60019
  if title in ('local_tile','partition_S','partition_D','retile'):return 60003
  if title in ('warpgroup_commit_batch','warpgroup_wait'):return 60008
 if 70000<=n<80000:
  if 'Python view' in title or title.startswith('局部名称 A_tiled_copy'):return 70002
  if '前端产生了 kernel' in title:return 70007
  if 'softmax' in title.lower() and ('分母' in title or '行宽' in title):return 70010
 if 60000<=n<70000:
  if title.startswith('从激活、滤波器') or 'fprop、dgrad、wgrad' in title:return 60015
 return n
def style(s):
 # Strip repeated editorial directions while retaining any technical clause next to them.
 s=re.sub(r'原节中与本机 NCU ([\d.]+) 帮助相符的长选项为','Nsight Compute '+r'\1'+' 支持',s)
 s=s.replace('原节','该采集').replace('源区间','代码范围').replace('固定头','该版本的头文件').replace('固定树','该版本').replace('定版','该版本').replace('旧示例','该示例').replace('按旧示例','按该示例').replace('旧标题里的','不同试验的').replace('旧字段','该字段').replace('旧运行日志','历史计时').replace('旧例','该示例').replace('原文的','该版本的').replace('原类','类型').replace('原指南','工具指南').replace('旧作者','作者').replace('原场景','工况').replace('原字段','字段').replace('原精度','输入精度').replace('原机 ','设备 ').replace('历史原作者','作者')
 s=re.sub(r'。?\s*(?:三次整 D 参考|固定头的辅助回调次序和返回下标可以独立复核|该版本的头文件的辅助回调次序和返回下标可以独立复核|固定源码示例|本机另两种工具另有标准帮助)。(?:$|\s)', '。', s)
 s=re.sub(r'数据发布提交为 `[0-9a-f]{40}`[，。]','',s)
 s=re.sub(r'(?:NVIDIA |固定 | )?([A-Za-z0-9_-]+)([（(]`?)([0-9a-f]{40})(`?[)）])',lambda m:m[1]+m[2]+m[3][:8]+m[4],s)
 s=re.sub(r'(?<![a-zA-Z\d])([a-f\d]{40})(?![a-f\d])',lambda m:m[1][:8],s)
 return s


def tidy_articles(document):
 parts=document.split('\n\n');out=[];known={};placed=defaultdict(list)
 for item in parts:
  if len(item)>40 and not item.startswith(('#','<a ','|','[')) and item in known:
   anchors=[]
   while out and (out[-1].startswith('<a ') or out[-1].startswith('## ')):
    cur=out.pop()
    if cur.startswith('<a '):anchors.append(cur)
   if anchors:placed[known[item]].extend(anchors)
   continue
  if item.startswith('## '):
   item=item.replace('取得公开报告，先核采集器和 launch','同一输入的 tile 与时间窗').replace('怎样证明这个候选运行过','输入分组与 native 路径的门槛').replace('从原类找到','从实现类型确定').replace('从算子库的实际类型与消费追踪选择','各实现的输入与选择条件').replace('旧标题里的速度、百分比和资源如何回到同一次比较','同一工况中的速度与资源').replace('旧','历史')
  if item=='在同一输出目录运行这个小检查。它逐函数统计 PTX 和 SASS 的静态位置，并打印完整符号的 SHA-256 前 12 位，避免屏幕上两个很长的模板名被截断后看起来一样。':
   item='按 PTX .entry 与 cuobjdump Function 的完整符号分组，各自统计指令和函数内的位置。符号太长时取 SHA-256 前 12 位作显示标签，匹配仍使用完整符号。'
  if not item.startswith(('#','<a ','|','[')):known[item]=len(out)
  out.append(item)
 return '\n\n'.join(('\n'.join(placed[i])+'\n\n' if i in placed else '')+value for i,value in enumerate(out))

def correct_verified(s):
 s=s.replace('未传 stream 时，postXfer 从内部 pool 选通信 stream','未传 stream 时在准备请求阶段从内部 pool 选通信 stream，postXfer 随后在选定的流提交')
 s=s.replace('LSU global load 平均 6 sectors/request','LSU global load 平均超过 5 sectors/request')
 s=s.replace('完成例 89 的 `103a` 构建后，先用 `sha256sum 103a.ptx 103a.cubin` 核对。','例 89 此次 sm_103a 静态观测绑定到同一对 PTX/cubin。')
 s=s.replace('从该版本输入到 PTX/cubin 的命令。','')
 s=s.replace('旧资料中','历史材料中').replace('旧标题里','不同工况的').replace('原报告中','报告中').replace('原单窗','单窗').replace('。 · 。','。')
 s=s.replace('只要对照本地文件中的原链接','逐项比对输入和观测')
 return s

