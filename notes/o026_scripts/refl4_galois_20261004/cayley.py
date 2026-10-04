import sys, itertools
sys.path.insert(0, '/home/marios/source/proxigap/notes/o026_scripts/refl4_20261002')
from psi import ring, esym
n = 64; mul, add, mono, scal, tau, val = ring(n); ONE = [1] + [0] * 63; ZERO = [0] * 64
def eq(f, g): return add(f, g, -1) == ZERO
z16 = mono(8); om = mono(16); I = mono(32); sqrt2 = add(om, mono(-16)); alpha = add(z16, mono(-8))     # zeta_16, zeta_8, i, sqrt2 = om + 1/om, alpha = 2cos(pi/8)
def pw(f, k):
    out = ONE
    for _ in range(k): out = mul(out, f)
    return out
kL = 25; s = mono(kL); sinv = mono(-kL)                      # the core point sigma = t^25
def u_pt(j): return mul(s, pw(z16, j % 16)) if j % 16 >= 0 else None
def point(j): return mul(s, mono((8 * j) % 128))             # sigma zeta_16^j
def yv(p, pinv): return add(p, pinv)
def chord_num(p):   # (sqrt2 - y(p)) * p = -(p - om)(p - 1/om)
    return scal(mul(add(p, om, -1), add(p, mono(-16), -1)), -1)
# (1) rho_j = psi(j-2) psi(j+2): rho(u) = (u - om)(u - 1/om) / ((u + om)(u + 1/om)); psi(k) = (sigma zeta^k - 1)/(sigma zeta^k + 1)
ok1 = True
for j in (1, 3, 5, 7):
    u = point(j); num = mul(add(u, om, -1), add(u, mono(-16), -1)); den = mul(add(u, om), add(u, mono(-16)))
    pm = point(j - 2); pp = point(j + 2)
    pnum = mul(add(pm, ONE, -1), add(pp, ONE, -1)); pden = mul(add(pm, ONE), add(pp, ONE))
    ok1 &= eq(mul(num, pden), mul(pnum, den))
print("(1) rho_j = psi(j-2) psi(j+2) for j = 1,3,5,7:", ok1)
# (2) u(T) = prod over the transversal of rho(eps u_j)^{..}: for the symmetric dressing T_s = {j = -3,-1,1,3}: u = ((y - alpha)/(y + alpha))^2, y = y(sigma)
def rho_frac(p):     # returns (num, den) of rho(p) with p a point; rho(-p) = den/num
    return mul(add(p, om, -1), add(p, mono(-16), -1)), mul(add(p, om), add(p, mono(-16)))
def u_of(js):        # js: list of residues j mod 16 (odd), the kept points sigma zeta_16^j
    N = ONE; D = ONE
    for j in js:
        a, b = rho_frac(point(j)); N = mul(N, a); D = mul(D, b)
    return N, D
y = yv(s, sinv); yt = tau(y)                                  # y(sigma) and its quarter turn y(i sigma)
yom = yv(mul(om, s), mul(mono(-16), sinv))                    # y(omega sigma)
def cayley_sq(yy): return pw(add(yy, alpha, -1), 2), pw(add(yy, alpha), 2)
N, D = u_of([-3, -1, 1, 3]); a, b = cayley_sq(y); print("(2a) symmetric dressing of sigma: u(T) = ((y - a)/(y + a))^2 :", eq(mul(N, b), mul(a, D)))
N, D = u_of([1, 3, 5, 7]); a, b = cayley_sq(yt); print("(2b) half-octagon {1,3,5,7} (dressing of i sigma): u(T) = ((tau y - a)/(tau y + a))^2 :", eq(mul(N, b), mul(a, D)))
N, D = u_of([-1, 1, 3, 5]); a, b = cayley_sq(yom); print("(2c) odd transversal {-1,1,3,5}: u(T) = ((y(omega sigma) - a)/(y(omega sigma) + a))^2 :", eq(mul(N, b), mul(a, D)))
N, D = u_of([1, 3, 5, 15]); a2, b2 = cayley_sq(yom)
yom2 = yv(mul(mono(-16), s), mul(om, sinv)); a3, b3 = cayley_sq(yom2)
print("(2d) odd transversal {1,3,5,-1}: at y(omega sigma):", eq(mul(N, b2), mul(a2, D)), " at y(omega^-1 sigma):", eq(mul(N, b3), mul(a3, D)))
# (3) W(c) = prod_j (c - c_j) = c^4 - 4c^2 + 2 + kappa, kappa = sigma^8 + sigma^-8  (as elementary symmetric functions of the c_j)
cs = [add(mul(pw(s, 2), mono(16 * j)), mul(pw(sinv, 2), mono(-16 * j))) for j in (1, 3, 5, 7)]
E = esym(cs, mul, add, n); kappa = add(mono(8 * kL), mono(-8 * kL))
print("(3) W(c) = c^4 - 4c^2 + (2 + kappa):", E[1] == ZERO, eq(E[2], scal(ONE, -4)), E[3] == ZERO, eq(E[4], add(scal(ONE, 2), kappa)))
# (4) e_4 of the symmetric dressing = + (sigma^4 + sigma^-4); of the odd transversal = - (same)
def e4(js): 
    ys = [yv(point(j), mul(sinv, mono(-8 * j))) for j in js]; return esym(ys, mul, add, n)[4]
k4 = add(mono(4 * kL), mono(-4 * kL))
print("(4) e_4(T_sym) = +kappa_4:", eq(e4([-3, -1, 1, 3]), k4), " e_4(T_odd) = -kappa_4:", eq(e4([-1, 1, 3, 5]), scal(k4, -1)), " e_4({1,3,5,7}) = +kappa_4:", eq(e4([1, 3, 5, 7]), k4))
# (5) the dressed point's quartic: prod over the two mirror pairs = (Y^2 - alpha y Y + y^2 - 2 + sqrt2)(Y^2 - alpha' y Y + y^2 - 2 - sqrt2) : check e_1, e_2 of the four points
alphap = add(mono(24), mono(-24))      # 2cos(3pi/8) = zeta_16^3 + zeta_16^-3
ys4 = [yv(point(j), mul(sinv, mono(-8 * j))) for j in (-3, -1, 1, 3)]; E4 = esym(ys4, mul, add, n)
y2 = mul(y, y)
pred_e1 = mul(y, add(alpha, alphap)); pred_e2 = add(add(scal(y2, 2), scal(ONE, -4)), mul(mul(alpha, alphap), y2))   # e2 = (y^2-2+s2) + (y^2-2-s2) + alpha alpha' y^2
print("(5) dressing e_1 = y(alpha + alpha'):", eq(E4[1], pred_e1), " e_2 = 2y^2 - 4 + alpha alpha' y^2 (alpha alpha' = sqrt2):", eq(E4[2], pred_e2), eq(mul(alpha, alphap), sqrt2))
