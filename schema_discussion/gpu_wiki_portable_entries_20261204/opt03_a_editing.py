"""Source-aware cleanup; no original access coordinates enter the reader edition."""
import re, html

def notes(raw):
    keep=[]
    for a in re.split(r';|；|\bprotocol 配套\b|,\s*tools\b',raw):
        if re.search(r'\b(?:ncu|ptxas|nvcc|cuobjdump)\s+(?:20)?\d+\.\d+|\d+\s*(?:GPUs?|launches|samples|cycles|ns|ms|KiB|MiB|SMs?)\b|(?:\d+/\d+)\s*cells|\bSASS gate\b|original.*threshold|未过|未测',a,re.I):
            a=re.sub(r'[\w./{}:-]+\.(?:jsonl?|csv|tsv|txt|md)', '',a)
            a=re.sub(r'[\w./{}-]*[{}][\w./{}-]*','',a)
            a=a.replace('cells','个工况').replace('SASS gate','SASS 检查')
            keep.append(a.strip(', ，'))
    return ('条件：'+'，'.join(keep)) if keep else ''

def clean_evidence(s):
    s=re.sub(r'\[(.+)\]\(#v-[0-9a-f]*\)',lambda m:m[1].replace('mma_shape_ext','MMA 形状扫描'),s)
    s=re.sub(r'b300kb://[^ ，。|]*','',s,flags=re.I)
    s=html.unescape(s.replace('&#124;',' / ')).replace('->','→')
    s=re.sub(r'\x60(?:gpu/|code/)([\w./-]+)\x60\s*·\s*(?:README|knowledge|link)\.md(?:、(?:knowledge|README|link)\.md)*',lambda m:m[1].split('/')[-1].replace('_',' '),s)
    s=re.sub(r'原登记限定：(.+)$',lambda m: notes(m[1]),s)
    s=re.sub(r'\b(?:provenance/clean_raw token|provenance/)\s*','',s)
    s=re.sub(r'(?<![\w.])(?:[a-f0-9]{12,64})(?![\w.])',lambda m:'' if re.search('[a-f]',m[0]) else m[0],s)
    s=re.sub(r'(?:\b\w+\.csv\s+\d+[/–]\d+|\b\w+\.csv:\d+(?:[、–]\d+)*|\b(?:configs|sources|campaign-[0-9]+/ncu|raw-data|runs|b300kb|data|components|tools/microbench|benchmarks)/[a-zA-Z0-9_./:?=#,{}\[\]~-]+)','',s)
    s=re.sub(r'\S+\.(?:jsonl|csv|md|py|cu|sh):L?\d+(?:[-–]\d+)?','',s)
    s=re.sub(r'\b(?:[\w./-]+\.(?:jsonl|json|csv|md|tsv|cu|py|sh|txt))\b','',s)
    s=re.sub(r'\b(?:H-\d+|M0\d\d|M9\d\d)\b','',s)
    s=re.sub(r'\b(?:compute|memory|mma|sched)/PR\d+','',s)
    s=re.sub(r'\b[A-Za-z0-9_./-]+@L?\d+\b|/also_measured/superseded/[0-9]+','',s)
    s=s.replace(chr(96)*2,'').replace('（）','').replace('()','')
    for a,b in [('独立微测 的模型','该模型'),('独立微测 的','该实验的'),('独立微测 另','另一微测'),('独立微测 B300','B300 微测'),('独立微测 自身','此模型'),('独立微测 维护者','原作者'),('由 derive 的具体形式计算整卡上限','按精度、活跃 SM 与时钟推算整卡上限'),('固定 独立微测 的 derive 在其','这套'),('仓内矩阵参考配置','软件使用的矩阵参考配置'),('仓库总介','项目概览'),('固定提交','该版本'),('未授权把它的目的 CTA 条件当作','其目的 CTA 条件仅适用此 store，不能推广到'),('授权 case 上','历史负载的'),('报告未报数字数','未给有效数'),('未列计时窗','未给定计时起止'),('源注册摘要','字段说明'),('原源未注册','来源未登记'),('导出证据','发布数据')]:
        s=s.replace(a,b)
    s=re.sub(r'\s*\[\d+(?:[., ]+\d*)*\]\s*$', '',s) if re.search(r'[\u4e00-\u9fff]。',s) else s
    s=s.replace('、。','。').replace(' · 。','。').replace('校。','校读。')
    s=re.sub(r' +([，。])',r'\1',s)
    s=re.sub(r'\s*历史\s*[A-Z]-?0\d+(?:/[A-Z]-?0\d+)*','历史测量',s)
    s=re.sub(r'需与 M(?:[13]\d\d) 的独立 D 条件分别回查','另有不同累加目标的独立对照',s)
    s=s.replace('两个失败实例见。','两种线程配置均未能启动。').replace('，具体扫表另见。','。')
    s=re.sub(r'\bH[1-5](?:/H[1-5]|/G1)?\b\s*','',s)
    s=s.replace('M105 报拒','另一编译输入遭拒').replace('给相对正确性、','一个输入通过相对正确性验证，').replace('原稿的 A 只从 SMEM 读取概括过宽，','').replace('原稿建议','作者建议')
    s=s.replace('来源键虽叫 query','该测试命名为 query').replace('来源键','字段依据').replace('固定 该实验的 derive 在其','该').replace('H3 探针 W01–03','独立的结构探针').replace('分别回查','分开解释').replace('原方法与回查','观察方法').replace('原测方法与回查','观察方法')
    s=s.replace('无本组同操作 独立的结构探针','没有能辨别结构的同操作对照').replace('无本组同操作 独立','没有同操作独立')
    return s.strip(' ·，')
