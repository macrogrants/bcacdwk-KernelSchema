"""Editorial rules for the verified baseline. Physical ranges never enter published prose."""
import re
from bisect import bisect_right
from pathlib import PurePosixPath
from urllib.parse import unquote

PREFIX = "microbench/nvidia/B300/"
ANCHOR = re.compile(r'<a\s+id="([^"]+)"\s*>\s*</a>')
H = re.compile(r"^(#{1,4}) (.+)")
OPAQUE = re.compile(r"(?:^|-)[a-f0-9]{8,}$")
SPECIAL_DEFAULT = {
    "instance-memory-and-links": 20018, "memory-parameters": 20019,
    "scheduling-parameters": 20015,
}
# Line | article | stable semantic section, starts inclusive (1 based).
RANGES = {
    'instructions': """
1 20050 dependency-and-issue
20 20007 fma-rn-f32
21 20013 ex2-approx-f32
22 20012 rcp-approx-f32
23 20009 fma-rn-bf16x2
24 20031 mma-sync-latency
25 20003 mma-issue
26 20035 fence-sc-cta
27 20050 dependency-and-issue
32 20007 ffma
46 20009 hfma2
60 20003 mma-issue
79 20003 cta-group-and-clock
121 20008 dfma-launch-gate
138 20050 dependency-and-issue
232 20008 dfma-launch-gate
248 20013 ex2-approx-f32
258 20035 fence-sc-cta
268 20009 fma-rn-bf16x2
274 20007 fma-rn-f32
287 20050 dependency-and-issue
307 20003 mma-issue
328 20031 mma-sync-latency
361 20042 instance-query
382 20012 rcp-approx-f32
394 20101 model-guards
406 20050 dependency-and-issue
414 20103 field-status
422 20051 axis-and-unit
426 20050 dependency-and-issue
430 20055 limits
434 20050 independent-controls
461 20007 ffma
473 20009 hfma2
499 20053 unknown-coverage
""",
    'memory': """
1 20002 pointer-chase
32 20004 ldgsts-tma
81 20005 p2p
98 20023 local-and-remote
104 20021 issue-and-completion
112 20023 multicast
116 20050 dependent-and-bulk-windows
201 20042 instance-query
219 20020 atomic-return
250 20050 independent-controls
274 20004 ldgsts-tma
290 20023 local-and-remote
306 20050 dependent-and-bulk-windows
359 20023 multicast
383 20005 p2p
407 20002 pointer-chase
432 20019 shared-vector
463 20021 issue-and-completion
491 20006 load-wait
""",
    'warp-collectives': """
1 20001 credux-max-f32
18 20001 dependency-variants
34 20016 last-wave
52 20001 dependency-variants
64 20001 ptx-probe
121 20001 credux-max-f32
158 20016 last-wave
173 20001 match-and-vote
188 20001 reduction-variants
204 20001 shuffle
210 20034 participants
224 20001 mixed-reduction
""",
    'device-query': """
1 20042 instance-query
7 20042 texture-and-surface
63 20043 execution-limits
67 20042 sm-and-gpc
71 20043 execution-limits
75 20042 sm-and-gpc
81 20043 execution-limits
546 20042 identity
637 20042 gpc-and-cluster
650 20042 instance-query
749 20042 mig
765 20043 occupancy
823 20043 registers
837 20043 shared-memory
868 20028 columns
893 20043 resident-warps
904 20030 participants-and-visibility
945 20044 target-support
""",
    'clock-and-scaling': """
1 20045 sampled-clock
85 20045 active-sm-scaling
148 20045 machine-interference
236 20045 steady-state-and-power
""",
    'instance-memory-and-links': """
1 20024 endpoint-startup
17 20018 hbm-controllers
32 20018 hbm-controllers
45 20018 l2-capacity
56 20018 l2-partitions
72 20018 persistence-window
82 20040 translation
107 20005 p2p
130 20005 on-chip-links
140 20005 p2p
237 20018 hbm-and-l2-bandwidth
365 20019 on-chip-service
""",
    'tensor-and-sm-models': """
1 20049 architecture-and-limits
39 20049 execution-precision
82 20049 software-peak-assumptions
131 20049 cta-group-topology
323 20041 precision-and-packed-input
427 20046 ridge-point
456 20049 tensor-peak
""",
    'derived-quantities': """
1 20046 layer-bandwidth
19 20046 ridge-point
31 20046 derived-quantities
37 20043 occupancy
44 20049 ss-ts-peak
62 20046 stage-count
""",
    'source-conditions': """
1 20006 load-wait
27 20050 dependency-and-issue
57 20028 allocation
63 20028 release
69 20006 load-issue
76 20006 store-issue
82 20021 issue-and-completion
106 20004 ldgsts-tma
117 20003 mma-issue
124 20005 p2p
151 20002 pointer-chase
161 20050 dependency-and-issue
""",
    'probe-methods-instructions': """
1 20050 invalid-measurements
31 20013 activation-controls
42 20014 conversion-controls
54 20011 bit-rearrangement
67 20035 scope-and-order
78 20041 operand-layout
87 20002 pointer-chase
107 20036 participants-and-bytes
117 20031 matrix-fragments
129 20009 packed-half-controls
139 20037 cancellation
149 20037 register-reallocation
160 20033 special-registers
170 20028 allocation
181 20030 commit
192 20028 release
203 20030 fence
213 20003 mma-issue
230 20028 relinquish
241 20030 wait
251 20053 unknown-coverage
281 20042 instance-query
290 20050 dependency-and-issue
291 20003 mma-issue
292 20004 ldgsts-tma
293 20036 participants-and-bytes
296 20041 operand-layout
""",
    'probe-methods-memory': """
1 20020 atomic-return
23 20018 persistence-window
35 20021 issue-and-completion
46 20032 copy-pipeline
57 20029 copy
68 20006 load-wait
79 20029 shift
89 20006 store-issue
100 20022 gather-scatter
112 20017 alignment
125 20018 cache-and-memory-conditions
215 20042 device-observations
289 20049 architecture-and-limits
295 20018 cache-and-memory-conditions
""",
    'probe-methods-warp-collectives': """
1 20023 local-and-remote
18 20001 election
28 20034 participants
40 20001 credux-max-f32
51 20034 participants
""",
    'arithmetic-parameters': """
1 20007 fp32-rates
13 20017 layout-sweep
19 20015 predication-and-divergence
30 20050 rate-denominators
37 20015 collector-working-set
43 20014 conversion-controls
75 20007 fp32-rates
98 20008 fp64-rates
112 20003 handshake
122 20010 integer-throughput
148 20003 issuer-polling
154 20050 rate-denominators
174 20017 load-rates
185 20003 accumulation
191 20003 operand-supply
197 20009 packed-half-controls
222 20050 rate-denominators
268 20013 special-function-rates
297 20049 architecture-and-limits
336 20028 columns
345 20049 software-peak-assumptions
369 20018 cache-and-memory-conditions
381 20042 device-observations
407 20051 axis-and-unit
""",
    'memory-parameters': """
1 20019 service-and-layout
19 20006 load-wait
37 20018 cache-and-memory-conditions
43 20006 store-issue
52 20019 service-and-layout
78 20006 load-wait
""",
    'scheduling-parameters': """
1 20031 mma-sync-issue
13 20015 scheduler-sharing
19 20034 participants
28 20035 scope-and-order
40 20031 mma-sync-issue
46 20015 scheduler-sharing
58 20034 participants
""",
    'gpu004-measurements': """
1 20047 event-and-wall-clock
54 20048 gemm-dispersion
73 20048 matched-shapes
""",
}

