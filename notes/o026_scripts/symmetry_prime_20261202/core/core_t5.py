exec(open("core.py").read())
x0=mu[5]; y0=pow(x0,M,p)
def doubly(cpp, structured=True):
    if structured:
        Ap={}
        for y in coarse:
            z=y*y%p
            if z not in Ap: Ap[z]=0 if z==y0*y0%p else rng.randrange(p)
        Cw={y:Ap[y*y%p]*pow(y,cpp,p)%p for y in coarse}        # coarse word, single class mod 2, zero at +-y0
    else:
        Cw={y:(0 if y==y0 else rng.randrange(p)) for y in coarse}
    A={}
    for y in coarse:
        B=Cw[y]*pow(y,-1,p)%p
        A[y]=rng.randrange(p) if y==y0 else B*pow((y-y0)%p,-1,p)%p
    return [((x-x0)%p)*A[pow(x,M,p)]%p*pow(x,7,p)%p for x in mu]
for label,st,cpp in (("random envelope",False,0),("one harmonic mod 2, even",True,0),("one harmonic mod 2, odd",True,1)):
    out=[count(S(doubly(cpp,st)),S(doubly(cpp,st)),x0) for _ in range(3)]
    print(f"{label:28s} (rank, bad, CA):",out)
