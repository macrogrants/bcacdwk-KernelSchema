from pathlib import Path
import csv,gzip,re, hashlib,subprocess,collections,json,sys
D=Path(__file__).resolve().parent
W=D.parents[1]/'gpu_wiki'
def rd(f):
    with (gzip.open if f.endswith('.gz') else open)(D/f,'rt') as ff: yield from csv.DictReader(ff,delimiter='\t')
def H(s):return hashlib.sha256(s).hexdigest()
anchors={};pages={}
for p in W.rglob('*.md'):
    n=p.relative_to(W).as_posix();lines=p.read_text().splitlines();pages[n]=lines
    anchors[n]=(0,lines[0])
    for i,l in enumerate(lines):
        for a in re.findall(r'<a id="([^"]+)"',l):anchors[n+'#'+a]=(i,l)
hashes={r['path']:r['sha256'] for r in rd('r17_final_path_sha256.tsv')}
print('file_set', len(hashes),len(pages), set(hashes)^set(pages))
print('updated_after_blind', [p for p in hashes if H((W/p).read_bytes())!=hashes[p]])
A={r['r16']:r['r17'] for r in rd('r17_a_anchor_map.tsv.gz')};B={r['R16_primary']:(r['role'],r['R17_primary']) for r in rd('r17_b_anchor_map.tsv.gz')}
def normalized(loc):
    if loc in A and A[loc] in anchors:return '正式答案',A[loc]
    if loc in B:
        a,b=B[loc];return (a,b) if (b in anchors or (a=='来源' and not b)) else ('unresolved',b)
    if loc in anchors:return '保留原锚',loc
    return 'unresolved',loc
with (D/'r18_a_coverage_counts.tsv').open('w') as ff:
    out=csv.writer(ff,delimiter='\t',lineterminator='\n');out.writerow(['axis','disposition','positions'])
    def report(axis,c):
        for k,v in c.items():out.writerow([axis,k,v])
        print(axis,sum(c.values()),str(c.most_common(7))[:620])
    for name,stat,primary in [
       ('r16_b2_H1_combined.tsv.gz','status','reader_primary'),('r16_b2_old_combined.tsv.gz','status','primary'),
       ('r16_b2_field_combined.tsv.gz','status',None),('r16_b2_full_programming.tsv.gz','status','primary'),
       ('r16_b2_full_profile.tsv.gz','status','primary'),('r16_a2_hardware_final_positions.tsv.gz','status','primary'),
       ('r15_a_h3.tsv','status','primary'),('r15_a_upstream.tsv.gz','disposition','primary')]:
        s=collections.Counter();roles=collections.Counter();bad=collections.Counter()
        for r in rd(name):
            s[r[stat]]+=1
            if not primary or not r[primary]:continue
            for l in r[primary].split('|'):
                role,dest=normalized(l.strip());roles[role]+=1
                if role=='unresolved':bad[l[:145]]+=1
        report(name,s);report(name+' unnest映射',roles)
        if bad: print('unresolved sample',bad.most_common(4))
    roleB=collections.Counter();bad=[]
    for r in rd('r17_b_source_to_answer.tsv.gz'):
        loc=r['R17_primary']; roleB[(r['axis'],r['R17_role'])]+=1
        if loc and loc not in anchors:bad.append(loc)
    report('B 物理端账投影',roleB);print('B投影缺锚',len(bad),bad[:3])
    ar=collections.Counter()
    for r in rd('r17_a_coordinates.tsv.gz'):
        loc=r['final_primary']; p=loc.split('#',1)[0]; i=int(r['published_answer_line'])-1
        if loc not in anchors:ar['缺锚']+=1;continue
        if i<len(pages[p]) and H(pages[p][i].encode())==r['answer_line_sha256']:ar['原位置内容逐字相同']+=1
        else:ar['内容或位置经R18订正，另核差异']+=1
    report('A 原结论内容指纹',ar)
    old=list(rd('r16_scope_max2_old_files.tsv'));src='ebce3d754c46287d8008352c0a012b12f4f0651c'
    oidby={x['path']:x['blob'] for x in old};git=Path.home()/'atrex-kernel-agent'
    nat={}
    for ent in subprocess.check_output(['git','-C',str(git),'ls-tree','-r','-z',src,'gpu-wiki/docs']).split(b'\0'):
        if ent:
            meta,n=ent.split(b'\t');nat[n.decode()]=meta.split()[2].decode()
    print('446 native check',len(nat),len(oidby),nat==oidby)
    hist=list(rd('r16_scope_max2_851.tsv.gz')); lookup={}
    for x in hist:
        for path,rev,oid in [('record_path','e09aea9a1c888171d188559398e9d9ebe5b9eadf','record_blob'),('origin_path',x['origin_commit'],'origin_object')]:
            key=rev+':'+x[path];lookup[key]=x[oid]
    check=subprocess.run(['git','-C',str(git),'cat-file','--batch-check=%(objectname)'],input=('\n'.join(lookup)+'\n').encode(),capture_output=True,check=True).stdout.decode().splitlines()
    gitlinks=0;bad_objects=0
    for got,k in zip(check,lookup):
        if got==lookup[k]:continue
        rev,path=k.split(':',1); native=subprocess.check_output(['git','-C',str(git),'ls-tree',rev,'--',path]).decode()
        if native.startswith('160000 commit '+lookup[k]+'\t'):gitlinks+=1
        else:bad_objects+=1
    print('851 JSON and origin git object',len(hist),len(lookup),'gitlinks',gitlinks,'differences',bad_objects)
    h2=list(rd('r16_a_ath_final.tsv.gz')); stats=collections.Counter(); tgt=set(); inssets=collections.Counter();families=collections.Counter()
    for x in h2:
        loc=x['A_route'] or x['B_route']
        if not loc:stats['具名无独立结论']+=1;continue
        role,dest=normalized(loc);stats[role]+=1
        if dest:tgt.add(dest)
        fam=x['uid'].split(':')[0]
        if fam=='i':inssets[role]+=1
        if fam=='c':families[x['uid'].split(':')[1].split('/')[0]]+=1
    report('H2 冻结 UID 映射',stats);report('H2 指令/变体逐键映射',inssets);report('H2 可见 cell 按 family',families);print('distinct H2 destinations',len(tgt))
    compare=collections.Counter()
    for x in rd('r18_a_ath_get.tsv'):
        compare[(x['found'],x['uid']==x['returned_id'],x['same_citation'])]+=1
    report('R18 刚执行 get 对每个旧 UID/引文',compare)
    agr=list(rd('r15_a_ath_coverage.tsv'));print('35 native topic-kind strata',sum(int(x['formal']) for x in agr),sum(int(x['R15']) for x in agr),sum(int(x['unnamed']) for x in agr))
