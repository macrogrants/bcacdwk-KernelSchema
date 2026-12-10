"""Route a concrete decision by its original consumer, not the bulk import page."""
import re
def route(r,z,old):
    from r17_b_compact import source_file
    p=r.page;file=source_file(r).lower();topic=z[1]
    context=(file+' '+(r.bold or '')+' '+z[2]).lower()
    def cuda(name):return 'programming/cuda-cpp/'+name+'.md'
    def dsl(name):return 'programming/cute-dsl/'+name+'.md'
    def cute(name):return 'programming/cute-cpp/'+name+'.md'
    if p.endswith('/stream-event-and-validation.md') and r.family in {'py-guard','binding','test-axis','helper','scoped-python','r11-native','native-operand','scoped-source','macro-source'}:
        if re.search(r'event|synchroniz|nvtx|replay|capture|graph|stream|cuda.?error',context):return old
        if re.search(r'nccl|nixl|rdma|transport|tuner|plugin\.cc|socket|topo',context):return cuda('communication-requests-and-window-lifetimes')
        if re.search(r'kv|paged|causal|mask_mod|score_mod|sparse.*attention|varlen',context):return cuda('attention-cache-contracts')
        if re.search(r'moe|expert|router',context):return cuda('moe-routing-and-combine')
        if re.search(r'gemm|quantiz|blockscale|grouped',context):return cuda('grouped-and-quantized-gemm')
        if re.search(r'gdn|recurrent|state.*update|kda',context):return cuda('recurrent-state-contracts')
        if r.family=='py-guard':return dsl('python-dispatch-and-rejection-conditions') if 'flashinfer' not in r.raw.lower() else cuda('flashinfer-input-errors')
        if file.startswith(('test','bench')) or 'fixture' in context or r.family=='test-axis':return dsl('python-fixture-and-oracle-conditions')
        if r.family in {'binding','scoped-python'}:return dsl('python-input-and-layout-conditions')
        if r.family=='r11-native' and re.search(r'assert|allclose|isclose|equal|tol\b',z[3],re.I):return cuda('return-values-and-oracles')
    if p.endswith('/operator-entry-points.md') and r.family=='binding':
        if re.search(r'moe|grouped|expert',context):return cuda('moe-routing-and-combine') if 'moe' in context or 'expert' in context else cuda('grouped-and-quantized-gemm')
        if re.search(r'mla|kv|mask|score_mod|paged|varlen|cache',context):return cuda('attention-cache-contracts')
        if re.search(r'(gdn|kda|gated_delta|state_update|ssu)',context):return cuda('recurrent-state-contracts')
        if re.search(r'sm100|blackwell',context) and re.search(r'flash|fmha|attention',context):return cute('blackwell-fmha-paths') if '::' in z[3] else dsl('python-input-and-layout-conditions')
        if re.search(r'schedul|tile|layout|warp|pipeline',context):return dsl('layout-and-pipelines')
        if file.startswith(('test','bench')):return dsl('python-fixture-and-oracle-conditions')
    if p=='programming/cute-cpp/layout-and-pipelines.md' and r.family in {'client-native-call','r11-native','template-choice','native-operand','macro-source'}:
        op=(z[2]+' '+z[3]).lower()
        if re.search(r'warpgroup|tma_store|arrive|mbarrier|producer_acquire|consumer_release|wait_group',op):return cute('async-ownership-and-waits')
        if re.search(r'local_tile|partition|make_tiled_copy|tma_partition|tile_to_shape|retile|copy_atom',op):return cute('tile-and-copy-recipes')
        if re.search(r'view|make_layout|composition|coalesce|raked_product',op):return cute('view-construction-and-shape-tests')
    return old
def discard(r,z):
    from r17_b_compact import source_file
    if not z or z[0]!='row':return z
    file=source_file(r);raw=' '.join(r.cs[:-1])
    if re.search(r'^(?:test_(?:logging|logger|log_level|print)|setup|conf|conftest|_version|build_wheel|versioneer)\.py$',file):
        if not re.search(r'(?:torch\.(?:cuda|b?float|int\d)|__CUDA_ARCH__|nvcc|cuda.toolkit|cuda.device|NCCL|CUDART|CUpti|NVTX|NSIGHT|NCU|gpu.rank|sm[_ ]?\d+|(?:dtype|head_dim|tile_size|cluster_shape|launch.global)|\bTFLOPS\b|\bDRAM\b)',raw,re.I):
            return ('source','宿主 logger/打包/测试配置只检查消息、路径或 Python 环境；原受测对象没有 GPU 数值、启动、资源或采集行为')
    return z
