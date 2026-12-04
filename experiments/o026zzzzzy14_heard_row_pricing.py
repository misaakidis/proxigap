"""Round note §378: heard-row classes and the pricing lemma for every line (about twenty seconds).

Setting (§376): line (u, v), Hankel pencil H(γ) = H_u + γH_v (a × (t+1)), witnesses = split locators Λ with
H(γ)Λ = 0, H_vΛ ≠ 0.  Label level: Φ ⊂ F[z]_{≤m} (common core removed), multiplier space F[z]_{<c}, a hyperplane
B = ker ψ, ν(Φ, B) = dim(Φ·F_{<c}) − dim(Φ·B) (ν ≥ 2 is needed for two colours).
Claims.
 (a) [P] Classes: every witness has a heard row ψ = [H_vΛ]; on Φ_ψ the pencil has rank ≤ 1 and the colour is a
     ratio of two linear forms.  Checked on real lines at n = 16, rung 2: the orbit pencil is one class (502
     colours, codim 1), curved antipodal lines one class (56 colours, codim 3), random prescribed lines singletons.
 (b) [P] Pricing lemma: codim Φ ≤ c − 2 ⇒ ν ≤ 1, for every hyperplane B.  Fold-hull version: for Φ ⊂ R·F[g]_{≤m},
     g any polynomial of degree M, ν ≥ 2 forces codim ≥ max_{r ∈ supp ψ} c_r − 1 ≥ ⌊a/M⌋ − 1.  Random tests: no
     violation; codim c − 1 attains ν = 2 (sharp).
 (c) [P] Rank-R lemma: classes ψ_1..ψ_R with ρ = dim span ψ_i and Φ = ΣΦ_i; codim Φ ≤ c − ρ − 1 ⇒ no class is rich.
     Hence ρ − 1 ≤ excess of every rich class, and a rich class of minimal codimension is the only rich class with
     its core.  Tested: no violation; two classes at excess 0 kill each other, a single class is rich.
 (d) [P] Hankel form: for a pole heard row ψ = ev_α, the class flat lies in ker Hankel_{c−1}((z − α)∘s_u) ∩
     ker Hankel_{c−1}((z − α)∘s_v); every Hankel kernel of codim c − 1 is rich (60/60), generic flats of that
     codim are rich only at c = 2.  With Prony the conditions are pole-value relations Σ_β w_β β^i V_U(β) = 0; the
     group law is the pole set {0, ∞}.
 (e) [T] Orbit pencil, n = 64, M = 4, rung 11: dim 𝒴 = 10, dim Π·𝒴 = 30 = W − 2, ν = 2, and ψ is supported on the
     degrees 3, 7 (polyphase class M − 1) with ψ_7/ψ_3 = α: the heard row is the top class evaluated at the pole.
"""
import itertools, functools, os, random, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import o026zzzzzy12_kronecker_flat as K
import o026zzzzzy13_restricted_flatness as RF

p = 7681


def mul(f, g):
    out = [0] * (len(f) + len(g) - 1)
    for i, x in enumerate(f):
        if x:
            for j, y in enumerate(g): out[i + j] = (out[i + j] + x * y) % p
    return out


pad = lambda f, N: (f + [0] * N)[:N]
hyper = lambda psi, c: K.nullsp([psi], c, p)
full = lambda m: [[int(i == l) for l in range(m + 1)] for i in range(m + 1)]


def nu(Phi, B, a):
    N = max(len(f) for f in Phi) - 1 + a
    return (K.rankp([pad(mul(f, [0] * j + [1]), N) for f in Phi for j in range(a)], p)
            - K.rankp([pad(mul(f, b), N) for f in Phi for b in B], p))


def lemma_tests(rng):
    viol = sharp = 0
    for _ in range(150):
        m = rng.randrange(4, 9); c = rng.randrange(2, 6); j = rng.randrange(0, c)
        Phi = K.nullsp([[rng.randrange(p) for _ in range(m + 1)] for _ in range(j)], m + 1, p) if j else full(m)
        for psi in ([pow(rng.randrange(2, p), i, p) for i in range(c)], [rng.randrange(p) for _ in range(c)]):
            v = nu(Phi, hyper(psi, c), c)
            viol += (m + 1 - len(Phi) <= c - 2 and v >= 2); sharp += (m + 1 - len(Phi) == c - 1 and v == 2)
    return viol, sharp


