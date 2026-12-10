"""Normalize exact instruction forms and fixed C++/DSL runtime calls, with source sites separate from execution."""
from r15_b_common import *
from r15_b_assert import url,source,area
from r03_b_source import valid_license
from collections import defaultdict
FLAV={
'ld':'从指定地址空间读到寄存器','st':'从源寄存器写入指定地址空间','cp':'异步发起复制；按方向及 completion 形式确定何时可读目的区域','mma':'参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配','wgmma':'warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待','tcgen05':'第五代 Tensor Core 操作，按次级操作选择 Tensor Memory、描述符或 barrier','mbarrier':'在指定 barrier 的当前 phase 管理到达、事务或完成','ldmatrix':'一个 warp 共同从共享内存读矩阵 fragment 到寄存器','stmatrix':'一个 warp 将寄存器矩阵 fragment 写到共享内存','red':'在目的地址执行归约，此种接口不返回操作前的值','atom':'地址上的原子读改写，目标寄存器接收操作前的值','redux':'在给定成员掩码内进行 warp 归约','fence':'在所列 scope 或 proxy 间建立内存序；需要到达与会合时另选同步','tensormap':'更新或传播 tensor map；检查字段、目标存储和 proxy 同步','clusterlaunchcontrol':'操作 cluster 工作领取或其响应，先检查取消是否成功','setmaxnreg':'调整参与 warpgroup 的寄存器预算；增减方向及参与协议决定能否进展','multimem':'操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标','bar':'参与线程到达、等待或在 barrier 上归约','barrier':'按指定 CTA 或 cluster 范围管理到达与等待','shfl':'掩码内的 warp lane 按索引、偏移或异或掩码交换寄存器','prmt':'按选择器重排寄存器字节','elect':'在参与线程中选出执行者','mapa':'在同一 cluster 内将地址映射到指定 CTA','cvt':'数值转换受输入、输出格式及舍入/饱和限定','movmatrix':'按 warp 矩阵 fragment 的映射在寄存器间移动元素','prefetch':'对所列缓存层发出预取提示；工作集和随后的 load 另行核对','vote':'在成员掩码内对谓词投票','cvta':'在 generic 和具体空间的地址表示间转换','nanosleep':'线程请求休眠，实际等待时间需测量','isspacep':'测试地址是否属于指定状态空间','match':'对 warp 参与 lane 的值作匹配','bfe':'按起始位与长度提取位域','bfi':'按起始位与长度向原字插入位域','brev':'反转输入的位顺序','lop3':'由真值表选择三个输入上的逻辑函数'}
TC={'mma':'用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加','alloc':'以列为单位申请 TMEM，遵循相应 CTA group 的参与要求','dealloc':'按申请时的地址、列数及参与协议归还 TMEM','relinquish_alloc_permit':'归还继续申请的许可，已申请的列仍需 dealloc','ld':'按 warp 所选访问形状将 TMEM 读入寄存器','st':'按 warp 所选访问形状将寄存器数据存入 TMEM','wait':'等待对应 TMEM 读或写队列；必须选择与待消费动作相符的方向','cp':'用共享内存描述符向 TMEM 复制','commit':'将 issuing thread 先前的同组异步 tcgen 工作关联到 mbarrier','fence':'按同步点的前后侧控制 tcgen 操作顺序','shift':'按所选粒度对 TMEM 内容移位'}
def interpretation(op):
 a=op.split('.');base=a[0];msg=(TC.get(a[1],FLAV[base]) if base=='tcgen05' and len(a)>1 else FLAV[base]);parts=[]
 if m:=re.search(r'm(\d+)n(\d+)k(\d+)',op):parts.append('单条矩阵形状 M×N×K 为 '+'×'.join(m.groups()))
 if m:=re.search(r'cta_group::([12])',op):parts.append('参与组含 '+m[1]+' 个 CTA')
 if m:=re.search(r'block(16|32)(?:\.|$)',op):parts.append('每个 scale 对应 '+m[1]+' 个沿 K 的元素')
 if 'satfinite' in a or 'sat' in a:parts.append('启用该变体的饱和规则')
 if 'pack::16b' in a:parts.append('寄存器按两个 16 位块打包')
 if '.sp.' in op:parts.append('稀疏矩阵变体需配套元数据')
 if 'trans' in a:parts.append('使用转置片段布局')
 if 'multicast' in a:parts.append('多播目的由参与 CTA 掩码指定')
 if 'mbarrier::complete_tx::bytes' in a:parts.append('按完成字节数记入 mbarrier')
 if 'bulk_group' in a:parts.append('发起线程通过 bulk group 提交/等待跟踪完成')
 if m:=re.search(r'\.(rn|rz|rp|rm)(?:\.|$)',op):parts.append('舍入模式为 '+{'rn':'最近偶数','rz':'向零','rp':'向正无穷','rm':'向负无穷'}[m[1]])
 if m:=re.search(r'\.(?:v|x)(\d+)(?:\.|$)',op):parts.append('该形式的向量宽或重复数为 '+m[1])
 dtys=[x for x in a if re.fullmatch(r'(?:[fsbu]\d+(?:x\d+)?|bf16(?:x2)?|tf32|e\dm\d(?:x\d+)?|ue\dm\d)',x)]
 if dtys:parts.append('格式字段按拼写次序为 '+', '.join(dtys))
 return msg+('。'+'；'.join(parts) if parts else '')+'。'
