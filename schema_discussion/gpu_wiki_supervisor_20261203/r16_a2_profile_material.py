from r16_a2_core import *
def main():
    material=[]
    for r in rows('r16_scope_max2_profile_661.tsv.gz'):
        if 'history' not in r['table']:continue
        b,ls=original('@old',OLD,r['path']);assert b==r['blob'];sp=r['intervals'];m=re.fullmatch('(\d+)-(\d+)',sp)
        if not m:raise ValueError(r)
        lo,hi=map(int,m.groups());seg='\n'.join(ls[lo-1:hi]);heading=next((s.lstrip('# ') for s in reversed(ls[:lo]) if re.match('^#{1,6} ',s)),'')
        material.append((r['table'],r['physical'],r['old_or_record_id'],r['path'],b,lo,hi,digest(seg),heading,seg))
    save('r16_a2_profile_material.tsv.gz','table physical old_id path blob first last sha256 heading original',material)
if __name__=='__main__':main()
