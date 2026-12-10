"""Recheck permitted B300 records, then navigate a wiki-only copy by visible README link labels."""
from pathlib import Path
from hashlib import sha256
import csv, io, json, re, runpy, shlex, shutil, subprocess, sys, tempfile
from urllib.parse import unquote

D=Path(__file__).resolve().parent
W=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else D.parents[1]/'gpu_wiki'
H=D.parents[2]
B=Path('microbench/nvidia/b300')
old=Path(json.loads((D/'audit2b_freeze.json').read_text())['clean_wiki'])
def sig(data):return sha256(data).hexdigest()
def cmd(*args):return subprocess.check_output(args)
def run(*args):return cmd(*args).decode()
sources={}
def get(q,key):
    tool=H/'athanor/b300kb/tools/query.sh'
    assert key in [x['id'] for x in json.loads(cmd('bash',tool,'search',q))['results']], (q,key)
    data=cmd('bash',tool,'get',key);out=json.loads(data)
    sources[key]=(out['citation'],sig(data))
    return out
def cell(q,key):return json.loads(get(q,'c:'+key)['claim'])
def moved(key,rate,amount,ms):
    r=cell(str(rate),key)
    raw=r['provenance']['clean_raw']
    matches=dict(re.findall(r'(\w+)=([\w.]+)',raw))
    assert int(matches['moved'])==amount and float(matches['ms'])==ms and r['m2_bw_gbps']==rate
    assert abs(rate-amount/(ms*1e6))/rate < 0.00014
    return r,matches
for key,rate,amount,t,stride,sct in [('1c19a791',6154.52,536870912,.08723,1,16),('814c76c6',4202.71,268435456,.06387,1,16),('34bb3059',2898.62,134217728,.04630,2,32)]:
    r,m=moved('global_ld/'+key,rate,amount,t)
    assert r['D2_instr']=='ld.global.v4.f32' and m['stride']==str(stride)
    assert r['D9_conc']['grid']==592 and r['D9_conc']['block']==256 and int(m['off'])==0
    assert r['m4_conflict']['sectors_per_req']==sct
    assert r['m3_sector_util_pct']==(50 if stride==2 else 100)
r,_=moved('v8_align/10ff58c7',6184.01,536870912,.08682)
assert r['m4_conflict']['sectors_per_req']==8 and 'sector-group' in r['m4_conflict']['note'] and 'measured_inst' not in r['m8_sass']
qbase='q:l2/gpu.gpc.tpc.sm.subpartition.ldst_unit.coalescing%2E'
curve=get('ldst_unit.coalescing',qbase+'throughput_by_stride_gbps')
assert [curve['value'][s] for s in ('s1','s2')]==[2334,1583] and '元素间隔' in curve['provenance']
assert '部分L2' in get('ldst_unit.coalescing',qbase+'coalesced_stride1_gbps')['provenance']
for k,rate,t,occ in [('ad2088c8',6119.45,.05072,47.25),('25652efd',6181.85,.05021,46.56)]:
    r,m=moved('cp_async/'+k,rate,310378496,t)
    assert r['D9_conc']==dict(grid=592,block=256,stages=4,smem_bytes=32784,occ_pct=occ)
    assert [int(m[x]) for x in ('cg','chunks','cpsz','nTiles','tileBytes')]==[1,2,16,64,8192]
    assert r['m8_sass']['measured_bypass_inst']==r['m8_sass']['measured_ldgsts_inst']==303104
for k,rate,peer in [('105a39bd',138.71,0),('a7903131',30.24,1)]:
    r=cell(str(rate),'nvlink_p2p/'+k)
    assert all(s in r['provenance']['clean_raw'] for s in [f'peer={peer}','tiles=200','tilebytes=65536'])
    assert r['D9_conc']==dict(grid=1,block=128,in_flight=1) and r['provenance']['per_call_ns']==(2167.5 if peer else 472.5)
for k,cy in [('5e6c0f4f',38.01),('a5652521',201.01)]:
    r=cell(str(cy),'dsmem/'+k);assert r['m5_latency_cyc']==cy and r['D9_conc']['cluster_dim']==2
