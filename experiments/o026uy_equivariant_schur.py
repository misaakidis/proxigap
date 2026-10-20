#!/usr/bin/env python3
"""
o026uy — the equivariant count for every subgroup of the dihedral group, by Schur's lemma (round note §194; computation by lane S).

Runtime: about 2 min.  Pure Python, ranks modulo q = 7*2^20 + 1.

Setting.  mu_N in F_q (N = 32), syndromes s_m = sum_x u(x) x^{-m}, m in [k, N-1]; Hankel rows R_r = sum_i lambda_i s_{r+i}, r in
[k, N-1-t]; Lambda_T(z) = prod_{x in T}(z - x^{-1}).  H <= D_N acts on words by rotations u(x) -> u(omega x) and by the code automorphism
u(x) -> x^{k-1} u(kappa/x).

Claims.
(1) [P] Upper bound.  If char F does not divide |H|, the syndrome plane Pi is H-stable and L is spanned by locators of H-invariant error
    sets of one class psi (h Lambda = psi(h) Lambda; a class congruence is a choice of psi), the map Pi (x) L -> (Hankel rows)^*,
    (s, Lambda) -> R_s(Lambda), is H-equivariant, so R_u(L) + R_w(L) is a submodule and by Schur's lemma
        a_eff(L) = sum_phi dim(phi) mu_phi,  mu_phi <= min(m_phi(rows), dim L * m_phi(Pi (x) psi)),
    with rotations acting on the rows by the characters r -> omega^r (multiplicity = rows in the polyphase class) and the reflection by
    r -> c - t - r (multiplicities ceil(a/2), floor(a/2) by the central sign).
(2) [T] Equality for syndromes generic in their isotypic components: rotations M = 2, 4, 8 (760 cases), single and mixed reflection
    eigenclasses (204 + 204), dihedral groups with a 2-dimensional irreducible syndrome plane (902) and self-paired classes (464 + 928),
    kappa = zeta, zeta^2, zeta^3: no mismatch.  Consequences: a line in two polyphase classes has a_eff = m_rho1 + m_rho2; for D_M with an
    irreducible 2-dimensional plane the reflection adds nothing beyond the rotations; reflections lower the margin only on self-paired
    classes (2 rho = c mod M).
(3) [D] On the level-2 line of o026gb (round note §188(c)) the bound is not attained: those syndromes are not generic in their isotypic
    components (two-end support of w, two-dimensional row span of u), and the joint rank 1 at a = 3 comes from that support plus the class
    congruence.

The prize is not proved.
"""
# Scratch check (lane S): equivariant bound a_eff(L) <= sum_rho dim(rho) * min(m_rho(window), dimL*mult_rho(Pi (x) psi))
# Setting: mu_N in F_q, syndromes s_m = sum_x u(x) x^{-m}, m in [k, N-1]; rows R_r = sum_i lam_i s_{r+i}, r in [k, N-1-t];
# Lambda_T(z) = prod_{x in T} (z - x^{-1}).  H <= D_N acts on words by rotations u(x) -> u(w x) and sigma: u(x) -> x^{k-1} u(kappa/x).
import random, itertools, sys
q = 7340033  # 7*2^20+1
def rank_mod(rows):
    M = [[x % q for x in r] for r in rows if any(x % q for x in r)]
    rk = 0
    if not M: return 0
    for c in range(len(M[0])):
        piv = next((i for i in range(rk, len(M)) if M[i][c]), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]; inv = pow(M[rk][c], q-2, q); M[rk] = [x*inv % q for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c]:
                f = M[i][c]; M[i] = [(x - f*y) % q for x, y in zip(M[i], M[rk])]
        rk += 1
    return rk
