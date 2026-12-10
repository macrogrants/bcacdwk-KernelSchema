"""核清本批 H3 采集区实存字节，按物理路径去重；外部 DOI/原机数据权另由来源表限定。"""
import hashlib
from collections import Counter,defaultdict
from pathlib import Path
from r09_b_common import C,D,rows,dump
from r09_b_crosswalk import AUTH,CYCLE,CUT
def main():
    h=C/'h3'; cycle=h/'CycleScope-project/CycleScope'/CYCLE;cut=h/'nvidia/cutlass'/CUT
    reg=defaultdict(list)
    def link(p,he,name,l):
        assert p.is_file(),p
        reg[p].append((he,f'{name}:{l}'))
    for n in ['r07_b_assets.tsv','r08_b_assets.tsv','r08_b_members.tsv','r08_b_cpu_assets.tsv','r08_b_flash_assets.tsv']:
        for i,r in rows(n):link(h/r['local_relative_to_h3'],r['sha256'],n,i)
    for i,r in rows('r08_a_cycle_assets.tsv'):link(cycle/r['path_under_fixed_revision'],r['sha256'],'r08_a_cycle_assets.tsv',i)
    for i,r in rows('r08_a_excerpt_licenses.tsv'):link(cut/r['relative_to_h3_nvidia_cutlass_revision'],r['excerpt_sha256'],'r08_a_excerpt_licenses.tsv',i)
    for i,r in rows('r07_a_archives.tsv'):link(Path(r['local_path']),r['sha256'],'r07_a_archives.tsv',i)
    for i,r in rows('r09_a_reference_sources.tsv'):
        path=r['pinned_url'].split('/'+CYCLE+'/',1)[-1]
        if (cycle/path).is_file():link(cycle/path,r['sha256'],'r09_a_reference_sources.tsv',i)
    for i,r in rows('r09_a_capture_sources.tsv'):
        p=cycle/r['path_at_CycleScope_revision']
        if p.is_file():link(p,r['sha256'],'r09_a_capture_sources.tsv',i)
    for n in ['r08_a_builds.tsv','r08_a_version_builds.tsv','r08_a_cute_builds.tsv','r08_a_dsl.tsv']:
        for i,r in rows(n):
            p=h/'local/r8-sm103'/r.get('archive_relative',r.get('archive_relative_to_local_r8_sm103',''))
            for key,pattern in [('ptx_sha256','*.ptx'),('emitted_ptx_sha256','*.ptx'),('cubin_sha256','*.cubin'),('assembled_cubin_sha256','*.cubin'),('disassembly_sha256','*.sass'),('disasm_sha256','*.sass')]:
                if r.get(key): 
                    paths=list(p.glob(pattern));assert len(paths)==1,(p,pattern);link(paths[0],r[key],n,i)
    items=[];publish=Counter()
    for p in sorted(h.rglob('*')):
        if not p.is_file():continue
        rel=p.relative_to(h);part=rel.parts;sha=hashlib.sha256(p.read_bytes()).hexdigest()
        links=reg.pop(p,[]);assert all(q==sha for q,_ in links),rel
        family=part[0]
        pbase=h/Path(*part[:3])
        if family=='local':
            right='本轮编译/诊断产物；工具自身、上游模板和输出的再分发仍分别核'
            origin='自建软件环境记录' if 'versions' in p.name else ('自建构建日志' if p.suffix=='.log' else '自建测试产物')
        else:
            locs=list(pbase.glob('LICENSE*'))
            assert len(locs)>0,pbase
            right=' | '.join(str(x.relative_to(h)) for x in locs)
            if family=='CycleScope-project':right+=' | '+str((pbase/'THIRD_PARTY_NOTICES.md').relative_to(h))
            origin='原包/展开成员或项目文件；数据范围见来源表'
        publish[family]+=1
        items.append([str(rel),p.stat().st_size,sha,origin,right,' | '.join(rr for _,rr in links) or 'R9 实际文件与散列复核；先前清单未逐件登记此路径'])
    assert not reg, list(reg)[:4]
    dump('r09_b_storage.tsv.gz','h3_relative_path bytes actual_sha256 kind rights_reference_or_scope prior_coverage',items)
    print('stored',len(items),'counts',dict(publish),'bytes',sum(x[1] for x in items),'H2 retained files',sum(p.is_file() for p in (C/'h2').rglob('*')))
if __name__=='__main__':main()
