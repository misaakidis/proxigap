# The opening polynomial (section 103): for a configuration C (n1 points) and a pair P with midpoint sb = t^kb and opening nu = t^j,
# compute the coefficients Xi_0..Xi_7 of GG(z) = G(C u P(nu)) as a polynomial in z = nu - 1/nu, exactly over Z[i][t^±1],
# check GG(z_nu) against the direct certificate, and print the Newton polygon (j, v(Xi_j)) at the horizon, versus v(z_nu) = M_P.
import sys
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shadow import build, lp_mul, lp_add, lp_scal, lp_sub_it, esym, val_level

def lp_sub(f, g): return lp_add(f, lp_scal(g, -1))
I = {0: (0, 1)}                                   # the imaginary unit as a Laurent poly
def mono(k): return {k: (1, 0)}
ONE = {0: (1, 0)}

def pell_data(ys):                                # ys: list of Laurent polys (the projections); returns dict of ladders
    n1 = len(ys); m = (n1 - 1) // 2
    e = esym(ys)
    S = {}; R = {}
    for j in range(m + 1):
        S = lp_add(S, lp_scal(e[2 * j], 2 ** (m - j))); R = lp_add(R, lp_scal(e[2 * j + 1], 2 ** (m - j)))
    e1, e2, e3 = e[1], e[2], e[3]
    et2 = lp_add(e2, lp_scal(ONE, n1 - 1)); et3 = lp_add(e3, lp_scal(e1, n1 - 1))
    Q1 = lp_sub(lp_mul(e1, S), R); F = lp_sub(lp_mul(et3, S), lp_mul(et2, R))
    Q1t = lp_sub(lp_mul(e1, R), lp_scal(S, 2)); Ft = lp_sub(lp_mul(et3, R), lp_scal(lp_mul(et2, S), 2))
    G1 = lp_sub(lp_mul(e2, S), lp_mul(e1, R)); G1t = lp_sub(lp_mul(e2, R), lp_scal(lp_mul(e1, S), 2))
    return dict(S=S, R=R, Q1=Q1, F=F, Q1t=Q1t, Ft=Ft, G1=G1, G1t=G1t)

def polymul(A, B):                                # polynomials in z with Laurent-poly coefficients (lists)
    C = [{} for _ in range(len(A) + len(B) - 1)]
    for i, a in enumerate(A):
        for j, b in enumerate(B):
            if a and b: C[i + j] = lp_add(C[i + j], lp_mul(a, b))
    return C
def polyadd(A, B):
    n = max(len(A), len(B)); return [lp_add(A[i] if i < len(A) else {}, B[i] if i < len(B) else {}) for i in range(n)]
def polyscal(A, c): return [lp_mul(a, c) if a else {} for a in A]

def plus_pair(D, pi0, pi1, n1):                      # Q1+, F+ as polynomials in z given pi0(z), pi1(z) (lists)
    Q1p = polyadd(polyadd(polyscal(pi0, D["Q1"]), polyscal(pi1, D["Q1t"])),
                  polyadd(polyscal(polymul(pi0, pi1), D["S"]), polyscal(polymul(pi1, pi1), D["R"])))
    Fp = polyadd(polyadd(polyscal(pi0, D["F"]), polyscal(pi1, D["Ft"])),
                 polyadd(polyadd(polyscal(polymul(pi0, pi0), D["Q1"]), polyscal(polymul(pi0, pi1), lp_add(D["Q1t"], D["G1"]))),
                         polyscal(polymul(pi1, pi1), D["G1t"])))
    # the shift of e~3 also contains (n1+1) s e_1-direction: (n1+1) pi1 <e_1, pi Pi> = (n1+1) pi1 (pi0 S + pi1 R)
    extra = polyadd(polyscal(polymul(pi0, pi1), D["S"]), polyscal(polymul(pi1, pi1), D["R"]))
    Fp = polyadd(Fp, [lp_scal(c, n1 + 1) if c else {} for c in extra])
    return Q1p, Fp

