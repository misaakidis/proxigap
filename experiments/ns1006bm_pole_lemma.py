r"""The pole lemma at (3,2): positive-dimensional families are controlled by the two poles 0 and infinity of the rotation axis.
Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 81.   Convention of ns1006w:  F_l(T) = det [[u.r0, u.r1], [w.r0, w.r1]],  r0 = (1, -e1, e2, -e3, 0), r1 = (0, 1, -e1, e2, -e3).
F is a symmetric polynomial of degree 2 in each of t1, t2, t3: F = sum phi_{ijk} t1^i t2^j t3^k over the cube {0,1,2}^3.  If F vanishes on a torsion coset (xi_1 s^a1, xi_2 s^a2, xi_3 s^a3),
then for every integer L the sum of phi_{ijk} xi^{(i,j,k)} over the lattice points of the cube with i a1 + j a2 + k a3 = L vanishes; the extreme levels are single vertices (or edges / faces when some a_i = 0):
  no fixed point, all a_i of one sign:        phi_000 = phi_222 = 0,   i.e.  p01 = p34 = 0          (consecutive Pluecker coordinates of the line)
  no fixed point, mixed signs:                phi_200 = phi_220 = 0,   i.e.  p12 = p23 = 0
  one fixed point eta, the other two opposite: P20(eta) := sum_i phi_{i20} eta^i = 0
  one fixed point eta, the other two alike:    P00(eta) = P22(eta) = 0
  two fixed points:                            F(xi1, xi2, .) = 0 identically  (a node of the quartic D_l: a 2-sparse point of the line)
  S1  the vertex coefficients and the three quadratics, symbolically (sympy)
  S2  all 4 580 integer lines: every line whose scalene pair-free count GROWS from n = 16 to n = 32 satisfies one of the five conditions with roots of unity; and how many lines satisfy none"""
import sys, itertools, cmath, math, collections
import numpy as np, sympy as sp
sys.path.insert(0, 'experiments')
from ns1006w_integer_lines import mvec, lines
if __name__ == "__main__":
    u = sp.symbols('u0:5'); w = sp.symbols('w0:5'); t = sp.symbols('t1:4')
    e1 = sum(t); e2 = t[0] * t[1] + t[0] * t[2] + t[1] * t[2]; e3 = t[0] * t[1] * t[2]
    r0 = [1, -e1, e2, -e3, 0]; r1 = [0, 1, -e1, e2, -e3]; dot = lambda a, b: sum(x * y for x, y in zip(a, b))
    F = sp.Poly(sp.expand(dot(u, r0) * dot(w, r1) - dot(u, r1) * dot(w, r0)), *t)
    p = lambda i, j: u[i] * w[j] - u[j] * w[i]
    phi = lambda i, j, k: F.coeff_monomial(t[0] ** i * t[1] ** j * t[2] ** k)
    for name, c, target in (("phi_000", phi(0, 0, 0), p(0, 1)), ("phi_200", phi(2, 0, 0), p(1, 2)), ("phi_220", phi(2, 2, 0), p(2, 3)), ("phi_222", phi(2, 2, 2), p(3, 4))):
        assert sp.expand(c - target) == 0; print(f"S1  {name} = {target}")
    Y = sp.symbols('Y'); quad = {}
    for name, (j, k) in (("P20", (2, 0)), ("P00", (0, 0)), ("P22", (2, 2))):
        coeffs = [phi(i, j, k) for i in range(3)]; quad[name] = coeffs
        P = {(a, b): p(a, b) for a, b in itertools.combinations(range(5), 2)}
        def as_p(expr):
            for (a, b), v in P.items():
                pass
            return expr
        print(f"S1  {name}(Y) = [{sp.factor(coeffs[0])}] + [{sp.factor(coeffs[1])}] Y + [{sp.factor(coeffs[2])}] Y^2")
    lam = {name: sp.lambdify(u + w, cs, 'math') for name, cs in quad.items()}
    # S2
    L = lines(); sets16, M16, cls16, idx = mvec(16); sets32, M32, cls32, _ = mvec(32)
    Pm = np.array(list(L.keys()), dtype=np.int64); rootsU = [cmath.exp(2j * math.pi * a / 64) for a in range(64)]
    def Scount(M, cls, chunk):
        Fv = np.einsum('rqh,lq->lrh', M, chunk); z = ~Fv.any(axis=2); return z
    grow = []; stats = collections.Counter(); none = 0
    pairs32 = list(itertools.combinations(range(32), 2)); setidx = {s: i for i, s in enumerate(sets32)}
    for s0 in range(0, len(Pm), 500):
        ch = Pm[s0:s0 + 500]; z16 = Scount(M16, cls16, ch); z32 = Scount(M32, cls32, ch)
        for kk in range(len(ch)):
            S16 = int((z16[kk] & (cls16 == 'S')).sum()); S32 = int((z32[kk] & (cls32 == 'S')).sum())
            P = tuple(ch[kk]); uu, ww = L[P]; p01, p12, p23, p34 = P[0], P[4], P[7], P[9]
            conds = []
            if p01 == 0 and p34 == 0: conds.append("poles-same")
            if p12 == 0 and p23 == 0: conds.append("poles-mixed")
            args = list(uu) + list(ww)
            def has_root(cs):
                return [r for r in rootsU if abs(cs[0] + cs[1] * r + cs[2] * r * r) < 1e-9] if any(cs) else list(rootsU)
            r20 = has_root(lam["P20"](*args)); r00 = has_root(lam["P00"](*args)); r22 = has_root(lam["P22"](*args))
            if r20: conds.append("one-fixed-opposite")
            if set(map(lambda c: round(c.real, 6) + 1j * round(c.imag, 6), r00)) & set(map(lambda c: round(c.real, 6) + 1j * round(c.imag, 6), r22)): conds.append("one-fixed-alike")
            zz = z32[kk]
            node = any(all(zz[setidx[tuple(sorted((a, b, c)))]] for c in range(32) if c not in (a, b)) for a, b in pairs32)
            if node: conds.append("node")
            if S32 > S16:
                grow.append((S16, S32, conds)); stats[tuple(conds) if conds else ("NONE",)] += 1
            elif not conds: none += 1
    print(f"S2  {len(Pm)} integer lines; {len(grow)} have a growing scalene pair-free count (n = 16 -> 32).  Conditions met by the growing lines:")
    for kset, v in sorted(stats.items(), key=lambda kv: -kv[1]): print(f"       {v:4d}  {kset}")
    print(f"    growing lines meeting NO condition: {stats.get(('NONE',), 0)}   (the lemma predicts 0);   non-growing lines meeting no condition: {none}")
