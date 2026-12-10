from r17_b_verify import *
def run():
    manifest={r['path']:r['sha256'] for r in tab(D/'r17_final_path_sha256.tsv')};nodes={};hrefs={};issues=[];bb=ll=total=0
    with ProcessPoolExecutor(max_workers=4) as pool:
        for p,digest,b,l,ids,urls in pool.map(render,sorted(manifest)):
            assert manifest[p]==digest and len(ids)==len(set(ids)),p;nodes[p]=set(ids);hrefs[p]=urls;bb+=b;ll+=len(ids);total+=len(urls)
    graph=defaultdict(set);external=set();internal=0
    for p,urls in hrefs.items():
        for url in urls:
            u=urlsplit(url)
            if u.netloc or u.scheme:external.add(url);continue
            dst=posixpath.normpath(posixpath.join(posixpath.dirname(p),unquote(u.path))) if u.path else p
            assert dst in nodes and (not u.fragment or unquote(u.fragment) in nodes[dst]),(p,url)
            graph[p].add(dst);internal+=1
    reached=visit(graph);assert reached==set(manifest)
    write('whole_tree_render.tsv','pages reachable bytes IDs rendered_links internal_occurrences unique_external broken_internal duplicate_ID unified_manifest_sha256',[(len(nodes),len(reached),bb,ll,total,internal,len(external),0,0,hashlib.sha256((D/'r17_final_path_sha256.tsv').read_bytes()).hexdigest())])
    print('global',len(nodes),bb,ll,total,internal,len(external))
if __name__=='__main__':run()
