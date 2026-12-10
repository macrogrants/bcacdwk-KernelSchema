from r16_b2_casegraph import *
from r16_b2_templates import angle_fields
from r16_b2_guard import htmlcode
from r16_b2_collective import outpage
from r16_b2_progress import settled
from functools import lru_cache
runtimes={'cudaMemcpy':('同步拷贝',('dst','src','字节数','cudaMemcpyKind')),'cudaMemcpyAsync':('异步拷贝',('dst','src','字节数','cudaMemcpyKind','stream')),
'cudaMemset':('字节填充',('目标','逐字节值','字节数')),'cudaMemsetAsync':('流内字节填充',('目标','逐字节值','字节数','stream')),
'cudaFuncSetAttribute':('函数属性',('实际 kernel','属性','属性值')),'cudaOccupancyMaxActiveBlocksPerMultiprocessor':('每 SM 驻留上界',('每 SM block 数输出','kernel','线程数','动态 shared 字节')),
'cudaLaunchKernelEx':('带扩展配置的启动',('launch config 指针','实际 kernel','实参')),'cublasGemmEx':('cuBLAS GEMM 计算与存储类型',('handle','transA','transB','m','n','k','alpha','A','Atype','lda','B','Btype','ldb','beta','C','Ctype','ldc','computeType','algo')),
'__shfl_xor_sync':('XOR lane 交换',('参与 mask','输入值','lane XOR 掩码','width')),'__shfl_down_sync':('向较大 lane 取值',('参与 mask','输入值','delta','width')),
'__shfl_up_sync':('向较小 lane 取值',('参与 mask','输入值','delta','width')),'cudaDeviceSynchronize':('设备完成等待',()),'cudaStreamSynchronize':('所指 stream 完成等待',('stream',)), '__syncwarp':('warp 参与者同步',('参与 mask',)),'__syncthreads':('CTA barrier',()),'clock64':('本 SM 的 cycle 计数位置',())}
runtime_note={'cudaMemcpy':'按 kind 确定 host/device 方向，count 以字节计，源目标的分配/有效长度另核。','cudaMemcpyAsync':'stream 决定设备工作次序；涉及 host 时还要核 pinned 存储、依赖与实际重叠。','cudaMemset':'value 按字节重复。给 float 数组写 value=1 不是写入每个元素的 1.0。','cudaMemsetAsync':'逐字节写入在指定 stream 排序，另一 stream 的消费需要明确依赖。','cudaFuncSetAttribute':'核实际 template kernel 指针和所设属性。MaxDynamicSharedMemorySize 的第三参以字节计，成功设置不等于该次 launch 实际申请了该数量。','cudaOccupancyMaxActiveBlocksPerMultiprocessor':'按特定 kernel、block 线程数和动态 shared 字节估可同时常驻的 block。占用上界不提供 achieved occupancy。','cudaLaunchKernelEx':'config 中的 grid、block、stream、动态 shared 与扩展 attributes 共同限定这个 launch。','cublasGemmEx':'A/B/C 类型、compute type 与 trans/leading dimension 各是独立槽；换 dtype 或转置须同时核尺寸、累加与写回。','__shfl_xor_sync':'源 lane 由本 lane 与掩码 XOR；只有同一 width 子组内且受参与协议保证的源值可用。','__shfl_down_sync':'在 width 子组内从 lane+delta 取数；跨出子组与读非参与 lane 要按 intrinsic 的边界处理。','__shfl_up_sync':'在 width 子组内从 lane−delta 取数；参与 mask 不是子组宽度。','cudaDeviceSynchronize':'等待设备此前提交的工作，可暴露异步错误；它本身不是 elapsed time。','cudaStreamSynchronize':'只等待所给 stream 的先前工作，跨 stream 的依赖另核。','__syncwarp':'mask 指定参与者，跨 warp 共享仍需相应 CTA/cluster 协议。','__syncthreads':'同一 CTA 的参与线程需按该 barrier 协议到达；不能据此宣称全 grid 同步。','clock64':'单次读取得到一个计数；须配对同 SM 的起止读数、工作量及测量开销才能推时延。'}
@lru_cache(600)
def fdata(repo,bl):
    ss=lines(repo,bl);buf='\n'.join(ss).encode();cl=clean(buf);msk=clean(buf,True);br=pair(msk);starts=[0,*[m.end() for m in re.finditer(b'\n',buf)]]
    return ss,buf,cl,msk,br,starts
