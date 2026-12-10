from r16_a2_core import *
def run():
    ev=defaultdict(list);origins=[]
    for r in rows('r16_scope_max2_fact_evidence.tsv'):
        lo,hi=int(r['start']),int(r['end']);rep=r['parent'];c=r['commit'];p=r['path'];bl,ls=original(rep,c,p)
        assert r['blob']==bl and digest('\n'.join(ls[lo-1:hi]))==r['span_sha256']
        u=ref(rep,c,p,lo,hi);title=Path(p).name+' L'+str(lo)+'–'+str(hi)
        ev[r['fact']].append('['+title+']('+u+')')
        origins.append((r['fact'],rep,c,p,bl,lo,hi,r['span_sha256'],u))
    for r in rows('r16_scope_max2_vendor_origins.tsv'):
        ev[r['fact']].append('['+r['document']+' 2025.4]('+r['vendor_link']+')')
    actual=[]
    for r in rows('r16_scope_max2_fact_candidates.tsv'):
        k=r['fact']
        if k=='C-conv-roles':actual.append((k,r['existing_page']+'#r16-conv-shape','B 主写，nvcc 13.1.115 三种方向的宿主执行见 r16_scope_max2_conv.tsv'));continue
        if k in ('H-identity','H-ROC-eligibility'):
            # Root navigation is not a place for third-party qualification notes.
            # The former belongs to a product identity; the latter to a real method with its own scope.
            page=('hardware/nvidia/B200_hardware_datasheet.md' if k=='H-identity' else 'profile/nsight-compute/nvidia-sm90/2025.1.1.0/h100-pcie-throughput.md')
        else:page=r['existing_page']
        if k in ('H-identity','H-ROC-eligibility'):
            withdraw_own_section(page,'source-'+tag(k));actual.append((k,'',ROLE if k=='H-identity' else OUT));continue
        body=r['candidate_reader_text'].replace('；正式页两个已有原注可以接到这组临界输入','').replace('；正式页已有状态交接，补这里的原作者试验身份与版本','').replace('正式页已有状态交接，补这里的原作者试验身份与版本。','').replace('20 个实际 PromQL 单独留账；','').replace('另见 C-sector','见同页的按 lane 计数或向量拷贝页').replace('R13 全物理区间','旧索引').replace('原文描述 .att','AMD 源文描述 .att')
        body += {
         'C-sector':' 对照 idx=blockIdx.x×blockDim.x+threadIdx.x 时，blockDim.x=256 下三个块都只覆盖四个连续 sector。',
         'Q-CE-dispatch':' 编译签名还接 x、target、target_logit、loss、lse、dx、weight 视图，第八个 Int32(0) 是 ignore_index 的编译占位。假 stream 使用 TVM FFI 环境流并传 --enable-tvm-ffi；实际 ignore_index 来自调用。',
         'P-communicator':' 旧例两条命令分别用 mpirun -np 4 和 torchrun --nproc_per_node=2；后者带 -k regex:nccl.*，-f 会覆盖同名输出。正例应给各 rank 选唯一输出。',
         'H-B200-clock':' 对 2048³、4096³，旧表的 TCA 分别 50.0%、74.25%，功率分别 964、984 W。TCA 与按实际时钟换算的 MFU 相减分别约 2.74、1.77 个百分点。',
         'H-Orin-e2e':' 同一 VQA 提示的两栏标准差为 109、25 ms。由表列 tok/s 算约 +36.5%，这个比例与以慢基线为分母的时延下降约 26.74% 分开。',
         'H-Orin-time':' 29.7/97.2≈30.56%；该页还将 64 步间隙与 1,643 ms 的另一 GEMM 合计比较。',
         'Q-softmax-merge':' 源码用两项 Float32 拼成一个 Int64 写入 reduction buffer，跨 warp/cluster 在同步后读取。'}.get(k,'')
        if k=='Q-softmax-schedule':body+=' 宿主复现替换架构枚举后只调用相应选择函数，未启动设备 kernel。'
        if k=='P-inspector':
            # Same published immutable JSON. Include a concrete denominator so panel 244 can be checked without an internal table.
            body+=' 两个 panel 都按 cluster 与 slurm_job_id 过滤。'
        if k=='Q-CE-mean':body+=' 宿主利用 PyTorch reference 代入设备叶的逐行损失，执行真实 wrapper 的末段；未执行 GPU 叶。 [前反向分派](layout-and-pipelines.md#source-q-ce-dispatch)'
        if k=='H-merged-fence-measure':body+=' [按 lane 与 block 重新算地址](vector-copy-tail.md#source-c-sector)'
        if k=='P-sectors':body+=' [按 lane 计 sector](../../../../programming/cuda-cpp/vector-copy-tail.md#source-c-sector)'
        if k=='P-axes':
            body+=' 公开包 gemm-profile-hot/06 非方阵报告 SHA-256 为 c2b25bdad678e671c1efc2c0a2a47d2f285dba1aa336f76c9a54699632bc37d6，Range 0/action 0 的 dram__bytes_read.sum=1,077,597,184 byte。读取端为 2025.4.1.0，生产端为 2025.4.0.0。'
        links=list(dict.fromkeys(ev[k]));assert links,k
        route=wiki_section(page,'source-'+tag(k),r['question'],body+'\n\n'+' · '.join(links))
        actual.append((k,route,r['decision']))
    save('r16_a2_scope_facts.tsv','fact primary disposition',actual)
    save('r16_a2_scope_evidence.tsv','fact repo commit path blob start end source_sha256 url',origins)
    fields={(r['history_id'],r['original_field']):r for r in rows('r16_b_payload_dispositions.tsv.gz') if r['status']==UNK}
    checked=[]
    for r in rows('r16_scope_max2_fields.tsv'):
        key=(r['history_id'],r['field']);z=fields.pop(key);assert z['field_sha256']==r['field_sha256'] and z['record_blob']==r['record_blob']
        checked.append((*key,z['field_sha256'],r['record_blob'],ROLE,r['origin'],r['original_r13_ids'],r['replay'],r['parts']))
    assert not fields and len(checked)==364
    save('r16_a2_field_dispositions.tsv','history_id field field_sha256 record_blob status original_markdown source_intervals reason parts',checked)
if __name__=='__main__':run()