mixed=get('mbarrier_latency_cyc','q:code/facts._build_b300.mbarrier_latency_cyc')
alias=get('mbarrier_cyc','q:arch/rates.latency.mbarrier_cyc')
named=get('mbar_arrive_wait_roundtrip_cycles','q:l2/gpu.gpc.tpc.sm.mbarrier_hw.mbar_arrive_wait_roundtrip_cycles')
proxy=get('mbarrier_hw.commit_latency_cycles','q:l2/gpu.gpc.tpc.sm.mbarrier_hw.commit_latency_cycles')
ping=get('round_trip_cyc','q:arch/handshake.mbarrier.round_trip_cyc')
assert mixed['value']==alias['value']==named['value']==proxy['value']==56
assert '混口径别名' in mixed['claim'] and 'deprecated: true' in alias['source_text']['text']
assert named['provenance'].split(' (')[0]==proxy['provenance'].split(' (')[0]
assert 'init(count1)' in named['provenance'] and 'commit-and-observe' in proxy['provenance']
assert ping['value']==487
with (D/'audit3_fix_a_sources.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['query_id','citation','get_reply_sha256'])
    for k in sorted(sources):w.writerow([k,*sources[k]])
covered=runpy.run_path(str(W/'examples/memory/warp_addresses.py'))['covered']
for width,stride,offset,expected in [(4,1,0,4),(4,2,0,8),(4,1,4,5),(16,1,0,16),(16,2,0,32),(32,1,0,32)]:
    assert covered((offset+width*stride*i for i in range(32)),width,32)==expected
def frag(text,id):
    parts=text.split(f'<a id="{id}"></a>')
    assert len(parts)==2,id
    return parts[1].split('<a id="',1)[0]
def num(n):
    paths=list((W/B).rglob('E'+str(n)+'-*.md'))
    assert len(paths)==1
    return paths[0].relative_to(W)
names=[B/'README.md',B/'memory/README.md',B/'scheduling/README.md']+[num(n) for n in (20004,20005,20017,20023,20032,20036,20048)]
def root_partition(s):
    return '\n'.join(x for x in s.splitlines() if x.startswith(('| peer copy','| TMA 的大 tile','| TMA 大 tile','| 顺序或连续读 HBM','| peer 指同卡')))+'\n'
links=re.compile(r'\[([^\]\n]+)\]\(([^()\s]+)\)')
count=0;frags=0
with (D/'audit3_fix_a_changed.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['wiki_path','scope','before_sha256','revised_sha256'])
    for name in names:
        a=(old/name).read_bytes();b=(W/name).read_bytes()
        assert a!=b,name
        scope='full page'
        if name==B/'README.md':
            scope='HBM, peer and TMA question rows incl LF';a=root_partition(a.decode()).encode();b=root_partition(b.decode()).encode()
        w.writerow([name,scope,sig(a),sig(b)])
        text=(W/name).read_text()
        for _,href in links.findall(text):
            if '://' in href:continue
            path,_,anchor=unquote(href).partition('#')
            dest=(W/name).parent/path if path else W/name
            assert dest.is_file() and dest.resolve().is_relative_to(W),(name,href)
            count+=1
            if anchor:
                assert f'id="{anchor}"' in dest.read_text(),(name,href)
                frags+=1
routes=[
(B,'v4 顺序读的有效载荷',['6154.52','0.08723','536870912','物理计数']),
(B,'标量 FP32 各 lane',['stride=2','8 个 sector','硬件请求计数']),
(B,'cluster / DSMEM',['38.01','201.01','物理距离','DRAM']),
(B,'跨 GPU 的 peer DRAM',['另一 GPU','同一 GPU','30.24','2167.5']),
(B,'cp.async.cg 的整核搬运量',['0.05072','0.05021','310378496','303104']),
(B,'固定在途字节的 LDGSTS',['7,024.05','6,961.02']),
(B/'memory','全局顺序读与向量跨距',['134217728','2898.62','32，50%']),
(B/'memory','v8 自然对齐',['sector-group','未提供同窗 NCU']),
(B/'memory','同 GPU 的 cluster shared',['cluster_dim=2','DSMEM','距离']),
(B/'memory','每线程 cp.async',['6119.45','6181.85','计数']),
(B/'scheduling','mbarrier 的代翻转',['混合别名','同一次往返','487 cyc/stage']),
(B,'整次 GEMM 的形状和时长',['2MNK','SS/TS','0.025556736092561667'])]
r=[]
sh='''
set -eu
walk() (
 cd "$1"
 url=$(awk -v lbl="[$2](" 'index($0,lbl){s=substr($0,index($0,lbl)+length(lbl)); print substr(s,1,index(s,")")-1); exit}' README.md)
 test -n "$url"
 doc=${url%%#*}; id=${url#*#}
 seg=$(awk -v a="id=\\"$id\\"" 'index($0,a){f=1;next} /<a id=/&&f{exit} f{print}' "$doc")
 shift 2
 for v in "$@"; do [[ $seg == *"$v"* ]]; done
 echo "$url"
)
'''
for name,label,facts in routes:
    opts=[(lbl,href) for lbl,href in links.findall((W/name/'README.md').read_text()) if label in lbl]
    assert len(opts)==1,(name,label)
    actual,href=opts[0];r.append((str(name),actual,href,json.dumps(facts,ensure_ascii=False)))
    sh+='\nwalk '+' '.join(shlex.quote(x) for x in [str(name),actual,*facts])
with tempfile.TemporaryDirectory(prefix='audit3-fix-a-reader-') as where:
    tmp=Path(where)
    for dirname in ('bin','lib64'):shutil.copytree(old.parent/dirname,tmp/dirname)
    shutil.copytree(W,tmp/'gpu_wiki')
    new=run('unshare','-Urn','chroot',tmp,'/bin/env','-i','LANG=C','PATH=/bin','/bin/bash','-c','cd /gpu_wiki\n'+sh).splitlines()
    assert new==[t[2] for t in r],new
with (D/'audit3_fix_a_routes.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(('start_directory','visible_link','direct_href','checked_fragment_text'))
    w.writerows(r)
print(f'{len(sources)} permitted source records checked; exact payloads/ms, commit-proxy linkage, ping-pong and endpoints verified. Six address-only sector calculations passed.')
print(f'{len(names)} revised pages, {count} local links and {frags} named anchors validated. {len(routes)} single-hop routes tested in networkless wiki-only chroot, zero search beyond the supplied README and its target.')
