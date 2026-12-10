"""Bind the 34 independent report locations of each constant Moral device attribute."""
import csv,gzip
from collections import defaultdict
from pathlib import Path
D=Path(__file__).resolve().parent
def read(name):
    with (gzip.open if name.endswith('.gz') else open)(D/name,'rt',newline='') as s:return list(csv.DictReader(s,delimiter='\t'))
def write(name,headers,rows):
    with (gzip.open if name.endswith('.gz') else open)(D/name,'wt',newline='') as s:
        w=csv.writer(s,delimiter='\t',lineterminator='\n');w.writerow(headers.split());w.writerows(rows)
raw=read('r08_b_report_fields.tsv.gz');props={x['field']:x for x in read('r10_a_b300.tsv') if x['field'].startswith('device__attribute_')}
pub={x['row_id']:x['primary'] for x in read('r15_a_positions.tsv.gz')}
reports={x['report']:x['sha256'] for x in read('r08_b_launches.tsv')};g=defaultdict(list)
for i,x in enumerate(raw,2):
    if x['field'].startswith('device__attribute_'):g[x['field']].append((i,x))
assert len(raw)==9601 and len(g)==len(props)==166 and set(g)==set(props)
refs=[];summary=[]
for key,rr in sorted(g.items()):
    prop=props[key];primary=pub[prop['id']];assert primary.startswith('hardware/') and set(reports)=={x['report'] for i,x in rr} and len(rr)==34
    pg,tag=primary.split('#');body=(D/'r15_stage/gpu_wiki'/pg).read_text();line=next(s for s in body.splitlines() if 'id="'+tag+'"' in s)
    assert key in line and prop['source_value'] in line,(key,prop['source_value'],line)
    assert len({x['author_and_import_value'] for i,x in rr})==1
    local_identifier=prop['source_value']=='只保留字段定位'
    for i,x in rr:
        assert (local_identifier or x['author_and_import_value']==prop['source_value']) and x['author_vs_import']=='exact'
        refs.append((i,x['report'],reports[x['report']],x['csv_column_1based'],key,x['reported_base_unit'],prop['source_value'] if local_identifier else x['author_and_import_value'],primary))
    summary.append((key,prop['source_value'],prop['original_unit'],34,primary))
write('r15_a_moral_device_keys.tsv','field value interpreted_unit same_value_reports primary',summary)
write('r15_a_moral_device_columns.tsv.gz','R8_line report sha256 column field raw_unit original_value primary',refs)
print(len(refs),'report columns',len(summary),'distinct device fields')
peer_path=D/'r15_b_raw_metrics.tsv.gz'
if peer_path.is_file():
    them=read(peer_path.name)
    ours={r[0]:(r[1],r[4]) for r in refs}
    peers={int(r['column_record']):(r['report'],r['key']) for r in them}
    assert len(ours)==5644 and len(them)==len(peers)==3957 and ours.keys().isdisjoint(peers)
    assert (ours|peers)=={i:(r['report'],r['field']) for i,r in enumerate(raw,2)}
    print('9,601 source rows verified across A/B by original physical row, report, and field')
