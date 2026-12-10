"""按定版 CUTLASS 教程、嵌入历史头和 R9 任务清单核出处。"""
import re,html,hashlib
from pathlib import Path
from collections import defaultdict,Counter
from r09_b_common import D,rows,dump
from r03_b_source import Objects,POOL,license_id,valid_license
from r11_a_source import scan,spans
M={
'00_quickstart':'shape 与 stride 描述一组有层级的坐标；静态和动态整数都能构造 layout。','01_layout':'Layout 把逻辑坐标映成偏移。size 数逻辑元素，cosize 描述 codomain footprint；有空洞时两者不同。','02_layout_algebra':'coalesce 不改按逻辑线性序访问时的映射；composition、divide 和 product 各自改变 domain 或 tiling。','02_layout_operations':'组合与 divide 必须保存内层/外层的 mode 含义；用每个逻辑坐标的实际输出核 layout。','03_tensor':'Tensor 由 engine 与 layout 组成。非 owning view 的复制不搬运底层数据，owning 的静态空间来自其 layout。','04_algorithms':'copy、gemm 等算法按 layout 与所给的 atom/tiled operation 解释 tensor；CTA 合作消费前按协议同步。','0t_mma_atom':'MMA atom 的线程值映射给出每个线程的 A/B/C fragment，再用 tiled MMA 构造更大的 tile。','0x_gemm_tutorial':'把 thread layout、每线程 fragment 和 gmem→smem copy 配在同一 GEMM tile 分解下。','0y_predication':'将 identity tensor 作与数据相同的 tile/partition，在最终逻辑坐标比较原问题尺寸以保护边缘。','0z_tma_tensors':'TMA 使用 tensor map 中的地址及多维坐标；TMA tensor 的 layout 产生坐标而不是普通线性偏移。','blackwell_cluster_launch_control':'persistent worker 先处理当前 block id，再向 CLC 请求取消未发射 cluster；只有响应成功才消费取得的工作。','blackwell_functionality':'支持表的 SM100、SM120 等章节各有自己的 dtype、layout、MMA 与 schedule 条件；保留该版本的明确行。','code_organization':'core headers、tools/util、examples 和测试各自负责库接口、参考设施与演示，不能从测试目录名推断已执行。','cutlass_3x_backwards_compatibility':'新旧 GEMM 适配器与布局/调用接口有代际边界；迁移时选现版本 device/kernel API。','cutlass_3x_design':'3.x 分解为 atom、tiled operation、collective、kernel、device；mainloop 与 epilogue composition 决定实例合同。','dependent_kernel_launch':'主、次 kernel 通过设备依赖信号和消费者等待配合；可提前调度并不允许提前读尚未发布的数据。','efficient_gemm':'threadblock/warp/instruction 分层切 tile；K 循环的 staging 可与计算重叠，尾波、寄存器与 shared 影响有效吞吐。','functionality':'按表头绑定 opcode class、arch、指令、输入/累加类型与示例；多列组合才是一条实际配置。','fundamental_types':'区分 C++ 数值类型、packed sub-byte reference、array 与位宽；指针加一的对象粒度由具体表示决定。','gemm_api':'2.x device GEMM 由至少 A/B/C 的元素布局、threadblock/warp/instruction tile、epilogue 与设备架构参数选择。','gemm_api_3x':'3.x GEMM 把 collective mainloop 和 epilogue 交给 kernel 层，再由 device adapter 组织 Arguments/workspace。','grouped_scheduler':'scheduler 为 threadblock 解析属于哪个 group 和该组局部 tile；visitor 的预计算/设备计算方案改变调度工作量。','heuristics':'启发式根据形状、类型与目标筛选候选配置；最后选中的 kernel 和实际速度仍由本次构建/测量决定。','implicit_gemm_convolution':'implicit GEMM 的 activation/filter iterator 将 convolution 坐标映到 GEMM 的 M/N/K；实际 stride、padding、dilation 在 problem shape 中提供。','layout':'layout object 将逻辑坐标映成 linear offset，stride 与元素存储方式共同决定访问。','pipeline':'多 stage 生产/消费借助 pipeline state 的 idx/phase 区分 full/empty；stage 重用需等待旧消费完成。','profiler':'profiler 可按 operation、形状和 dtype 筛选实例，并分别检查 verification 与 timing 的结果。','programming_guidelines':'宿主、设备与两端可调用的函数从修饰符区分。模板与架构门禁需在实际翻译单元验证。','quickstart':'配置 CUDA 与 CUTLASS include、build target 后执行指定示例或 profiler，按是否实际运行与通过 reference 核成功。','terminology':'threadblock tile、warp-level operation、MMA instruction 与 epilogue 表示不同层次，陈述 MNK 时应注明所属层。','tile_iterator_concept':'iterator 的访问宽度、坐标步进与 predication 决定如何读 tile，边界逐取数位置检查。','utilities':'参考计算、host/device tensor 与测试辅助功能由 tools/util 提供；可用作正确性 oracle 而非库 kernel 计时。','building_in_windows_with_visual_studio':'Windows 使用 Visual Studio/CMake 的编译步骤是宿主平台配置；不单独证明 device target。','building_with_clang_as_host_compiler':'clang 作为 host compiler 的构建配置与 nvcc device target 分开。','ide_setup':'IDE 配置仅影响工程/导航；实际编译由工具链及架构选项决定。'}
def oldlines(txt):
 v=[];anchors=[]
 for h in re.findall(r'<div class="line">(.*?)</div>',txt,re.S):
  z=re.sub(r'<span class="lineno">.*?</span>','',h,flags=re.S);v.append(html.unescape(re.sub('<[^>]+>','',z)).replace('\xa0',' '));m=re.search(r'<a name="(l\d+)"',h);anchors.append(m[1] if m else '')
 return '\n'.join(v),anchors
