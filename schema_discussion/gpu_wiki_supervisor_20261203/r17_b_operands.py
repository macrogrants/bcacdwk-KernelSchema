"""Distinguish ABI-equivalent uses from call operands that change direction, access size, or participation."""
import html,re
from collections import defaultdict
def actual(r):
    q=r.codes
    return (q[1] if len(q)>1 and r.family in {'native-operand','helper'} else
            ' '.join(q[:2]) if r.family=='client-r11' else
            q[0] if q else '')
def args(s):
    lo=s.find('(');out=[];start=lo+1;depth=0;quoted=False
    if lo<0:return []
    for i in range(start,len(s)):
        c=s[i]
        if c=='"' and (not i or s[i-1]!='\\'):quoted=not quoted
        if quoted:continue
        if c in '([{':depth+=1
        elif c in ')]}':
            if depth==0:
                out.append(s[start:i].strip());return out
            depth-=1
        elif c==',' and depth==0:out.append(s[start:i].strip());start=i+1
    return []
def selector(r,c):
    op=actual(r);q=args(op);sl=c.slug
    if not op:return
    enums=lambda rx:list(dict.fromkeys(re.findall(rx,op)))
    # Operand positions below are the actual CUDA API slots. Guard expressions hidden in a caller
    # are not treated as universal API preconditions.
    if sl=='cuda-memcpy':
        kind=enums(r'cudaMemcpy(?:HostToHost|HostToDevice|DeviceToHost|DeviceToDevice|Default)')
        if kind:
            d={'HostToHost':'host→host','HostToDevice':'host→device','DeviceToHost':'device→host','DeviceToDevice':'device→device','Default':'按两端指针属性判断'}
            direction=d[kind[0][len('cudaMemcpy'):]]
            return ('复制方向与排队位置',kind[0]+('，Async' if 'Async(' in op else ''),direction+('；成功提交后在传入 stream 上排队，消费者还需等待完成' if 'Async(' in op else '；本调用的复制方向由 kind 固定'))
    if sl=='cuda-fill' and len(q)>=3:
        val=q[1].lower().rstrip('ul')
        if re.fullmatch(r'(?:-?\d+|0x[0-9a-f]+)',val):
            i=int(val,0)&255
            return ('按字节填充',q[1],f'每个字节为 0x{i:02x}，连续四字节的位型是 0x{i:02x}{i:02x}{i:02x}{i:02x}')
    if sl=='function-opt-in':
        attr=enums(r'cudaFuncAttribute[A-Za-z]+')
        if attr:
            lit=re.search(re.escape(attr[0])+r',(?:\s*//\s*\w+)*\s*(\d{2,})\s*\)',op)
            if lit:return ('具体函数请求的属性',attr[0]+' = '+lit[1],f'向这一 kernel 实例申请 {lit[1]} B 的动态 shared 上限；再核实际 launch 的动态字节数和返回码')
    if sl=='device-attributes':
        names=enums(r'(?:cudaDevAttr|CU_DEVICE_ATTRIBUTE_)[A-Za-z_0-9]+')
        if names:
            x=names[0];low=x.lower()
            if 'shared' in low:meaning='shared 容量按该键的 block/SM 和 opt-in 口径读取，单位为字节'
            elif 'multiprocessorcount' in low:meaning='得到选定设备的 SM 个数，用它换算每 SM 或整卡工作量'
            elif 'compute' in low and 'capability' in low:meaning='得到计算能力的一部分；将同一设备的 major 与 minor 成对记录'
            elif 'clock' in low:meaning='得到设备属性给定的时钟字段；另取实际测量窗中的频率'
            elif 'cluster' in low:meaning='用于判断该设备的 cluster 启动能力；仍核具体 kernel 与 grid 配置'
            else:return
            return ('按属性键读取设备',x,meaning)
    if sl=='shuffle' and len(q) in (3,4):
        width=q[3] if len(q)==4 else '32'
        if width not in {'2','4','8','16','32'}:return
        src=q[2]
        if not re.fullmatch(r'(?:0[xX][a-fA-F0-9]+|\d+)',src):return
        typ=op.split('(')[0].strip();mask=q[0].lower().rstrip('u')
        masktxt='，全 warp mask' if mask in {'0xffffffff','4294967295'} else ''
        if typ.endswith('_xor_sync'):move='与 lane '+src+' 位异或选来源'
        elif typ.endswith('_down_sync'):move='从相对更高 '+src+' 个 lane 的来源读取（组界处按指令语义处理）'
        elif typ.endswith('_up_sync'):move='从相对更低 '+src+' 个 lane 的来源读取（组界处按指令语义处理）'
        else:move='从子组中指定 lane '+src+' 读取'
        return ('shuffle 的来源与子组',typ+'，width='+width+masktxt+'，操作数='+src,move+'；被读取的 lane 须有效参与')
    if sl in {'async-copy','warpgroup-commit','cpp-partition-view','mma-call','tma-desc-fence'}:
        # Only explicit mode and pointer protocol flags give a reliable discrimination here.
        flags=enums(r'(?:CopyBulk(?:TensorTile)?(?:G2S|S2G)[A-Za-z0-9_]*|(?:SM(?:90|100|103|120)_)[A-Za-z0-9_]*(?:LOAD|STORE|TMA|MMA)[A-Za-z0-9_]*|(?:cta_group|ctaGroup|multicast_mask|mbar_ptr|zero_fill|pred)\s*=\s*(?:True|False|None|[012])\b)')
        if flags:return ('显式搬运或 MMA 模式','，'.join(flags),'按所列模式选择参与组、方向或谓词；将该设置与同一传输的完成点及缓冲区所有者配对')
    return
def render(sets,bound):
    from r17_b_compact import h,code,select_refs
    out=[]
    for c,groups in sets.items():
        if not groups:continue
        out+=['',f'#### {c.heading}的实参对照','','| 会改变动作的实参 | 该选择的结果 |','|---|---|']
        for (kind,what,effect),rs in sorted(groups.items()):
            aid=c.slug+'-'+h(what+effect)[:9]
            out+=['| <a id="'+aid+'"></a>'+code(what)+' | '+effect+' |']
            for r in rs:bound[r.page+'#'+r.anchor]=('正文','programming/'+c.page+'.md#'+aid,'相同操作按实际有序实参的方向、属性、参与者或有效字节区分',what)
        out+=['',' · '.join(filter(None,[select_refs([r for rs in groups.values() for r in rs],2)])),'']
    return out
