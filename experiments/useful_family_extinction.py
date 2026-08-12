import itertools, cmath
def esym(S, s):
    """returns [e_0, e_1, ..., e_r] for the multiset {zeta^a : a in S}"""
    poly = [1+0j]                      # prod (Y - alpha), poly[i] = coeff of Y^{r-i}
    for a in S:
        z = cmath.exp(2j*cmath.pi*a/s)
        new = [0j]*(len(poly)+1)
        for i, cf in enumerate(poly):
            new[i]   += cf
            new[i+1] -= cf*z
        poly = new
    return [(-1)**i * poly[i] for i in range(len(poly))]   # e_i

print("family = unions of t cosets of the order-2^c translation subgroup, plus a FIXED remainder R")
for s in (16, 32):
  for c in (1, 2, 3):
    T = list(range(0, s, s >> c))
    cosets = [[(b + t) % s for t in T] for b in range(s >> c)]
    for extra in (0, 1, 2):
        R = list(range(1, 1+extra)) if extra else []
        avail = [i for i, co in enumerate(cosets) if not any(x in co for x in R)]
        t_pick = len(avail)//2
        fam = [sorted(R + [a for i in pk for a in cosets[i]])
               for pk in itertools.combinations(avail, t_pick)]
        if len(fam) < 2: continue
        L = [esym(S, s) for S in fam]
        r = len(fam[0]); pinned = 0
        for q in range(1, r+1):
            vals = {(round(x[q].real,7), round(x[q].imag,7)) for x in L}
            if len(vals) == 1: pinned = q
            else: break
        pred = (1 << c) - 1
        print(f"s={s:3d}  |T|=2^{c}={1<<c:2d}  |R|={extra}  r={r:3d}  |F|={len(fam):7d}"
              f"   pinned lambda_1..lambda_{pinned:<2d} (predicted q={pred:2d})"
              f"   {'OK' if pinned == pred else 'MISMATCH'}")