def opening_polynomial(ksC, kb):
    ys = [lp_add(mono(k), mono(-k)) for k in ksC]
    tys = [lp_sub_it(y) for y in ys]              # quarter turn: y(it)
    Dx = pell_data(ys); Dy = pell_data(tys)
    ab = lp_add(mono(kb), mono(-kb)); zb = lp_sub(mono(kb), mono(-kb)); cb = lp_add(mono(2 * kb), mono(-2 * kb))
    # pi0 = -(cb + z^2), pi1 = -zb z ; y-side: pi0y = cb - z^2, pi1y = -i ab z
    pi0 = [lp_scal(cb, -1), {}, lp_scal(ONE, -1)]; pi1 = [{}, lp_scal(zb, -1)]
    pi0y = [cb, {}, lp_scal(ONE, -1)]; pi1y = [{}, lp_scal(lp_mul(I, ab), -1)]
    Q1p, Fp = plus_pair(Dx, pi0, pi1, len(ksC)); Q1yp, Fyp = plus_pair(Dy, pi0y, pi1y, len(ksC))
    GG = polyadd(polymul(Q1p, Fyp), polymul(Fp, Q1yp))
    return GG, Dx, Dy

def v2(a):
    if a == 0: return 10 ** 9
    v = 0
    while a % 2 == 0: a //= 2; v += 1
    return v

def lower_hull(pts):
    pts = sorted(pts); hull = []
    for p in pts:
        while len(hull) >= 2 and (hull[-1][0] - hull[-2][0]) * (p[1] - hull[-2][1]) - (hull[-1][1] - hull[-2][1]) * (p[0] - hull[-2][0]) <= 0:
            hull.pop()
        hull.append(p)
    return hull

if __name__ == "__main__":
    n = 64
    cases = [("near-cert centred, pair (5,37)", [1, 17, 33, -15, 9], 5, 37),
             ("near-cert centred, pair (1,33)", [17, -15, 9, 5, 37], 1, 33),
             ("near-cert centred, pair (9,5)", [1, 17, 33, -15, 37], 9, 5),
             ("control, pair (61,-27)", [53, 13, -39, -31, 5], 61, -27),
             ("control, pair (13,5)", [61, 53, -39, -31, -27], 13, 5)]
    for name, ksC, k, kp in cases:
        # pair P = {t^k, t^kp}: sigma' = -sigma nu^2?  P(nu) = {sb/nu, -sb nu}: sb/nu = t^k, -sb nu = t^kp  ->  sb^2 = -t^(k+kp) = t^(k+kp+n), sb = t^((k+kp+n)/2)
        kb = (k + kp + n) // 2; j = kb - k                      # nu = t^j
        GG, Dx, Dy = opening_polynomial(ksC, kb)
        z = lp_sub(mono(j), mono(-j))
        # evaluate GG at z: Horner
        val = {}
        for coeff in reversed(GG): val = lp_add(lp_mul(val, z), coeff)
        Q1, Q2, Gd = build(ksC + [k, kp]); Gdirect = Gd       # G = Q2 tQ1 + tQ2 Q1 + 2(n1-1) Q1 tQ1 = 2 G''
        # our GG is G = Q1 F_y + F Q1_y with F = Q2 + (n1-1)Q1 -> equals Gdirect
        diff = lp_sub(val, Gdirect)
        # equality in Z[zeta_2n]: reduce modulo t^n + 1 (the pair's second point is -t^(kb+j) = t^kp only in the quotient)
        red = {}
        for e, (a, b) in diff.items():
            q, r = divmod(e, n); sgn = 1 if q % 2 == 0 else -1
            red[r] = (red.get(r, (0, 0))[0] + sgn * a, red.get(r, (0, 0))[1] + sgn * b)
        ok = all(c == (0, 0) for c in red.values())
        vals = [val_level(c, n) if c else None for c in GG]
        MP = 2 ** v2(k - kp)
        pts = [(jj, vv) for jj, vv in enumerate(vals) if vv is not None]
        hull = lower_hull(pts)
        slopes = [(hull[i + 1][1] - hull[i][1]) / (hull[i + 1][0] - hull[i][0]) for i in range(len(hull) - 1)]
        print(f"{name}: degree {len(GG) - 1}; GG(z_nu) == G(C u P): {ok}; M_P = {MP}; v(G(C u P)) = {val_level(Gdirect, n)}; v(G(C)) = {val_level(build(ksC)[2], n)}")
        print(f"     v(Xi_j) = {vals};  Newton polygon vertices {hull}; root valuations (negative slopes) {[-s for s in slopes]}", flush=True)
