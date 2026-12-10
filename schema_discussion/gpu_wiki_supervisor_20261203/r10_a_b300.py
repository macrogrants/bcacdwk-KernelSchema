"""厂商合同、具名部署、用户指定版式和纸面推导；每个实例保留自己的版本。"""
import hashlib
import tarfile
from r10_a_common import *

MF='r08_b_report_fields.tsv.gz'
STUDY=C/'h3/Antoniomv7/gb300-microbench/b6d72b970142dbed778212e25b1e73cb0abf3a38/runs/study-20261021T202311Z'
PUB='Moral BSD-3-Clause 项目，数据事实自述及定位；二次发布另依源条件。'
CY='8cc965b1593e5e050b178bb62fbbdc9be0d184e8'
NV='NVIDIA 文档事实自述、版本与定位；不转存 PDF、原表或图。'
def karea(k):
    if k.startswith(('maximum_texture','maximum_surface')):return 'array-limits'
    if any(w in k for w in ('pci','rdma','peer','async_engine','dma_buf','host_numa')):return 'interconnect'
    if any(w in k for w in ('register','shared_memory','scheduler','thread','max_grid','max_block','cta','multiprocessor','warp','cooperative','cluster')):return 'execution-limits'
    if any(w in k for w in ('clock','frequency')):return 'power-thermal'
    if any(w in k for w in ('l2','l1_cache','persist')):return 'on-chip-memory'
    if any(w in k for w in ('memory','mem_','ecc','fb_','fbp_','texture','surface','pitch','array')):return 'memory'
    return 'instance-query'
def ref_unit(k):
    if k in ['total_memory','l2_cache_size','total_constant_memory','smem_per_sm_bytes','smem_per_block_bytes','smem_per_block_optin_bytes','total_mem_bytes','l2_cache_bytes'] or 'shared_memory_per_' in k or k=='max_persisting_l2_cache_size':return 'byte（字段定义）'
    if 'khz' in k or k in ('memory_clock_rate','clock_rate'):return 'kHz（设备属性）'
    if k in ['fb_bus_width','global_memory_bus_width','memory_bus_width_bits']:return 'bit（设备属性）'
    return ''
def meaning(k):
    for pat,txt in [
       ('max_shared_memory_per_block_optin','可请求的 block 上限。超过默认动态共享内存时还要由函数显式 opt in。'),
       ('max_shared_memory_per_block','默认单 block 共享内存，opt-in 字段另读。'),
       ('shared_memory_per_multiprocessor','整 SM 驻留预算；每个 CTA 的可申请字节独立受限。'),
       ('reserved_shared_memory','每 CTA 预留量与 opt-in、每 SM 上限一起读。'),
       ('total_memory','本次对设备可见的 global memory；与产品页的 GB 列分别引用。'),
       ('ecc_enabled','只表明该公开实例 ECC 状态；没有开关对照可解释容量差异。'),
       ('bus_width','用作该设备内存接口宽度，读写吞吐还需具体时钟与传输。'),
       ('max_ipc','工具属性的理论 issue 上限，服务时间和实测 IPC 另证。'),
       ('maximum_texture|maximum_surface','限定资源类型、层或维度的可创建上界。'),
       ('gpu_pci_ext_downstream|gpu_pci_ext_gpu_|gpu_pci_ext_gen','原报告链路枚举或编码。接口代际、能力、协商值和有效载荷各自核对。'),
       ('gpu_pci_(ext_device_id|device_id|sub_system_id)','可与厂商 PCI 产品与 subsystem 表交叉，另见 PCI-MORAL。'),
       ('l2_cache_size','判断缓存工作集的容量参照；命中率、时延按实测单列。'),
       ('clock|frequency','设备额定或上界字段；特定 kernel 实钟查同一次采集。')]:
        if re.search(pat,k):return txt
    return use(karea(k))