OTHER_RANGES = {
  "hardware/nvidia/B200_hardware_datasheet.md": """
477 10002 identity
483 10002 clock-and-peak
489 21002 cache-latency
495 21007 hadamard-ceiling
501 21006 flashmla
507 21006 clock-corrected-mfu
515 21006 matrix-work
531 21006 nvml-and-kernel-clock
550 21006 padding
563 21006 instruction-counts
597 21006 residency
631 21006 inferred-clock
646 21007 cross-generation-ports
654 21006 matched-shapes
682 21007 two-cta-shared
690 21007 registers-and-stages
698 10002 system-and-board
706 21007 tile-and-synchronization
714 10002 fp4-payload
722 21007 mbarrier-completion
730 21007 memory-traffic
738 21007 tensor-memory-columns
746 21007 tensor-map
754 21007 assembly-targets
762 21007 whole-kernel-denominator
770 21007 launch-configuration
778 21007 clc-tail
786 21007 historical-comparisons
""",
  "hardware/amd/MI300X_hardware_datasheet.md": """
389 21501 att-hit-stall
395 21502 ck-asm-layout
401 21502 fp8-fragment
407 21502 ck-traversal
413 21501 profiler-buffer
419 21501 tool-versions
427 21502 tile-roofline
435 21502 cu-utilization
459 21501 static-export
467 21502 tile-roofline
475 21501 dispatch-selection
503 21501 att-and-pmc
511 21501 trace-identity
519 10018 roofline
""",
  "hardware/amd/MI308X_hardware_datasheet.md": """
246 21503 gemm-throughput
252 21503 attention-load-dependencies
260 21503 gdn-dispatch
268 21503 lds-instruction-ratio
276 21503 moe-debug-copy
284 21503 profiler-library-versions
292 21503 attention-outputs
300 21503 dispatch-selection
308 21503 roofline-and-utilization
316 21503 instruction-trace
324 21503 validation
332 21503 cu-utilization
340 21503 timing-scope
348 21503 att-and-p50
356 10019 roofline
364 10019 comparative-precision
372 21503 historical-comparisons
""",
  "hardware/amd/MI355X_hardware_datasheet.md": """
279 21504 lds-xor
285 21504 gqa-dispatch
293 21504 dispatch-selection
301 21504 roofline
309 21504 instruction-trace
317 21504 validation
325 10020 compiler-target
333 21504 historical-comparisons
""",
  "hardware/nvidia/RTX-5090_hardware_datasheet.md": """
68 21404 hadamard-ceiling
74 21404 reduction-width
80 21404 shared-ceiling
""",
  "hardware/nvidia/L20_hardware_datasheet.md": """
19 21302 hgemm-shapes
25 21302 shared-bank-mapping
""",
  "hardware/nvidia/RTX-4090_hardware_datasheet.md": "17 21402 hgemm-shapes",
  "microbench/nvidia/H100/memory.md": """
1 21103 block-store
37 21103 clone
52 21101 address-sectors
107 21101 shared-vector
118 21103 logical-and-dram-bytes
126 21102 reduction-hierarchy
132 21101 sector-geometry
138 21101 shared-bank-padding
144 21103 byte-denominator
150 21102 hadamard
166 21101 half-line-regions
172 21103 register-pressure
176 21103 address-spaces
182 21103 spills
188 21103 shared-staging
194 21103 local-and-constant
200 21103 host-transfer
206 21101 bank-geometry
""",
  "microbench/nvidia/B200/flashinfer-operator-windows.md": """
1 21003 fp8-gemm
37 21003 moe
78 21004 normalization
114 21004 fp4-normalization
148 21004 quantization
185 21005 sampling
317 21004 rope-and-kv
""",
}
TABLE_RANGE = {}
for k, block in {**RANGES, **OTHER_RANGES}.items():
    fields = [line.split() for line in block.splitlines() if line.strip()]
    table = [(int(a), int(b), c) for a, b, c in fields]
    assert table == sorted(table) and len({r[0] for r in table}) == len(table), k
    TABLE_RANGE[k] = table

