# Certificate value at the horizon as a polynomial in the seven sheet signs eps_i (eps_i^2 = 1), coefficients in Z[t]/(t^64 + 1), t = zeta_128.
import sys, itertools
sys.path.insert(0, '/home/marios/source/proxigap/notes/o026_scripts/refl4_20261002')
from psi import ring
n = 64
mul, add, mono, scal, tau, val = ring(n)
ZERO = [0] * n; ONE = [1] + [0] * (n - 1)
def sp_add(A, B, s=1):
    C = dict(A)
    for S, f in B.items():
        C[S] = add(C.get(S, ZERO), f, s)
    return {S: f for S, f in C.items() if any(f)}
def sp_mul(A, B):
    C = {}
    for S, f in A.items():
        for T, g in B.items():
            U = S ^ T
            C[U] = add(C.get(U, ZERO), mul(f, g))
    return {S: f for S, f in C.items() if any(f)}
def sp_scal(A, c): return {S: scal(f, c) for S, f in A.items()}
def sp_tau(A): return {S: tau(f) for S, f in A.items()}
def sp_half(A):
    out = {}
    for S, f in A.items():
        assert all(c % 2 == 0 for c in f), "not even"
        out[S] = [c // 2 for c in f]
    return out
def certificate(base, signed):
    """base: list of base exponents; signed: which indices carry a formal sign eps_i."""
    n1 = len(base); m = (n1 - 1) // 2
    ys = []
    for i, k in enumerate(base):
        f = add(mono(k), mono(-k)); ys.append({frozenset([i]) if i in signed else frozenset(): f})
    e = [{frozenset(): ONE}]
    for y in ys:
        e = [e[0]] + [sp_add(e[k], sp_mul(e[k - 1], y)) for k in range(1, len(e))] + [sp_mul(e[-1], y)]
    a = {}; b = {}
    for j in range(m + 1):
        a = sp_add(a, sp_scal(e[2 * j], 2 ** (m - j))); b = sp_add(b, sp_scal(e[2 * j + 1], -(2 ** (m - j))))
    Q1 = sp_add(sp_mul(e[1], a), b); Q2 = sp_add(sp_mul(e[3], a), sp_mul(e[2], b))
    G = sp_add(sp_add(sp_mul(Q2, sp_tau(Q1)), sp_mul(sp_tau(Q2), Q1)), sp_scal(sp_mul(Q1, sp_tau(Q1)), 2 * (n1 - 1)))
    return sp_half(G), e, Q1, Q2
def report(base, signed, label, names):
    G2, e, Q1, Q2 = certificate(base, signed)
    vs = sorted(((val(f), tuple(sorted(names[i] for i in S))) for S, f in G2.items()), key=lambda x: (x[0] if x[0] is not None else 10**9))
    print(f"{label}: base {base}; {len(G2)} sign-monomials with nonzero coefficient; the 12 of least valuation:")
    for v, S in vs[:12]: print(f"    v = {v:4d}   eps_{'' if not S else '*'.join(map(str, S))}")
    return G2
if __name__ == "__main__":
    base = [1, 17, 33, 49, 5, 37, 9]; names = base
    G2 = report(base, set(range(7)), "FAILING fold", names)
    # the two parity classes: value for all signs +1 and for eps_49 = -1 ; and the sum/difference structure
    def evaluate(G2, signs):
        tot = ZERO
        for S, f in G2.items():
            s = 1
            for i in S: s *= signs[i]
            tot = add(tot, f, s)
        return tot
    plus = evaluate(G2, [1] * 7); minus = evaluate(G2, [1, 1, 1, -1, 1, 1, 1])
    print("  v(G''(zeta_128)) all signs +1:", val(plus), " | eps_49 = -1:", val(minus))
    g0 = G2.get(frozenset(), ZERO); gP = G2.get(frozenset([0, 1, 2, 3]), ZERO)
    print("  v(g_empty) =", val(g0), " v(g_P) =", val(gP), " v(g_empty + g_P) =", val(add(g0, gP)), " v(g_empty - g_P) =", val(add(g0, gP, -1)))
    for base2, lab in (([1, 17, 33, 49, 5, 37, 13], "passing fold, lone 13"), ([1, 17, 33, 49, 9, 41, 5], "passing fold, couple 9")):
        report(base2, set(range(7)), lab, base2)