def direct(repo,bl,n,op):
    ss,buf,cl,mask,br,starts=fdata(repo,bl);beg=starts[n-1];end=starts[n] if n<len(starts) else len(buf)
    leaf=op.split('<')[0].split('::')[-1].split('.')[-1];r=[]
    if not re.fullmatch(r'\w+',leaf):return []
    for m in re.finditer(rb'(?<!\w)'+re.escape(leaf.encode())+rb'(?!\w)',mask[beg:end]):
        at=beg+m.end();x=at
        while x<len(mask) and chr(mask[x]).isspace():x+=1
        tpl=''
        if mask[x:x+1]==b'<':
            a=x;lev=1;x+=1
            while x<len(mask) and x<a+1600 and lev:lev+=(mask[x:x+1]==b'<')-(mask[x:x+1]==b'>');x+=1
            if lev:continue
            tpl=flat(data(cl[a:x]))
            while x<len(mask) and chr(mask[x]).isspace():x+=1
        if mask[x:x+1]!=b'(' or x not in br:continue
        y=br[x];args=flat(data(cl[x+1:y]));r.append((n,bisect.bisect_right(starts,y),tpl,args,beg+m.start(),y))
    return r
def definition_sources(repo,bl,ua,n,terms):
    ss,buf,cl,mask,br,starts=fdata(repo,bl);src=data(cl[starts[max(0,ua-1)]:starts[n-1]])
    res=[]
    for t in dict.fromkeys(terms):
        if not re.fullmatch(r'[A-Za-z_]\w*',t) or t in ('nullptr','true','false','NULL','cudaMemcpyDeviceToDevice','cudaMemcpyHostToDevice','cudaMemcpyDeviceToHost','cudaMemcpyDefault'):continue
        # Prefer real local assignments/declarations; do not infer a runtime value from a variable name.
        pat=r'(?m)(?:^|[;{}])\s*(?:(?:constexpr|static|const|unsigned)\s+)*(?:[\w:]+(?:\s*<[^;\n]+?>)?[ &*]+)?'+re.escape(t)+r'\s*(?:=(?!=)\s*([^;]{1,400})|\(([^;{}]{1,160})\))\s*;'
        found=list(re.finditer(pat,src))
        if found:
            m=found[-1];val=flat(m[1] or m[2]);line=ua+src[:m.start()].count('\n');res.append((t,val,line))
        else:
            m=re.search(r'\b(?:const\s+)?(?:dim3|size_t|u?int\w*|cudaStream_t|[A-Za-z_]\w*::\w+|Tensor\w*)\s*(?:const\s*)?[&* ]+\b'+re.escape(t)+r'\b',src[:1600])
            if m:res.append((t,'调用者参数 '+flat(m[0]),ua+src[:m.start()].count('\n')))
    return res
def launches(repo,bl,n):
    ss,buf,cl,mask,br,starts=fdata(repo,bl);begin=starts[n-1];end=starts[n] if n<len(starts) else len(buf);out=[]
    for m in re.finditer(rb'<<<',mask[max(0,begin-200):min(end+500,len(buf))]):
        pos=max(0,begin-200)+m.start();op=mask.find(b'>>>',pos+3,min(len(buf),pos+3500))
        if op<0:continue
        j=op+3
        while j<len(mask) and chr(mask[j]).isspace():j+=1
        if j not in br or mask[j:j+1]!=b'(':continue
        if not (pos>=begin and pos<end or pos<begin and j>=begin):continue
        pre=data(cl[max(0,pos-640):pos]);kernel=re.search(r'([\w:.]+(?:\s*<[^;{}]{1,450}>)?)\s*$',pre)
        out.append((data(cl[pos+3:op]),data(cl[j+1:br[j]]),flat(kernel[1]) if kernel else '',bisect.bisect_right(starts,pos),bisect.bisect_right(starts,br[j])))
    return out
