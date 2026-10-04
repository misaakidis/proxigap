# Verify the final general step on broader data (n_1 = 7, 9, 11; horizons 64, 128):
#  (Steep)   v_n(G_e(zeta)) == w0            (even half attains its Boolean order)
#  (Odd)     v_n(G_o(zeta)) == W := v(F)+v(Q1)  and  W == ord of the odd shadow   (section 83.2)
#  (Id)      G_e^2 - G_o^2 == -(F tauF)(Q1 tauQ1)  as polynomials (section 83.1)
#  (Core)    Witt digits of the fold core: w, h, and ord(vbar - (1+x^{n/2}) ubar)   (section 83.3)
import sys, random, time
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shadow import build, lp_mul, lp_add, lp_sub_it, val_level, mod_1pi, ord_at_1
from math import comb
from sympy import Poly, symbols, factor_list, cyclotomic_poly, div
t = symbols('t')

def cls(f, r):                      # part of a Laurent poly (dict exp->(re,im)) with exponents = r mod 4
    return {e: c for e, c in f.items() if e % 4 == r}
def scal(f, k): return {e: (k * a, k * b) for e, (a, b) in f.items()}
def imag(f):   return {e: b for e, (a, b) in f.items() if b}
def real(f):   return {e: a for e, (a, b) in f.items() if a}
def is_zero(f): return all(c == (0, 0) for c in f.values())

def x_coeffs(f, J):                 # f: dict exp->int Laurent; coefficients c_j (j<J) of (1+x)^D f(1+x)
    D = -min(f); c = [0] * J
    for e, g in f.items():
        E = e + D
        for j in range(min(J, E + 1)): c[j] += g * comb(E, j)
    return c
def v2(n):
    if n == 0: return 10**9
    v = 0
    while n % 2 == 0: n //= 2; v += 1
    return v

def analyse(ks, n):
    n1 = len(ks)
    Q1, Q2, G = build(ks)                               # G = Q2 tauQ1 + tauQ2 Q1 + 2(n1-1) Q1 tauQ1 over Z[i]
    F = lp_add(Q2, scal(Q1, n1 - 1))
    tQ1 = lp_sub_it(Q1); tF = lp_sub_it(F)
    Ge = {e: (a // 2, b // 2) for e, (a, b) in G.items()}          # G'' = G/2
    # odd half: G_o'' = F_[3] Q1_[1] - F_[1] Q1_[3]  (exponents = 0 mod 4), times i to match G'' = i(F1 Q1 - F3 Q3)
    Go = lp_add(lp_mul(cls(F, 3), cls(Q1, 1)), scal(lp_mul(cls(F, 1), cls(Q1, 3)), -1))
    Go_i = {e: (-b, a) for e, (a, b) in Go.items()}                 # i * Go
    # identity check: (iGe')^2 ... use Ge, Go_i directly: Ge^2 - Go_i^2 == -(F tF)(Q1 tQ1) ?
    lhs = lp_add(lp_mul(Ge, Ge), scal(lp_mul(Go_i, Go_i), -1))
    rhs = scal(lp_mul(lp_mul(F, tF), lp_mul(Q1, tQ1)), -1)
    ident = is_zero(lp_add(lhs, scal(rhs, -1)))
    # valuations at the horizon zeta_{2n} (v(2) = n)
    vGe = val_level(Ge, n); vGo = val_level(Go_i, n); vF = val_level(F, n); vQ1 = val_level(Q1, n)
    w0 = ord_at_1(mod_1pi(Ge)); w0_odd = ord_at_1(mod_1pi(Go_i))
    wF = ord_at_1(mod_1pi(F)); wQ1 = ord_at_1(mod_1pi(Q1))
    # fold core Witt digits
    g = imag(Ge); N = 2 * n; h = {}
    for e, c in g.items(): h[e % N] = h.get(e % N, 0) + c
    P = Poly([h.get(e, 0) for e in range(N - 1, -1, -1)], t)
    cont = 0
    from math import gcd
    from functools import reduce
    cont = reduce(gcd, [abs(c) for c in P.all_coeffs() if c], 0)
    P = Poly([c // cont for c in P.all_coeffs()], t)
    cyc = {}
    for d in [1, 2, 4, 8, 16, 32, 64, 128, 256]:
        Phi = Poly(cyclotomic_poly(d, t), t)
        while True:
            q, r = div(P, Phi)
            if r.is_zero: P = q; cyc[d] = cyc.get(d, 0) + 1
            else: break
    while P.eval(0) == 0: P = Poly(P.all_coeffs()[:-1], t)       # strip t^k
    core = {e: c for e, c in enumerate(P.all_coeffs()[::-1]) if c}
    cx = x_coeffs(core, len(P.all_coeffs()) + 1)
    w = next(j for j in range(len(cx)) if cx[j] % 2)
    hc = next((j for j in range(w) if cx[j] % 4), None)
    # Witt units: ubar = (c_j mod 2)_{j>=w} shifted; vbar = ((c_j mod 4)/2 mod 2)_{j>=hc} shifted  (second digit below w only; above w mix - use j<w part)
    ubar = [cx[j] % 2 for j in range(w, len(cx))]
    twist = [0] * len(ubar)
    for j, u in enumerate(ubar):
        if u: twist[j] ^= 1
        if u and j + n // 2 < len(twist): twist[j + n // 2] ^= 1
    if hc is not None:
        vbar = [((cx[j] % 4) // 2) % 2 for j in range(hc, w)]
        L = min(len(vbar), len(twist))
        diff = next((j for j in range(L) if vbar[j] != twist[j]), L)
    else:
        vbar = []; diff = None
    return dict(n1=n1, w0=w0, vGe=vGe, steep=(vGe == w0), vGo=vGo, W=(vF + vQ1), w0_odd=w0_odd, wF=wF, wQ1=wQ1,
                odd_ok=(vGo == vF + vQ1 == w0_odd), ident=ident, core_deg=len(P.all_coeffs()) - 1, cont=cont, cyc=cyc,
                w_core=w, h_core=hc, gap=(w - hc) if hc is not None else None, twist_match_order=diff)

if __name__ == "__main__":
    rng = random.Random(5)
    out = []
    for n, n1, N in [(64, 7, 6), (64, 9, 6), (64, 11, 4), (128, 7, 4), (128, 9, 3)]:
        labels = [1 + 4 * j for j in range(n // 4)]
        for _ in range(N):
            ks = sorted((l + n * rng.randint(0, 1) + n) % (2 * n) - n for l in rng.sample(labels, n1))
            t0 = time.time(); r = analyse(ks, n)
            print(f"n={n} n1={n1} ks={ks}: Steep {r['steep']} (v={r['vGe']}, w0={r['w0']}); odd half: v(G_o)={r['vGo']} W={r['W']} w0'={r['w0_odd']} ok={r['odd_ok']}; "
                  f"identity {r['ident']}; w(F)={r['wF']} w(Q1)={r['wQ1']}; core deg {r['core_deg']} content {r['cont']} cyc {r['cyc']}: w={r['w_core']} h={r['h_core']} w-h={r['gap']} (n={n}); "
                  f"ord(vbar - (1+x^(n/2)) ubar) = {r['twist_match_order']}  ({time.time()-t0:.0f}s)", flush=True)
