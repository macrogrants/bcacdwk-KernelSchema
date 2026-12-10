from r16_b_common import *
from r16_b_release import READ,ROLE
import ast
pg='programming/cute-dsl/layout-and-pipelines.md'
def nlist(x):
    try:s=ast.literal_eval(x)
    except (ValueError,TypeError):return None
    return tuple(s) if isinstance(s,(tuple,list)) and all(type(v)==int and v>=0 for v in s) else None
def main():
    c=connect();locks=roots();rights={(r['repo'],r['path']):r['file_license'] for r in records('r15_b_release_source_positions.tsv.gz') if r['path'].endswith('.py')};out=[];tabs=defaultdict(list)
    dim={'cute.arch.grid_dim':('grid','返回 grid 各轴的 CTA 数'), 'cute.arch.block_dim':('block','返回一个 CTA 各轴的线程数'),'cute.arch.block_idx':('block-id','返回本 CTA 在 grid 内的三维编号'),'cute.arch.thread_idx':('thread-id','返回线程在 CTA 内的三维编号'),'cute.arch.warp_idx':('warp-id','先按 x 快变将 CTA 内的 thread id 线性化，再整除 32'),'cute.arch.lane_idx':('lane','读取 warp 内 lane 编号'),'cute.arch.block_idx_in_cluster':('cluster-rank','读取 CTA 在 cluster 内的线性 rank'),'cute.arch.cluster_idx':('cluster-id','读取当前 cluster 在 grid 内的三维编号'),'cute.sym_int':('symbol','默认 32-bit、divisibility=1 的符号整数量')}
    pp='python/CuTeDSL/cutlass/cute/';official=lambda f,a,b:stable('NVIDIA/cutlass',rev,pp+f,a,b)
    for repo,path,bl in c.execute("select distinct repo,path,blob from items where axis like '③%' and kind='CuTe DSL operation'"):
        if not valid_license(rights.get((repo,path),'')):continue
        ls=lines(repo,bl);s='\n'.join(ls)
        try:t=ast.parse(s)
        except (SyntaxError,ValueError):continue
        if not any(isinstance(n,ast.Import) and any(a.name=='cutlass.cute' and a.asname=='cute' for a in n.names) or isinstance(n,ast.ImportFrom) and n.module=='cutlass' and any(a.name=='cute' and a.asname in (None,'cute') for a in n.names) for n in ast.walk(t)):continue
        calls=defaultdict(list)
        for n in ast.walk(t):
            if isinstance(n,ast.Call):calls[(n.lineno,ast.unparse(n.func))].append(n)
        for r in c.execute("select * from items where repo=? and blob=? and axis like '③%' and kind='CuTe DSL operation'",(repo,bl)):
            raw=r['phrase'].partition('；')[0];cs=calls.get((r['n'],raw),())
            if len(cs)!=1:continue
            n=cs[0];args=n.args;kws={k.arg:k.value for k in n.keywords};tag=desc='';st=ROLE
            if raw in dim and not args and not kws:tag='dsl-query-'+dim[raw][0];desc=dim[raw][1]+'；只归并这个无操作数查询调用本身，后续条件、启动和跨线程同步各由其原操作核'
            if raw in ('cute.select','cute.group_modes','cute.size') and args and isinstance(args[0],ast.Name):
                if raw in ('cute.select','cute.size') and (len(args)==1 and set(kws)=={'mode'} or len(args)==2 and not kws):
                    v=nlist(args[1] if len(args)==2 else kws['mode'])
                    if v and len(v)<=4 and max(v)<8 and (raw=='cute.select' and len(set(v))==len(v) or raw=='cute.size' and len(v)==1):
                        kt=('select' if raw=='cute.select' else 'size',v);tag='dsl-mode-'+kt[0]+'-'+'-'.join(map(str,v));desc=f'{raw} 使用 {v}。原成员仅为该 mode 操作的直接具名输入；输入的实际布局、shape 或 stage 条件分开裁决。'
                        tabs[kt].append((repo,path,bl,n.lineno,n.end_lineno))
                if raw=='cute.group_modes' and len(args)==3 and not kws and all(isinstance(x,ast.Constant) and type(x.value)==int for x in args[1:]):
                    a,b=[x.value for x in args[1:]]
                    if 0<=a<b<=8:
                        kt=('group',(a,b));tag=f'dsl-mode-group-{a}-{b}';desc=f'按半开范围 [{a},{b}) 分组，与输入视图的 mode 身份绑定；只核这项转换，不把消费协议合并。';tabs[kt].append((repo,path,bl,n.lineno,n.end_lineno))
            if tag:out.append((r['i'],pg+'#'+tag,st,repo,locks[repo],path,bl,n.lineno,n.end_lineno,ast.unparse(n),desc))
    table=['| 原调用 | 在同一逻辑形状上做什么 | 固定代码中的一个调用 |','|---|---|---|']
    for (typ,axes),vs in sorted(tabs.items()):
        tag='dsl-mode-'+typ+'-'+'-'.join(map(str,axes));repo,path,bl,lo,hi=sorted(vs,key=lambda z:z[0]!='reference-projects/cutlass')[0]
        shape=tuple(range(2,max(6,max(axes)+2)+2))
        if typ=='select':expr='select(x, mode='+str(list(axes))+')';outsh=tuple(shape[i] for i in axes);detail='输入 '+str(shape)+'，按所列轴与顺序得 '+str(outsh)+'。layout 同时选择对应 stride。'
        elif typ=='size':expr='size(x, mode='+str(list(axes))+')';detail='普通 layout 的 shape='+str(shape)+'，该轴长度为 '+str(shape[axes[0]])+'。TiledMma/TiledCopy 在该版走自己的 size 分支。'
        else:
            a,b=axes;expr=f'group_modes(x, {a}, {b})';outsh=shape[:a]+(shape[a:b],)+shape[b:];detail='输入 '+str(shape)+'，分组后为 '+str(outsh)+'。该段包含起点，终点是下一轴。'
        table.append(f'| <a id="{tag}"></a>`{expr}` | {detail} | [{Path(path).name} L{lo}]({url(repo,locks[repo],path,lo,hi)}) |')
    append(pg,'dsl-mode-selection','select、group_modes、size 对同一份视图取的轴有什么区别','把 rank-3 输入想成 shape=(2,3,4)。select(x, mode=[2,0]) 选择第三轴、第一轴，输出 shape=(4,2)；group_modes(x,0,2) 保留所有轴，得到 ((2,3),4)；size(x,mode=[1]) 对普通 layout 则给 3。三者都不执行数据搬运。下列直接调用使用一个局部视图与常量 mode，例中给出轴数足够的形状，实际 caller 的分片与 stage 仍须按原件。['+'select 与 group_modes]('+official('core.py',2536,2660)+') · [size 与 TiledMma/TiledCopy]('+official('core.py',3417,3464)+')\n\n'+'\n'.join(table))
    tbl=['| 查询 | 输出和单位 |','|---|---|']
    for op,(tag,desc) in dim.items():tbl.append(f'| <a id="dsl-query-{tag}"></a>`{op}()` | {desc} |')
    append(pg,'dsl-coordinate-query','gridDim、blockIdx 和 warp id 中哪一个可以作为 CTA 内线程编号','block=(8,8,1) 时，thread_idx=(3,4,0) 在 CTA 内线性编号为 35，因此 warp_idx 为 1。grid_dim 说的是网格规模，block_idx 说的是 CTA 在网格的位置，cluster 的线性 CTA rank 又有自己的编号域。符号维度在编译期描述未知值，divisibility 是实参应满足的整除条件。['+'CuTe 的坐标 getter]('+official('arch/nvvm_wrappers.py',312,432)+') · [cluster rank]('+official('arch/nvvm_wrappers.py',472,478)+') · [sym_int 默认宽度与整除]('+official('typing.py',264,279)+')\n\n'+'\n'.join(tbl))
    dump('r16_b_dsl_modes.tsv.gz','member primary status repo revision path blob start end actual_expression reason',out);print('layout selectors',len(tabs),'source members',len(out))
if __name__=='__main__':main()