ROOT_SECTIONS = {'by-card', 'by-instruction', 'by-problem', 'by-tool'}
HUB = {'instructions','memory','warp-collectives'}
# Discard only access/process coordinates whose technical information is delivered elsewhere or empty.
REMOVALS = {
    ("hardware/nvidia/B300_hardware_datasheet.md", "ath-lookup"): "private_lookup：旧节说明授权取键；实际规格和测量分别收进同卡实体。",
    (PREFIX+"warp-collectives.md", "lookup"): "private_lookup：授权取键清单；归约原值、分母和独立对照在正文有落点。",
    (PREFIX+"instructions.md", "reading-ath-uid"): "private_lookup：原服务的 UID 查询规则；覆盖与未识别分母改记覆盖说明。",
}


def valid_slug(s):
    return bool(re.fullmatch(r'[a-z0-9][a-z0-9-]*', s)) and not OPAQUE.search(s)


def plain_heading(line):
    return re.sub(r"\s*·\s*\[.*", "", line.partition(" ")[2]).strip()


def section_slug(lines, n):
    """Use the preceding real heading anchor, avoiding opaque row IDs and external provenance."""
    for k in range(n-1, max(-1,n-6), -1):
        stripped = lines[k].strip()
        if not stripped:
            continue
        if ANCHOR.fullmatch(stripped):
            anchor = ANCHOR.search(stripped)[1]
            if valid_slug(anchor) and not re.match("(?:reading-|result-|historic-limits-|ath-|lookup)",anchor):
                return anchor.removeprefix("details-")
            continue
        if stripped.startswith("[") and "](#details-" in stripped:
            continue
        break
    return ""


