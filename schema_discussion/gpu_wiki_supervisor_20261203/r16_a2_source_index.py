"""Freeze complete parent-locked files for the A relation set and establish local, per-file rights and syntax."""
import ast,sqlite3
from r16_a2_db import DB
from r16_a2_core import *
from r03_b_source import Objects
def run():
    db=sqlite3.connect(DB);db.executescript('DROP TABLE IF EXISTS sources;CREATE TABLE sources(repo,path,revision,blob,lang,license_basis,source_lines,sha256,raw,parse_state, PRIMARY KEY(repo,path))')
    output=[];group=defaultdict(list)
    for r,p,b,v,n in db.execute('select repo,path,blob,revision,count(*) from h group by repo,path,blob,revision'):group[r].append((p,b,v,n))
    for repo,files in sorted(group.items()):
        root=LIVE if repo=='.' else POOL/repo;rev=files[0][2];assert all(f[2]==rev for f in files)
        rawtree=subprocess.check_output(['git','-C',root,'ls-tree','-rz',rev]);tree={p.decode():a.decode().split()[-1] for z in rawtree.split(b'\0') if z for a,p in [z.split(b'\t',1)]}
        ob=Objects(root)
        for path,b,_,count in files:
            assert tree[path]==b,(repo,path);raw=ob.read(b);ss=raw.splitlines();lic=locks[repo]['root_license'];head='\n'.join(ss[:32])
            for value,check in [('Apache-2.0','Apache License, Version 2'),('BSD-3-Clause','Redistribution and use in source and binary forms'),('MIT','Permission is hereby granted, free of charge'),('GPL','GNU General Public License'),('NVIDIA limited','NVIDIA Confidential')]:
                if check.lower() in head.lower():lic=value+'；文件声明'
            m=re.search(r'SPDX-License-Identifier:\s*([A-Za-z0-9.+() -]+)',head)
            if m:lic=m[1].strip()+'；文件 SPDX'
            lang=Path(path).suffix.lstrip('.')
            kind='text'
            if lang=='py':
                try:ast.parse(raw);kind='Python AST'
                except SyntaxError as e:kind='Python 语法待核 行'+str(e.lineno)
            db.execute('insert into sources values(?,?,?,?,?,?,?,?,?,?)',(repo,path,rev,b,lang,lic,len(ss),digest(raw),raw,kind))
            output.append((repo,rev,path,b,count,len(ss),digest(raw),lic,kind))
        ob.close();db.commit()
    assert sum(x[4] for x in output)==79399
    save('r16_a2_source_files.tsv.gz','repo commit path blob assigned_members source_lines decoded_sha256 rights syntax',output)
    print(len(output),'files verified',sum(x[4] for x in output),'source positions',Counter(x[8] for x in output).most_common(5))
if __name__=='__main__':run()