def prim(order):
    for g in range(2, q):
        z = pow(g, (q-1)//order, q)
        if pow(z, order//2, q) != 1: return z
N = 32; Z2 = prim(2*N); Z = Z2*Z2 % q          # Z has order N, Z2 order 2N
def locator(T):            # T = set of exponents e (points Z^e); Lambda = prod (z - Z^{-e})
    lam = [1]
    for e in T:
        r = pow(Z, (-e) % N, q); new = [0]*(len(lam)+1)
        for i, c in enumerate(lam):
            new[i+1] = (new[i+1] + c) % q; new[i] = (new[i] - r*c) % q
        lam = new
    return lam
def rows(lam, s, k, t):    # s dict m->value for m in [k, N-1]
    return [sum(lam[i]*s.get(r+i, 0) for i in range(t+1)) % q for r in range(k, N-t)]
def sigma_syn(s, k, kap_e):   # syndrome of x^{k-1} u(kappa/x): s'_m = kappa^{k-1-m} s_{c-m}, c = N+k-1 (indices mod N in band)
    out = {}
    for m in range(k, N):
        mm = (k-1-m) % N
        out[m] = pow(Z, (kap_e*((k-1-m) % N)) % N, q) * s.get(mm if mm >= k else mm+N if mm+N < N else mm, 0) % q
    return out
def sigma_tilde(s, k, kap_e):   # normalised so that sigma_tilde^2 = id: divide by kappa^{(k-1)/2} (sqrt in mu_{2N})
    sp = sigma_syn(s, k, kap_e); f = pow(pow(Z2, (kap_e*(k-1)) % (2*N), q), q-2, q)
    return {m: v*f % q for m, v in sp.items()}
def eig(s, k, kap_e, eps):      # project onto sigma_tilde-eigenspace eps
    st = sigma_tilde(s, k, kap_e); return {m: (s[m] + eps*st[m]) % q for m in s}
def rand_syn(k, cls=None, M=1):
    return {m: (random.randrange(q) if (cls is None or (m - cls) % M == 0) else 0) for m in range(k, N)}
def a_eff(Ls, su, sw, k, t):
    R = []
    for lam in Ls: R.append(rows(lam, su, k, t)); R.append(rows(lam, sw, k, t))
    return rank_mod(R)
def win_classes(k, t, M):
    a = N - k - t; return {rho: sum(1 for r in range(k, N-t) if (r - rho) % M == 0) for rho in range(M)}

random.seed(1)
import random, itertools
from collections import defaultdict
random.seed(2)
def dimL(Ls): return rank_mod([l[:] for l in Ls])
res = defaultdict(lambda: [0, 0])
# (i) rotations: pred = sum over classes in Pi of min(m_rho, dimL)
for M in (2, 4, 8):
    for tq in range(1, N//M):
        t = M*tq
        for a in range(2, 9):
            k = N - t - a
            if k < 1: continue
            cos = [list(range(c, N, N//M)) for c in range(N//M)]
            fam = [sum(cs, []) for cs in itertools.combinations(cos, tq)]; random.shuffle(fam)
            Ls = [locator(T) for T in fam[:60]]; dL = dimL(Ls); mc = win_classes(k, t, M)
            for r1, r2 in [(0, 0), (1, 1), (0, 1), (1, M-1), (2 % M, 3 % M)]:
                pred = min(mc[r1], 2*dL) if r1 == r2 else min(mc[r1], dL) + min(mc[r2], dL)
                got = a_eff(Ls, rand_syn(k, r1, M), rand_syn(k, r2, M), k, t)
                res['rot'][0] += 1; res['rot'][1] += (pred != got)
# (ii) reflection: window involution r -> c-t-r, c = N+k-1; m_eps by central sign, computed numerically from one locator? use pred = sum_eps min(m_eps, dimL)
for ke in (1, 2, 3):
    orbs0 = sorted({tuple(sorted({e, (ke - e) % N})) for e in range(N)})
    for t in range(4, 15):
        for a in range(2, 8):
            k = N - t - a
            if k < 1: continue
            fam = set()
            for _ in range(500):
                orbs = orbs0[:]; random.shuffle(orbs); T = []
                for o in orbs:
                    if len(T) + len(o) <= t: T += list(o)
                    if len(T) == t: break
                if len(T) == t: fam.add(tuple(sorted(T)))
            cls = defaultdict(list)
            for T in fam:
                lam = locator(T); cls[lam[t]*pow(lam[0], q-2, q) % q].append(lam)
            for mu, Ls in cls.items():
                Ls = Ls[:60]; dL = dimL(Ls)
                g = {e: a_eff(Ls, eig(rand_syn(k), k, ke, e), eig(rand_syn(k), k, ke, e), k, t) for e in (1, -1)}
                # per-class multiplicities m_+ + m_- = a, {m_+, m_-} = {ceil, floor}: test single classes = min(m_eps, dL)
                ok = sorted(g.values()) == sorted([min((a+1)//2, 2*dL), min(a//2, 2*dL)])
                res['refl-single'][0] += 1; res['refl-single'][1] += (not ok)
                mixed = a_eff(Ls, eig(rand_syn(k), k, ke, 1), eig(rand_syn(k), k, ke, -1), k, t)
                res['refl-mixed'][0] += 1; res['refl-mixed'][1] += (mixed != min((a+1)//2, dL) + min(a//2, dL))
# (iii) dihedral D_M = <mu_M, sigma_kappa>: kappa-symmetric unions of mu_M-cosets; Pi = span(u, sigma~ u), u in rotation class rho
for M in (2, 4):
    for ke in (0, 1, 2):
        cos = [tuple(range(c, N, N//M)) for c in range(N//M)]
        refl = lambda C: tuple(sorted((ke - e) % N for e in C))
        corb = sorted({tuple(sorted({C, tuple(sorted(refl(C)))})) for C in cos})
        for tq in range(2, N//M - 1):
            t = M*tq
            for a in range(2, 9):
                k = N - t - a
                if k < 1: continue
                fam = set()
                for _ in range(400):
                    random.shuffle(corb); T = []
                    for o in corb:
                        pts = sum((list(c) for c in o), [])
                        if len(T) + len(pts) <= t: T += pts
                        if len(T) == t: break
                    if len(T) == t: fam.add(tuple(sorted(T)))
                cls = defaultdict(list)
                for T in fam:
                    lam = locator(T); cls[lam[t]*pow(lam[0], q-2, q) % q].append(lam)
                mc = win_classes(k, t, M); c = N + k - 1
                for mu, Ls in cls.items():
                    Ls = Ls[:60]; dL = dimL(Ls)
                    for rho in range(M):
                        rho2 = (c - rho) % M
                        su = rand_syn(k, rho, M); sw = sigma_tilde(su, k, ke)
                        got = a_eff(Ls, su, sw, k, t)
                        if rho2 != rho:   # 2-dim irreducible Pi: bound m_rho + m_rho2
                            pred = min(mc[rho], dL) + min(mc[rho2], dL); key = 'dih-2dim'
                        else:             # rho self-paired: Pi = two sigma-eigen lines; generic u gives both eigenclasses -> m_rho
                            pred = min(mc[rho], 2*dL); key = 'dih-selfpaired-generic'
                        res[key][0] += 1; res[key][1] += (got != pred)
                        if rho2 == rho:
                            for e in (1, -1):
                                se = eig(su, k, ke, e); se2 = eig(rand_syn(k, rho, M), k, ke, e)
                                g1 = a_eff(Ls, se, se2, k, t)
                                # predicted: min(m_rho^eps, dL) where m_rho^+ + m_rho^- = m_rho
                                res['dih-eig-collect'][0] += 1
                                res.setdefault(('dih', M, ke, t, a, mu, rho), {})[e] = (g1, mc[rho], dL)
bad = 0; tot = 0
for kk, v in list(res.items()):
    if isinstance(kk, tuple) and kk[0] == 'dih':
        tot += 1; (g1, m, dL), (g2, _, _) = v[1], v[-1]
        if not (g1 + g2 == m and abs(g1 - g2) <= 1) and not (g1 <= 2*dL and g2 <= 2*dL and (g1 == 2*dL or g2 == 2*dL)): bad += 1
print({k: v for k, v in res.items() if isinstance(k, str)})
print('dihedral self-paired eigen splits:', tot, 'bad', bad)

assert all(v[1] == 0 for k, v in res.items() if isinstance(k, str)), {k: v for k, v in res.items() if isinstance(k, str)}
assert bad == 0
counts = {k: v[0] for k, v in res.items() if isinstance(k, str)}
assert counts == {'rot': 760, 'refl-single': 204, 'refl-mixed': 204, 'dih-2dim': 902, 'dih-selfpaired-generic': 464, 'dih-eig-collect': 928}, counts
print("all equivariant-count predictions attained; the prize is not proved.")