def headings(lines):
    current = ""
    current_slug = ""
    sections = []
    for n, line in enumerate(lines):
        if H.match(line) and not line.startswith("# "):
            current, current_slug = plain_heading(line), section_slug(lines,n)
        elif ANCHOR.fullmatch(line.strip()):
            anchor = ANCHOR.search(line)[1]
            if valid_slug(anchor) and not anchor.startswith(("reading-", "result-", "historic-limits-", "ath-")):
                current_slug = anchor.removeprefix("details-")
        sections.append((current, current_slug))
    for n, line in enumerate(lines):
        if ANCHOR.fullmatch(line.strip()):
            for j in range(n+1,min(n+7,len(lines))):
                if H.match(lines[j]):
                    sections[n] = sections[j]
                    break
                if lines[j].strip() and not lines[j].startswith(("[查看此题", "<a id=")):
                    break
    return sections


def param_section(stem, heading):
    if stem.startswith("model-tensor-"):
        return re.sub(r'^model-tensor-(pipe|completion)-', '', stem)
    if stem.startswith("probe-compute-units-ext-"):
        return stem.removeprefix("probe-compute-units-ext-").replace("uniform-xor-add-xor-add-on-warp-uniform-values","uniform-xor-add")
    if stem.startswith("opcode-"):
        family = stem.removeprefix("opcode-")
        if not heading:
            return family
        protocols = [("近邻证据","independent-controls"),("另一个原行","other-windows"),("可汇编","assembly-targets"),
                     ("实际生成","machine-code"),("会被拒绝","invalid-inputs"),("等待多久","dependency-latency"),
                     ("发射率","issue-rate"),("参与者","operands-and-participants"),("测到了什么","variants")]
        return family+"-"+next((v for s,v in protocols if s in heading),"method")
    if stem.startswith("probe-"):
        return stem.removeprefix("probe-")+"-"+("missing-fields" if "缺测" in heading else "conditions")
    if stem.startswith("parameters-"):
        return stem.removeprefix("parameters-")+"-"+("sweep" if "下标" in heading else "rates")
    if " · " in heading and "模型参数" in heading:
        return heading.split(" · ")[1].replace(".","-").replace("_","-").lower()
    if stem.startswith("model-sources-"):
        return "field-status"
    if stem == "copy-campaigns": return "paired-variation" if "离散" in heading else "ldgsts-tma"
    if stem == "umma-campaigns":
        return "independent-variation" if "离散" in heading else ("fitted-throughput" if "拟合" in heading else "group-shape-and-burst")
    return {"model-instruction-service":"service-result-completion", "model-instruction-warp-queue":"queue-guards",
            "method-fp4-operand-layout":"operand-layout","calibrated-sweep-points":"axis-and-unit",
            "peer-bandwidth":"p2p", "cycle-wave":"issue-and-result","cycle-cyclescope":"calibration-windows",
            "cycle-ublkcp":"service-and-completion","flashkda-phase-budget":"whole-kernel" if "整核" in heading else "row-phases",
            "reported-observations":"workload-observations"}.get(stem, "measurement-conditions")


