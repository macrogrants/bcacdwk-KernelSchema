"""Freeze the merged publication; re-use the full offline audit without writing any R08 receipt."""
import csv, hashlib, json, runpy, sys
from pathlib import Path
D=Path(__file__).resolve().parent
assert len(sys.argv)==2, 'supply a separate read-only wiki root'
ctx=runpy.run_path(str(D/'gap08_freeze_check.py'),run_name='__main__')
r=ctx['root'];write=ctx['save'];summary=ctx['summary']
assert all(not p.stat().st_mode & 0o222 for p in r.rglob('*'))
before={x['wiki_path']:x for x in ctx['read_table'](D/'gap08_final_sha256.tsv')}
after={name:(role,size,digest) for name,role,size,digest in ctx['inventory']}
diff=[]
for name in sorted(before.keys()|after.keys()):
    old=before.get(name,{}).get('sha256','')
    new=after.get(name,('','',''))[2]
    if old!=new:diff.append([name,'changed' if old and new else ('added' if new else 'removed'),old,new])
write('gap09_final_delta.tsv',['wiki_path','change','R08_sha256','R09_sha256'],diff)
write('gap09_final_sha256.tsv',['wiki_path','role','bytes','sha256'],ctx['inventory'])
write('gap09_final_links.tsv',['from','to','fragment'],ctx['links'])
write('gap09_final_outlinks.tsv',['from','public_citation'],ctx['ext'])
write('gap09_final_orders.tsv',['R03_order','owner','R03_inputs','R03_planned_anchor','R04_or_R05_done_anchor','R06_checked_anchor','R09_file_sha256'],ctx['receipts'])
write('gap09_final_candidates.tsv',['R03_input','R03_decision','orders','R09_file_anchors_and_SHA','existing_or_withheld_scope'],ctx['routes'])
summary['R03_R04_R05_R06_R09_joined_orders']=summary.pop('R03_R04_R05_R06_R08_joined_orders')
summary['R08_to_R09_changes']=dict(ctx['Counter'](x[1] for x in diff))
summary['R06A_positions_files_blobs']=[661,147,146];summary['R06B_positions_files_blobs']=[629,119,118]
summary['R06B_file_identity']='(actual_mount, parent_lock_or_migration_pin, path) after join on original ledger + row'
summary['R06B_dispositions']=json.loads((D/'gap09_fix_b_checks.json').read_text())['R06B_dispositions']
(D/'gap09_final_checks.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
