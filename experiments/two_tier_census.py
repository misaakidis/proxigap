"""Two-tier census: base-field words, extension-field challenges.

Tests the subfield-aware benchmark of correction #3 (bridging_lemma.md B7)
at small scale, and probes the near-generator (large e2) regime.

Setting: B = F_17, F = F_289 = B[theta], theta^2 = 3 (non-residue mod 17).
Domain mu_16 = B^* (n = 16), k = 3, code C_F = RS[F, mu_16, 3] with subcode
C_B. Line: f1, f2 : mu_16 -> B (BASE-field words), challenge gam = g0 +
theta*g1 in F.

Decomposition [exact, 3 lines]: c = c0 + theta*c1 (c0, c1 in C_B) agrees
with f1 + gam*f2 at x iff (component-wise over the basis {1, theta}):
    c0(x) = f1(x) + g0*f2(x)   AND   c1(x) = g1*f2(x).
So for g1 != 0, writing v := c1/g1 in C_B: an extension-challenge cluster
is a pair (base-line cluster (g0, c0, S0), f2-list member (v, T_v)) with
shared set S0 cap T_v -- and as g1 ranges over B^*, c = (c0 - g0*v) +
gam*v is one AFFINE FAMILY with slope v in Lambda(C_B, ., f2): the B4
slopes made visible. Families are deduped by (u0, v) := (c0 - g0*v, v).

Benchmarks: A_B(t) = C(16,t)*17^(4-t), A_F(t) = C(16,t)*289^(4-t).
Base cutoff ~ t=8; extension cutoff ~ t=6.

PREDICTIONS (pre-registered):
 P1 random f2 (e2 small, m2 ~ 5): ZERO extension-challenge families with
    joint set >= 6 -- consistent with A_F(6) ~ 0.1.
 P2 planted-e2 f2 (= codeword u + 3 errors, T_u = 13, e2 = 10): extension
    families at t = 6 at A_B scale (order 10 >> A_F(6) ~ 0.1), some at
    t = 7 -- live demonstration that extension-challenge cluster counts
    track the SUBFIELD annealed benchmark, not the top-field one.
 P3 spot-check with genuine F_289 arithmetic: constructed family members
    agree with f1 + gam*f2 exactly on the predicted set.
 P4 base-challenge (g1 = 0) cluster counts match single-field expectations.
"""
import itertools
import random
from math import comb
random.seed(23)

p, n, k = 17, 16, 3
D = 3  # theta^2 = 3, a quadratic non-residue mod 17
g = 3  # primitive root mod 17; mu_16 = F_17^*
X = [pow(g, i, p) for i in range(n)]
assert len(set(X)) == n

CW = []
for c in itertools.product(range(p), repeat=k):
    CW.append(tuple((c[0] + c[1] * x + c[2] * x * x) % p for x in X))

def agrset(w1, w2):
    return frozenset(i for i in range(n) if w1[i] == w2[i])

def base_clusters(f1, f2, tmin):
    out = []
    for g0 in range(p):
        gw = [(f1[i] + g0 * f2[i]) % p for i in range(n)]
        for ci, cw in enumerate(CW):
            S = agrset(cw, gw)
            if len(S) >= tmin:
                out.append((g0, ci, S))
    return out

def f2_list(f2, tmin):
    out = []
    for ci, cw in enumerate(CW):
        T = agrset(cw, f2)
        if len(T) >= tmin:
            out.append((ci, T))
    return out

# ---- F_289 arithmetic for the P3 spot check ----
def fmul(a, b):
    return ((a[0] * b[0] + D * a[1] * b[1]) % p, (a[0] * b[1] + a[1] * b[0]) % p)

def fadd(a, b):
    return ((a[0] + b[0]) % p, (a[1] + b[1]) % p)

def spot_check(f1, f2, u0, v, g0, g1, S):
    ok = True
    for i in S:
        gam = (g0, g1)
        cval = fadd((CW[u0][i], 0), fmul(gam, (CW[v][i], 0)))
        wval = fadd((f1[i], 0), fmul(gam, (f2[i], 0)))
        ok &= (cval == wval)
    return ok