pg='programming/cuda-cpp/launch-geometry-and-status.md'
def run():
    c=sql();done=settled();groups=defaultdict(list);out=[];miss=Counter()
    for r in c.execute("select c.*,s.statement,s.before,s.control,s.lexical_guard,u.a ua,u.b ub from corpus c join sites s on s.i=c.i left join units u on s.uid=u.uid where c.kind in ('CUDA launch','CUDA operation','CUDA timing') order by c.blob,c.i"):
        if r['i'] in done:continue
        try:n=int(r['lo'])
        except (ValueError,TypeError):miss['literal-index']+=1;continue
        repo=r['repo'];bl=r['blob'];ss,_,cl,mask,br,starts=fdata(repo,bl);ua=r['ua'] or max(n-50,1);typ=r['kind'];name=r['phrase'].split('；')[0].removeprefix('调用 ');caller=r['before'] or r['scope'] or Path(r['path']).name
        if typ=='CUDA launch':
            found=launches(repo,bl,n);k0=r['phrase'].split('kernel=')[-1].split('; launch operands')[0].strip()
            if len(found)>1:found=[v for v in found if v[2]==k0 or v[2].endswith('::'+k0)]
            if len(found)!=1:
                miss['launch syntax']+=1;continue
            geometry,kargs,kname,a,b=found[0];argv=angle_fields(flat(geometry));name=kname or k0
            if len(argv) not in (2,3,4):miss['geometry count']+=1;continue
            pos=argv+['0','编译模式选定的默认 stream'] if len(argv)==2 else argv+['编译模式选定的默认 stream'] if len(argv)==3 else argv
            actual=tuple(pos);res=definition_sources(repo,bl,ua,a,argv);op='kernel launch';extra=flat(kargs)
        else:
            if name not in runtimes:miss['other runtime API']+=1;continue
            found=direct(repo,bl,n,name)
            if not found:
                if name in ss[n-1] and re.search(r'["\'].*'+re.escape(name),ss[n-1]):
                    out.append((r['i'],ROLE,'',repo,r['revision'],r['path'],bl,n,n,name,'','','','','该 API 名在错误文本/说明字面量中，语法上无此调用。实际返回码处理另核。'));continue
                if ss[n-1].lstrip().startswith(('//','*','/*')):
                    out.append((r['i'],ROLE,'',repo,r['revision'],r['path'],bl,n,n,name,'','','','','源码注释提及 API；不增加实际调用或计量窗。'));continue
            if len(found)!=1:miss['runtime native ambiguity']+=1;continue
            a,b,tpl,args,st,en=found[0];actual=tuple(angle_fields(args)) if args else ();res=definition_sources(repo,bl,ua,n,actual);op=name;extra=''
        if len(str(actual))>1600:miss['large expression']+=1;continue
        variants=tuple((k,v) for k,v,_ in res)
        key=(op,name,actual,variants,extra,flat(r['control']))
        groups[key].append((dict(r),a,b,res,caller))
    cats=defaultdict(list)
    for key,xs in sorted(groups.items()):
        op,name,actual,res,extra,ctrl=key;r,a,b,defs,caller=sorted(xs,key=lambda s:s[0]['repo']!='reference-projects/cutlass')[0];tag='call-'+hash_text(repr(key))[:12];dest=pg+'#'+tag;src=url(r['repo'],r['revision'],r['path'],a,b)
        labels=('grid','block','动态 shared（B）','stream') if op=='kernel launch' else runtimes[name][1];what='；'.join(htmlcode(labels[j] if j<len(labels) else '实参 '+str(j+1))+'='+htmlcode(val) for j,val in enumerate(actual))
        inp='；'.join(htmlcode(k)+'='+htmlcode(v) for k,v in res);evidence='[源调用]('+src+')'
        cats[op].append('| <a id="'+tag+'"></a>'+htmlcode(name)+' | '+(what or '无显式操作数')+' | '+(inp or '按调用入口提供的对象/实参')+(('；分支 '+htmlcode(ctrl)) if ctrl else '')+' | '+(htmlcode(extra) if extra else '见该次调用')+' | '+evidence+' |')
        for z,lo,hi,dd,owner in xs:
            out.append((z['i'],READ,dest,z['repo'],z['revision'],z['path'],z['blob'],lo,hi,name,repr(actual),repr(dd),owner,repr((z['control'],z['lexical_guard'],extra)),'完整 launch 配置、实参和其本地定义' if op=='kernel launch' else runtime_note[name]))
    block=['[返回 CUDA 启动与数据移动](launch-and-data-movement.md) · [Wiki 入口](../../README.md#by-problem)']
    for op,rows0 in sorted(cats.items()):
        lead='grid 与 block 取实际展开值，第三项是动态共享字节，第四项是 stream。只省略后两项时分别沿 0 bytes 和当前编译模式的默认 stream。' if op=='kernel launch' else runtime_note[op]
        block+=['## '+op,lead,'<details>\n<summary>查看不同实参、输入定义与源点</summary>\n','| kernel 或 API | 有序实参 | 可从本地定义取得的值/主机分支 | kernel 数据参数 | 原件 |\n|---|---|---|---|---|\n'+'\n'.join(rows0),'</details>']
    outpage(pg,'CUDA launch、资源、访存与同步调用各自能证明什么','代码中的 launch 记录了谁用哪些参数提交工作。需要运行结果时另核错误状态、实际 device/stream、同步与测试输出。对 occupancy helper 的每 SM 上界、kernel attributes 和实际申请的动态 shared 分别作判断。','\n\n'.join(block))
    patch('programming/cuda-cpp/launch-and-data-movement.md',[('r16-real-kernel-calls','### 核配置、函数属性和随后等待属于同一项吗\n\n比较核函数的实际 grid、block、动态 shared 与 stream，再对照设置属性的目标和 occupancy 查询的实参。代码里的错误文字不会提交工作。[按真实调用核四个槽](launch-geometry-and-status.md)')])
    dump('r16_b2_runtime_members.tsv.gz','member status primary repo revision path blob first last actual_operation actual_operands bound_local_values enclosing_caller active_context reason',out);print('runtime',len(out),len(groups),miss)
if __name__=='__main__':run()
