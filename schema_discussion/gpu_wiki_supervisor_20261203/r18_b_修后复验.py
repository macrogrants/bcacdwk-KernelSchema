"""Independently re-read the corrected hardware, probes and identity ledger."""
import csv,gzip,hashlib,json,re,subprocess
from collections import Counter
from pathlib import Path
D=Path(__file__).resolve().parent;H=Path.home();W=H/'KernelSchema/gpu_wiki'
root=H/'gpu_wiki_collect_20261203/h1/aka/e09aea9a1c888171d188559398e9d9ebe5b9eadf'
def table(n):
 with (gzip.open(D/n,'rt') if n.endswith('.gz') else (D/n).open()) as f:return list(csv.DictReader(f,delimiter='\t'))
def sh(b):return hashlib.sha256(b).hexdigest()
def get(uid):
 raw=subprocess.check_output(['bash',str(H/'athanor/b300kb/tools/query.sh'),'get',uid])
 v=json.loads(raw);assert v['found'] and uid==v['id']
 return sh(raw),v
def row(path,anchor):
 return next(l for l in (W/path).read_text().splitlines() if 'id="'+anchor+'"' in l)
for uid,(count,total) in {'3814bc03':(8,60),'8d319c3e':(64,452),'b072b480':(32,228),'bee1096e':(64,452)}.items():
 sig,g=get('c:compute_units_ext/'+uid);j=json.loads(g['claim']);s=j['m8_sass']
 assert (s['loop_hist']['MUFU.RCP'],s['loop_instr_total'])==(count,total)
 assert sum(s['loop_hist'].values())==total
 if uid=='b072b480':
  assert j['m2_fit']['slope_cyc_per_op']==42.0 and s['loop_hist']['FMUL']==s['loop_hist']['FSEL']==64 and s['loop_hist']['FSETP.GEU.AND']==s['loop_hist']['FSETP.GT.AND']==32
 print('noftz',uid,count,total,j['m2_latency_cyc'],sig,sep='\t')
for uid,k in [('b4f2f76b','CVT_RT_S32'),('9ff87203','MUFU.COS')]:
 sig,g=get('c:compute_units_ext/'+uid);j=json.loads(g['claim']);h=j['m8_sass']['loop_hist']
 if k=='CVT_RT_S32':assert h['F2I.NTZ']==h['I2FP.F32.S32']==32 and j['m2_fit']['slope_cyc_per_op']==24
 else:assert h['FMUL.RZ']==h['MUFU.COS']==32
 print('analog',k,uid,j['m8_sass']['loop_instr_total'],repr(h),sig,sep='\t')
sig,g=get('f:activation_math/M023');assert '20.04' in g['claim'] and 'ffma' in g['claim'].lower()
print('simple reciprocal',g['id'],sig,sep='\t')
add=table('r18_fix_a_new_ath.tsv');known={r['uid'] for r in table('r16_a_ath_final.tsv.gz')};assert len(add)==7 and len(known)==4902
for r in add:
 uid=r['uid'];assert uid not in known;known.add(uid);sig,g=get(uid);assert sig==r['bounded_get_sha256'] and g['citation']==r['original_citation']
 p,a=r['published'].split('#');line=row(p,a);assert g['confidence']=='measured'
 if uid.startswith('c:compute_units_ext/'):
  j=json.loads(g['claim']);assert uid in line
  vals=j['m5_coexist_degradation']
  for key in ['coex_cyc_per_unit','solo_cyc_per_unit','degradation_x','solo_op_per_cyc_sm','coex_op_per_cyc_sm','neutral_control_x','over_control_x','window_overlap','summed_vs_best_solo']:
   assert str(vals[key]) in line,(uid,key)
  assert j['U7_coexist'] in line
 else:
  j=json.loads(g['source_text']['text']);txt=(W/p).read_text();assert j['G2_ncta']==148 and j['m_globaltimer_min_delta_ns']==32 and j['m_globaltimer_med_delta_ns']==0 and j['m_globaltimer_skew_span_ns']==256 and all(v in txt for v in [uid,'GPU5','148','32 ns','0 ns','256 ns'])
 print('new UID',uid,g['kind'],sig,p+'#'+a,sep='\t')
assert known=={r['uid'] for r in table('r18_fix_a_ath_union.tsv.gz')} and len(known)==4909 and 6219-len(known)==1310
print('ATH denominator',len(known),6219-len(known),'old+7 exact union; 6 compute and 1 sync',sep='\t')
for r in table('r18_fix_a_amd_targets.tsv'):
 rev=r['revision'];pb=subprocess.check_output(['git','-C',str(root/r['repository']),'show',rev+':'+r['path']]);l=pb.splitlines()[int(r['line'])-1];assert sh(l)==r['source_line_sha256']
 text=row(r['page'],r['anchor'])
 if 'MI300X' in r['page']:
  assert all(a in text for a in ('WAVE_SIZE = 32','False','64','gfx942','gfx1250'));assert all(t in l for t in [b'gfx1250',b'WAVE_SIZE',b'32'])
 else:assert all(t in text for t in ('ds_read_b64_tr','160 KiB','gfx950')) and b'ds_read_b64_tr' in l
 print('fixed AMD',r['page'],r['anchor'],rev,r['line'],sh(l),sep='\t')
# Validate every existing R17 A coordinate against concrete text, plus each signed R18 change.
def lines(path):return (W/path).read_text().splitlines()
new={r['coordinate']:r for r in table('r18_fix_a_coordinates_delta.tsv.gz')}
st={};upd=0
for r in table('r17_a_coordinates.tsv.gz'):
 c=r['coordinate'];p,_,a=r['final_primary'].partition('#')
 if p not in st:st[p]=lines(p)
 ls=st[p]
 if c in new:
  u=new[c];assert u['R17_answer_sha256']==r['answer_line_sha256'] and u['final_primary']==r['final_primary']
  li=int(u['R18_answer_line']);idx=int(u['R18_anchor_line']);h=u['R18_answer_sha256'];upd+=1
 else:li=int(r['published_answer_line']);idx=int(r['published_anchor_line']);h=r['answer_line_sha256']
 assert sh(ls[li-1].encode())==h and (not a or 'id="'+a+'"' in ls[idx-1]),(c,p,idx,li)
assert upd==len(new)==559
print('R18 A coordinates',11603,upd,sum(int(r['incoming_physical_references']) for r in new.values()),sep='\t')