def main():
 objs={};cache={};docs=[];facts=[];manual=[];mc=defaultdict(list)
 def fetch(repo,oid):
  if repo not in objs:objs[repo]=Objects(POOL/repo)
  return objs[repo].read(oid)
 for i,r in rows('r03_b_manual_cells.tsv.gz'):mc[r['blob']].append(i)
 for i,r in rows('r03_b_manual_versions.tsv'):
  oid=r['blob'];path=r['path'];src=fetch(r['repo'],oid);ln=src.splitlines();key=Path(path).stem;head=next((n for n,s in enumerate(ln,1) if re.match(r'^#+\s|^\s*\.\. toctree::',s)),1)
  headings=','.join(str(n) for n,s in enumerate(ln,1) if re.match(r'^#{1,3}\s|^\s*\.\. toctree::',s))
  rule=M.get(key,'此页是 '+key+' 的入口/目录；实际 API、示例和变体回其指向的定版章节。')
  manual.append([i,r['repo'],r['rev'],path,oid,head,headings,rule,spans(mc[oid]),'同一原文件按 blob 合并；变体表按该版和原列名查。'])
 for i,r in rows('r03_b_doxygen.tsv.gz'):
  p=r['generated_path']
  if not p.endswith('_source.html'):continue
  oid=r['blob'];repo=r['repo'];eq='token 顺序相同' in r['source_relation'];key=(oid,eq)
  if key not in cache:
   text=fetch(repo,oid);src,anchors=oldlines(text);lic=license_id(src[:4500]);read=[]
   if eq:decision='已对 token 序列；实际知识回同锁 header'
   elif not valid_license(lic):decision='历史内嵌源无可识别可再用文件头；许可限定位，R12B'
   else:
    extra=scan(src,'historical/'+p.replace('_source.html','.hpp'),[])
    for (st,k,sub,note),ns in extra.items():
     pts=[anchors[n-1] for n in ns if anchors[n-1]]
     if pts:read.append([repo,p,oid,lic,st,k,sub,note,','.join(pts),'历史内嵌源码；不强联当前头'])
    decision='历史文件独立原行事实' if read else '旧版接口/通用声明；未确认新的矩阵或同步合同'
   first=len(facts)+2;facts.extend(read);cache[key]=[decision,len(anchors),len(read),f'{first}-{len(facts)+1}' if read else '',lic]
  docs.append([i,repo,r['rev'],p,oid,r['current_source_path'],r['source_relation'],*cache[key]])
 for o in objs.values():o.close()
 dump('r11_a_cutlass_manual.tsv','R3_row repo rev path blob first_section all_section_lines reader_answer table_rows boundary',manual)
 dump('r11_a_generated_headers.tsv.gz','R3_row repo rev document blob linked_current_header R3_relationship decision embedded_lines independent_units fact_rows embedded_license',docs)
 dump('r11_a_generated_facts.tsv.gz','repo document doc_blob actual_file_license stack kind subject reading html_line_ids boundary',facts)
 print('manual',len(manual),len({x[4]for x in manual}),'embedded',len(docs),'historical facts',len(facts))
if __name__=='__main__':main()
