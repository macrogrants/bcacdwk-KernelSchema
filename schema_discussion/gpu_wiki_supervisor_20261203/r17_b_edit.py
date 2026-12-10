import re,posixpath
from collections import Counter,defaultdict
from r17_b_compact import idre,links
generic={
    'client-templated-conditions':'predicates','client-abi-fallback-and-return':'predicates','native-source-operands-and-consumers':'operations','project-guards-and-return-values':'values','macro-forwarders-and-limited-forms':'values','older-python-source-choices':'operations','client-typed-conditions':'types','python-value-contracts':'values','caller-operands':'operations','old-executable-relationships':'historic','r11-native-source-contracts':'operations','client-test-inputs':'tests','source-python-helper-contracts':'operations','actual-template-specializations':'types','client-r11-concrete-calls':'operations','client-native-call-protocol':'operations','legacy-evidence-rows':'history',
}
def clean_page(p,ls,base,bound,protected):
    from r17_b_language import MERGES
    text='\n'.join(ls); current=set(idre.findall(text))
    for marker,kind in generic.items():
        start='<a id="'+marker+'"></a>';end='<!-- end '+marker+' -->'
        if start not in text or end not in text:continue
        a=text.index(start);b=text.index(end,a)+len(end);part=text[a:b]
        # The paragraph is a structural introduction if *every* concrete row has moved;
        # authored material, meaningful links, protected anchors, and standalone examples survive.
        if len(idre.findall(part))!=1 or p+'#'+marker in protected:continue
        if any(re.search(r'\]\((?:[^):]+\.md|https?://)',v) for v in part.splitlines()) or '```' in part:continue
        candidate='decide-'+kind
        if candidate not in current:
            if p.endswith('/diagnosing-instantiation-errors.md'):candidate='read-first-failing-predicate'
            elif p.endswith('/launch-and-data-movement.md'):candidate='cuda-runtime-decisions'
            else:candidate=next((x for x in sorted(current) if x.startswith('decide-')),None)
        if not candidate:continue
        bound[p+'#'+marker]=('导航',p+'#'+candidate,'原组题头；其中的独立来源逐行重绑，不按题头替代技术命题','')
        text=text[:a]+text[b:]
    text=re.sub(r'<!--\s*(?:end|begin)\s+[^>]*?-->','',text)
    ls=text.splitlines()
    # A bare topic heading used to head an extracted table. Drop the heading after relocation.
    lines=[];in_code=False
    for i,l in enumerate(ls):
        if l.startswith('```'):in_code=not in_code
        if not in_code and l.startswith(('## ','### ')):
            j=i+1
            while j<len(ls) and (not ls[j].strip() or re.fullmatch(r'<a id="[^"]+"></a>',ls[j])):j+=1
            if j==len(ls) or ls[j].startswith(('## ','### ')):continue
        if ('这页按真正不同的结果归并输入' in l or l.startswith('查表时先选择与原接口一致的字段。')):continue
        if '保留在来源见证' in l or '同一原型的局部重命名' in l:continue
        if '下表保留槽次序与明确委托' in l:continue
        l=re.sub(r'(?:附 reference、附 init|附 reference、未附 init|未附 reference、附 init|未附 reference、未附 init)。同一输入名在另一 case 另取其轴和可选性。',lambda m:m[0].split('。')[0].replace('附 reference、附 init','含参考函数与初始化').replace('附 reference、未附 init','含参考函数，无初始化器')+'。',l)
        if l.startswith(('在原实现的相应重载中，输入映到下列返回或动作','按原实现操作选择。API 解释查固定','同一原型的局部重命名','从编译器指出的第一个断言进入','从固定来源的命中行继续查','从实际类型、值与其作用域检查','下表保留','这些源点按','与上一版相比，本页','按真实操作选择。API 解释查固定')):continue
        l=l.replace('以原授权自述','以来源自述').replace('原授权数值键','数据宽度').replace('在本批','在这些').replace('本批所涉','对应的').replace('按原件本表','')
        if p=='programming/ptx/decoding-memory-and-matrix-forms.md':
            l=l.replace('常见 wgmma.mma_async[.sp].sync.aligned.<shape>.<D>.<A>.<B>[.satfinite] 中','常见 `wgmma.mma_async[.sp].sync.aligned.<shape>.<D>.<A>.<B>[.satfinite]` 中')
        lines.append(l)
    # A source-alias run next to a single answer shares one focusable target.
    # Keep a cross-wiki/R13/R14 name when it is in active use.
    def compress(m):
        aliases=idre.findall(m[0])
        keep=[a for a in aliases if p+'#'+a in protected] or aliases[:1]
        for a in aliases:
            if a not in keep:
                bound[p+'#'+a]=('正文',p+'#'+keep[0],'同一可见行上的来源别名；该行的术语、量和上下文保持可见','')
        return ''.join('<a id="'+a+'"></a>' for a in keep)
    return [re.sub(r'(?:<a id="[^"]+"></a>){2,}',compress,row) for row in lines]
