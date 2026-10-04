# R~_5 at an antipodal five-point configuration, symbolically.  Phi_5 in sigma-variables (y_i = s_i + 1/s_i, tau y_i = i (s_i - 1/s_i),
# G = Q2 tauQ1 + tauQ2 Q1 + 2(n1-1) Q1 tauQ1, Phi'' = G/(2i)).  Wall: s_2 = -s_1 (1 + eps); W = d/d eps at 0 = -s_1 dPhi/ds_2 at the wall.
# Then R~_5(wall) := W / (-s_1 * prod of the 9 other pair factors (s_a + s_b)), checked to be a Laurent polynomial, and expressed in
# c_1 = s_1^2 + s_1^-2, w_1 = s_1 - 1/s_1 and the free points.
import sympy as sp, itertools, time
t0 = time.time()
s1, s3, s4, s5, eps = sp.symbols('s1 s3 s4 s5 eps')
I = sp.I
def esym(xs):
    e = [sp.Integer(1)]
    for x in xs:
        e = [e[0]] + [sp.expand(e[k] + e[k-1]*x) for k in range(1, len(e))] + [sp.expand(e[-1]*x)]
    return e
def Phi(sig):
    n1 = len(sig); m = (n1 - 1)//2
    def QQ(ys):
        e = esym(ys)
        a = sum(2**(m-j)*e[2*j] for j in range(m+1)); b = -sum(2**(m-j)*e[2*j+1] for j in range(m+1))
        return sp.expand(e[1]*a + b), sp.expand(e[3]*a + e[2]*b)
    ys = [s + 1/s for s in sig]; ws = [I*(s - 1/s) for s in sig]
    Q1, Q2 = QQ(ys); tQ1, tQ2 = QQ(ws)
    G = sp.expand(Q2*tQ1 + tQ2*Q1 + 2*(n1-1)*Q1*tQ1)
    return sp.expand(G/(2*I))
sig = [s1, -s1*(1+eps), s3, s4, s5]
P = Phi(sig)
P0 = P.subs(eps, 0); assert sp.simplify(P0) == 0, "merge rule"
W = sp.expand(sp.diff(P, eps).subs(eps, 0))
print("W computed", time.time()-t0, "s; terms", len(sp.Add.make_args(W)))
pairs = [(s1, s3), (s1, s4), (s1, s5), (-s1, s3), (-s1, s4), (-s1, s5), (s3, s4), (s3, s5), (s4, s5)]
den = -s1*sp.prod([a + b for a, b in pairs])
R, rem = sp.div(sp.Poly(sp.expand(W*(s1*s3*s4*s5)**8), s1, s3, s4, s5), sp.Poly(sp.expand(den*(s1*s3*s4*s5)**8), s1, s3, s4, s5))
print("division exact:", rem.is_zero)
Rexpr = sp.expand(R.as_expr()); print("R~_5(wall) Laurent terms:", len(sp.Add.make_args(Rexpr)), "degrees in s1:", sorted({m[0] for m in R.monoms()}))
# dependence on s1: through c1 = s1^2 + s1^-2 only?  test: invariance under s1 -> -s1, s1 -> 1/s1, s1 -> i s1 (c1 -> -c1 ... no: c(i s) = -c)
for name, sub in (("s1->-s1", -s1), ("s1->1/s1", 1/s1)):
    print(name, "invariant:", sp.simplify(Rexpr.subs(s1, sub) - Rexpr) == 0)
# in the free points: symmetric?
print("symmetric in free points:", sp.simplify(Rexpr.subs({s3: s4, s4: s3}, simultaneous=True) - Rexpr) == 0)
# reduce modulo 2 (coefficients): shadow
Rm2 = sp.Poly(Rexpr.subs({}), s1, s3, s4, s5)
terms = {m: int(c) for m, c in R.terms()}
odd = {m for m, c in terms.items() if c % 2}
print("terms", len(terms), "odd-coefficient terms", len(odd), "coefficient set", sorted(set(terms.values()))[:20], "...")
import pickle; pickle.dump(terms, open('R5wall.pkl', 'wb'))
print("done", time.time()-t0)