def main():
    out=[];sources={r['source_id']:r for _,r in read('r07_a_sources.tsv')}
    areas=['identity','identity','identity','eight-gpu','eight-gpu','compute','tensor-core','eight-gpu','tensor-core','tensor-core','eight-gpu','tensor-core','memory','eight-gpu','eight-gpu','mig','execution-limits','interconnect','interconnect','interconnect','interconnect','instance-query','execution-limits','on-chip-memory','execution-limits','execution-limits','execution-limits']
    for i,r in read('r07_a_hardware.tsv'):
        s=sources[r['source_id']];k=r['fact_id'];area=areas[int(k[1:])-1]
        u={'H01':'GB；实例数；CC','H02':'CC','H03':'十六进制 ID','H04':'GPU；TB；TB/s','H05':'GPU；TFLOPS','H06':'TFLOPS','H07':'PFLOPS','H08':'PFLOPS','H09':'PFLOPS','H10':'PLFOPS（原误植）；PFLOPS','H11':'PFLOPS；POPS','H12':'TOPS；PFLOPS；TFLOPS','H13':'GB；TB/s；W','H14':'GB；TB；switch 数','H15':'TB；TB/s；kW','H16':'profile 名；资源份额；实例数','H17':'dies；billion transistors；TB/s；SM；GB','H18':'GB/s；TB/s；链／方向','H19':'TB/s；GB/s；双向→对称单向','H20':'RU；Gb/s；TB/s','H21':'端口映射','H22':'bytes；SM；bytes/UUID','H23':'threads/block；blocks/SM；warps/SM；threads/SM；ratio','H24':'32-bit 寄存器；KB；bank 数','H25':'reg32；warp','H26':'regs/thread；threads；regs/block；CTA/SM','H27':'reg32/warp；reg32/CTA'}[k]
        out.append(row(k,gid('r07_a_hardware.tsv',i),s['url']+' '+r['locator'],r['original_label'],s['title']+' '+s['version_and_date'],r['original_label'],r['value_and_conditions'],u,r['evidence_class']+'；'+r['locator'],r['evidence_class'],r['limit'],B+area,rights=s['rights']))
    for i,r in read('r07_a_programming.tsv'):
        p=r['fact_id'];n=int(p[1:]);s=sources[r['source_id']]
        area='toolchain' if n<=6 or n>=22 else ('synchronization' if n in (12,13,14,15) else 'numeric-behavior')
        out.append(row(p,gid('r07_a_programming.tsv',i),s['url']+' '+r['locator'],r['original_target_or_variant'],s['version_and_date'],p,r['versioned_finding'],'版本／格式／合同；数值及单位见原事实',r['original_target_or_variant'],r['evidence_class'],r['boundary'],B+area,'跨引至 R11 编程主行',rights=s['rights']))
    for k,peak,ref in [('FP64 合列',1.2,'H12'),('FP32 CUDA',75,'H06'),('TF32 dense，sparse/2',1100,'H12'),('FP16 / BF16 dense，sparse/2',2250,'H10'),('FP8 / FP6 dense，sparse/2',4500,'H09'),('FP4 dense，单 GPU 印值',14000,'H07')]:
        f=peak/7.7; out.append(row('ROOF-'+str(len([e for e in out if e[0].startswith('ROOF')])+1),ref+' + H13','4169750 Oct25 p.5 单 GPU 各精度与带宽列','HGX B300 单 GPU','同页单卡额定、decimal SI','额定 Roofline 脊点 / '+k,format(f,'.6f'),'FLOP/byte',f'{peak} TFLOPS ÷ 7.7 TB/s；两个发行表值均有舍入','本轮算术推导','以实际 DRAM 字节与同精度 FLOP 计算工作负载 AI；该点不预测实际时钟或 kernel 效率。',B+'roofline',rights=NV))
    pub=defaultdict(list);checked=set()
    for i,r in read(MF):
        if r['field'].startswith('device__attribute_'):pub[r['field']].append((i,r))
    for _,r in read('r08_b_launches.tsv'):
        p=STUDY/r['author_csv'];assert hashlib.sha256(p.read_bytes()).hexdigest()==r['csv_sha256']
        with p.open() as f:
            hdr,unit,values=list(csv.reader(f))[:3]
        for j,k in enumerate(hdr,1):
            if k not in pub:continue
            hits=[z for _,z in pub[k] if z['report']==r['report']]
            assert len(hits)==1 and int(hits[0]['csv_column_1based'])==j and values[j-1]==hits[0]['author_and_import_value'] and unit[j-1]==hits[0]['reported_base_unit']
            checked.add((k,r['report']))
    assert len(checked)==166*34
    public_ids={}
    for i,(key,vals) in enumerate(pub.items(),1):
        z=vals[0][1];assert len({(r['reported_base_unit'],r['author_and_import_value']) for _,r in vals})==1
        k=key.removeprefix('device__attribute_');eid='MOR-'+k;public_ids[k]=eid; masked=k in ('pci_domain_id','pci_device_id','pci_bus_id','device_index','multi_gpu_board_group_id','host_numa_id')
        v=z['author_and_import_value']; meaning_text=meaning(k);ru=z['reported_base_unit'] or 'CSV 单位行为空'+('；'+ref_unit(k) if ref_unit(k) else '')
        if masked:v='只保留字段定位';meaning_text='复查同机设备、路径或 NUMA 归属；当前索引仅对采集机有意义。'
        out.append(row(eid,gid(MF,vals[0][0]),'b6d72b970142 / study-20261021T202311Z/'+z['report']+'；同名作者 CSV row 3 col '+z['csv_column_1based'],'NVIDIA B300 SXM6 AC','Moral，2026-10-21，采集器 2025.4.0.0 / driver 610.43.02',key,v,ru,'34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段','第三方原机采集属性',meaning_text,B+karea(k),'部署定位' if masked else '可写',rights=PUB))
    assert {int(float(pub['device__attribute_gpu_pci_device_id'][0][1]['author_and_import_value'])),int(float(pub['device__attribute_gpu_pci_sub_system_id'][0][1]['author_and_import_value']))}=={0x318210de,0x20e610de}
    out.append(row('PCI-MORAL','MOR-gpu_pci_device_id；MOR-gpu_pci_ext_device_id；MOR-gpu_pci_sub_system_id；H03','34 个报告同场，Linux 580.95.05 Appendix A 同产品行','NVIDIA B300 SXM6 AC','Moral 148 SM；报告内原设备名、PCI ID 与厂商列表匹配','PCI 产品三元组','3182 / 10DE / 20E6','hex；Device / Subsystem Vendor / Subsystem Device','ext_device_id 12674=0x3182；830607582=0x318210de；551948510=0x20e610de。按高低 16 位复算。','跨源标识匹配','可将 Moral 这批 148 SM 实例挂到准确驱动产品行；L20D 的 PCI 标识在原授权环境单独核。',B+'identity',rights=PUB+' '+NV))
    env=json.loads((STUDY/'gemm-profile-hot/metadata.json').read_text())
    for path in ['cuda_toolkit','cutlass_commit','python','packages/torch','packages/nvidia-cutlass-dsl','packages/cuda-python','packages/cuda-bindings','packages/nvidia-cublas','nsight_compute','gpu/driver_version','gpu/power_limit','gpu/clocks_max_sm','gpu/clocks_max_memory','gpu/ecc_mode_current','gpu/vbios_version']:
        x=env
        for s in path.split('/'):x=x[s]
        out.append(row('ENV-MOR-'+path.replace('/','-'),'r07_b_source_rows.tsv:10–12；r08_b_launches.tsv:26','study-20261021T202311Z/gemm-profile-hot/metadata.json#/'+path,'NVIDIA B300 SXM6 AC','Moral BF16 CuTe DSL 热缓存采集；源 5f6902c536a2，发布 b6d72b970142',path,x,'W' if path.endswith('power_limit') else 'MHz' if 'clocks_max' in path else '原字段字符串','2026-10-21；capture metadata','作者运行元数据','编译器、库、采集器与设备驱动各自定位；NCU session CUDA Version 原记 13.3。',B+'toolchain',rights=PUB))
    bf=['mean_power_w','mean_sm_clock_mhz','mean_temperature_c','mean_sustained_tflops','minimum_gpu_duty_fraction']
    for filename in ['umma_power','umma_device_scaling']:
        p=STUDY/'analysis'/(filename+'.csv')
        for i,r in enumerate(csv.DictReader(p.open()),2):
            for k in bf if filename=='umma_power' else ['active_sms','cluster_count','mean_tflops','mean_tflops_per_sm','mean_effective_sm_clock_mhz','smi_mean_sm_clock_mhz','mean_temperature_c']:
                unit='W' if k=='mean_power_w' else '°C' if k=='mean_temperature_c' else 'MHz' if 'mhz' in k else 'TFLOP/s/SM' if k.endswith('_per_sm') else 'TFLOP/s' if 'tflops' in k else 'fraction' if 'fraction' in k else 'count'
                sc=r['method']+'；'+r.get('scale','全卡 sustained')+'；'+('预热 10000 ms，采样 30000 ms，三 campaign，power limit 1100 W。' if filename=='umma_power' else '3 campaign；isolated 与 device_scale 具体 active_sms='+r['active_sms']+'、work_units='+r['work_units']+'、cluster_count='+r['cluster_count'])
                out.append(row(f'MOR-{filename}-{i}-{k}','r08_b_study_rows.tsv.gz（按 member/源行定位）',f'study-20261021T202311Z/analysis/{filename}.csv:{i}#{k}','NVIDIA B300 SXM6 AC','作者 BF16 UMMA 负载',k,r[k],unit,sc,'原测后作者汇总','结合负载大小与时间窗解释全卡降频、吞吐及功率；不能用功耗窗口替代 CUDA-event 采样。',B+('power-thermal' if filename=='umma_power' else 'tensor-core'),rights=PUB))
    for i,r in read('r08_b_napkin_runs.tsv'):
        for k,u in [('sm','SM'),('visible_bytes','B'),('driver','driver'),('cuda','version'),('host_pcie_gen_max','PCIe generation')]:
            if not r[k]:continue
            eid=f'NAP-{i}-{k}';out.append(row(eid,gid('r08_b_napkin_runs.tsv',i),f"f2b4f8fbb8ac:{r['source']}#{r['json_base'] or '/'} ({k})",r['name'],'gpu004 具名部署',k,r[k],u,r['captured_at']+'；driver '+r['driver']+'；CUDA '+r['cuda'],'作者原机快照','复测按时间各留出处；内嵌 GEMM 自报的驱动/采集时间独立。',B+('interconnect' if k.startswith('host') else 'memory' if k=='visible_bytes' else 'instance-query'), '可写' if i==2 else '重复部署字段',f'NAP-2-{k}' if i!=2 else '', 'gpu004 napkin MIT；自述作者数据及定位'))
    # The five device.json files are byte-identical; verify that the earlier independent receipt lists one blob.
    cc=[r for _,r in read('r09_a_capture_sources.tsv') if r['path_at_CycleScope_revision'].endswith('device.json')]
    assert len(cc)==5 and len({r['git_blob'] for r in cc})==1
    p=C/'h3/CycleScope-project/CycleScope'/CY/cc[0]['path_at_CycleScope_revision'];data=json.loads(p.read_text());assert hashlib.sha256(p.read_bytes()).hexdigest()==cc[0]['sha256']
    for k,v in data.items():
        out.append(row('CYCLE-'+k,'r09_a_capture.tsv:2–6；r09_a_capture_sources.tsv',CY+':'+cc[0]['path_at_CycleScope_revision']+'#/'+k,data['name'],'五个作者示例携带同 blob；独立机器数未披露',k,v,ref_unit(k) or ('源字段字符串' if isinstance(v,str) else '原键计数'),'两版本字段 driver_version/cuda_version 均为 13.2，不能解读为 Linux 驱动分支。','随 trace 发布的设备属性','按设备记录解读 launch 资源；这五份共用同一组值。',B+('memory' if k=='total_mem_bytes' else 'on-chip-memory' if k=='l2_cache_bytes' else 'instance-query'),rights='CycleScope MIT，第三方 notices 随版；作者事实自述'))
    for i,r in read('r08_b_flash_fields.tsv'):
        if r['family'] not in ('devices','device identity','api_instances','carveout'):continue
        ptr=r['pointer'];k=ptr.split('/')[-1]
        val=r['value'];unit='byte（字段口径）' if k in ('shared_mem_config_bytes','shared_per_sm','reserve_per_cta','dynamic_smem','static_smem') else 'reg32/thread' if k=='registers' else 'regs/SM' if k=='registers_per_sm' else '原键计数或标签'
        out.append(row(f'FLASH-{i}',gid('r08_b_flash_fields.tsv',i),'ea8683469a7a:'+r['source']+'#'+ptr,r['device'],r['family'],k,val,unit,'kernel 配置见同一 api_instances index；0 为 rows_kernel、1 为 ref::rows_kernel。','作者汇报 API/设备信息' if r['family']!='carveout' else '作者从报告汇总；6 原件缺','occupancy API 返回可容纳 CTA 数；实际激活、持续吞吐与报告级采样另外判断。',B+'execution-limits',rights='FlashKDA MIT；作者 JSON 自述，NCU 六份未见'))
    import io
    from decimal import Decimal
    casefile='kernel_wiki/aka-cuda-operators-20261030/operators/gemm/dense/mxfp4_gemm/performance/ncu/0.csv'
    case=list(csv.reader(io.StringIO(blob(D.parent.parent,PRIVATE,casefile))))
    comparisons={}
    for n,published in (('gpu_pci_device_id',0x318210de),('gpu_pci_ext_device_id',0x3182),('gpu_pci_sub_system_id',0x20e610de)):
        ci=case[3].index('device__attribute_'+n)
        held={Decimal(rr[ci].replace(',','')) for rr in case[5:10]}
        assert len(held)==1 and next(iter(held))>0
        comparisons[n]=next(iter(held))==published
    assert list(comparisons.values())==[False,True,False]
    out.append(row('PCI-CASE','r03_a_case0_device_fields.tsv；H03；PCI-MORAL',PRIVATE+':'+casefile+':4,5,6–10','NVIDIA L20D','限 case 0 原授权环境；逐 capture 比较','三个 PCI 字段与 H03 的一致性','ext_device_id 相符；packed device_id 与 sub_system_id 均不相符','仅核对状态','五个 capture 三列各自非空且同值。私有原字段、数字、设备标识留原处。','既有报告的非识别性字段比较','可区分原报告标签和 H03 的具体子系统。确认实际 OEM SKU 仍需该部署的板卡与驱动枚举依据。',B+'identity','仅授权受众核对状态',rights='原报告只保留定位和核对状态，数值及设备标识不出原件'))
    envfile=casefile.rsplit('/',1)[0]+'/result.json'
    caseenv=json.loads(blob(D.parent.parent,PRIVATE,envfile))['environment']
    for k,expected in [('name','NVIDIA L20D'),('build_target','10.3a'),('driver','580.105.08'),('torch','2.9.0+cu130'),('torch_cuda','13.0'),('nvcc','V13.1.115'),('ncu','2025.4.1.0')]:
        assert expected in str(caseenv[k])
        out.append(row('ENV-CASE-'+k,'r02_b.md:16；r08_b_case_scope.tsv:2',PRIVATE+':'+envfile+'#/environment/'+k,'NVIDIA L20D','内部 case 0；R2 已获准记录的环境与版本',k,expected,'标签／版本','环境版本、编译目标和报告 CC 各自读取。CuTe DSL 版本未列，该实现是 CUDA。','用户既有运行元数据','作为当前历史 case 的可比配置；不能把这套 nvcc、CUDA runtime 或驱动移给公开研究机。',B+'toolchain','既有授权受众',rights='R2 已获准登记这些版本；原 JSON、UUID、输入和日志不复制'))
    dump('b300',HEAD,out)
    private=[]
    for i,r in read('r03_a_case0_device_fields.tsv'):
        k=r['key'].removeprefix('device__attribute_')
        private.append(row('CASE-'+k,gid('r03_a_case0_device_fields.tsv',i),PRIVATE+':mxfp4_gemm/performance/ncu/0.csv:4,5,6–10 col '+r['column'],'NVIDIA L20D','case 0；CC 10.3；build_target 10.3a；5/5 一致',r['key'],'授权位置读值',r['unit'],'同一候选、时间窗和 launch，不公开原 shape、设备标识或属性值','用户既有运行','原机核对 '+k+'。另一台 Moral 报告同名字段见 '+public_ids[k]+'，只作字段示范。',B+karea(k),'原值仅定位',rights=r['disposition']))
    dump('private_attributes',HEAD,private)
    p=D/'../wiki_migration_20261203/execution/design-wiki/archive/gpu_wiki-a586afd0.tar.gz';member='gpu_wiki/hardware/B300_hardware_datasheet.md'
    with tarfile.open(p) as t:data=t.extractfile(member).read()
    assert hashlib.sha256(data).hexdigest()=='cd001b4e372b838011d28f73cfbafffb752cbd00992bd6a9608e7b1ef74de01c'
    archived=[];ls=data.decode().splitlines()
    for i,r in read('r03_a_design_archive_cells.tsv'):
        l=int(r['line']);col=r['column'];s=r['section'];se=next((a for j,a in enumerate(['identity','execution-limits','compute','memory','on-chip-memory','roofline','interconnect','power-thermal','eight-gpu'],1) if s.startswith(str(j)+'.')),'identity')
        txt=ls[l-1];k=txt.strip().strip('|').split('|')[0].strip().replace('**','') if col.isdigit() else '原文说明／测法／脚注';h=r['original_header']
        kind='用户原稿；原字段描述、来源和方法在所指条目'
        if 59<=l<=97:kind='用户原稿；按列区分自测、所称官方比较值与作者换算'
        if 159<=l<=170:kind='用户原稿自测；单 warp 全依赖随机指针链，工作集、cycles 与换算时钟各查原列'
        if 174<=l<=185 or l>=241:kind='用户原稿推导；峰值／带宽或八卡外推'
        if 222<=l<=237:kind='用户原稿；卡功率限值和负载传感器窗口分列'
        archived.append(row('LAY-'+str(i-1),gid('r03_a_design_archive_cells.tsv',i),member+f':{l} col {col}', 'NVIDIA B300（Blackwell Ultra）','SXM，HGX 主档；旧稿不含 L20D',k,h or '回授权原件',h or '见原段',s,kind,'原件回读；正式页改用已核的厂商、公开原机或获准 ATH 证据。',B+se,'内部版式／测法定位',rights='用户指定内部对照；表格、实测原值、图和全文无另行分发授权'))
    dump('archive',HEAD,archived)
if __name__=='__main__':main()
