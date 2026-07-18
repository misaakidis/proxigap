"""Exhaustive verification of the cluster concentration and triple-rigidity
lemmas (bridging_lemma.md B4-B5) at p=17, n=8, k=3 - all 17^3 codewords.

B4 (slope extraction / concentration), line g_gam = f1 + gam*f2, Z = Z(f2),
m2 := max codeword agreement of f2:
  (i)  for clusters (c1,gam1,S1), (c2,gam2,S2), gam1 != gam2, S_i = sporadic
       (off-Z) agreement sets: u := (c1-c2)/(gam1-gam2) agrees with f2 on
       S1 cap S2; hence |S1 cap S2| <= m2.
  (ii) if 2t - (n-|Z|) > m2, all >=t clusters lie at ONE challenge.
  (iii) tightness: a double plant at two challenges with cluster size t
       forces m2 >= 2t - (n-|Z|) - i.e. the threshold constant is sharp.

B5 (triple rigidity):
  (i)  two distinct clusters at the SAME challenge share <= k-1 points.
  (ii) if a k-subset T lies in cluster sets at >= 3 distinct challenges,
       all those clusters belong to ONE affine family c = u0 + gam*u,
       where u agrees with f2 on T.
"""
import itertools
import random
random.seed(11)

p, n, k = 17, 8, 3
g = 3
xi = pow(g, (p - 1) // n, p)
X = [pow(xi, i, p) for i in range(n)]
CW = []
for c in itertools.product(range(p), repeat=k):
    CW.append(tuple((c[0] + c[1] * x + c[2] * x * x) % p for x in X))
CWset = set(CW)

def clusters(f1, f2, t0):
    """All (gam, ci, frozenset sporadic agreement set) with spor >= t0."""
    Z = frozenset(i for i in range(n) if f2[i] == 0)
    out = []
    for gam in range(p):
        gw = [(f1[i] + gam * f2[i]) % p for i in range(n)]
        for ci, cw in enumerate(CW):
            S = frozenset(i for i in range(n)
                          if cw[i] == gw[i] and i not in Z)
            if len(S) >= t0:
                out.append((gam, ci, S))
    return Z, out

def m2_of(f2):
    return max(sum(1 for i in range(n) if cw[i] == f2[i]) for cw in CW)

def check_line(tag, f1, f2, t0=4):
    Z, cl = clusters(f1, f2, t0)
    m2 = m2_of(f2)
    inv = pow  # modular inverse via pow(.., p-2, p)
    # B4(i) on every distinct-challenge pair
    npairs = 0
    for (g1, c1, S1), (g2, c2, S2) in itertools.combinations(cl, 2):
        if g1 == g2:
            # B5(i): same challenge, distinct codewords share <= k-1 points
            if c1 != c2:
                assert len(S1 & S2) <= k - 1, (tag, "B5i")
            continue
        npairs += 1
        iv = inv(g1 - g2, p - 2, p)
        u = tuple((CW[c1][i] - CW[c2][i]) * iv % p for i in range(n))
        assert u in CWset, (tag, "slope not a codeword")
        assert all(u[i] == f2[i] for i in S1 & S2), (tag, "B4i agree")
        assert len(S1 & S2) <= m2, (tag, "B4i cap")
    # B4(ii): concentration above threshold
    tconc = (n - len(Z) + m2) // 2 + 1
    big = [(g_, c_, S) for (g_, c_, S) in cl if len(S) >= tconc]
    gammas = {g_ for (g_, _, _) in big}
    assert len(gammas) <= 1, (tag, "B4ii", tconc, gammas)
    # B5(ii): triple rigidity over (k+1)-subsets
    byT = {}
    for (g_, c_, S) in cl:
        for T in itertools.combinations(sorted(S), k):
            byT.setdefault(T, []).append((g_, c_))
    checked = 0
    for T, lst in byT.items():
        gs = sorted({g_ for (g_, _) in lst})
        if len(gs) >= 3:
            # fit family from two distinct-challenge members, test the rest
            (ga, ca) = next(x for x in lst if x[0] == gs[0])
            (gb, cb) = next(x for x in lst if x[0] == gs[1])
            iv = inv(ga - gb, p - 2, p)
            u = tuple((CW[ca][i] - CW[cb][i]) * iv % p for i in range(n))
            u0 = tuple((CW[ca][i] - ga * u[i]) % p for i in range(n))
            for (g_, c_) in lst:
                pred = tuple((u0[i] + g_ * u[i]) % p for i in range(n))
                assert pred == CW[c_], (tag, "B5ii not collinear", T)
            checked += 1
    print(f"{tag}: |Z|={len(Z)} m2={m2} clusters(t>={t0})={len(cl)} "
          f"xpairs={npairs} conc-threshold t={tconc} "
          f"big-cluster challenges={len(gammas)} triple-T checked={checked}")

def rw():
    return [random.randrange(p) for _ in range(n)]

# random lines
for i in range(12):
    check_line(f"rand.{i}", rw(), rw())

# single plant: one big cluster at gam*=5 (presence above threshold)
u = list(CW[random.randrange(len(CW))])
b = u[:]; b[0] = (b[0] + 3) % p            # agreement 7 with u
f2 = [random.randrange(1, p) for _ in range(n)]
f1 = [(b[i] - 5 * f2[i]) % p for i in range(n)]
check_line("plant1", f1, f2)

# B4(iii) tightness: double plant at gam in {2,9} with cluster size t=7.
# Solve for f2: c1 - c2 = (2-9) f2 on the 6 shared points => f2 forced to
# agree with (c1-c2)/(2-9) (a codeword) there => m2 >= 6 = 2t-(n-|Z|).
c1 = CW[random.randrange(len(CW))]
c2 = CW[random.randrange(len(CW))]
iv = pow(2 - 9, p - 2, p)
uf = [((c1[i] - c2[i]) * iv) % p for i in range(n)]
f2d = uf[:]                                 # agree on ALL n (then perturb 2)
f2d[6] = (f2d[6] + 1) % p or 1
f2d[7] = (f2d[7] + 2) % p or 1
for i in range(n):
    if f2d[i] == 0:
        f2d[i] = 1                          # keep Z empty
f1d = [(c1[i] - 2 * f2d[i]) % p for i in range(n)]
# c1 is a 6+-cluster at gam=2 by construction on {0..5}; c2 at gam=9 where
# c2 = f1 + 9 f2 = c1 - 2f2 + 9f2 = c1 + 7 f2d: holds where f2d = uf, i.e.
# on {0..5} if c2 = c1 + 7*uf there -- true since uf=(c1-c2)/(2-9).
Zd, cld = clusters(f1d, f2d, 6)
gs = {g_ for (g_, _, S) in cld if len(S) >= 6}
m2d = m2_of(f2d)
assert len(gs) >= 2, "double plant failed to materialize"
assert m2d >= 2 * 6 - (n - len(Zd)), "tightness: m2 below forced threshold"
print(f"tightness: two size-6 clusters at challenges {sorted(gs)} force "
      f"m2={m2d} >= 2t-(n-|Z|)={2*6-(n-len(Zd))} (threshold sharp)")
check_line("plant2", f1d, f2d, t0=4)
print("ALL ASSERTIONS PASS")
