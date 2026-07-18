"""Exhaustive verification of the line dichotomy lemma at p=17.

Claims tested (notation of dichotomy_lemma.md; line g_gam = f0 + gam*f1):

L1 (pointwise): for codeword c, point x: {gam : c(x)=g_gam(x)} is empty,
   a single gam, or all of F; "all" iff f1(x)=0 and c(x)=f0(x).
C2 (profile): |S_gam(c)| = P(c) + spor_gam(c) with P(c)=#{x: f1(x)=0, c(x)=f0(x)},
   and sum_gam spor_gam(c) = #{x: f1(x)!=0}.
C3 (fold/S): S-point of member (q0,q1) at fiber y={x,-x} at challenge gam
   <=> exactly one of Phi_+(gam), Phi_-(gam) vanishes, where
   Phi_eps(gam) = c(eps*x) - f0(eps*x) - gam*f1(eps*x), c(eps*x)=q0(y)+eps*x*q1(y).
   Active set is <=2 challenges, or all-but-<=1 ("persistent"), and persistent
   <=> exactly one eps has f1(eps*x)=0 and c(eps*x)=f0(eps*x).
T4 (reduction): Pr_gam[|Lambda(delta,g_gam)| > |Lambda_pers(a-t)| + T]
   <= N_t * nmax / (t*T*q) with N_t = #codewords having a gam-cluster of
   >= t sporadic points, nmax = #{x: f1(x)!=0}.
"""
import itertools, random
random.seed(2026)
p = 17
F = list(range(p))

def find_musub(order):
    g = 3  # primitive root mod 17
    e = (p - 1) // order
    xs = sorted({pow(g, e * i, p) for i in range(order)})
    assert len(xs) == order
    return xs

# ---------- list version: domain = mu_8, k=3 ----------
D = find_musub(8)
n = len(D)
k = 3
codewords = []
for c in itertools.product(F, repeat=k):
    codewords.append([ (c[0] + c[1]*x + c[2]*x*x) % p for x in D ])

def check_list_version(f0, f1):
    Z = [i for i in range(n) if f1[i] == 0]
    for cw in codewords:
        P = sum(1 for i in Z if cw[i] == f0[i])
        spor_total = 0
        for gam in F:
            g = [(f0[i] + gam*f1[i]) % p for i in range(n)]
            agr = sum(1 for i in range(n) if cw[i] == g[i])
            spor = agr - sum(1 for i in Z if cw[i] == f0[i])
            assert spor >= 0
            spor_total += spor
        # C2: total sporadic incidences = #{x : f1(x) != 0 } exactly? Each
        # such x contributes exactly one gam (unique solve). So yes:
        assert spor_total == n - len(Z), (spor_total, n - len(Z))
        # L1 pointwise
        for i in range(n):
            act = [gam for gam in F if cw[i] == (f0[i] + gam*f1[i]) % p]
            if f1[i] != 0:
                assert len(act) == 1
            else:
                assert len(act) in (0, p)
                assert (len(act) == p) == (cw[i] == f0[i])
    # T4 for a grid of (delta,t,T)
    for a in (5, 6, 7):
        for t in (2, 3, 4):
            for T in (1, 2):
                pers_thresh = a - t
                Z = [i for i in range(n) if f1[i] == 0]
                def Pc(cw): return sum(1 for i in Z if cw[i] == f0[i])
                pers = [cw for cw in codewords if Pc(cw) >= pers_thresh]
                lam_sizes, Nt_set = [], set()
                for gam in F:
                    g = [(f0[i] + gam*f1[i]) % p for i in range(n)]
                    lam = 0
                    for ci, cw in enumerate(codewords):
                        agr = sum(1 for i in range(n) if cw[i] == g[i])
                        if agr >= a: lam += 1
                        spor = agr - Pc(cw)
                        if spor >= t: Nt_set.add(ci)
                    lam_sizes.append(lam)
                lhs = sum(1 for L in lam_sizes if L > len(pers) + T) / p
                rhs = len(Nt_set) * (n - len(Z)) / (t * T * p)
                assert lhs <= rhs + 1e-12, (a, t, T, lhs, rhs)