def override(t):
    if re.search(r'案 NCU 五次均报|三个 PCI 字段与|私有 packed device|PCI 产品映射仅',t):
        return '五次采集报告 NVIDIA L20D、CC 10.3。标准 PCI device 与 subsystem 组合能匹配驱动表的一条 L20 记录，extended device 单独能匹配 B300 SXM6 AC，extended device 与该 subsystem 合并时没有完整匹配。该部署的 OEM SKU 未确定。' if 'PCI 产品映射仅' not in t else '五次采集，CC 10.3，OEM SKU 未确定。'
    if re.search('以下各项属于.*pending-review',t):
        return '下列是工作负载作者报告的现象。每行给出其设备、可见的测法和结果，现有资料缺少独立同工况复跑。'
    if '精确源值按上述 CSV 和列名回查' in t:t=t.replace('表内显示精度用于比较，精确源值按上述 CSV 和列名回查。','表中为各自窗口的显示精度。')
    if '原样本仅有私有位置' in t:t=t.replace('原样本仅有私有位置时，本版模型的具体坐标仍属于发布配置','对应原始样本未发布时，各形状的值按该版模型配置解释')
    if re.search(r'授权 .*含|184 条历史源行|\bSHA-256 为|发布提交为|以下成员均以|接在 .*之后|原授权环境|以下 .*读数适用.*授权|数据为原授权|原授权受众选|精确 get 和|仅作数据迁移沿革',t):return ''
    if re.search(r'六 sparse 与两个|读错的 Notes|抽到了 Notes|数据覆盖层|覆盖层全部撤出|sparse 字段抽到|迁移时读错|迁移数据曾',t):
        return 'MI308X 的 206 BF16、412 FP8 是软件参考 TFLOP/s，5.3 TB/s 是带宽。原技术表的备注未提供可用于本卡的 2:4 稀疏峰值。'
    if '两个原记录的' in t and 'per_precision' in t:
        return '两种 FP4 的单项没有另列单位，整卡峰值模型将二者作为 TFLOP/s 候选，采用 148 SM 和 1.902 GHz 张量时钟。'
    if t.startswith('旧摘要 80') and '168.73471069335938' in t:
        return 'M256N160K96、group 2、SS、normal 的发布 pipe 值为 168.73471069335938；对应 completion 为结构性零。该形状的早期 beat 登记为 80，两次复测 82.4/82.3 均未通过，缺少可进一步配对的原始计时。'
    if re.search('关系已拆为实名|直接回查的键。$|^例如：$|^发布模型值，来源登记到字段。$|先按模型分支选 kind',t):return ''
    if '单线程查表时，每个地址依赖' in t:return ''
    if t.startswith('单链每步执行普通 MUFU.RCP') and '另三格' in t:return ''
    if '13.x 内工具链稳定性已在' in t:return ''
    return t.replace('本表各工况的共同条件：','共同输入：')
def clean_paragraph(t):
    t=override(t)
    ls=[]
    for c in re.split(r'(?<=。)\s*',t):
        if not c:continue
        if re.search(r'57 个文件 12,344 个坐标全部重解|逐行维持指令|已知反例可独立写入|每个键的状态、条件|逐键使用上报|对应原文件的唯一|只有授权才能|每个取证包|下面各行都给可直接|以下成员均以|CSV 列号从|回查 （本地）|分别回查 |单独 UID|独立 UID|^受众限|^原受众|此测法.*原键|^H2 local/peer|复现步骤和环境见各自|固定检出|替换为任一表内键|先定义一次命令|完整回显需|^例如：$|需回原物理行|^\s*··|^源格\s*。|\bCSV 第\s*\d+\s*行，列号|^数据库层',c):continue
        if c.strip() in ('先看。','访问远端显存再核。','原值可。','独立。','。','，'):continue
        c=c.replace('依赖加载的 L1/L2/DRAM/SMEM 层级应查 B 的 latency 主行，指令链另记','依赖加载按 L1/L2/DRAM/SMEM 和实际工作集分别计时').replace('具体取法遵各 finding','按各操作的测法')
        c=re.sub(r'\b(?:[0-9]+个)?工况的具体取法遵各 finding','按该操作的测法',c)
        ls.append(c)
    return ' '.join(ls).strip()
