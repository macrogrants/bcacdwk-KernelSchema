"""Editorial dispositions for original H1 coordinates; retain metrics independent of unique technical claims."""
from collections import Counter,defaultdict
import re
from r15_b_publish_core import allrows,rows,dump
from r15_b_assert import source
from r03_b_source import valid_license
from r15_b_release_triage import OPEN,ROLE,UNSURE,READ,SCOPE
visitor='include/cutlass/epilogue/fusion/sm90_visitor_tma_warpspecialized.hpp'
accepted={'is_static_v<EdgeTuple>':'SM90 TopologicalVisitor 的 EdgeTuple 必须为静态值型。','cute::rank(EdgeTuple{}) == sizeof...(Ops)':'SM90 TopologicalVisitor 要求依存边表的顶层 rank 等于操作节点数。','sizeof...(Ops) > 1':'SM90 TopologicalVisitor 只接收至少两个操作节点。'}
pending_rules=[
 ('compile assertion','编译断言','按原特化完整类型重建宏展开；用接受/拒绝变体区分公共 gate、同名参数和只在测试体成立的断言'),
 ('编译期类型绑定','模板类型选择','回到定义和实际模板特化，核 operand/地址空间/dtype 与 thread、value 或 CTA 的含义'),
 ('配置常量','编译期常量','核宿主/设备分支及完整定义，判清几何、位宽、stage 与临时内部量；可编译数值优先复算'),
 ('PTX spelling','PTX 拼法','回原 opcode、完整操作数/修饰、目标与编译对象；区分引用字符串、特化及可汇编新形式'),
 ('authored table','源文档实际表格','重开前后表头、行名和方法；核版本、工况、量纲及控制变量。排行或目录仅作出处'),
 ('test declaration','测试登记或 fixture','核完整测试体、输入/预期/运行证据；替换几何以外有变化时不能归入已核的同体 sweep'),
 ('CuTe DSL operation','DSL 分片/同步调用','追实际 atom、源/目的、参与者、phase 和边界谓词；原调用已取得，局部名不能决定是否新合同'),
 ('CuTe partition/copy','CuTe C++ 分区/搬运','恢复实际 atom/线程与值布局及地址空间，再核生产者、消费者和所有权'),
 ('Python 工具/测试调用','Python 测试或工具调用','检查实参、harness 的输入构造/验收与计时边界，独立结果须有运行件'),
 ('C++ 调用的实参','C++ 实参合同','补全所有实参及被调特化，核调用者的入口条件、同步和可观察输出'),
 ('CUDA timing','CUDA 时窗','配对同一次事件创建、record、wait、elapsed、设备和 stream，区分宿主总时延与设备事件'),
 ('CUDA operation','CUDA 调用','从实参及调用者核资源、返回码、地址/作用域，设备查询和实际输出分记'),
]
def unresolved(kind,table,op):
    for k,name,check in pending_rules:
        if k==kind:return name,check
    name=kind or op or table
    if 'leetcuda' in table:return '作者整核工况','从同源行恢复设备、输入、dtype、baseline 与测量方法；用同一工作量重算比较，缺设备时保留作者实例'
    if 'cache' in table:return '测试键/工件出处','按原工件和内容摘要核是否存在独立结果和可用输入'
    if 'target' in name.lower() or '目标' in name:return '目标及版本','复查该分支的版本判词、编译目标、实际产物及运行身份'
    if 'test' in (table+name).lower() or '测试' in name:return name,'核测试具体输入、期望和 harness 证据；原参数串或声明不能代替执行'
    if '文档' in name or 'table' in name.lower() or '手册' in name:return name,'回原段、实际标题和列单位，恢复例程、版本、范围及有无独立结论'
    return name,'以本表物理行回原文件核输入、作用域、输出及下游使用；补齐与现有具名主行的逐条件对照'
def semantic_role(why):
    if '测试名' in why:return '测试注册','原测试体中的断言、显式参数和执行结果单独裁决'
    if '测试配置' in why:return '同测试体几何枚举','任一 dtype、scale、schedule、runner、oracle 改变便须另判'
    if '迁移字段' in why:return '迁移字段到原文定位','父主题、附属旧段与测窗按各自分母另核'
    if '函数指针' in why:return '重载编译测试取址','须有实际调用/运行结果方能断言设备行为'
    if '缓存' in why:return '缓存工件定位','输入键或摘要无法证明当前卡重跑成功'
    if '同名转发' in why:return '模板关联类型同名转发','在另处计算布局、寄存器宽度或架构选择的别名须另核'
    if 'AST' in why:return '无字面配置的原语分片/交接','新增掩码、目标空间、stage 身份、尾部谓词须另核'
    if '调用' in why:return '已核普通 API/局部对象位置','新增来源目标、控制量、等待或测窗须另核'
    return '已核原位置用途','更改参与者、输入、原输出或运行身份须另开条件'