def subject(line):
    cells = ANCHOR.sub("",line).strip("|").split("|")
    return unquote(cells[0]).strip(" `").lower()


def model_family(field, default):
    first = re.split(r'[:：；;,，\s]',field,1)[0]
    families = [("tensor.completion",20102), ("tensor.pipe",20101), ("blackwell.tmem",20109),
                ("instruction.service",20103),("instruction.warp_queue",20104),
                ("instruction.fetch",20108),("register_file",20108),("storage.",20106),("memory.",20105),
                ("control.",20107),("synchronization.",20107),("launch.",20107),("kernel.",20107),
                ("blackwell.umma",20107),("blackwell.clc",20107)]
    return next((number for key,number in families if key in first), default)


PAPER_TOPICS = {
    "paper-method":"measurement-protocol", "paper-working-sets":"working-set-protocol",
    "paper-s4-t1":"decompression-formats", "paper-s5-t2":"lz4-data-patterns",
    "paper-s5-t3":"decompression-inflight-chunks", "paper-s6-t4":"matrix-type-and-opcode",
    "paper-s6-t5":"matrix-dependency-latency", "paper-s6-t6":"matrix-shape-and-accumulation",
    "paper-s6-t7":"dtype-throughput", "paper-s7-t10":"working-set-bandwidth-summary",
    "paper-s7-t13":"stream-triad-working-sets", "paper-s4-t3":"mixed-alu-chains",
    "paper-s5-t5":"low-precision-matrix-operands", "paper-s5-t6":"power-by-dtype",
    "source-assumptions":"software-device-assumptions",
}

