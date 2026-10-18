"""o026tz -- conic peeling: the layer-1 census as lines meeting a conic, over every field (framework section 398).

Setting (framework section 397, the parallel lane's reformulation).  Labels mu_N inside F, pair parts S of size m, ambient space
K = F[Y]_(<= m+1) of dimension m + 2, a pencil Pi = span(phi_1, phi_2) of functionals on K.  S is pierced at layer one iff
det[phi_i(V_S), phi_i(Y V_S)] = 0 (V_S the locator), iff Pi meets Ann(V_S F[Y]_(<=1)) = span{ev_s : s in S}.

Claims.
  (1) [P, any field] Conic peeling.  For a base P of size m - 1, K/(V_P F[Y]_(<=2)) ... dually: the quotient of K* by
          span{ev_s : s in P} is (V_P F[Y]_(<=2))* = F^3, where ev_x (x not in P) becomes V_P(x)(1, x, x^2): the conic.  The pencil
          becomes the span of phibar_i = (phi_i(V_P), phi_i(Y V_P), phi_i(Y^2 V_P)).  If Pi meets span{ev_P} trivially, the completions
          x with P u {x} pierced are the polygon roots of the quadratic <phibar_1 x phibar_2, (1, x, x^2)>, which is not identically zero:
          at most two, in every field, accidents included.  If Pi meets span{ev_P}, every completion is pierced by that one functional
          (one certificate for all of them).
          [T] direct piercing test = cross-product roots on 400 random bases for four pencil classes, N = 32, m = 14, a 32-bit prime
          (a completion where one pencil member is itself supported on S, e.g. phi_2 = ev_(y3) + b ev_(y4) with y3, y4 in S, counts as
          pierced: the pencil meets Ann_S; it is the fixed-functional case, one certificate).
  (2) [T] The pi-pencil (O026 section 164, rescaled: phi_1 = [Y^0] + a[Y^(m+1)], phi_2 = ev_(y3) + b ev_(y4), y4 = a/pi_0) averages
          about 0.3 S-dependent polygon completions per base against the bound 2, a few bases in a hundred carrying two; its other
          completions are captured by the fixed member phi_2 (one certificate).  Random, coefficient and evaluation pencils carry no
          S-dependent completion (accidents at a 32-bit prime); evaluation pencils only fixed captures.
  (3) [P arithmetic] At the prize (N = 128 labels, m = 60) the pi-pencil's layer-one density (60/128)(1/128) is 0.253 completions per
          base (density times N - m + 1 = 69), so the conic bound 2 per base is a factor 7.9 (2.98 bits) above it.  With the exact
          twisted weight of a product coset (section 397: 3.871 C_1 at density 1/128), the bound gives at most (2/69)/(1/128) x 3.871 =
          14.36 C_1 for the twisted layer, above the allowance 11.2 C_1; a mean of one completion per base would give 7.18 C_1, inside it.
Runtime: about 20 s.
"""
import math
import random

random.seed(398)


def is_prime(q):
    if q < 2:
        return False
    for d in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if q % d == 0:
            return q == d
    d, s = q - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, q)
        if x in (1, q - 1):
            continue
        for _ in range(s - 1):
            x = x * x % q
            if x == q - 1:
                break
        else:
            return False
    return True