class Review:
    def __init__(self,rights):
        self.rights=rights;self.explicit=[];self.lock={r['repo']:r['rev'] for r in allrows('r09_b_h1_locks.tsv')};self.summary=Counter();self.examples={};self.native=Counter();self.bench={(r['input_table'],r['physical']):r for r in allrows('r15_b_release_benchmark_review.tsv.gz')};self.cula={str(i):r for i,r in rows('r03_b_cula_author_rows.tsv')}
    def decide(self,r,state,why,reader):
        repo,path,bl,ln=r['repo'],r['path'],r['blob'],r['line']
        z=self.bench.get((r['input'],r['physical']))
        if z and state!='排除/限定位':
            return z['editorial_state'],z['proposition'] if z['editorial_state']==OPEN else ('测试/运行目录' if z['editorial_state']==ROLE else (r['op'] or r['input'])),z['next_step']
        if state=='有正文或有据并入':return READ,'读者具名命题','可按同源码与具体主行双向复核'
        if state=='来源角色已判、无独立运行结论':return (ROLE,*semantic_role(why))
        if state=='排除/限定位':
            if why.startswith('归并语法'):
                return ROLE,why,'例外是参数值、具体算例、实际校验或同步条件另有独立语义，回其原项。'
            simple=[('标准库','宿主/标准库一致性测试'),('通用 C++','通用 C++ 性质'),('C++ 标准类型','宿主标准类型别名'),('无设备独有条件','通用接口一致性'),('头文件重复包含保护','头文件 include guard'),('只包含/导入/再导出','仅导入/再导出'),('普通声明未额外','普通声明'),('表头定义','表头或目录'),('空分隔','空格坐标'),('目录/头文件导航','目录坐标')]
            for word,role in simple:
                if word in why and '第三方' not in why and '受限' not in why:
                    return ROLE,role,'原位置仅支撑 '+role+'；若给出 GPU 特化、测量值、具体类型或可观察行为，要按其实际源位另判。'
            return SCOPE,'既定范围/权源或限定位',why
        if path.endswith(visitor) and valid_license(self.rights.get((repo,path),('',''))[0]) and r['kind']=='compile assertion' and ln.isdigit():
            expr=r['normalized'].removeprefix('该实例通过编译的必要断言 ')
            if expr in accepted:
                lines=source(repo,bl);n=int(ln);context=' '.join(lines[max(0,n-14):n])
                if 'struct Sm90TopologicalVisitor' in context and expr in lines[n-1]:
                    self.explicit.append((r['member'],repo,self.lock[repo],path,bl,ln,expr,accepted[expr]));return OPEN,accepted[expr],'按原模板分别制作静态拓扑、多节点与边数相符/不符的最小读者例，候选主文为 CUTLASS epilogue'
        return (UNSURE,*unresolved(r['kind'],r['input'],r['op']))
    def observe(self,r,v):
        repo=r['repo'];p=r['path'];rev=self.lock.get(repo,'');tab=r['input']
        b=self.bench.get((tab,r['physical']))
        if b:repo,rev,p=b['repo'],b['commit'],b['path']
        elif tab=='r03_b_cula_author_rows.tsv':
            repo='reference-projects/cuLA';rev=self.lock[repo];p=self.cula[r['physical']]['source']
        elif not repo:repo='专表登记（来源按物理行）';rev='详见 '+tab

        key=(v[0],repo,rev,tab,v[1],v[2]);self.summary[key]+=1;self.examples.setdefault(key,(r['member'],p,r['blob'],r['line'],r['physical']));self.native[v[0]]+=1
    def finish(self):
        dump('r15_b_release_h1_editorial_slices.tsv.gz','editorial_state repo origin_commit input_table source_feature exception_or_action positions first_member example_path example_blob example_line example_table_row',([*k,n,*self.examples[k]]for k,n in sorted(self.summary.items())))
        dump('r15_b_release_known_native.tsv','member repo origin_commit path blob line condition writable_proposition',self.explicit)
        assert sum(self.native.values())==805644
