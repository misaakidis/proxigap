# Float check: (a) sigma^4 G_7 has degree <= 8 in sigma_7; (b) G_7 equals the Lagrange interpolant through the 12 merge nodes -sigma_i^{+-1}.
import cmath, random
def esym(ys):
    e = [1.0]
    for y in ys: e = [e[0]] + [e[k] + e[k-1]*y for k in range(1, len(e))] + [e[-1]*y]
    return e
def pell(ys):
    a, b = 0.0, 1.0
    for eta in ys: a, b = b - eta*a, 2*a - eta*b
    return a, b
def Qs(ys):
    a, b = pell(ys); e = esym(ys) + [0.0]*4
    return e[1]*a + b, e[3]*a + e[2]*b
def G(sig):
    n1 = len(sig); y = [s + 1/s for s in sig]; w = [1j*(s - 1/s) for s in sig]
    Q1, Q2 = Qs(y); Q1w, Q2w = Qs(w)
    return Q2*Q1w + Q2w*Q1 + 2*(n1-1)*Q1*Q1w
rng = random.Random(1)
def rnd(): return cmath.exp(2j*cmath.pi*rng.random())*(0.7 + 0.6*rng.random())
base = [rnd() for _ in range(6)]
# (a) degree: 10 random sigma_7, fit sigma^4 G as polynomial of degree 9 and look at the degree-9 coefficient
import numpy as np
xs = [rnd() for _ in range(10)]; vals = [x**4 * G(base + [x]) for x in xs]
coef = np.polyfit(xs, vals, 9)
print("deg-9 coefficient (should be ~0):", abs(coef[0]), " deg-8:", abs(coef[1]))
# (b) Lagrange through 12 merge nodes
nodes = []
for i, s in enumerate(base):
    for nu in (-s, -1/s):
        rest = base[:i] + base[i+1:]; y = s + 1/s; c = y*y - 2
        nodes.append((nu, nu**4 * (-(c*c)) * G(rest)))
x = rnd()
interp = 0
for j, (nj, gj) in enumerate(nodes):
    L = 1
    for m, (nm, _) in enumerate(nodes):
        if m != j: L *= (x - nm)/(nj - nm)
    interp += gj*L
print("G_7 direct:", G(base+[x]), " Lagrange of six G_5's:", interp/x**4, " rel.err:", abs(G(base+[x]) - interp/x**4)/abs(G(base+[x])))
# merge rule check itself
s = base[0]; print("merge check rel.err:", abs(G(base + [-s]) - (-( (s+1/s)**2 - 2)**2)*G(base[1:]))/abs(G(base+[-s])))
