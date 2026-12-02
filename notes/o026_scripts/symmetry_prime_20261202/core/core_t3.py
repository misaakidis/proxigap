exec(open("core.py").read())
x0=mu[5]
s0=S(matched(x0,2)); s1=S(matched(x0,2))
res=[(i,)+count(s0,s1,mu[i]) for i in range(n)]
big=[r for r in res if r[2]>0]
print("holes with any bad gamma:",[(i,nr,cnt) for i,nr,cnt,ca in big])
print("same coset as x0:",[i for i in range(n) if pow(mu[i],M,p)==pow(x0,M,p)])
print("rank distribution over holes:",sorted({r[1] for r in res}))
# can a line be matched to two holes? dim of intersection of matched spaces in syndrome space
def matched_space(x1,c):
    basis=[]
    for y in coarse:
        w=[((x-x1)%p)*(1 if pow(x,M,p)==y else 0)*pow(x,c,p)%p for x in mu]; basis.append(S(w))
    return np.array(basis)
V0=matched_space(x0,2); r0=rank(V0)
worst=0; where=None
for i in range(n):
    if mu[i]==x0: continue
    for c in range(M):
        V1=matched_space(mu[i],c); inter=r0+rank(V1)-rank(np.vstack([V0,V1]))
        if inter>worst: worst,where=inter,(i,c)
print("dim matched space:",r0,"  max dim of intersection with another (hole,class):",worst,where)
