"""On each frozen H1 edge, verify both compressed reverse ranges without relying on their order."""
from collections import Counter, defaultdict
from sys import intern
from r16_scope_arbiter import rows,expand,write

groups=defaultdict(lambda:[set(),set()])
keys=set()
counts=Counter()
for r in rows('r16_b2_H1_combined.tsv.gz'):
    entry=int(r['member'])
    assert entry not in keys
    keys.add(entry)
    path_group=r['reader_primary']
    if not path_group:
        counts[r['status']]+=1
        continue
    physical=int(r['physical'])
    for dest in set(intern(s.strip()) for s in path_group.split('|') if s.strip()):
        k=dest,intern(r['input_table']),intern(r['witness'])
        m,p=groups[k];m.add(entry);p.add(physical)
group_count=len(groups)
member_edges=sum(len(v[0]) for v in groups.values())
for r in rows('r16_b2_H1_reverse.tsv.gz'):
    k=(r['primary'],r['original_table'],r['supporting_ledger'])
    m,p=groups.pop(k)
    assert m==set(expand(r['original_member_ranges'])) and p==set(expand(r['physical_ranges'])),k
assert not groups and counts=={'② 已证实仅来源角色':79690,'原范围排除':168267}
print('groups',group_count,'edges',member_edges,'non-linked',counts,flush=True)
write('final_reverse.tsv','H1_members unique_primary_table_proof_groups linked_member_edges readable_without_primary source_without_primary scoped_without_primary',[(len(keys),group_count,member_edges,0,counts['② 已证实仅来源角色'],counts['原范围排除'])])
