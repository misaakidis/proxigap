"""Round note §384: coincidences split into an angular (2-adic torsion) part and a radial (odd-torus) part (about a minute
and a half).

At r, r - 1 = 2^32 m_odd with m_odd odd and smooth.  The discrete log s = log z lives in Z/(r-1) = Z/2^32 x Z/m_odd: the
angular part (the 2-power torus mu_{2^32}, "the circle") and the radial part (the odd torus).  The fold z -> z^2 is
s -> 2s: it kills the angular part after at most 32 folds and permutes the odd torus (m_odd odd).
Claims.
 (a) [P] F_full(beta, kappa) is contained in F_odd(beta, kappa) (equality of odd parts), and F_odd is the union of the
     full fibres over the at most 2^32 angular values.  A swap whose ratio prod_A (beta - y) / prod_B (beta - y) is a
     2-power root of unity collides in the odd part only.
 (b) [P] Reflection moves y -> beta^2 / y at a half label multiply V by -beta / y, a 2-power root of unity: they are
     invisible in the odd part and separated only by the angular condition prod_S y = beta^|S| (dyadic rigidity).
 (c) [T] 3-subset collisions (same product class) at r, full / odd / 2-adic: heaviest 3-swap root 50 / 50 / 55; half
     label 0 / 16128 / 2; quarter label and random 0 / 0 / 2-3 (2-adic random model about 3).  Recomputed here.
 (d) [T] 4-subset collisions (scratch run step5/odd4.py; full = mod 2^32*2508409, odd = mod 254760293^2): heaviest
     12,596 / 12,596 / 26,862; half label 337,344 / 2,694,752 / 350,824; random 0 / 0 / 14,007 (2-adic random baseline
     about 14,000).  Stated, not recomputed here.
Reading: at chiral poles the radial part is exactly as discriminating as the full group; at the achiral half label the
radial part is degenerate and the angular part cuts it.  Remaining lemma (open): radial anti-concentration of subset
sums of the odd parts of log(beta - y) at chiral poles, a statement invariant under the fold.
"""
import itertools, math, random, collections, time

r = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001; m = r - 1
FAC = {2: 32, 3: 1, 11: 1, 19: 1, 10177: 1, 125527: 1, 859267: 1, 906349: 2, 2508409: 1, 2529403: 1, 52437899: 1, 254760293: 2}
g = 7; TAB = {}


def bsgs(q, h, gq):
    s = math.isqrt(q) + 1
    if q not in TAB:
        t = {}; x = 1
        for j in range(s): t.setdefault(x, j); x = x * gq % r
        TAB[q] = (t, pow(pow(gq, s, r), r - 2, r))
    t, giant = TAB[q]; y = h
    for i in range(s + 1):
        if y in t: return (i * s + t[y]) % q
        y = y * giant % r


def dlog(h):
    X = 0; M = 1
    for q, e in FAC.items():
        gq = pow(g, m // q, r); x = 0
        for i in range(e):
            hi = pow(h * pow(g, (m - x) % m, r) % r, m // q ** (i + 1), r)
            x += (bsgs(q, hi, gq) if q > 2 else (0 if hi == 1 else 1)) * q ** i
        qe = q ** e; t = ((x - X) * pow(M, -1, qe)) % qe; X += M * t; M *= qe
    return X % m


L = 256; z = pow(g, m // L, r); mu = [pow(z, i, r) for i in range(L)]
M2 = 2 ** 32; Modd = m // M2


def census3(beta):
    idx = [i for i in range(L) if mu[i] != beta]
    ell = {i: dlog((beta - mu[i]) % r) for i in idx}
    out = {}
    for kind, mod in (("full", m), ("odd", Modd), ("2-adic", M2)):
        c = collections.Counter()
        for t in itertools.combinations(idx, 3):
            c[(sum(t) % L, (ell[t[0]] + ell[t[1]] + ell[t[2]]) % mod)] += 1
        out[kind] = sum(v * (v - 1) // 2 for v in c.values())
    return out


if __name__ == "__main__":
    assert Modd % 2 == 1 and M2 * Modd == m
    assert math.gcd(2, Modd) == 1                                   # squaring permutes the odd torus
    beta_h = pow(g, m // 512, r); y = mu[5]; sy = beta_h * beta_h % r * pow(y, r - 2, r) % r
    ratio = (beta_h - sy) * pow(beta_h - y, r - 2, r) % r
    assert pow(ratio, 512, r) == 1 and dlog(ratio) % Modd == 0    # (b) reflection ratio is 2-power torsion
    heavy = 0x352eb4c8ac47b4858dccf08c2b8176898bc2f9bab4d99a888ad89259518c2d6a
    rng = random.Random(384)
    res = {}
    for name, beta in (("heaviest", heavy), ("half label", beta_h), ("random", rng.randrange(2, r))):
        t0 = time.time(); res[name] = census3(beta)
        print(f"(c) {name:10s}: full {res[name]['full']}, odd {res[name]['odd']}, 2-adic {res[name]['2-adic']}  ({time.time() - t0:.0f}s)", flush=True)
    assert res["heaviest"]["full"] == res["heaviest"]["odd"] == 50
    assert res["half label"]["full"] == 0 and res["half label"]["odd"] == 16128
    assert res["random"]["full"] == res["random"]["odd"] == 0 and res["random"]["2-adic"] < 15
    print("ok")