def census(tag, f1, f2):
    m2 = max(len(agrset(cw, f2)) for cw in CW)
    BC = base_clusters(f1, f2, 4)
    FL = f2_list(f2, 4)
    fams = {}   # (u0, v) -> max joint size
    for (g0, c0, S0) in BC:
        for (v, T) in FL:
            j = len(S0 & T)
            if j >= 4:
                u0 = tuple((CW[c0][i] - g0 * CW[v][i]) % p for i in range(n))
                key = (u0, v)
                if fams.get(key, 0) < j:
                    fams[key] = j
    base_per_t = {t: len({(g0, c0) for (g0, c0, S) in BC if len(S) >= t})
                  for t in range(4, 9)}
    print(f"{tag}: e2 = m2-k = {m2 - k}")
    print(f"  {'t':>3} {'A_B':>8} {'A_F':>8} {'base(g1=0)':>11} {'ext families':>13}")
    for t in range(4, 9):
        AB = comb(n, t) * p ** (4 - t)
        AF = comb(n, t) * (p * p) ** (4 - t)
        nf = sum(1 for j in fams.values() if j >= t)
        print(f"  {t:>3} {AB:>8.3g} {AF:>8.3g} {base_per_t[t]:>11} {nf:>13}")
    # P3 spot check on up to 3 largest families
    for (u0_vals, v), j in sorted(fams.items(), key=lambda kv: -kv[1])[:3]:
        u0i = CW.index(u0_vals) if u0_vals in CWset else None
        if u0i is None:
            raise AssertionError("family base point not a codeword")
        # reconstruct one witness pair to get the set
        S = None
        for (g0, c0, S0) in BC:
            for (vv, T) in FL:
                if vv == v and tuple((CW[c0][i] - g0 * CW[vv][i]) % p
                                     for i in range(n)) == u0_vals \
                        and len(S0 & T) == j:
                    S = S0 & T
                    g0w = g0
                    break
            if S is not None:
                break
        for g1 in (1, 5, 16):
            assert spot_check(f1, f2, u0i, v, g0w, g1, S), "P3 FAILED"
    return fams

CWset = {cw: i for i, cw in enumerate(CW)}
CWset = set(CW)
def rw():
    return [random.randrange(p) for _ in range(n)]

print("=== E1: random generator (P1) ===")
for i in range(3):
    census(f"rand.{i}", rw(), rw())

print("=== E2: planted-e2 generator (P2) ===")
for i in range(3):
    u = list(CW[random.randrange(len(CW))])
    f2p = u[:]
    for j in random.sample(range(n), 3):
        f2p[j] = (f2p[j] + random.randrange(1, p)) % p
    census(f"plant.{i}", rw(), f2p)
print("ALL CHECKS PASS (P3 asserted inline)")

print("=== E3: joint plant (P2', the correction-#3 phenomenon in vitro) ===")
# f2 = codeword u + 3 errors (T_u = 13); f1 planted so that a base cluster
# c* at g0*=7 has agreement set inside T_u of size 10: the resulting
# extension family sits at joint t = 10, where A_F(10) ~ 1e-11.
u = list(CW[random.randrange(len(CW))])
f2j = u[:]
errs = random.sample(range(n), 3)
for j in errs:
    f2j[j] = (f2j[j] + random.randrange(1, p)) % p
Tu = [i for i in range(n) if i not in errs]
Sstar = set(random.sample(Tu, 10))
cstar = CW[random.randrange(len(CW))]
f1j = [0] * n
for i in range(n):
    if i in Sstar:
        f1j[i] = (cstar[i] - 7 * f2j[i]) % p       # cluster at g0* = 7 on Sstar
    else:
        f1j[i] = random.randrange(p)
fams = census("joint", f1j, f2j)
top = max(fams.values())
AF10 = comb(n, 10) * (p * p) ** (4 - 10)
assert top >= 10, ("joint plant failed", top)
print(f"  top extension family: joint size {top}; A_F(10) = {AF10:.3g} "
      f"-> a structured family where the top-field benchmark predicts "
      f"~1e-11. Subfield/structured term is not optional.")

print("=== E4: controlled e2 dial (Track B / Nt_attack.md) ===")
# Dial: f2 = codeword + n_err errors (few errors ⇒ large e2), plus pure random.
# PREDICTION: ext families at t≥6 ~0 for random/small-e2; rise with e2.
print(f"  {'mode':>8} {'e2':>4} {'t5':>5} {'t6':>5} {'t7':>5}  (means over 5 draws)")

def e2_dial_row(label, make_f2, draws=5):
    acc = {5: 0.0, 6: 0.0, 7: 0.0}
    e2s = []
    for _ in range(draws):
        f2 = make_f2()
        m2 = max(len(agrset(cw, f2)) for cw in CW)
        e2s.append(m2 - k)
        f1 = rw()
        BC = base_clusters(f1, f2, 4)
        FL = f2_list(f2, 4)
        fams = {}
        for (g0, c0, S0) in BC:
            for (v, T) in FL:
                j = len(S0 & T)
                if j >= 4:
                    u0 = tuple((CW[c0][i] - g0 * CW[v][i]) % p for i in range(n))
                    key = (u0, v)
                    if fams.get(key, 0) < j:
                        fams[key] = j
        for t in (5, 6, 7):
            acc[t] += sum(1 for j in fams.values() if j >= t)
    e2_mean = sum(e2s) / len(e2s)
    print(f"  {label:>8} {e2_mean:>4.1f} {acc[5]/draws:>5.1f} "
          f"{acc[6]/draws:>5.1f} {acc[7]/draws:>5.1f}")

def plant_f2(n_err):
    def make():
        u = list(CW[random.randrange(len(CW))])
        f2 = u[:]
        if n_err:
            for j in random.sample(range(n), n_err):
                f2[j] = (f2[j] + random.randrange(1, p)) % p
        return f2
    return make

e2_dial_row("random", rw)
for n_err in (8, 6, 4, 3, 2, 1, 0):
    e2_dial_row(f"err{n_err}", plant_f2(n_err))
print("E4 done.")
