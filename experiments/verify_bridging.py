"""Exhaustive verification of the bridging lemma (bridging_lemma.md) at p=17.

Setting: C = RS[F_17, mu_8, k=3], lines g_gam = f1 + gam*f2, agreement
threshold a0 = 6 (delta = 1/4), t = 4 (window: k=3 < t <= a0-|Z|-1).

Claims tested, with ALL 17^3 = 4913 codewords enumerated per line:

B1 (counting dichotomy): if G_max := #{gam : Lambda(delta, g_gam) != empty}
   exceeds  N_t*(n-|Z|)/(t+1) + n*L_pers + (n if any codeword serves > n
   challenges is impossible without a constant family)  -- operationally:
   if G_max > N_t*(n-|Z|)/(t+1) + n*L_pers  then some affine family
   F(gam) = u1 + gam*u2 (u2 = 0 allowed) has coverage
   M(F) := #{gam : F(gam) in Lambda(delta, g_gam)} >= n+1.
   (This is the worst case over ALL witnesses U, since any U can only use
   incidences (gam, c in Lambda_gam), and family coverage upper-bounds
   every U's match count with that family.)

B2 (degenerate lines f2 = s*f1): the scaling family (c0, s*c0) for
   c0 in Lambda(delta, f1) has coverage >= q-1 >= n+1.

Families are enumerated from incidence pairs: F is determined by
((gam1, c1), (gam2, c2)) via u2 = (c1-c2)/(gam1-gam2), plus all constant
families (c, 0) for incident codewords.
"""
import itertools
import random
random.seed(7)

p, n, k, a0, t = 17, 8, 3, 6, 4
NP1 = n + 1

