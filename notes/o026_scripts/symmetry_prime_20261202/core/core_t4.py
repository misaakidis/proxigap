exec(open("core.py").read())
x0=mu[5]; s0=S(matched(x0,2)); s1=S(matched(x0,2))
for i in range(n):
    H0=family_matrix(s0,mu[i]); H1=family_matrix(s1,mu[i])
    gm=rng.randrange(p); Hg=(H0+gm*H1)%p
    if rank(Hg)==1:
        rows=[m for m in range(a) if Hg[m].any()]
        print("hole",i,"same coset" if pow(mu[i],M,p)==pow(x0,M,p) else "other coset","nonzero rows",rows,
              "rowspace fixed?", rank(np.vstack([H0[rows],H1[rows]]))==1)