def hull_tests(rng):
    viol = 0
    for _ in range(80):
        M = rng.choice([2, 3, 4]); g = [rng.randrange(p) for _ in range(M)] + [1]
        m = rng.randrange(3, 6); a = rng.randrange(M + 1, 4 * M); s = a // M; j = rng.randrange(0, s + 1)
        PhiQ = K.nullsp([[rng.randrange(p) for _ in range(m + 1)] for _ in range(j)], m + 1, p) if j else full(m)
        R = [rng.randrange(1, p), 1]; Phi = []
        for q in PhiQ:
            acc, gp = [0], [1]
            for c_ in q:
                acc = [((acc[i] if i < len(acc) else 0) + c_ * (gp[i] if i < len(gp) else 0)) % p
                       for i in range(max(len(acc), len(gp)))]
                gp = mul(gp, g)
            Phi.append(mul(R, acc))
        v = nu(Phi, hyper([rng.randrange(p) for _ in range(a)], a), a)
        viol += (m + 1 - len(PhiQ) <= s - 2 and v >= 2)
    return viol


def rankR_tests(rng):
    viol = 0
    for _ in range(150):
        m = rng.randrange(4, 9); c = rng.randrange(3, 7); rho = rng.randrange(1, c); j = rng.randrange(0, c)
        Phi = K.nullsp([[rng.randrange(p) for _ in range(m + 1)] for _ in range(j)], m + 1, p) if j else full(m)
        Psi = [[rng.randrange(p) for _ in range(c)] for _ in range(rho)]
        rows = []
        for y in K.nullsp(Psi, c, p):
            for q in Phi:
                r = [0] * (m + c)
                for i in range(c):
                    for l in range(m + 1): r[i + l] = (r[i + l] + y[i] * q[l]) % p
                rows.append(r)
        Sig = K.nullsp(rows, m + c, p)
        funcs = [[sum(s[i + l] * q[l] for l in range(m + 1)) % p for q in Phi] for s in Sig for i in range(c)]
        d = K.rankp(funcs, p) if funcs else 0
        viol += (j <= c - rho - 1 and d > rho)
    return viol


def coexist(rng):
    m = 6
    def flat():
        return K.nullsp([[1] + [0] * (m - 1) + [(-rng.randrange(1, p)) % p]], m + 1, p)
    def lam_dims(Phis, psis, c):
        rows = []
        for Phi, psi in zip(Phis, psis):
            for y in K.nullsp([psi], c, p):
                for q in Phi:
                    r = [0] * (m + c)
                    for i in range(c):
                        for l in range(m + 1): r[i + l] = (r[i + l] + y[i] * q[l]) % p
                    rows.append(r)
        Sig = K.nullsp(rows, m + c, p)
        return tuple(K.rankp([[sum(s[next(i for i in range(c) if psi[i]) + l] * q[l] for l in range(m + 1)) % p
                               for q in Phi] for s in Sig], p) if Sig else 0 for Phi, psi in zip(Phis, psis))
    ev = lambda: [1, rng.randrange(2, p)]
    return lam_dims([flat()], [ev()], 2), lam_dims([flat(), flat()], [ev(), ev()], 2)


def hankel_char(rng):
    hk, rnd = [], {}
    for _ in range(45):
        m = rng.randrange(5, 9); c = rng.randrange(2, 5); al = rng.randrange(2, p)
        B = hyper([pow(al, i, p) for i in range(c)], c)
        sig = [rng.randrange(p) for _ in range(m + c - 1)]
        hk.append(nu(K.nullsp([[sig[i + l] for l in range(m + 1)] for i in range(c - 1)], m + 1, p), B, c))
        rnd.setdefault(c, set()).add(nu(K.nullsp([[rng.randrange(p) for _ in range(m + 1)] for _ in range(c - 1)],
                                                 m + 1, p), B, c))
    return set(hk), rnd


def real_classes(rng):
    H, Pp, L, k, X, a, t, Ts = RF.H, RF.p, RF.L, RF.k, RF.X, RF.a, RF.t, RF.Ts
    def norm(v):
        j = next(i for i in range(len(v)) if v[i] % Pp); iv = pow(v[j], Pp - 2, Pp); return tuple(x * iv % Pp for x in v)
    def analyse(u, v):
        ln = K.Line(X, Pp, k, a, list(map(int, u)), list(map(int, v))); b = RF.badsets(u, v); cls = {}
        for T, gm in b.items():
            E = tuple(i for i in range(L) if i not in T); lam = K.locator(E, X, Pp)
            cls.setdefault(norm([sum(r[l] * lam[l] for l in range(t + 1)) % Pp for r in ln.Hv]), []).append((E, gm))
        out = []
        for ws in cls.values():
            core = set.intersection(*[set(E) for E, _ in ws])
            locs = [K.locator([i for i in E if i not in core], X, Pp) for E, _ in ws]
            out.append((len({g for _, g in ws}), (t - len(core) + 1) - K.rankp(locs, Pp)))
        return sorted(out, reverse=True)
    outer = [x for x in X if x != 1]; pc = {}
    for U in itertools.combinations(outer, k + 2): pc.setdefault(functools.reduce(lambda s, y: s * y % Pp, U, 1), []).append(U)
    u, v = H.pencil(1, max(pc.values(), key=len)[0], 12345, True); orb = analyse(u, v)
    anti = [T for T in Ts if all((i + 8) % 16 in T for i in T)]
    an = analyse(*RF.prescribed([(T, rng.randrange(1, Pp)) for T in rng.sample(anti, 7)], rng))
    rd = analyse(*RF.prescribed([(T, rng.randrange(1, Pp)) for T in rng.sample(Ts, 7)], rng))
    return orb, an, rd