# ---------- fold version: mu_8 -> mu_4, m=3 (q0 in P_<2, q1 in P_<1) ----------
Dbig = find_musub(8)
inv2 = pow(2, p-2, p)
pairs = []  # (x, -x, y)
seen = set()
for x in Dbig:
    if x in seen: continue
    mx = (-x) % p
    seen.add(x); seen.add(mx)
    pairs.append((x, mx, (x*x) % p))
assert len(pairs) == 4

def split(w):  # w : dict x -> val on mu_8; returns fe, fo on y's
    fe, fo = {}, {}
    for x, mx, y in pairs:
        fe[y] = ((w[x] + w[mx]) * inv2) % p
        fo[y] = ((w[x] - w[mx]) * inv2 * pow(x, p-2, p)) % p
    return fe, fo

def check_fold_version(f0, f1):
    f0e, f0o = split(f0); f1e, f1o = split(f1)
    for a0, a1, b0 in itertools.product(F, repeat=3):
        for x, mx, y in pairs:
            q0y = (a0 + a1*y) % p
            cx  = (q0y + x*b0) % p    # c(x)
            cmx = (q0y + mx*b0) % p   # c(-x)
            active = []
            for gam in F:
                ge = (f0e[y] + gam*f1e[y]) % p
                go = (f0o[y] + gam*f1o[y]) % p
                A = (q0y - ge) % p
                B = (b0 - go) % p
                spt = (A*A - y*B*B) % p == 0 and not (A == 0 and B == 0)
                # C3 factorization: exactly one of Phi+ , Phi- vanishes
                Phip = (cx - f0[x] - gam*f1[x]) % p
                Phim = (cmx - f0[mx] - gam*f1[mx]) % p
                assert spt == ((Phip == 0) != (Phim == 0)), "factorization fails"
                if spt: active.append(gam)
            na = len(active)
            assert na <= 2 or na >= p - 1, (na,)
            pers_p = (f1[x] == 0 and cx == f0[x])
            pers_m = (f1[mx] == 0 and cmx == f0[mx])
            assert (na >= p - 1) == (pers_p != pers_m), "persistent charact. fails"

def rand_word(dom): return {x: random.randrange(p) for x in dom}
def rand_list_word(): return [random.randrange(p) for _ in range(n)]

trials_list = [ (rand_list_word(), rand_list_word()) for _ in range(12) ]
# specials: f1 with planted zeros; f1 = 3*f0 (scalar); f1 = 0
f0s = rand_list_word()
f1z = rand_list_word(); f1z[0] = f1z[3] = f1z[5] = 0
trials_list += [ (f0s, f1z), (f0s, [(3*v) % p for v in f0s]), (f0s, [0]*n) ]
for f0, f1 in trials_list:
    check_list_version(f0, f1)
print("list version: L1/C2/T4 pass on", len(trials_list), "lines")

trials_fold = [ (rand_word(Dbig), rand_word(Dbig)) for _ in range(6) ]
f0w = rand_word(Dbig)
f1w = rand_word(Dbig); f1w[Dbig[0]] = 0; f1w[(-Dbig[2]) % p] = 0
ev = rand_word(Dbig)
evw = {x: ev[min(x, (-x) % p)] for x in Dbig}   # even word: w(-x)=w(x)
trials_fold += [ (f0w, f1w), (f0w, {x: (3*f0w[x]) % p for x in Dbig}), (f0w, evw) ]
for f0, f1 in trials_fold:
    check_fold_version(f0, f1)
print("fold version: C3 factorization + persistent characterization pass on",
      len(trials_fold), "lines x 4913 members x 4 fibers x 17 challenges")
print("ALL PASS")
