from collections import defaultdict
import re
from a_routes import W,EXPLICIT,write
from a_scope import nearest
P=re.compile(r'\$(?:\{(?P<br>[A-Za-z_][\w]*)|(?P<plain>[A-Za-z_][\w]*))',re.ASCII)

def classify(page,k):
 if k=='ATHANOR_ROOT':return '原授权环境；函数用 ${...:?请设为获准的 athanor 工作树} 指定输入，目录未附'
 if k=='A':return '未发布作者本地位置的标识；出现在说明文字，不是要求执行的命令'
 if k=='KERNEL':return 'rocprofv3 旧命令的 workload；同页未给变量赋值/具体文件，需原环境或读者指定'
 if k=='CUTLASS46':return '页内明示所指的固定 CUTLASS 检出；必须另取该源码'
 if k.startswith('__') or re.fullmatch('r[0-9]+',k):return '编译器符号或指令临时寄存器名'
 if k=='ref' and 'python-input-and-layout' in page:return 'JSON Schema 属性名'
 if 'b300-bf16-gemm' in page:return '页内下载/解包示例定义的变量或 shell 提供的 PWD'
 if 'b300-async-copy' in page:return '同句明示这是所列公开报告的路径'
 if 'sass/b300-' in page:return '此页未定义 study；同 Wiki 的 BF16 报告下载例明确设为解包后的研究目录' if k=='study' else '同块前一行赋值，依赖 study 下的外部公开报告'
 if 'b300-capture-and-replay' in page:return '历史 ncu 命令/作者调用片段，索引选项语义；完全重跑需要原脚本的变量及应用'
 if 'documented-constraints-and-use-cases' in page:return '项目文档/脚本/CMake 的引文；还原原构建/调用取决于所引项目或调用方'
 if 'stream-event-and-validation' in page:return '项目构建/工具探测摘录，运行需要相应项目、编译器和输入'
 if 'communication-' in page:return '项目配置、环境变量或 CMake 输入/监控变量；用当前项目或调用方的值'
 return '上下文见原页'

def main():
 rs=[];count=0
 for p in sorted(W.rglob('*.md')):
  page=str(p.relative_to(W)); lines=p.read_text().splitlines(); positions=defaultdict(list)
  for i,l in enumerate(lines,1):
   for m in P.finditer(EXPLICIT.sub('',l)):positions[m['br'] or m['plain']].append(i);count+=1
  if positions:
   ids=nearest(lines)
   for k,ls in sorted(positions.items()):rs.append([page,k,len(ls),','.join(map(str,sorted(set(ls)))),ids[ls[0]-1],classify(page,k)])
 write('a_all_variable_context.tsv',[['relative_page','dollar_name','occurrences','lines','first_anchor','reader_context']]+rs);print(len(rs),count,len({r[0] for r in rs}))
if __name__=='__main__':main()