def orbit64(rng):
    n, k, M, a = 64, 32, 4, 11; X = K.make(p, n); W = n - k; t = W - a
    z = [pow(x, M, p) for x in X]; fib = {}
    for i, zz in enumerate(z): fib.setdefault(zz, []).append(i)
    labels = sorted(fib); core = fib[1][1:]; outer = [y for y in labels if y != 1]
    Rc = lambda x: functools.reduce(lambda s, b: s * b % p, [(x - X[t_]) % p for t_ in core], 1)
    V = lambda U, x: functools.reduce(lambda s, b: s * b % p, [(x - y) % p for y in U], 1)
    cls = {}
    for U in itertools.combinations(outer, 10): cls.setdefault(functools.reduce(lambda s, y: s * y % p, U, 1), []).append(U)
    U0 = max(cls.values(), key=len)[0]
    while True:
        alpha = rng.randrange(2, p)
        if alpha not in fib: break
    f2 = [(-Rc(x) * pow(zz - alpha, p - 2, p)) % p for x, zz in zip(X, z)]
    f1 = [Rc(x) * V(U0, zz) % p * pow(zz * (zz - alpha) % p, p - 2, p) % p for x, zz in zip(X, z)]
    ln = K.Line(X, p, k, a, f1, f2); Pi, _ = ln.spaces(); Pi = K.nullsp(K.nullsp(Pi, t + 1, p), t + 1, p)
    HuB = [[sum(r[l] * b[l] for l in range(t + 1)) % p for b in Pi] for r in ln.Hu]
    HvB = [[sum(r[l] * b[l] for l in range(t + 1)) % p for b in Pi] for r in ln.Hv]
    Ysp = K.nullsp([[HuB[i][j] for i in range(a)] for j in range(len(Pi))] +
                   [[HvB[i][j] for i in range(a)] for j in range(len(Pi))], a, p)
    dPY = K.rankp([pad(mul(b, y), W) for b in Pi for y in Ysp], p)
    dPF = K.rankp([pad(mul(b, [0] * j + [1]), W) for b in Pi for j in range(a)], p)
    psi = K.nullsp(Ysp, a, p)[0]; sup = [j for j in range(a) if psi[j]]
    return len(Ysp), dPY, dPF, sup, psi[7] * pow(psi[3], p - 2, p) % p == alpha


if __name__ == "__main__":
    rng = random.Random(378)
    orb, an, rd = real_classes(rng)
    print("(a) classes (colours, codim): orbit", orb[:2], " antipodal", an[:2], " random", rd[:3])
    assert orb == [(502, 1)] and an[0] == (56, 3) and len(an) == 1 and all(c == 1 for c, _ in rd)
    viol, sharp = lemma_tests(rng); hv = hull_tests(rng)
    print(f"(b) pricing lemma: violations {viol}, sharp cases {sharp}; hull version (random g): violations {hv}")
    assert viol == 0 and sharp > 0 and hv == 0
    rv = rankR_tests(rng); one, two = coexist(rng)
    print(f"(c) rank-R lemma violations {rv}; one class lambda-dim {one}, two minimal classes {two}")
    assert rv == 0 and one == (2,) and two == (0, 0)
    hk, rnd = hankel_char(rng)
    print(f"(d) Hankel kernels nu {hk}; generic codim-(c-1) flats nu by c {rnd}")
    assert hk == {2} and rnd.get(2, {2}) == {2} and all(v_ == {1} for c_, v_ in rnd.items() if c_ >= 3)
    dY, dPY, dPF, sup, ratio = orbit64(rng)
    print(f"(e) orbit n=64: dim Y {dY}, dim Pi*Y {dPY}, dim Pi*F {dPF}, psi support {sup}, psi_7/psi_3 = alpha {ratio}")
    assert (dY, dPY, dPF, sup, ratio) == (10, 30, 32, [3, 7], True)
    print("ok")