def run():
 locs={};lics={}
 for i,r in rows('r11_a_source_files.tsv.gz'):lics[r['repo'],r['path']]=r['license']
 out={};allforms=defaultdict(list)
 for _,r in rows('r15_b_members.tsv.gz'):
  if r['kind']!='PTX spelling' or not r['primary']:continue
  i=r['member'];repo,path,bl,ln=r['repo'],r['path'],r['blob'],r['line'];op=r['normalized'].split('；')[0].strip();h=op.split('.')[0]
  if not path or not ln.isdigit() or not valid_license(lics.get((repo,path),'')):out[i]=['源元数据未携带独立准入实物；历史生成文档按原版处理',''];continue
  if re.search(r'(?:^|/)(artifacts|sources)/prs/',path):out[i]=['排除第三方 PR 摘录；独立原来源另证',''];continue
  if h not in FLAV or not re.fullmatch(r'[\w.:]+',op):out[i]=['待核：原拼写缺操作/限定字段',''];continue
  allforms[(h,op)].append((i,repo,path,bl,int(ln)))
 for h in sorted(set(k[0] for k in allforms)):
  gs=sorted((op,rr) for (base,op),rr in allforms.items() if base==h);parent=PTXC+('#synchronization' if h in ('bar','barrier','fence','mbarrier') else '#memory' if h in ('ld','st','cp','ldmatrix','stmatrix','prefetch','multimem','mapa') else '#operands')
  for j,batch in enumerate(chunks(gs,70),1):
   p='programming/ptx/'+slug(h)+'-source-forms'+('-'+str(j) if len(gs)>70 else '')+'.md';content=[]
   for op,members in batch:
    a='form-'+slug(op)+'-'+sh(op)[:7];short=sorted(members,key=lambda v:(v[1]!='reference-projects/cutlass',len(v[1]),len(v[2])));best=None
    for i,repo,path,bl,ln in short:
     ll=source(repo,bl);actual=' '.join(ll[max(0,ln-1):ln+2])
     if op in actual:best=(repo,path,ln);break
    if not best:
     for i,*_ in members:out[i]=['待核：原字符串跨行或生成格式，复核完整操作数','']
     continue
    # Ignore dangling macro-string fragments and aliases, retain only identified mnemonic tokens.
    content.append(region(p,a)+' **'+code(op)+'**。'+interpretation(op)+' [定版拼写位置]('+url(*best)+')')
    for i,*_ in members:out[i]=['源拼写同一形式；只合并该拼写的操作与修饰，不主张相同运行或全体实参等价',p+'#'+a]
   if content:
    page(p,h+' · 精确指令变体'+('（'+str(j)+'）' if len(gs)>70 else ''),'以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。','\n\n'.join(content),parent)
    sub(parent,link(parent,p,h+' 指令的修饰与格式'+('（'+str(j)+'）' if len(gs)>70 else ''))+'。')
 dump('r15_b_spellings.tsv.gz','member disposition primary',([i,*v] for i,v in sorted(out.items(),key=lambda z:int(z[0]))))
if __name__=='__main__':run()