N, m = 32, 14
p = next(q for q in range(2 ** 31 + 1, 2 ** 32, N) if is_prime(q))
g = next(a for a in range(2, 1000) if pow(a, (p - 1) // 2, p) != 1)
z = pow(g, (p - 1) // N, p)
MU = [pow(z, i, p) for i in range(N)]
D = m + 2                                   # dim K


def mul_lin(V, r):
    out = [0] * (len(V) + 1)
    for i, c in enumerate(V):
        out[i + 1] = (out[i + 1] + c) % p
        out[i] = (out[i] - r * c) % p
    return out


def locator(pts):
    V = [1]
    for s in pts:
        V = mul_lin(V, s)
    return V


def pad(V):
    return V + [0] * (D - len(V))


def evf(y):
    return [pow(y, j, p) for j in range(D)]


def apply(f, V):
    return sum(a * b for a, b in zip(f, pad(V))) % p


def pencil(kind):
    if kind == "pi":
        a, y3, pi0 = MU[1], MU[3], MU[5]
        y4 = a * pow(pi0, -1, p) % p
        b = random.randrange(1, p)
        f1 = [0] * D
        f1[0], f1[m + 1] = 1, a
        f2 = [(u + b * w) % p for u, w in zip(evf(y3), evf(y4))]
    elif kind == "ev":
        u = random.sample(MU, 4)
        c = [random.randrange(1, p) for _ in range(2)]
        f1 = [(x + c[0] * y) % p for x, y in zip(evf(u[0]), evf(u[1]))]
        f2 = [(x + c[1] * y) % p for x, y in zip(evf(u[2]), evf(u[3]))]
    elif kind == "coef":
        i, j, k, l = random.sample(range(D), 4)
        f1, f2 = [0] * D, [0] * D
        f1[i], f1[j], f2[k], f2[l] = 1, random.randrange(1, p), 1, random.randrange(1, p)
    else:
        f1 = [random.randrange(p) for _ in range(D)]
        f2 = [random.randrange(p) for _ in range(D)]
    return f1, f2


def pierced_direct(f1, f2, S):
    V = locator(S)
    YV = [0] + V
    a, b, c, d = apply(f1, V), apply(f1, YV), apply(f2, V), apply(f2, YV)
    if (a, b) == (0, 0) or (c, d) == (0, 0):
        return "deg"
    return "pierced" if (a * d - b * c) % p == 0 else "no"


def cross(u, v):
    return [(u[1] * v[2] - u[2] * v[1]) % p, (u[2] * v[0] - u[0] * v[2]) % p, (u[0] * v[1] - u[1] * v[0]) % p]


def conic_roots(f1, f2, P):
    VP = locator(P)
    shifts = [VP, [0] + VP, [0, 0] + VP]
    b1 = [apply(f1, s) for s in shifts]
    b2 = [apply(f2, s) for s in shifts]
    cvec = cross(b1, b2)
    if cvec == [0, 0, 0]:
        return None                               # the pencil meets span{ev_P}: persistent base
    return [i for i in range(N) if MU[i] not in P and (cvec[0] + cvec[1] * MU[i] + cvec[2] * MU[i] ** 2) % p == 0]


def main():
    stats = {}
    for kind in ("pi", "ev", "coef", "rand"):
        f1, f2 = pencil(kind)
        genuine, captured, two, persistent = 0, 0, 0, 0
        for _ in range(400):
            Pidx = random.sample(range(N), m - 1)
            P = [MU[i] for i in Pidx]
            roots = conic_roots(f1, f2, P)
            status = {i: pierced_direct(f1, f2, P + [MU[i]]) for i in range(N) if i not in Pidx}
            if roots is None:
                assert all(v in ("pierced", "deg") for v in status.values())    # every completion pierced
                persistent += 1
                continue
            assert len(roots) <= 2
            assert sorted(roots) == sorted(i for i, v in status.items() if v in ("pierced", "deg"))
            gen = [i for i in roots if status[i] == "pierced"]
            genuine += len(gen)
            captured += len(roots) - len(gen)
            two += len(gen) == 2
        stats[kind] = (genuine / 400, two, persistent)
        print(f"(1)+(2) {kind:4s}: S-dependent completions per base {genuine / 400:.3f} (bound 2), bases with two {two},"
              f" fixed-functional completions {captured / 400:.3f} per base, persistent bases {persistent}")
    assert 0.15 < stats["pi"][0] < 0.5 and stats["pi"][1] >= 1
    assert all(stats[k][0] == 0 for k in ("ev", "coef", "rand"))

    Np, mp = 128, 60
    dens_pi = (mp / Np) * (1 / Np)
    per_base = dens_pi * (Np - mp + 1)
    assert abs(per_base - 0.2527) < 1e-3 and abs(math.log2(2 / per_base) - 2.98) < 0.01
    bound = (2 / (Np - mp + 1)) / (1 / Np) * 3.871
    half = (1 / (Np - mp + 1)) / (1 / Np) * 3.871
    assert abs(bound - 14.36) < 0.01 and abs(half - 7.18) < 0.01 and half < 11.2 < bound
    print(f"(3) prize: pi-pencil {per_base:.3f} completions per base; conic bound 2 is 2^{math.log2(2 / per_base):.2f} above;"
          f" twisted layer <= {bound:.2f} C_1 (bound) vs {half:.2f} C_1 (one per base), allowance 11.2 C_1")


if __name__ == "__main__":
    main()
    print("all claims hold")
