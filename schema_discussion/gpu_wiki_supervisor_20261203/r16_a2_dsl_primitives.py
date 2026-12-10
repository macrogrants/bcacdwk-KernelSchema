"""Limit projection credit to complete imported API calls whose result has an actual consumer.
Modes, shape hierarchy, dtypes, branch guards and caller-local consumers are preserved in the witness.
"""
import ast,sqlite3
from r16_a2_core import *
from r16_a2_db import DB
api='reference-projects/cutlass';sdk=locks[api]['rev']
P='programming/cute-dsl/layout-and-pipelines.md'
families={
 'make_layout':('core','形状和 stride 怎样匹配？','CuTe 的布局由坐标域和该坐标的位移组成。shape=(2,3)、stride=(1,4) 时，坐标 (1,2) 对应偏移 9；六个逻辑元素之间有空洞。显式 stride 的嵌套结构必须与 shape 一致。把形状 ((2,2),3) 与 stride=(1,4) 直接配对会在构建前被拒。未传 stride 的路径由 shape 构建标准紧凑布局。','stride'),
 'size':('core','布局的元素数和覆盖地址数如何分开？','size 对普通 tensor/layout 查询逻辑域的元素数，mode 为静态整数序列。shape=(2,3) 的全域大小为 6，取 mode=[1] 得 3；对 stride=(1,4) 的布局，最大位移为 9，实际覆盖的地址跨度为 10 个槽。TiledMma 与 TiledCopy 在该 SDK 实现里走自己的 size 属性，必须区分对象种类。','mode'),
 'size_in_bytes':('core','计算一份 staged tile 的存储应使用哪个字节数？','固定实现先求 layout 的 cosize，再将 cosize×dtype.width 除以 8 向上取整。上例 10 个槽若为 FP16 需 20 B；若只用 6 个逻辑元素估计则会少 8 B。layout 为 None 时为 0；内层 Swizzle 取 outer 的 cosize，需要调用者保证置换落在相应陪域。若 ComposedLayout 内层是普通 Layout，则取内层 cosize。','dtype'),
 'make_rmem_tensor':('tensor','寄存器片段继承了什么，又需要单独初始化什么？','调用以 Numeric dtype 和已有 layout/shape 创建当前线程的 rmem tensor；给 shape 时先构建布局，不会从同形状源拷贝数据。例如 make_rmem_tensor((4,),Float32) 提供 4 个 FP32 位置，规约前仍需显式写初值。布尔 dtype 的底层分配为 i8。编译后每线程占用量仍须看实际资源报告。','rmem'),
 'make_identity_tensor':('tensor','怎样给 ragged tile 保留全局坐标？','identity tensor 存在的是坐标映射，按 shape=(2,3) 在 (1,2) 索引时得到坐标 (1,2)。实现 pack shape 并产生 identity tensor，无需真实输入数组。让它与数据使用相同的分块和分区，再以逻辑边界判定 lane；它本身不读取 A/B，也不是提前生成的数值掩码。','shape'),
 'make_tensor':('tensor','给指针换一个 layout 会搬数据吗？','make_tensor 把 iterator 和 layout 配成一个 view。连续存放 6 个值时，(2,3) 与 stride=(3,1) 将 (1,2) 映到第 5 个位置；改变 stride 会改变同一指针的取址。该创建动作没有读写数据；原 iterator 的地址空间、元素类型与 backing storage 的边界仍然有效。','iterator'),
 'select':('core','如何保留轴并交换其顺序？','对三元组 (M,N,K)，select(..., mode=[2,0]) 得 (K,M)；[3] 超过 rank=3 的末轴而被拒。tuple 分支直接按给定下标取元素；Layout/ComposedLayout 分支交给对应 IR 操作。后续 tile 和坐标也应按新顺序配对。','rank'),
 'ceil_div':('core','计算 tile 个数如何处理尾块？','当输入和 tiler 都为整数时，固定实现使用 (n+t−1)//t。129 个元素、tile 宽 64 需要 3 个 tile，末 tile 仅 1 个有效元素。这个数仅用于覆盖范围，访问实际数据时仍须加尾部判断。嵌套 shape/tiler 走另一条 CuTe IR 分支，标量算例不可随意用于跨轴平铺。','tiler'),
 'local_tile':('core','MNK 问题的 A、B 和 C 各自选哪些轴？','CuTe local_tile 等价于先 zipped_divide 再按 rest 坐标取 tile。对 GEMM 的 (M,N,K)，A 的投影 (1,None,1) 选 M,K，B 的 (None,1,1) 选 N,K，C 的 (1,1,None) 选 M,N。以 M=65、tile_M=64 为例，最后一块的 overlay 并不会自行抹掉越界 lane。保留 None 的坐标可以留下切片维。','tiler'),
}
def run():
    c=sqlite3.connect(DB);c.row_factory=sqlite3.Row;allhits=[];member=[];exceptions=[]
    for name,(module,title,explain,token) in families.items():
        fp='python/CuTeDSL/cutlass/cute/'+module+'.py';bl,ls=original(api,sdk,fp);tree=ast.parse('\n'.join(ls));fn=next(t for t in tree.body if isinstance(t,ast.FunctionDef) and t.name==name and len(t.body)>2);sig=ast.unparse(fn.args);assert token.lower() in ('\n'.join(ls[fn.lineno-1:fn.end_lineno])).lower()
        selected=[];examples={}
        for r in c.execute("select * from pycalls where callee=? and inputs_simple>0 and guards='' and consumers!='[]'",('cute.'+name,)):
            call=ast.parse(r['expression'],mode='eval').body;users=json.loads(r['consumers'])
            # Only forward an already-formed operand; an arithmetic expression, selection or run-time predicate owns independent meaning.
            if r['statement'] in ('If','Assert','Return','While','Raise'):continue
            if not r['assigned'] and r['statement'] in ('For','AsyncFor'):continue
            if any(isinstance(n,(ast.BinOp,ast.IfExp,ast.Compare,ast.Call)) and n is not call for n in ast.walk(call)):continue
            if any(any(t in txt for t in ('raise ','assert ','raise(','assert(')) for _,txt in users):continue
            # Mode/kind are API semantics; case-specific permutations stay with their distinct physical selector.
            if name=='select':
                vals=[kw.value for kw in call.keywords if kw.arg=='mode']+list(call.args[1:])
                if vals and not all(isinstance(v,(ast.Tuple,ast.List)) and all(isinstance(e,ast.Constant) and isinstance(e.value,int) and e.value>=0 for e in v.elts) for v in vals):continue
            if name=='local_tile':
                proj=next((ast.unparse(v.value).replace(' ','') for v in call.keywords if v.arg=='proj'),None)
                if proj not in ('(1,None,1)','(None,1,1)','(1,1,None)'):continue
            if len(users)>70:continue
            samp=(r['repo'],r['path'],r['scope'],r['expression'],users[0][1])
            key=(r['repo'],r['scope'].split('.')[-1]);examples.setdefault(key,(r,samp))
            selected.append((r,users))
        examples=list(examples.values());examples.sort(key=lambda q:(len(q[0]['expression'])+len(q[1][-1]),q[0]['path']))
        if not selected:continue
        samples=[]
        # Examples vary independent parents and preserve the actual producer and nearest real consumer.
        used=set()
        for r,q in examples:
            if r['repo'] in used or len(r['expression'])>180 or len(q[-1])>240:continue
            uses=json.loads(r['consumers']);call=' '.join(r['expression'].split());use=' '.join(uses[0][1].split())
            if '<' in use or '>' in use:use=use.replace('<','&lt;').replace('>','&gt;')
            link=ref(r['repo'],locks[r['repo']]['rev'],r['path'],r['lo'],max(r['hi'],uses[0][0]));samples.append('| '+r['scope']+' | `'+call.replace('|','&#124;')+'` | `'+use.replace('|','&#124;')+'` | [固定调用与消费]('+link+') |')
            used.add(r['repo'])
            if len(samples)==3:break
        body=explain+' 各项目原调用的完整函数、表达式和实参以各自父修订为准。 [CuTe 固定实现]('+ref(api,sdk,fp,fn.lineno,fn.end_lineno)+')'
        if samples:body+='\n\n| 调用函数 | 局部表达式 | 随后的用途 | 原件 |\n|---|---|---|---|\n'+'\n'.join(samples)
        adr=wiki_section(P,'source-cute-'+name.replace('_','-'),title,body)
        for r,us in selected:
            assert r['lo']<=r['hi'] and r['start']<=r['lo']<=r['end'] and r['scope_sha']
            full=c.execute('select raw,revision from sources where repo=? and path=?',(r['repo'],r['path'])).fetchone();src=full['raw'].splitlines()
            witness=digest('\n'.join(src[r['lo']-1:r['hi']]))
            allhits.append((r['i'],r['repo'],full['revision'],r['path'],r['blob'],r['lo'],r['hi'],witness,r['scope'],r['start'],r['end'],r['scope_sha'],r['expression'],r['consumers'],name,adr))
            member.append((r['i'],ROLE,adr,'无局部分支并通过静态参数形态审查；这处导入的 CuTe 原语把已有的操作数/绑定送到下一条具名消费者。父函数、实参、使用行及独立 selector 问题按各自证据保留。',r['scope_sha']))
    save('r16_a2_dsl_forwarding.tsv.gz','member repo commit path blob lo hi source_sha256 function first last function_sha256 producer downstream_consumers operator primary',allhits)
    save('r16_a2_dsl_members.tsv.gz','member status primary reason owner_sha256',member);print(len(member),Counter(r[-2] for r in allhits))
if __name__=='__main__':run()
