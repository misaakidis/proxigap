exec(open("sing4.py").read().split("tests={")[0])
for cls in range(4):
    idx=[j for j in allidx if j%4==cls]; rows=sum(1 for r in range(A) if (23+r)%4==cls)
    res=[]
    for _ in range(8):
        pr=profile(fromh(rnd(idx)),fromh(rnd(idx))); res.append((pr['normal_rank'],pr['distinct']))
    print("class",cls,"window rows",rows,res, "mean bad", sum(d for _,d in res)/8)
# carriers: polyphase support of h
crng=random.Random(0); coarse=sorted({pow(x,2*H.M,P) for x in mu})
eu={y:crng.randrange(P) for y in coarse}
L=C([(x-x0)*eu[pow(x,2*H.M,P)]%P for x in mu])
supp=sorted({(23+r-4*c)%4 for c in range(D) for r in range(A) if L[c][r]})
print("carrier h occupies classes mod 4:",supp)
