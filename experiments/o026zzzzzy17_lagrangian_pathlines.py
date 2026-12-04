"""Round note §381: the Lagrangian picture — pathlines, visit conservation, and why curvature does not help (seconds).

Challenge γ is time.  Eulerian: a fixed support T is bad at ≤ 1 time.  Lagrangian: follow the kernel locator.
Claims.
 (a) [P] Pathlines.  K(γ) = V_0 ⊕ span P_i(γ) (minimal indices ε_i); freezing labels (v_0, c) gives a pathline
     Λ(γ) = v_0 + Σ c_i P_i(γ) of degree ε = max ε_i, and every witness lies on one.  From H_uP_0 = 0,
     H_uP_e + H_vP_{e−1} = 0, H_vP_D = 0: the heard row along a pathline is ψ(γ) = −Σ_e γ^e H_uP_{e+1}, of degree
     ε − 1.  Straight pathlines (ε = 1) are flat heard-row classes (§378); curved pathlines meet each class ≤ ε − 1
     times (births).
 (b) [P] Visit conservation.  Each domain point is a root at most ε times along a pathline, so a pathline carries at
     most ε·n/t colours.  [T] n = 16, k = 8, rung 4 (t = 4), vertex-free flat pencils from (A, B): A = X⁴, B = 1 gives
     exactly n/t = 4 colours (one class); random (A, B) and Möbius-twisted powers ((X−b)/(X−c))⁴ give 0.  Lines through
     3 prescribed witnesses have exactly the 3 prescribed colours; their witnesses (up to 114) spread over up to 58
     heard-row classes, each with one colour.
 (c) [P]+[T] Pole-value trajectories.  Quotienting the vertex, a line with poles P and residues c_u, c_v moves along
     λ_β(γ) = k_β/(c_{u,β} + γ c_{v,β}) (§360(a)): a line through 0 iff two poles share the ratio.  Three-pole rational
     lines at n = 16, rung 2: generic residues are curved ({0:4, 2:1}), equal ratios flat ({0:4, 1:1}).
 (d) [T] Bending kills the attack.  Orbit pencil (n = 16, rung 2, flat, 502 colours) plus a third pole β with any
     residue (generic, c/α, −α, a half label in μ_32; on u, v or both): at most 2 colours.
"""
import functools, itertools, os, random, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import o026zzzzzy12_kronecker_flat as K
import o026zzzzzzxs_three_block_horizon as H

# ---- (b): rung 4 horizon
p4 = 65521; n4 = 16; k4 = 8; W4 = 8; a4 = 4; t4 = 4
X4 = K.make(p4, n4)
M4 = [[pow(X4[i], 1 + j, p4) for i in range(n4)] for j in range(W4)]


def word(m):
    ns = K.nullsp([M4[j][:W4] + [(-m[j]) % p4] for j in range(W4)], W4 + 1, p4)[0]
    return [x * pow(ns[W4], p4 - 2, p4) % p4 for x in ns[:W4]] + [0] * (n4 - W4)


def rows_for(vec, off):
    out = []
    for i in range(a4):
        r = [0] * (2 * W4)
        for l in range(t4 + 1): r[off + i + l] = vec[l]
        out.append(r)
    return out


def flat_line(A, B, rng):
    rows = rows_for(A, 0) + [[(x + y) % p4 for x, y in zip(r1, r2)] for r1, r2 in zip(rows_for(A, W4), rows_for(B, 0))] + rows_for(B, W4)
    sol = K.nullsp(rows, 2 * W4, p4); cc = [rng.randrange(p4) for _ in sol]
    m = [sum(c * s[j] for c, s in zip(cc, sol)) % p4 for j in range(2 * W4)]
    return word(m[:W4]), word(m[W4:])


def classes4(u, v):
    ln = K.Line(X4, p4, k4, a4, u, v); cls = {}
    for E in itertools.combinations(range(n4), t4):
        lam = K.locator(list(E), X4, p4); g = ln.colour(lam)
        if g is None: continue
        hv = [sum(r[l] * lam[l] for l in range(t4 + 1)) % p4 for r in ln.Hv]
        j = next(i for i in range(a4) if hv[i]); iv = pow(hv[j], p4 - 2, p4)
        cls.setdefault(tuple(x * iv % p4 for x in hv), set()).add(g)
    return ln.kronecker(), sorted((len(s) for s in cls.values()), reverse=True), len(set().union(*cls.values())) if cls else 0


def powlin(r_, e):
    out = [1]
    for _ in range(e): out = [((out[j - 1] if j else 0) - r_ * (out[j] if j < len(out) else 0)) % p4 for j in range(len(out) + 1)]
    return out


