from r17_b_compact import *
def run():
    reports=[]
    for name,col in [('r16_a2_release_sha256.tsv','frozen_file_sha256'),('r16_b2_release_digests.tsv','sha256')]:
        for row in tab(D/name):
            f=D/row['artifact'];fp=hashlib.sha256()
            with f.open('rb') as fi:
                for chunk in iter(lambda:fi.read(4*1024*1024),b''):fp.update(chunk)
            assert row[col]==fp.hexdigest(),f
            reports.append((name,row['artifact'],f.stat().st_size,fp.hexdigest()))
    write('r16_frozen_check.tsv','R16_manifest artifact bytes original_and_current_sha256',reports)
    print('unchanged frozen artifacts',len(reports),flush=True)
if __name__=='__main__':run()
