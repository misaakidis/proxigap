# The certificate value at the horizon as an element of the horizon field L = Q(cos 4 pi / n) (degree n/8):
#   G''(zeta_2n) = -2 sin(2 pi/n) * Z,  Z = sum_k m_k U_2k(cos 2pi/n) = sum_j z_j eta_j,  eta_j = u^j + u^-j, u = zeta_(n/2).
# Coordinates: D_r (imbalance vector, r = 2 mod 4, r < n/2) = Chebyshev coordinates of Z;  z_j = tail sums of D = period coordinates.
# Checks: D_r = 0 unless r = 2 mod 4;  D_(n-r) = D_r;  v(Z) = v(G'') - 4 is a multiple of 8;  float check of G''(zeta) = -2 sin(2pi/n) Z;
#         content s = v_2(gcd D) = v_2(gcd z);  v = n s + omega with omega = 4 mod 8;  Boolean order of Z/2^s in F_2[x_L]/x_L^(n/8).
import sys, cmath, math
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shadow import build, val_level
from math import gcd, comb
from functools import reduce

def v2(a):
    if a == 0: return 10**9
    v = 0
    while a % 2 == 0: a //= 2; v += 1
    return v

def integer_part(G):                         # G'' = G/2 = i f with f integer: return f as {exp: int}
    f = {}
    for e, (a, b) in G.items():
        assert a % 2 == 0 and b % 2 == 0
        a //= 2; b //= 2
        assert a == 0, (e, a, b)             # G'' purely imaginary coefficients
        if b: f[e] = b                       # G'' = i f  ->  f = -i G'' : (a+bi)(-i) = b - ai, so f_e = b
    return f

def imbalance(f, n):                         # D_r = sum_q (-1)^q f_(r + q n), r in [0, n)
    D = [0] * n
    for e, c in f.items():
        q, r = divmod(e, n)
        D[r] += c if q % 2 == 0 else -c
    return D

def analyse(ks, n):
    Q1, Q2, G = build(ks)
    f = integer_part(G)
    D = imbalance(f, n)
    ok_class = all(D[r] == 0 for r in range(n) if r % 4 != 2)
    ok_sym = all(D[r] == D[n - r] for r in range(1, n))
    free = [D[2 + 4 * k] for k in range(n // 8)]                      # Chebyshev coordinates of Z
    z = [sum(free[k:]) for k in range(n // 8)]                        # period coordinates (tail sums)
    s = v2(reduce(gcd, [abs(d) for d in free], 0))
    Gpp = {e: (a // 2, b // 2) for e, (a, b) in G.items()}
    v = val_level(Gpp, n)
    # float check
    th = 2 * math.pi / n; zeta = cmath.exp(1j * math.pi / n)
    val = sum((a + 1j * b) * zeta ** e for e, (a, b) in Gpp.items())
    Z = sum(free[k] * math.sin((2 * k + 1) * th) / math.sin(th) for k in range(n // 8))
    Zp = sum(z[j] * (2 * math.cos(2 * j * th) if j else 1) for j in range(n // 8))
    flt = abs(val - (-2 * math.sin(th) * Z)) / max(1, abs(val))
    # Boolean order of Z/2^s in F_2[x_L]/(x_L^(n/8)):  eta_j = Dickson_j(c), c = 2 + x_L; mod 2 Dickson_j(x) = sum_i j/(j-i) C(j-i,i) x^(j-2i)
    m = n // 8
    def dickson_mod2(j):
        if j == 0: return {0: 1}            # eta_0 = 1 (not 2)
        out = {}
        for i in range(j // 2 + 1):
            c = (j * comb(j - i, i)) // (j - i)
            if c % 2: out[j - 2 * i] = out.get(j - 2 * i, 0) ^ 1
        return {d: 1 for d, c in out.items() if c}
    poly = [0] * m
    for j in range(m):
        if (z[j] >> s) % 2:
            for d in dickson_mod2(j):            # c^d = (2 + x_L)^d = x_L^d mod 2
                if d < m: poly[d] ^= 1
    omega_L = next((d for d in range(m) if poly[d]), None)
    return dict(ok_class=ok_class, ok_sym=ok_sym, D=free, z=z, s=s, v=v, omega=v - n * s, v_Z_mod8=(v - 4) % 8,
                vL=(v - 4) // 8, omega_L=omega_L, pred_vL=(n // 8) * s + (omega_L if omega_L is not None else -1),
                float_err=flt, Z=Z, Zp=Zp)

if __name__ == "__main__":
    n = 64
    for name, ks in [("centred   {1,17,33,113} + 9 + (5,37)", [1, 17, 33, 113, 9, 5, 37]),
                     ("uncentred {1,17,33,49}  + 9 + (5,37)", [1, 17, 33, 49, 9, 5, 37]),
                     ("galois-lane example (regime 2)", [-63, -59, -55, -47, -31, -27, 49]),
                     ("galois-lane example (regime 3)", [-63, -59, -55, -31, -27, -15, 17]),
                     ("control [61,53,13,-39,-31,5,-27]", [61, 53, 13, -39, -31, 5, -27]),
                     ("nine pairs", [1, 5, 9, 13, 17, 21, 25, 29, 33])]:
        ks = [((k + n) % (2 * n)) - n for k in ks]
        r = analyse(ks, n)
        print(name, ks, flush=True)
        print("   D (Chebyshev) =", r["D"], " z (periods) =", r["z"])
        print(f"   class/sym ok {r['ok_class']} {r['ok_sym']}; s = {r['s']}; v = {r['v']} = {n}*{r['s']} + {r['omega']}; (v-4) mod 8 = {r['v_Z_mod8']}; "
              f"v_L(Z) = {r['vL']} vs (n/8) s + omega_L = {r['pred_vL']} (omega_L = {r['omega_L']}); float err {r['float_err']:.1e}; Z = {r['Z']:.6g} = {r['Zp']:.6g}", flush=True)