# ---- (c), (d): rung 2 horizon
p, L, k = H.p, H.L, H.k; X = [int(x) for x in H.X]; a = 2
inv = lambda x: pow(x % p, p - 2, p)


def stats(u, v):
    return H.bad_count(np.array(u), np.array(v), a), K.Line(X, p, k, a, list(map(int, u)), list(map(int, v))).kronecker()


if __name__ == "__main__":
    rng = random.Random(381)
    eps, cl, _ = classes4(*flat_line([0, 0, 0, 0, 1], [1, 0, 0, 0, 0], rng))
    rnd = max(classes4(*flat_line([rng.randrange(p4) for _ in range(4)] + [1], [rng.randrange(p4) for _ in range(5)], rng))[1] or [0] for _ in range(4))
    mob = max(sum(classes4(*flat_line(powlin(rng.randrange(p4), 4), powlin(rng.randrange(p4), 4), rng))[1]) for _ in range(3))
    print(f"(b) fold A=X^4,B=1: Kronecker {eps}, class sizes {cl}; random max class {rnd}; Mobius-twisted colours {mob}")
    assert eps == {1: 1} and cl == [4] and rnd == [0] and mob == 0
    # curved line with a vertex: three prescribed witnesses, search for one with many colours, all singleton classes
    best = None
    for _ in range(12):
        rows = []
        for E in rng.sample(list(itertools.combinations(range(n4), t4)), 3):
            lam = K.locator(list(E), X4, p4); gm = rng.randrange(1, p4)
            for i in range(a4):
                r = [0] * (2 * W4)
                for l in range(t4 + 1): r[i + l] = lam[l]; r[W4 + i + l] = gm * lam[l] % p4
                rows.append(r)
        sol = K.nullsp(rows, 2 * W4, p4); cc = [rng.randrange(p4) for _ in sol]
        m = [sum(c * s[j] for c, s in zip(cc, sol)) % p4 for j in range(2 * W4)]
        e_, c_, d_ = classes4(word(m[:W4]), word(m[W4:]))
        if best is None or len(c_) > len(best[1]): best = (e_, c_, d_)
    print(f"(b) prescribed line with the most classes: Kronecker {best[0]}, {len(best[1])} heard-row classes, "
          f"distinct colours {best[2]}, max colours per class {max(best[1])}")
    assert len(best[1]) > 4 and max(best[1]) == 1 and best[2] == 3
    # (c)
    def off():
        while True:
            b = rng.randrange(2, p)
            if b not in X: return b
    types = {}
    for shape in ("curved", "flat"):
        poles = [0, off(), off()]; cu = [rng.randrange(1, p) for _ in range(3)]; cv = [rng.randrange(1, p) for _ in range(3)]
        if shape == "flat":
            r_ = rng.randrange(1, p); cv[1] = cu[1] * r_ % p; cv[2] = cu[2] * r_ % p
        u = [sum(c * inv(x - b) for c, b in zip(cu, poles)) % p for x in X]; v = [sum(c * inv(x - b) for c, b in zip(cv, poles)) % p for x in X]
        types[shape] = stats(u, v)[1]
    print("(c) three-pole rational lines:", types); assert types == {"curved": {0: 4, 2: 1}, "flat": {0: 4, 1: 1}}
    # (d)
    outer = [x for x in X if x != 1]; pc = {}
    for U in itertools.combinations(outer, k + 2): pc.setdefault(functools.reduce(lambda s, y: s * y % p, U, 1), []).append(U)
    alpha = 12345; u0, v0 = H.pencil(1, max(pc.values(), key=len)[0], alpha, True); u0, v0 = list(map(int, u0)), list(map(int, v0))
    base = stats(u0, v0); g32 = next(g for g in range(2, p) if pow(pow(g, (p - 1) // 32, p), 16, p) != 1)
    worst = 0
    for beta in (off(), X[3] * inv(alpha) % p, (-alpha) % p, pow(g32, (p - 1) // 32, p)):
        for eu, ev_ in ((1, 0), (0, 1), (1, 1)):
            ru, rv = rng.randrange(1, p) * eu, rng.randrange(1, p) * ev_
            u = [(x + ru * inv(xx - beta)) % p for x, xx in zip(u0, X)]; v = [(x + rv * inv(xx - beta)) % p for x, xx in zip(v0, X)]
            worst = max(worst, stats(u, v)[0])
    print(f"(d) orbit pencil {base}; with any third pole: at most {worst} colours"); assert base[0] == 502 and worst <= 2
    print("ok")