# The mixed chip/model tables use these actual component paths. Read the row's subject
# before its result: a comparison in the result does not make it the primary device.
COMPONENT_FIELDS = [
    (r'program.*launch|giga.?thread|prologue.kernel_launch|launch_latency',20047,'event-and-wall-clock'),
    (r'cluster_launch_control|query_cancel|try_cancel',20037,'cancellation'),
    (r'dsmem|cluster_cga|multicast',20023,'local-and-remote'),
    (r'copy.engine|pcie|host_copy',20024,'endpoint-startup'),
    (r'nvlink|p2p',20005,'p2p'),(r'tlb|mmu|address_translation',20040,'translation'),
    (r'tma_engine|tma.full|tma_load',20021,'issue-and-completion'),
    (r'decompression',20026,'formats'),(r'l0i|icache|instruction_cache',20038,'instruction-footprint'),
    (r'l1_constant|constant_cache',20039,'broadcast-and-divergence'),
    (r'mbarrier',20036,'participants-and-bytes'),(r'fence',20035,'scope-and-order'),
    (r'global_atomic|atomic',20020,'atomic-return'),
    (r'smem_bank|smem.read|smem.write|ld_shared|smem_layout|smem.read',20019,'service-and-layout'),
    (r'smem|carveout',20043,'shared-memory'),
    (r'tmem_alloc|tmem.*legal_sizes|tmem_col|tmem.*total|capacity.tmem',20028,'columns'),
    (r'tmem_st|tmem.*(st_|write)|tmem_wr',20006,'store-issue'),
    (r'tmem_ld|tmem.*(ld_|read)|tmem_rd',20006,'load-wait'),
    (r'tmem|mma_latency|tcgen05_mma_sp|mma_shape|per_mma|handshake|collector.buffer',20003,'operand-supply'),
    (r'tensor_core|tensorcores',20049,'tensor-peak'),
    (r'fp32_pipe|fp32_alu|ffma|fadd|fp32.aggregate',20007,'fp32-rates'),
    (r'fp64_pipe|fp64_alu|dfma|dadd|fp64.aggregate',20008,'fp64-rates'),
    (r'fp16_pipe|hfma|bfadd|packed_16b',20009,'packed-half-controls'),
    (r'int_pipe|imad|uniform_pipe',20010,'integer-throughput'),
    (r'bitops|lop3|shf|prmt',20011,'bit-rearrangement'),
    (r'mufu.rcp|sfu.*rcp',20012,'rcp-approx-f32'),(r'sfu|mufu',20013,'special-function-rates'),
    (r'warp_scheduler|predication|scheduler.sharing|collector_ws',20015,'scheduler-sharing'),
    (r'setmaxnreg',20037,'register-reallocation'),(r'register|capacity.reg|regfile|reg32|warp_alloc',20043,'registers'),
    (r'ldst_unit|load_pattern|ld_global|st_global|coalesc|lane_rate.lsu',20017,'load-rates'),
    (r'l2_cache|l2_residency|l2_partition|hbm_|hbm.controller|(?:^|[._])l2(?:[._]|$)|dram|bandwidth.l1',20018,'hbm-and-l2-bandwidth'),
    (r'pmu|droop|temperature|power|clock_domain|effective_clock',20045,'sampled-clock'),
    (r'gpu.gpc|gsp|smid|^gpu.?$',20042,'sm-and-gpc'),
]


def component_landing(field):
    field=re.sub(r"^(?:get )?q:[^/]+/", "", field).replace("'","").replace("/",".")
    for regex,num,slug in COMPONENT_FIELDS:
        if re.search(regex,field):
            return num,slug
    return None


def memory_method_landing(text):
    families = [
        ('gather4',20022,'gather-scatter'),('prefetch',20021,'issue-and-completion'),
        ('cluster peer|远端 shared|多目标|multicast|peer 写|dsmem',20023,'local-and-remote'),
        ('跨 numa|numa1|nvlink|nv18',20005,'p2p'),
        ('tcgen05.cp|smem.+tmem',20029,'copy'),
        ('tmem|tcgen05.ld|tcgen05.st',20006,'load-wait'),
        ('cp.async|cp_async|cg16',20032,'copy-pipeline'),
        ('tma|bulk',20021,'issue-and-completion'),('32 b|向量|128.bit|256.bit|自然对齐',20017,'alignment'),
        ('cache policy|l2|evict_',20018,'persistence-window'),('指针链',20002,'pointer-chase'),
        ('常量',20039,'broadcast-and-divergence'),('bank|共享读',20019,'service-and-layout'),
        ('atomic|原子',20020,'atomic-return'),('页大小|tlb',20040,'translation'),('解压',20026,'formats'),
        ('设备之间|同卡',20042,'device-observations'),
    ]
    for regex,num,slug in families:
        if re.search(regex,text.lower()):return num,slug
    return None


