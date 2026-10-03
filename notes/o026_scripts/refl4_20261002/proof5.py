# Finite check behind "v(S) = 20 for every five-point configuration and every n >= 32".
# S = cofactor of the Vandermonde in det[c s, c/s, 1, c, c^2], c = s^2 + s^-2.  At our points s_i = t (1 + d_i), v(d_i) >= 4,
# v(t - 1) = 1, v(2) = n.  Expand S(x(1+d_1),...,x(1+d_5)) = sum_alpha c_alpha(x) d^alpha.  Enough:
#   (i)  c_0(x) = (x-1)^20 * unit(x) + 2*(...)   with unit(1) odd,
#   (ii) for 1 <= |alpha| <= 4:  (x-1)^(21 - 4|alpha|) divides c_alpha(x) mod 2   (terms with |alpha| >= 5 have v >= 20 + ... see below)
import sympy as sp, itertools, pickle, os
from collections import defaultdict
from math import comb
s = sp.symbols('s1:6')
if os.path.exists("S5.pkl"): terms = pickle.load(open("S5.pkl", "rb"))
else:
    def row(x):
        c = x**2 + x**-2
        return [c*x, c/x, 1, c, c**2]
    D = sp.together(sp.Matrix([row(x) for x in s]).det(method='berkowitz')); num, den = sp.fraction(D)
    vd = sp.prod([s[i]-s[j] for i in range(5) for j in range(i+1, 5)])
    S, rem = sp.div(sp.Poly(sp.expand(num), *s), sp.Poly(sp.expand(vd), *s)); assert rem.is_zero
    mn = [min(m[i] for m in S.monoms()) for i in range(5)]
    terms = {tuple(m[i]-mn[i] for i in range(5)): int(c) for m, c in S.terms()}; pickle.dump(terms, open("S5.pkl", "wb"))
print("S: terms", len(terms), "max degree per variable", max(max(m) for m in terms), "total degrees", sorted({sum(m) for m in terms}))
# c_alpha(x) = sum_beta s_beta x^{|beta|} prod_i C(beta_i, alpha_i)
x = sp.symbols('x')
def calpha(al):
    co = defaultdict(int)
    for be, c in terms.items():
        w = c
        for b, a in zip(be, al): w *= comb(b, a)
        if w: co[sum(be)] += w
    return co
def ord_at_one_mod2(co):
    p = sp.Poly(sum((c % 2)*x**k for k, c in co.items()), x, modulus=2)
    if p.is_zero: return None
    k = 0; f = sp.Poly(x+1, x, modulus=2)
    while True:
        qq, r = sp.div(p, f)
        if not r.is_zero: return k
        p = qq; k += 1
c0 = calpha((0,)*5); g = sp.Poly(sum(c*x**k for k, c in c0.items()), x)
print("c_0(x) = S(x,...,x) =", sp.factor(g.as_expr()))
print("order of vanishing of c_0 at x = 1 modulo 2:", ord_at_one_mod2(c0))
worst = {}
for tot in range(1, 6):
    for al in itertools.combinations_with_replacement(range(5), tot):
        a = [0]*5
        for i in al: a[i] += 1
        if max(a) > 4: continue
        o = ord_at_one_mod2(calpha(tuple(a))); need = 21 - 4*tot
        key = tot; cur = worst.get(key)
        val = 10**9 if o is None else o
        if cur is None or val < cur[0]: worst[key] = (val, tuple(a))
for tot in sorted(worst): print(f"|alpha| = {tot}: least order at x = 1 (mod 2) over all alpha = {worst[tot][0] if worst[tot][0] < 10**9 else 'identically 0 mod 2'}  at {worst[tot][1]};  needed > {20 - 4*tot}")
