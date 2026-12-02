exec(open("m2v.py").read().split("S=[set(U) for U in Us]")[0])
S=[set(U) for U in Us]; n_=n
def maps():
    for u in range(1,n_,2):
        for c in range(n_):
            yield (("rot" if u==1 else "ref" if u==n_-1 else "affine u=%d"%u),c,lambda x,c=c,u=u:(u*x+c)%n_)
cnt=0; explained=0; kinds={}
seen=set()
for i in range(len(Us)):
    a=[int(x) for x in L[i]]
    for j in range(i+1,len(Us)):
        if S[i]&S[j]: continue
        b=[int(x) for x in L[j]]
        def ann(q,r,s):
            f=[0,0,0,0]; f[q]=(a[r]*b[s]-a[s]*b[r])%p; f[r]=(a[s]*b[q]-a[q]*b[s])%p; f[s]=(a[q]*b[r]-a[r]*b[q])%p
            return np.array(f,dtype=np.int64)
        z=(mm(L,ann(0,1,2))==0)&(mm(L,ann(1,2,3))==0)&(mm(L,ann(0,1,3))==0)
        members=[t for t in np.nonzero(z)[0]]
        if len(members)<=2: continue
        key=frozenset(members)
        if key in seen: continue
        seen.add(key); cnt+=1
        fam=[S[t] for t in members]
        # symmetry: a nontrivial map of mu_n permuting the family
        ok=None
        for kind,c,f in maps():
            if kind=="rot" and c==0: continue
            img=[set(f(x) for x in A) for A in fam]
            if all(any(I==B for B in fam) for I in img): ok=(kind,c); break
        if ok: explained+=1; kinds[ok[0]]=kinds.get(ok[0],0)+1
        elif cnt-explained<=6: print("  unexplained:", [sorted(A) for A in fam])
print(f"n={n}: pencils with >2 split members: {cnt} distinct families; stabilised by a nontrivial rotation/reflection: {explained} {kinds}")