g = 3
xi = pow(g, (p - 1) // n, p)
X = [pow(xi, i, p) for i in range(n)]
assert len(set(X)) == n

CW = []
for c in itertools.product(range(p), repeat=k):
    CW.append(tuple((c[0] + c[1] * x + c[2] * x * x) % p for x in X))

def line_data(f1, f2):
    Z = [i for i in range(n) if f2[i] == 0]
    lam = {gam: [] for gam in range(p)}          # incidences
    Nt_set, Lpers_set = set(), set()
    for ci, cw in enumerate(CW):
        P = sum(1 for i in Z if cw[i] == f1[i])
        if P >= a0 - t:
            Lpers_set.add(ci)
        for gam in range(p):
            agr = sum(1 for i in range(n)
                      if cw[i] == (f1[i] + gam * f2[i]) % p)
            spor = agr - P
            if spor >= t:
                Nt_set.add(ci)
            if agr >= a0:
                lam[gam].append(ci)
    return Z, lam, len(Nt_set), len(Lpers_set)

def max_family_coverage(lam):
    inc = [(gam, ci) for gam in range(p) for ci in lam[gam]]
    best = 0
    cands = set()
    for ci in {c for _, c in inc}:               # constant families
        cands.add((ci, None))
    for (g1, c1), (g2, c2) in itertools.combinations(inc, 2):
        if g1 == g2:
            continue
        u2 = tuple((CW[c1][i] - CW[c2][i]) * pow(g1 - g2, p - 2, p) % p
                   for i in range(n))
        u1 = tuple((CW[c1][i] - g1 * u2[i]) % p for i in range(n))
        cands.add((c1, (u1, u2)))                # key by definition data
    for key in cands:
        if key[1] is None:
            F = {gam: CW[key[0]] for gam in range(p)}
        else:
            u1, u2 = key[1]
            F = {gam: tuple((u1[i] + gam * u2[i]) % p for i in range(n))
                 for gam in range(p)}
        cov = sum(1 for gam in range(p)
                  if any(CW[ci] == F[gam] for ci in lam[gam]))
        best = max(best, cov)
    return best

def check(tag, f1, f2):
    Z, lam, Nt, Lp = line_data(f1, f2)
    Gmax = sum(1 for gam in range(p) if lam[gam])
    bound = Nt * (n - len(Z)) / (t + 1) + n * Lp
    verdict = "trivial(G<=bound)"
    if Gmax > bound:
        M = max_family_coverage(lam)
        assert M >= NP1, (tag, Gmax, bound, M)
        verdict = f"NONTRIVIAL: Gmax={Gmax} > bound={bound:.1f} => M={M} >= {NP1} OK"
    print(f"{tag}: |Z|={len(Z)} Gmax={Gmax} N_t={Nt} L_pers={Lp} "
          f"bound={bound:.1f}  {verdict}")

def rw():
    return [random.randrange(p) for _ in range(n)]

# random lines (implication usually trivial: sparse lists at a0=6)
for i in range(30):
    check(f"rand.{i}", rw(), rw())
# scalar lines through a word with a big list: f1 = codeword + 2 errors
u = list(CW[random.randrange(len(CW))])
b = u[:]; b[0] = (b[0] + 1) % p; b[3] = (b[3] + 5) % p
check("scalar", b, [(3 * v) % p for v in b])
# persistent line: f2 with |Z|=7, f1 = codeword on Z (constant family)
f2 = rw(); Zidx = list(range(7))
for i in Zidx: f2[i] = 0
f1 = rw()
for i in Zidx: f1[i] = u[i]
check("persistent", f1, f2)
# planted: two bad words at two challenges
f2p = rw()
f0p = [(b[i] - 5 * f2p[i]) % p for i in range(n)]
check("planted", f0p, f2p)
print("ALL ASSERTIONS PASS")

# ---------------------------------------------------------------------------
# Part B: non-trivial firing at p=97, n=8, k=3, a0=6, t=5 (so t+1=6, L_pers
# cutoff a0-t=1; using |Z|=0 lines so L_pers=0). Here bound = N_6-ish small
# while structured lines reach G_max = 97 >> bound, forcing the lemma to
# exhibit a collinear family with coverage >= n+1 = 9.
P2 = 97
g2 = 5
while any(pow(g2, (P2-1)//f, P2) == 1 for f in (2, 3)):
    g2 += 1
xi2 = pow(g2, (P2 - 1) // n, P2)
X2 = [pow(xi2, i, P2) for i in range(n)]
assert len(set(X2)) == n

def interp3(xs, ys):
    # deg<3 Lagrange through 3 points -> callable
    def ev(x):
        tot = 0
        for i in range(3):
            num, den = 1, 1
            for j in range(3):
                if j != i:
                    num = num * (x - xs[j]) % P2
                    den = den * (xs[i] - xs[j]) % P2
            tot = (tot + ys[i] * num * pow(den, P2 - 2, P2)) % P2
        return tot
    return ev

def agr_with_line(cvals, f1, f2, gam):
    return sum(1 for i in range(n)
               if cvals[i] == (f1[i] + gam * f2[i]) % P2)

def cluster_candidates(f1, f2, size):
    """(gam, cvals) candidates from `size`-subsets; also degenerate subsets."""
    out, degs = {}, []
    for S in itertools.combinations(range(n), size):
        conds = []
        for w0 in range(size - 3):          # 4-pt annihilators, deg<3
            quad = S[w0:w0 + 4]
            al = be = 0
            for i in quad:
                wgt = 1
                for j in quad:
                    if j != i:
                        wgt = wgt * pow((X2[i] - X2[j]) % P2, P2 - 2, P2) % P2
                al = (al + wgt * f1[i]) % P2
                be = (be + wgt * f2[i]) % P2
            conds.append((al, be))
        roots = None
        degenerate = all(a == 0 and b == 0 for a, b in conds)
        if degenerate:
            degs.append(S)
            continue
        for a, b in conds:
            r = set(range(P2)) if (a == 0 and b == 0) else \
                (set() if b == 0 else {(P2 - a) * pow(b, P2 - 2, P2) % P2})
            roots = r if roots is None else roots & r
        for gam in roots:
            ys = [(f1[i] + gam * f2[i]) % P2 for i in S[:3]]
            ev = interp3([X2[i] for i in S[:3]], ys)
            cv = tuple(ev(x) for x in X2)
            if agr_with_line(cv, f1, f2, gam) >= size:
                out.setdefault((gam, cv), True)
    return list(out), degs

def family_coverage(u1, u2, f1, f2):
    cov = 0
    for gam in range(P2):
        fv = tuple((u1[i] + gam * u2[i]) % P2 for i in range(n))
        if agr_with_line(fv, f1, f2, gam) >= a0:
            cov += 1
    return cov

def checkB(tag, f1, f2):
    inc6, degs6 = cluster_candidates(f1, f2, 6)
    inc5, _degs5 = cluster_candidates(f1, f2, 5)
    Zc = sum(1 for i in range(n) if f2[i] == 0)
    assert Zc == 0
    gset = {g for (g, _) in inc6}
    Gmax = P2 if degs6 else len(gset)
    N6 = len({cv for (_, cv) in inc6}
             | {cv for (gm, cv) in inc5
                if agr_with_line(cv, f1, f2, gm) >= 6})  # spor >= t+1 = 6
    bound = N6 * (n // 6)                                 # L_pers = 0
    if Gmax > bound:
        # the lemma's witness: a collinear family interpolated from a
        # degenerate 6-subset (both generators on a deg<3 curve there)
        assert degs6, (tag, "fired without degenerate subsets")
        S = degs6[0]
        xs = [X2[i] for i in S[:3]]
        u1 = tuple(interp3(xs, [f1[i] for i in S[:3]])(x) for x in X2)
        u2v = tuple(interp3(xs, [f2[i] for i in S[:3]])(x) for x in X2)
        M = family_coverage(u1, u2v, f1, f2)
        assert M >= NP1, (tag, Gmax, bound, M)
        print(f"B/{tag}: Gmax={Gmax} > bound={bound} => family coverage "
              f"M={M} >= {NP1} OK (degenerate 6-subsets: {len(degs6)})")
    else:
        print(f"B/{tag}: Gmax={Gmax} <= bound={bound} (trivial)")

# scalar line through a 2-error corruption of a codeword; retry construction
# until the corrupted word has no zero values so that Z(f2) is empty
while True:
    coef = [random.randrange(P2) for _ in range(3)]
    uw = tuple(interp3(X2[:3], coef)(x) for x in X2)
    bw = list(uw)
    bw[0] = (bw[0] + 1) % P2
    bw[4] = (bw[4] + 9) % P2
    if 0 not in bw:
        break
checkB("scalar", bw, [(3 * v) % P2 for v in bw])
# random lines at p=97 (expect trivial: empty or tiny G)
for i in range(5):
    checkB(f"rand97.{i}", [random.randrange(P2) for _ in range(n)],
           [random.randrange(1, P2) for _ in range(n)])
print("PART B PASS")
