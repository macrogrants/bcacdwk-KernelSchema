"""将两个 R3 清单逐文件与 72 个 Git 树比对，并生成可逐行读取的审核任务。"""
import gzip
import itertools
import re
import subprocess
from collections import Counter,defaultdict
from r09_b_common import C,D,rows,writer,dump,js

VER='e09aea9a1c888171d188559398e9d9ebe5b9eadf'
ROOT=C/'h1/aka'/VER
def git(p,*args):return subprocess.check_output(['git','-C',str(p),*args])

def byrepo(name,key):
    return {k:list(s) for k,s in itertools.groupby(rows(name),lambda x:x[1][key])}

def main():
    locks=dict((r['path'],r) for _,r in rows('r03_a_locks.tsv'))
    a=byrepo('r03_a_files.tsv.gz','repository')
    b=byrepo('r03_b_remaining.tsv.gz','repo')
    assert a.keys()==b.keys()==locks.keys()
    facets=[
        ('r03_b_residual_review.tsv.gz','state'),('r03_b_behaviour_review.tsv.gz','use_state'),
        ('r03_b_final_units_review.tsv.gz','state'),('r03_b_open.tsv.gz','final_source_treatment'),
        ('r03_b_tail_review.tsv.gz','status'),('r03_b_target_actions.tsv.gz','knowledge_status')]
    extra=defaultdict(list)
    for name,col in facets:
        for line,r in rows(name):
            extra[r['repo'],r['path']].append(f'{name}:{line}')
    h1rows=[]; chunks=[]; blockers=Counter()
    with gzip.open(D/'r09_b_h1_paths.tsv.gz','wt',compresslevel=4) as f:
        out=writer(f,'repo rev path oid kind A_file_row B_source_row file_rights_row license_at file_license R3_stage A_knowledge_index B_primary_relations B_contract_relations target_hit_count later_review_locators')
        for repo,lock in locks.items():
            sha=lock['sha'];root=ROOT/repo; tree=git(root,'rev-parse',sha+'^{tree}').decode().strip()
            assert git(root,'rev-parse','HEAD').decode().strip()==sha
            prefix=('aka' if repo=='.' else re.sub(r'[^A-Za-z0-9_.-]+','-',repo).strip('-'))+'.'+sha[:12]
            filetab=f'r03_b_分片/{prefix}.files.tsv.gz'
            facttab=f'r03_b_分片/{prefix}.facts.tsv.gz'
            af={r['path']:(i,r) for i,r in a.pop(repo)}; bf={r['path']:(i,r) for i,r in b.pop(repo)}
            rf={r['path']:(i,r) for i,r in rows(filetab)}
            paths={}
            for rec in git(root,'ls-tree','-r','-z',sha).rstrip(b'\0').split(b'\0'):
                info,path=rec.split(b'\t',1);mode,kind,oid=info.decode().split()
                paths[path.decode()]=(kind,oid)
            assert paths.keys()==af.keys()==bf.keys()==rf.keys(),repo
            groups=Counter(); kinds=Counter()
            for path,(kind,oid) in paths.items():
                ai,ar=af[path];bi,br=bf[path];ri,rr=rf[path]
                assert ar['oid']==br['blob']==rr['blob']==oid and ar['kind']==kind
                disp=br['combined_disposition'];kinds[kind]+=1;groups[disp]+=1
                out.writerow([repo,sha,path,oid,kind,ai,bi,f'{filetab}:{ri}',rr['license_source'],rr['license'],
                              disp,ar['linked_shard_rows'],br['normalized_source_relations'],br['additional_contract_relations'],
                              br['target_hit_count'],'|'.join(extra.pop((repo,path),()))])
            n=len(paths);src=next(r for _,r in rows('r03_a_verified_sources.tsv') if r['repository']==repo)
            assert src['tree']==tree and int(src['total_entries'])==n
            if repo!='.':
                assert git(ROOT/lock['direct_parent'],'rev-parse',lock['parent_sha']+':'+lock['path_in_parent']).decode().strip()==sha
            h1rows.append([repo,sha,tree,kinds['blob'],kinds['commit'],lock['direct_parent'],src['license_locator'],src['license_kind'],filetab,facttab,js(groups)])
            for state,ct in sorted(groups.items()):
                if state in ('尚无结构化答复的技术候选','已有结构化源码/合同或手册表，文意仍待复核','CUDA 标准库通用 API；GPU 专项事实待核'):
                    act='R11A 按源码功能形成独立可写事实或给出原行排除理由；每条列固定目标、调用合同、适用版本与构建/运行层级'
                elif state=='derived-doc':
                    act='R11A 核 r03_b_doxygen 现行/历版/无匹配与文件许可；同版本同源码实质相同才合并'
                elif state in ('rights-location','eula-location','locator-only','asset'):
                    act='R12B 核文件头、原报告数据条款及披露受众；有获准自写事实予以独立映射'
                elif state=='migrated-record':
                    act='R11A/R11B 按记录原章、历史修订及生成器回源重述各可读问题；整核榜单仅导航'
                elif state=='non-target-check':
                    act='R10A/B 与 R11B 核独立硬件、计量、工具；非目标编程按函数排除'
                elif state=='hardware-A':
                    act='R10A/B 对每个已拆证据行重组原卡、指标、条件、量纲'
                else:
                    act='R13A/B 对关联分片核证据与具体用途；无范围内信息记可复查原因'
                chunks.append([repo,sha,state,ct,'r09_b_h1_paths.tsv.gz',filetab,facttab,act]);blockers[state]+=ct
    assert not extra and len(h1rows)==72 and sum(r[3] for r in h1rows)==187661 and sum(r[4] for r in h1rows)==71
    assert len({r[1] for r in h1rows})==65
    dump('r09_b_h1_locks.tsv','repo rev git_tree verified_blobs verified_gitlinks parent root_license_locator root_license file_shard relation_shard count_by_R3_stage',h1rows)
    dump('r09_b_h1_work.tsv','repo rev R3_stage paths selection_table file_rights_index source_relation_index owner_action',chunks)
    print('trees',len(h1rows),'groups',len(chunks),'file states',js(blockers))
if __name__=='__main__':main()