def row_boundary(path, n, line, heading, hslug, base):
    """Return owner, meaningful landing section, editorial action, reason for this source line."""
    path = str(path)
    stem=PurePosixPath(path).stem
    original_anchor = ANCHOR.search(line)
    aid = original_anchor[1] if original_anchor else ""
    hold = (path,aid)
    if hold in REMOVALS:
        return None, "", "remove", REMOVALS[hold]
    if path=="README.md":
        return 0, aid if aid in ROOT_SECTIONS else (hslug if hslug in ROOT_SECTIONS else ""), "section", "四种读者问题和所属本地入口。"
    if stem == 'probe-methods-instructions':
        if n == 289:
            return None, "", "remove", "empty_header：旧平台说明的栏目表头，四种实质问法分别接收。"
        if n in {255,256,257,258,259,268,269,270}:
            return None, "", "remove", "editing_index：旧查询用法、次序或索引的版本盘点；具体技术条件另入原题。"
    if path == "hardware/nvidia/B300_hardware_datasheet.md" and 196 <= n < 236:
        if line.startswith('|') and ('get ' in line and ('| `get' in line or line.count('get ')>=1)):
            return 10001, "rated-and-instance-values", "section", "提取可公开已说明的量、对象、窗口；访问命令留在编辑账。"
    inside = path.startswith(PREFIX)
    table = TABLE_RANGE.get(path) or (TABLE_RANGE.get(stem) if inside else None)
    if table and n>=table[0][0]:
        i=bisect_right([r[0] for r in table],n)-1
        _,number,slug=table[i]
    else:
        number=base
        if inside:
            slug=param_section(stem,heading)
        else:
            slug=hslug or (aid if valid_slug(aid) and line.startswith("<a") else "")
            if not slug and heading.isascii():
                slug=re.sub(r'[^a-z0-9]+','-',heading.lower()).strip('-')
            if not slug:
                slug="specifications" if path.startswith("hardware/") else "measurement-conditions"
    if path=="hardware/nvidia/B300_hardware_datasheet.md":
        special={"identity":"identity","execution-limits":"execution-limits","synchronization":"execution-limits",
                 "compute":"compute","tensor-core":"tensor-core","fp4-blockscale-model":"tensor-core","fp4-e2m1-model":"tensor-core",
                 "numeric-behavior":"numeric-behavior","payload-fp4":"numeric-behavior","payload-fp6":"numeric-behavior",
                 "payload-fp32":"numeric-behavior","payload-fp64":"numeric-behavior","historic-limits-hardware-specs-b300":"tensor-core",
                 "moral-source":"identity","reading-sys-mem":"eight-gpu","details-eight-gpu":"eight-gpu","toolchain":"toolchain"}
        slug=special.get(aid,slug)
        if "授权接口" in heading: slug="identity"
        if "Moral 公开实机" in heading: slug="identity"
    if inside and stem=='on-chip-models' and 'blackwell.tmem' in heading:
        number=20109
    if inside and stem.startswith('model-sources-') and line.startswith('|') and aid:
        number=model_family(subject(line),number)
        slug="field-status"
    if inside and stem=='gpu004-measurements' and aid:
        field=subject(line)
        if 'gemm' in field or 'compute_tflops' in field or n>=73: number,slug=20048,"matched-shapes"
        elif 'hbm_latency' in field: number,slug=20002,"index-ring-events"
        elif 'g2g' in field: number,slug=20005,"gpu004-transfer"
        elif any(x in field for x in ('h2d','d2h','host_copy')): number,slug=20024,"endpoint-startup"
        elif any(x in field for x in ('hbm_gbps','elementwise')): number,slug=20018,"sequential-bandwidth"
    if inside and stem=='source-conditions' and n>=124 and n<151 and line.startswith('|') and aid:
        if 'host' in subject(line): number,slug=20024,"endpoint-startup"
    if inside and stem=='probe-methods-instructions' and 7<=n<31 and aid:
        for needle,dest,anchor in (('DFMA',20008,'dfma-launch-gate'),('IMAD',20010,'imad'),('FFMA',20007,'ffma'),
                                   ('LOP3',20011,'lop3'),('batch 解压',20026,'formats'),('128 位加载',20017,'alignment'),
                                   ('TLB',20040,'translation'),('NUMA',20005,'p2p'),('TCGEN',20003,'mma-issue'),
                                   ('TMA',20021,'issue-and-completion'),('262144B',20021,'issue-and-completion'),
                                   ('向量宽度',20017,'alignment')):
            if needle.lower() in line.lower(): number,slug=dest,anchor; break
    if inside and stem=='probe-methods-instructions' and n in range(271,280):
        number,slug=20041,"published-layout-checks"
    if inside and stem=='source-conditions' and n>=82 and n<106 and 'UBLKCP' in line:
        number,slug=20111,"service-and-completion"
    if inside and stem=='probe-aggregate-metrics' and aid:
        slug=subject(line).removeprefix("c:").strip("/`").replace("_","-")+"-coverage"
    if inside and stem=='probe-compute-matrix': slug="repeated-measurements"
    if inside and stem=='probe-grid-sched' and n>=137: number,slug=20037,"cancellation"
    if inside and stem=='tensor-and-sm-models' and 'roofline' in aid: number,slug=20046,'ridge-point'
    if inside and stem=='source-conditions' and '指令' in heading and '未' in line: slug='independent-controls'
    if inside and stem=='memory-parameters' and heading:
        group=heading.split('：')[0].split(' ')[0]
        if group.startswith('tmem_'): number,slug=20006,("load-wait" if 'access' in group else 'tmem-bandwidth-and-layout')
        elif group.startswith('smem_'): number,slug=20019,'service-and-layout'
        elif group=='mma_tmem_write_port': number,slug=20006,'store-issue'
    if inside and stem=='model-instruction-service' and aid:
        field=subject(line)
        if '谓词关' in field: slug='predicate-disabled'
        elif 'itof' in field: slug='conversion'
        elif 'ldg' in field: slug='memory-and-control'
    if inside and stem in ('probe-compute-units-ext-ld-shared-v4', 'probe-compute-units-ext-ld-global-v4'):
        slug='vector-issue-and-dependencies'
    if inside and stem in ('opcode-tcgen05-ld','probe-tcgen05-ldst') and ('需要等待多久' in heading or n<6):
        slug='load-wait'
    if inside and stem.startswith('probe-compute-units-ext-'):
        if '缺测' in heading or '未报告' in heading or '不确定' in heading: slug+='-missing-fields'
        elif '负对照' in heading or '失败' in heading: slug+='-negative-controls'
    if not inside and slug.startswith("historic-limits-hardware-specs-"):
        slug="published-resource-limits"
    if not inside and slug in PAPER_TOPICS:
        slug=PAPER_TOPICS[slug]
        if path=="microbench/nvidia/B200/instructions.md" and slug=="working-set-bandwidth-summary":
            number=21002
    if inside and aid and line.startswith('|') and stem in ('device-query','arithmetic-parameters','tensor-and-sm-models','instance-memory-and-links'):
        field=subject(line)
        technical=component_landing(field)
        if stem=='device-query' and n<546 and (n<400 or n>500):
            if technical: number,slug=technical
            elif 242<=n<=399 or 501<=n<=527: number,slug=20042,'device-observations'
        elif stem=='tensor-and-sm-models' and 133<=n<325 and technical:
            number,slug=technical
        elif stem=='arithmetic-parameters' and (n>=299 or 222<=n<268) and technical:
            number,slug=technical
        elif stem=='instance-memory-and-links' and n>=367 and technical:
            number,slug=technical
    if inside and stem=='probe-methods-memory' and aid and line.startswith('|') and 125<=n<215:
        technical=memory_method_landing(line.split(" | ")[1]) if " | " in line else None
        if technical: number,slug=technical
    if inside and stem=='probe-methods-memory' and 219<=n<=287:
        if 219<=n<=231: number,slug=20050,'independent-controls'
        elif 232<=n<=240 or 279<=n<=287: number,slug=20045,'machine-interference'
        elif 241<=n<=250: number,slug=20015,'predication-and-divergence'
        elif 251<=n<=256 or 270<=n<=278: number,slug=20027,'occupancy-controls'
        elif 257<=n<=265: number,slug=20016,'last-wave'
        else: number,slug=20047,'event-and-wall-clock'
    return number,slug,"section","同一技术问题内保留原行的输入、测量/模型身份、单位及缺项。"
