exec(open("sing.py").read().split("rng=random.Random(5)")[0])
rng=random.Random(11)
u=[rng.randrange(P) for _ in range(N)]; Mu=C(u)
ok=all(Mu[c][r]==Mu[c+1][r+4] for c in range(D-1) for r in range(A-4))
print("stride-4 Toeplitz:",ok)
def fromh(h):  # h dict index->value, index 3..31
    return [[h.get(23+r-4*c,0) for r in range(A)] for c in range(D)]
def rnd(idx): return {j:rng.randrange(P) for j in idx}
allidx=list(range(3,32))
tests={
 "generic":lambda:(rnd(allidx),rnd(allidx)),
 "one class (mod 4)":lambda:(rnd([j for j in allidx if j%4==0]),rnd([j for j in allidx if j%4==0])),
 "two classes":lambda:(rnd([j for j in allidx if j%4 in(0,2)]),rnd([j for j in allidx if j%4 in(0,2)])),
}
def geo():
    lam=rng.randrange(1,P); a=[rng.randrange(P) for _ in range(4)]; b=[rng.randrange(P) for _ in range(4)]
    return ({j:a[j%4]*pow(lam,j//4,P)%P for j in allidx},{j:b[j%4]*pow(lam,j//4,P)%P for j in allidx})
tests["coset wave (common ratio)"]=geo
def geo_u_only():
    lam=rng.randrange(1,P); a=[rng.randrange(P) for _ in range(4)]
    return ({j:a[j%4]*pow(lam,j//4,P)%P for j in allidx},rnd(allidx))
tests["coset wave on u only"]=geo_u_only
for name,f in tests.items():
    res=[]
    for _ in range(6):
        hu,hw=f(); pr=profile(fromh(hu),fromh(hw)); res.append((pr['normal_rank'],pr['base'],pr['distinct']))
    print(f"{name:28s}",res)
print("random-rate at rank r: 3003/193^(r-1) =",[round(3003/193**(r-1),2) for r in (1,2,3)])
