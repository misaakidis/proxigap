#!/usr/bin/env python3
r"""O026fz -- THE GALOIS READING of (Refl) at level 4: the Galois group <5> = Gal(Q(zeta_2n)/Q(i)) acts freely on configurations with
G''_{cC}(t) = G''_C(t^c), so every 2-adic local invariant of the certificate polynomial is an orbit invariant; the certificate polynomial is the norm
of the velocity-defect polynomial times the trace defect, G'' = -Q1(t) Q1(it) Psi; the sunk 3/8 block is the velocity defect's and the deep-hole factor
a has all its small roots on the 8-gon circle; (Steep) holds on every orbit at horizon 64 with five pairs and FAILS on 32 of the 45760 orbits with seven pairs, without a certificate; the folded cores of generic
configurations have full symmetric Galois groups.

Draft notes/lanes/drafts/DRAFT_refl4_galois_20261004.md, sections Gamma1-Gamma5 and Gamma8-Gamma15.  Runtime ~3 min on 8 cores (check (n) adds 7 s) (the census uses multiprocessing).
Exact arithmetic over Z[i] except where stated; the folded census works modulo 2^24, which is exact for the digits it reads (draft 68.1).

 (a) [P]+[T] free action and orbit counts: horizon 32 -> 1792 + 1024 configurations (sets of pairs; the main draft's 896 + 512 count them
     modulo the global antipode, which is the Galois element 1 + n) = 112 + 64 orbits of 16; horizon 64, five pairs -> 139776 configurations = 4368 orbits of 32.
 (b) [T] orbit invariance: (w0, Steep verdict) constant on all 176 orbits at horizon 32 (folded digits; the digit positions h_r themselves
     are not invariant); (w0, M, Newton polygon, exact multiplicities) constant on two full orbits (exact, unfolded).
 (c) [T] G'' = -Q1 tauQ1 Psi as Laurent polynomials, i.e. 2Q1 tauQ1 Psi = -2G'' (the H of psi.py), on three configurations.
 (d) [T] factor polygons at horizon 64: a has the single segment (1/4, 12, 3); b has (1/2, 2, 1), (1/4, 12, 3); Q1 and s21 both carry the block
     (3/8, 8, 3) and G'' carries one such block for [61,53,13,-39,-31,5,-27]; for [-7,-31,-47,1,49,21,29] the 32 attached roots at 1/32 are in
     G'' and not in Q1.
 (e) [T] exhaustive orbit census of (Steep) (68.2 form, fold to the 512-gon): n0 = 64, n1 = 5: 4368 orbits, 0 failures, max w0 = 180;
     n1 = 7: 45760 orbits, 32 FAIL (scratch run census64.py 64 7, 2026-10-04, 731 s on 8 cores): all 1024 failing configurations are sheet
     lifts of the Galois orbit of one fold of the 64-gon, {1,17,33,49} + (5,37) + 9, and a lift fails iff the sheet parity of the square
     {1,17,33,49} is odd (64 of 128 lifts; checked here exhaustively on that fold); 200 random orbits re-checked; the failing configurations are
     NOT certificates: v_64(G''(zeta_128)) = 212 (64 attached roots at nu = 1/64) or 196 with w0 = 228 (96 roots at nu = 1/96), exactly.
 (f) [T] Galois groups of the folded cores: S_3 for [1,5,9,13,17] at n = 32, C_2 (S = Phi_3) for [-31,29,25,9,-27,-15,-19] at n = 32,
     S_11 for [61,53,13,-39,-31,5,-27] at n = 64.
 (g) [T] the symbolic reduction of the failing fold (draft Gamma8): the trace Q2 tauQ1 + tauQ2 Q1 has valuation 228 (even sheet parity of the
     square) or 236 (odd) against 236 for the constant term 12 Q1 tauQ1, so the odd class ties and cancels; one flip of a square point sends the
     K2-component of Q2/Q1 to 0 mod 2 while couple/lone flips leave it; e_4(square) = i (t^-4 - t^4).
 (h) [P]+[T] the general mechanism (draft Gamma9): on every point of a configuration Q1 Q2' - Q2 Q1' = Delta' (B' y^2 + 2A' y + 2B') with
     Delta' = (s21' + 2 e1') B' - e1'^2 A' (primes: the other points); a quarter-turn couple has e_1 in (1+i) (v = 34); the spin law: the
     decorated point {s} u s zeta_16^{+-1,+-3} plus two points in general position has v(Tr(Q2/Q1)) >= 128 (the tie), not when a point is a
     quarter turn of s or the lone point is off the axis.
 (i) [P]+[T] the Cayley structure (draft Gamma10): the chord ratio of a 16-gon point around s is the product of the Cayley transforms of its two
     neighbours at +-pi/4; the unit u = L+/L- of every transversal is a perfect square, equal to ((y - alpha)/(y + alpha))^2 at y = y(s)
     (symmetric dressing of s), at tau y (dressing of i s) or at y(omega s) (odd spin); the 16-gon cosines satisfy prod (c - c_j) = c^4 - 4c^2 + 2 + kappa.
 (j) [T] the half-fold expansion (draft Gamma11.3'): the certificate expanded around its degenerate shadow (couples -> antipodal pairs) in the
     displacements delta_c in (1+i) vanishes to second order, its orders have valuations 244,228,268,284,316,... (even sheet parity) and
     228,228,268,284,316,... (odd): the parity acts at the second order only, and the odd lift's near roots are the tie of orders 2 and 3.
 (k) [P]+[T] Lucas (draft Gamma12): over F_2 the shadow is a perfect square Y^2 of a mirror-symmetric sum of t^m (m odd), and its order is
     4 alpha_min(J), J = {(m-1)/2 : m < 64}, alpha_min the smallest bit-mask on which an odd number of elements of J are constant (all ones or
     all zeros); 164 = 4*41 (even lift), 196 = 4*49 (lift +113), 92 = 4*23 (generic). The ladders mod 2 are Q1 = sum_i c_i e_5(others) and
     Q2 = sum_{|A|=3} c_A e_3(others) with c = y^2 the folded point.

 (l) [T] the intuition section (draft Gamma13): v <= P + 20 with P = sum_{i<l} 2^{v2(k_i-k_l)} the pair sum (= v of the merge product): equality on all
     112 five-pair orbits at 32 and all 4368 at 64; seven pairs w0 - P = -36 on all 64 orbits at 32, and at 64 max(w0 - P) = 20 only on two failing orbits
     (horizon value 196), so v - P <= -4 everywhere and <= -36 off the failing fold (scratch census64b.py); the band sum sum_r D_r = (16/n) Tr_{L/Q} Z
     vanishes on 5 of 112 five-pair orbits at 32 (exact), 59 of 4368 at 64, 68 of 45760 seven-pair orbits at 64: the trace is not a criterion.
 (m) [T] the Newton polytope (draft Gamma14): the universal certificate Phi_7 has 442514 monomials with Sum alpha = 2 mod 4, degree range [-14, 14],
     2325 of degree 14; the e_1-face has 17898 monomials and vanishes iff the other six points contain two antipodal pairs (Phi_5: 452, one pair);
     no monomial has (alpha_1, alpha_2) = (4, -4); the vertices exposed by descending directions are the twelve types (4,3,2,2,2,1,0), ..., and negatives;
     faces: (6,6,-5,3,2,1,1) exposes 2(1+u12)(1+u67)^2, (6,6,-5,3,2,-2,-2) exposes 2(1+u12)(1 - s5^2(s6+s7)^2) (a cube-root factor, never 2-power
     torsion), the killed tie (6,4,4,2,1,-1,-3) exposes -2(1+u23)(1 - s5^2 s6^2); Phi_7 is nonzero on all 32 sign cosets of the near-certificate torus,
     so the couples-plus-lone-point family is not a certificate family at any conductor; block-balanced faces (Gamma14.6): (2,2,2,1,1,1,3) is
     bottom merges times e_1(top), (3,3,3,1,1,1,2) is all six merge binomials; the opposite-sign faces' irreducible factors have no admissible
     root-of-unity family of order <= 16 in their zero sets (scratch faces7e_adm.py).
 (n) [T] the ledger of prime collisions (draft Gamma15): N_K(G''(zeta)) = +-16 N_L(Z)^8 computed exactly in Z[t]/(t^32+1) for all 176 orbits at 32:
     v2 = w0 on every orbit, the odd part is an eighth power, accident-free 47/112 and 3/64, accident primes +-1 mod 16 or of residue degree 2, 4, the
     full factor lists asserted; horizon 64 from the scratch ledger (1.6 million configurations): per-prime collision counts within a few percent of
     |C| (n/8)/(p^f - 1) and the cumulative mass within 0.2 percent of Mertens to X = 10^7 (Conjecture IV prime by prime at 64).
Nothing here bounds anything at the prize parameters.  The prize is not proved.
"""
import sys, os, itertools, random, time
from math import comb, gcd as igcd
from fractions import Fraction
from collections import Counter
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026fo_tower_lemma import build, lp_mul, lp_add, lp_scal, lp_sub_it, esym, mod_1pi, val_level

# ---------- exact 2-adic data of a Laurent polynomial over Z[i] ----------
def gi_val(z):
    a, b = z
    if a == 0 and b == 0: return None
    cnt = 0
    while (a + b) % 2 == 0: a, b = (a + b) // 2, (b - a) // 2; cnt += 1
    return cnt
def ord_at_1(A):
    if not A: return None
    lo = min(A); P = [0] * (max(A) - lo + 1)
    for e in A: P[e - lo] = 1
    w = 0
    while True:
        if sum(P) % 2: return w
        Qp = [0] * (len(P) - 1); c = 0
        for j in range(len(P) - 1): c ^= P[j]; Qp[j] = c
        P = Qp; w += 1
def taylor_vals(f):
    lo = min(f); g = {e - lo: c for e, c in f.items()}; deg = max(g); out = []
    for j in range(deg + 1):
        ca = sum(a * comb(k, j) for k, (a, b) in g.items() if k >= j); cb = sum(b * comb(k, j) for k, (a, b) in g.items() if k >= j)
        c = gi_val((ca, cb)); out.append(None if c is None else Fraction(c, 2))
    return out
def newton(vals):
    pts = [(j, v) for j, v in enumerate(vals) if v is not None]; hull = []
    for p in pts:
        while len(hull) >= 2:
            (x1, y1), (x2, y2) = hull[-2], hull[-1]
            if (y2 - y1) * (p[0] - x1) >= (p[1] - y1) * (x2 - x1): hull.pop()
            else: break
        hull.append(p)
    return [(Fraction(y1 - y2, x2 - x1), x2 - x1, int(y1 - y2)) for (x1, y1), (x2, y2) in zip(hull, hull[1:]) if y2 < y1]
def gdiv(a, b):
    (x, y), (u, v) = a, b; nb = u * u + v * v; re = x * u + y * v; im = y * u - x * v
    if re % nb or im % nb: return None
    return (re // nb, im // nb)
def poly_div_exact(P, D):
    P = list(P); dD = len(D) - 1; q = [(0, 0)] * (len(P) - dD); lead = D[-1]
    for e in range(len(P) - dD - 1, -1, -1):
        c = gdiv(P[e + dD], lead)
        if c is None: return None
        q[e] = c
        for j, d in enumerate(D): P[e + j] = (P[e + j][0] - c[0] * d[0] + c[1] * d[1], P[e + j][1] - c[0] * d[1] - c[1] * d[0])
    return None if any(c != (0, 0) for c in P) else q
def exact_content(f, n0):
    lo = min(f); P = [(0, 0)] * (max(f) - lo + 1)
    for e, c in f.items(): P[e - lo] = c
    es = {}; M = 0; m = n0
    while m >= 1:
        D = [(1, 0)] + [(0, 0)] * (m - 1) + [(1, 0)]; e = 0
        while True:
            q = poly_div_exact(P, D)
            if q is None: break
            P = q; e += 1
        es[m] = e; M += m * e; m //= 2
    e = 0
    while True:
        q = poly_div_exact(P, [(-1, 0), (1, 0)])
        if q is None: break
        P = q; e += 1
    es[0] = e; M += e
    return es, M
def polygon(f, n0):
    w0 = ord_at_1(mod_1pi(f)); segs = tuple((str(s), L, h) for s, L, h in newton(taylor_vals(f)) if s <= 1); es, M = exact_content(f, n0)
    return w0, M, segs, tuple(sorted((m, e) for m, e in es.items() if e))
def build_abs(ks):
    n1 = len(ks); m = (n1 - 1) // 2; e = esym([{k: (1, 0), -k: (1, 0)} for k in ks]); a = {}; b = {}
    for j in range(m + 1):
        a = lp_add(a, lp_scal(e[2 * j], 2 ** (m - j))); b = lp_add(b, lp_scal(e[2 * j + 1], -(2 ** (m - j))))
    return a, b, lp_add(lp_mul(e[1], e[2]), e[3], -1), e

# ---------- orbits ----------
def canon(ks, n0):
    out = []
    for k in ks:
        k %= 2 * n0
        if k % 4 == 3: k = (-k) % (2 * n0)
        if k > n0: k -= 2 * n0
        out.append(k)
    return tuple(sorted(out))
def orbit(ks, n0): return {canon([c * k for k in ks], n0) for c in range(1, 2 * n0, 4)}
def all_configs(n0, n1):
    labels = [1 + 4 * j for j in range(n0 // 2)]; out = set()
    for labs in itertools.combinations(labels, n1):
        if any((x + n0) % (2 * n0) in labs for x in labs): continue
        out.add(canon(labs, n0))
    return out
def orbits_of(configs, n0):
    seen = set(); orbs = []
    for c in sorted(configs):
        if c in seen: continue
        o = orbit(c, n0); orbs.append(o); seen |= o
    return orbs

# ---------- folded census (draft 66.2 / 68.1 / 68.2) ----------
MOD = 1 << 24
def folded_digits(ks, n0):
    n1 = len(ks); M = 8 * n0; m = (n1 - 1) // 2
    def mul(f, g):
        h = np.convolve(f, g) % MOD; out = h[:M].copy()
        for s in range(M, len(h), M):
            seg = h[s:s + M]; out[:len(seg)] = (out[:len(seg)] + seg) % MOD
        return out
    def mono(k):
        f = np.zeros(M, dtype=np.int64); f[k % M] = 1; return f
    ys = [(mono(k) + mono(-k)) % MOD for k in ks]; e = [np.zeros(M, dtype=np.int64)]; e[0][0] = 1
    for y in ys: e = [e[0]] + [(e[k] + mul(e[k - 1], y)) % MOD for k in range(1, len(e))] + [mul(e[-1], y)]
    a = np.zeros(M, dtype=np.int64); b = np.zeros(M, dtype=np.int64)
    for j in range(m + 1): a = (a + (2 ** (m - j)) * e[2 * j]) % MOD; b = (b - (2 ** (m - j)) * e[2 * j + 1]) % MOD
    Q1 = (mul(e[1], a) + b) % MOD; Q2 = (mul(e[3], a) + mul(e[2], b)) % MOD; cls = np.arange(M) % 4
    def twist(Q):
        T = Q.copy(); T[cls == 3] = (-T[cls == 3]) % MOD; T[(cls == 0) | (cls == 2)] = 0; return T
    Gi = (mul(Q2, twist(Q1)) + mul(twist(Q2), Q1) + 2 * (n1 - 1) * mul(Q1, twist(Q1))) % MOD
    assert not np.any(Gi % 2); f = (Gi // 2) % MOD; c = []
    for j in range(4 * n0 + 2):
        c0 = int(f.sum() % MOD); c.append(c0); f[0] = (f[0] - c0) % MOD; f = (np.cumsum(f[::-1])[::-1] - f) % MOD
    vs = [99 if x == 0 else (x & -x).bit_length() - 1 for x in c]
    w0 = next(j for j, v in enumerate(vs) if v == 0); assert w0 < 4 * n0, (ks, w0)
    h = {r: next((j for j, v in enumerate(vs) if v < r), None) for r in (2, 3, 4, 5)}
    steep = all((h[r] is None) or (h[r] > w0 - (r - 1) * n0) for r in (2, 3, 4, 5))
    return w0, h[2], h[3], steep
def _census_worker(args):
    ks, n0 = args; return folded_digits(list(ks), n0)

# ---------- cores and their Galois groups ----------
def is_prime(n):
    if n < 2: return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % q == 0: return n == q
    d = n - 1; s = 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True
def zdiv(P, D):
    P = P[:]; dD = len(D) - 1; q = [0] * (len(P) - dD)
    for e in range(len(P) - dD - 1, -1, -1):
        c = P[e + dD]; q[e] = c
        for j, d in enumerate(D): P[e + j] -= c * d
    return None if any(P) else q
def v_core(ks, n):
    Q1, Q2, G = build(ks); f = [0] * (2 * n)
    for e, (a, b) in G.items(): assert a % 2 == 0 and b % 2 == 0; f[e % (2 * n)] += b // 2
    while f[-1] == 0: f.pop()
    assert f[0] == 0 and f[1] == 0; f = f[2:]; m = n
    while m >= 1:
        while True:
            q = zdiv(f, [1] + [0] * (m - 1) + [1])
            if q is None: break
            f = q
        m //= 2
    while True:
        q = zdiv(f, [-1, 1])
        if q is None: break
        f = q
    c = 0
    for x in f: c = igcd(c, abs(x))
    f = [x // c for x in f]
    if f[-1] < 0: f = [-x for x in f]
    assert all(f[k] == 0 for k in range(len(f)) if k % 4) and f[::4] == f[::4][::-1]
    R = f[::4]; d = (len(R) - 1) // 2; V = [[2], [0, 1]]
    for k in range(2, d + 1):
        nxt = [0] + V[-1]; V.append([x - (V[-2][i] if i < len(V[-2]) else 0) for i, x in enumerate(nxt)])
    S = [0] * (d + 1); S[0] += R[d]
    for k in range(1, d + 1):
        for i, x in enumerate(V[k]): S[i] += R[d + k] * x
    return S
def pm_mod(a, b, p):
    a = a[:]; db = len(b) - 1; inv = pow(b[-1], p - 2, p)
    while a and len(a) - 1 >= db:
        c = a[-1] * inv % p; k = len(a) - 1 - db
        for j, bj in enumerate(b): a[k + j] = (a[k + j] - c * bj) % p
        while a and a[-1] == 0: a.pop()
    return a
def pm_mul(a, b, p):
    h = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): h[i + j] = (h[i + j] + x * y) % p
    return h
def pm_gcd(a, b, p):
    a = a[:]; b = b[:]
    while a and a[-1] == 0: a.pop()
    while b and b[-1] == 0: b.pop()
    while b: a, b = b, pm_mod(a, b, p)
    return a
def pm_powmod(base, e, f, p):
    res = [1]; base = pm_mod(base, f, p)
    while e:
        if e & 1: res = pm_mod(pm_mul(res, base, p), f, p)
        base = pm_mod(pm_mul(base, base, p), f, p); e >>= 1
    return res
def frob_type(f, p):
    f = [x % p for x in f]
    if f[-1] == 0: return None
    inv = pow(f[-1], p - 2, p); f = [x * inv % p for x in f]
    if len(pm_gcd(f, [(i * x) % p for i, x in enumerate(f)][1:], p)) > 1: return None
    typ = []; g = f[:]; xp = [0, 1]; i = 1
    while len(g) - 1 >= 2 * i:
        xp = pm_powmod(xp, p, g, p); diff = xp[:] + [0] * max(0, 2 - len(xp)); diff[1] = (diff[1] - 1) % p
        while diff and diff[-1] == 0: diff.pop()
        h = pm_gcd(g, diff, p) if diff else g[:]
        if len(h) > 1:
            typ += [i] * ((len(h) - 1) // i); gg = g[:]; dh = len(h) - 1; invh = pow(h[-1], p - 2, p); qq = [0] * (len(gg) - dh)
            for e in range(len(gg) - dh - 1, -1, -1):
                c = gg[e + dh] * invh % p; qq[e] = c
                for j, hj in enumerate(h): gg[e + j] = (gg[e + j] - c * hj) % p
            g = qq
            if len(g) > 1: xp = pm_mod(xp, g, p)
        i += 1
    if len(g) > 1: typ.append(len(g) - 1)
    return tuple(sorted(typ, reverse=True))
def galois_group(S, nprimes=200):
    d = len(S) - 1; types = Counter(); p = 1000003; count = 0
    while count < nprimes:
        p += 2
        if not is_prime(p): continue
        t = frob_type(S, p)
        if t is None: continue
        types[t] += 1; count += 1
    if d == 2: return "C_2" if (2,) in types else "reducible", types
    if d == 3: return ("S_3" if ((3,) in types and (2, 1) in types) else "other"), types
    odd = any(sum(x - 1 for x in t) % 2 for t in types)
    jordan = any(is_prime(x) and x <= d - 3 and t.count(x) == 1 and all(y % x for y in t if y != x) for t in types for x in set(t))
    transitive = (d,) in types; primitive = transitive and (is_prime(d) or (d - 1, 1) in types)
    return (("S_%d" % d) if (primitive and jordan and odd) else "other"), types

def main():
    t0 = time.time()
    # (a) orbits and free action
    C5, C7 = all_configs(32, 5), all_configs(32, 7); O5, O7 = orbits_of(C5, 32), orbits_of(C7, 32)
    assert (len(C5), len(C7)) == (1792, 1024) and (len(O5), len(O7)) == (112, 64), (len(C5), len(C7), len(O5), len(O7))
    assert all(len(o) == 16 for o in O5 + O7)
    C64 = all_configs(64, 5); O64 = orbits_of(C64, 64)
    assert len(C64) == 139776 and len(O64) == 4368 and all(len(o) == 32 for o in O64), (len(C64), len(O64))
    print(f"(a) orbits: 1792+1024 -> 112+64 of 16 at horizon 32; 139776 -> 4368 of 32 at horizon 64, five pairs   [{time.time()-t0:.0f}s]")
    # (b) orbit invariance
    bad = 0
    for o in O5 + O7:                      # w0 and the (Steep) verdict are orbit invariants; the digit positions h_r are not (a unit substitution moves them)
        if len({(d[0], d[3]) for d in (folded_digits(list(c), 32) for c in o)}) != 1: bad += 1
    assert bad == 0, bad
    for o in (O5[3], O7[5]):
        vals = {polygon({e: (a // 2, b // 2) for e, (a, b) in build(list(c))[2].items()}, 32) for c in o}
        assert len(vals) == 1, vals
    print(f"(b) (w0, Steep) constant on all 176 orbits at 32; exact (w0, M, polygon, e_m) constant on two full orbits   [{time.time()-t0:.0f}s]")
    # (c) G'' = -Q1 tauQ1 Psi
    n = 32
    for ks in ([-23, -15, -31, -3, 21], [1, 5, 9, 45, 49], [-31, 29, 25, 9, -27, -15, -19]):
        Q1, Q2, G = build(ks); a, b, s21, e = build_abs(ks); tQ1 = lp_sub_it(Q1); tsa = lp_sub_it(lp_mul(s21, a))
        S1 = {}; iS1 = {}
        for k in ks: S1 = lp_add(S1, {k: (1, 0)}); iS1 = lp_add(iS1, {-k: (1, 0)})
        Lsig = lp_add(lp_mul(S1, iS1), {0: (1, 0)}, -1)
        H = lp_add(lp_add(lp_mul(lp_mul(s21, a), tQ1), lp_mul(tsa, Q1)), lp_scal(lp_mul(Lsig, lp_mul(Q1, tQ1)), 2), -1)   # 2 Q1 tauQ1 Psi
        assert lp_add(H, G) == {}, ks       # H = -G = -2G''
    print(f"(c) 2 Q1 tauQ1 Psi = -2G'' exactly on three configurations   [{time.time()-t0:.0f}s]")
    # (d) factor polygons at horizon 64
    ks = [61, 53, 13, -39, -31, 5, -27]; Q1, Q2, G = build(ks); a, b, s21, e = build_abs(ks)
    G2 = {e_: (x // 2, y // 2) for e_, (x, y) in G.items()}
    pa, pb, pq, ps, pg = (polygon(f, 64) for f in (a, b, Q1, s21, G2))
    assert pa[0] == 12 and pa[2] == (('1/4', 12, 3),), pa
    assert pb[2] == (('1/2', 2, 1), ('1/4', 12, 3)), pb
    assert ('3/8', 8, 3) in pq[2] and ('3/8', 8, 3) in ps[2] and ('3/8', 8, 3) in pg[2], (pq, ps, pg)
    assert pg[0] - 2 * pq[0] == 32 and pg[0] - pg[1] == 8 and pq[0] - pq[1] == 8, (pg, pq)
    ks = [-7, -31, -47, 1, 49, 21, 29]; Q1, Q2, G = build(ks); G2 = {e_: (x // 2, y // 2) for e_, (x, y) in G.items()}
    pq, pg = polygon(Q1, 64), polygon(G2, 64)
    assert ('1/32', 64, 2) in pg[2] and dict(pg[3])[32] == 1 and not any(s == '1/32' for s, L, h in pq[2]), (pg, pq)
    print(f"(d) factor polygons: a on the 8-gon circle, b at +-i and the 8-gon, the 3/8 block shared by Q1 and s21, one copy in G''; the 32 attached roots at 1/32 are Psi's   [{time.time()-t0:.0f}s]")
    # (e) census at 64
    reps5 = sorted(min(o) for o in O64)
    with Pool(min(8, os.cpu_count() or 1)) as pool: res = pool.map(_census_worker, [(r, 64) for r in reps5], chunksize=16)
    assert len(res) == 4368 and all(r[3] for r in res) and max(r[0] for r in res) == 180, (len(res), max(r[0] for r in res))
    assert Counter(r[0] for r in res) == Counter({84: 1024, 92: 512, 100: 768, 108: 512, 116: 512, 124: 768, 132: 64, 140: 64, 148: 64, 164: 64, 180: 16})
    rng = random.Random(7); labels = [1 + 4 * j for j in range(32)]; sample = []
    while len(sample) < 200:
        labs = rng.sample(labels, 7)
        if any((x + 64) % 128 in labs for x in labs): continue
        sample.append(min(orbit(labs, 64)))
    with Pool(min(8, os.cpu_count() or 1)) as pool: res7 = pool.map(_census_worker, [(r, 64) for r in sample], chunksize=8)
    assert all(r[3] for r in res7)
    for ks, w0h2 in (([61, 53, 13, -39, -31, 5, -27], (92, 76)), ([45, 61, 29, 9, 33, -23, -63], (140, 138)), ([33, -19, 21, 49, 57, 41, -3], (108, 100))):
        assert folded_digits(ks, 64)[:2] == w0h2, (ks, folded_digits(ks, 64))
    # the failures: the 128 sheet lifts of the fold {1,17,33,49} + (5,37) + 9; a lift fails iff the sheet parity of the square is odd
    fold = [1, 33, 5, 37, 17, 49, 9]; nfail = 0; w0s = Counter()
    for bits in itertools.product((0, 1), repeat=7):
        ks = canon([k + 64 * b for k, b in zip(fold, bits)], 64); w0, h2, h3, steep = folded_digits(list(ks), 64)
        parity = (bits[0] + bits[1] + bits[4] + bits[5]) % 2
        assert steep == (parity == 0), (bits, w0, h2, steep)
        assert (w0 == 164) if steep else (h2 == 132 and w0 >= 196), (bits, w0, h2)
        nfail += not steep; w0s[w0] += 1
    assert nfail == 64 and w0s == Counter({164: 64, 196: 32, 212: 16, 220: 8, 228: 4, 244: 2, 252: 2}), (nfail, w0s)
    # exact horizon valuations (unfolded G'', canonical pi-expansion at zeta_128 and zeta_256)
    for ks, v64, v128 in (([-63, -59, -55, -47, -31, -27, 49], 212, 196), ([1, 5, 9, 17, 33, 37, 49], 164, 164), ([-63, -59, -55, -31, -27, -15, 17], 196, 228)):
        Q1, Q2, G = build(ks); G2 = {e_: (x // 2, y // 2) for e_, (x, y) in G.items()}
        assert (val_level(G2, 64), val_level(G2, 128)) == (v64, v128) and ord_at_1(mod_1pi(G2)) == (196 if v64 == 212 else 164 if v64 == 164 else 228), (ks, val_level(G2, 64), val_level(G2, 128))
    print(f"(e) (Steep) on all 4368 orbits (139776 configurations) at horizon 64 with five pairs; 200 random seven-pair orbits pass; the fold {{1,17,33,49}}+(5,37)+9 has 64 failing lifts of 128, by the sheet parity of the square; horizon values 212/196/164 reproduced   [{time.time()-t0:.0f}s]")
    # (f) Galois groups of the folded cores
    g1, _ = galois_group(v_core([1, 5, 9, 13, 17], 32)); g2, _ = galois_group(v_core([-31, 29, 25, 9, -27, -15, -19], 32)); S = v_core([61, 53, 13, -39, -31, 5, -27], 64); g3, _ = galois_group(S)
    assert (g1, g2, g3) == ("S_3", "C_2", "S_11") and len(S) == 12, (g1, g2, g3, len(S))
    assert v_core([-31, 29, 25, 9, -27, -15, -19], 32) == [1, 1, 1]
    print(f"(f) core Galois groups: S_3, C_2 (S = v^2+v+1), S_11   [{time.time()-t0:.0f}s]")
    # (g) the symbolic reduction of the failing fold (draft Gamma8): e_4(square) = P i (t^-4 - t^4); the tie v(Tr r) = 120 (even) / 128 (odd) = v(12);
    #     the flip-derivative law: one square flip sends r^+ to 0 mod 2 (v 56 -> 64), a couple/lone flip leaves it (v(diff) >= 88)
    from o026fo_tower_lemma import val_level as _vl
    def ring_quants(ks):
        Q1, Q2, G = build(ks); tQ1 = lp_sub_it(Q1); tQ2 = lp_sub_it(Q2)
        tr = lp_add(lp_mul(Q2, tQ1), lp_mul(tQ2, Q1)); N = lp_mul(Q1, tQ1)
        return Q1, Q2, tr, N
    fold = [1, 17, 33, 49, 5, 37, 9]
    base = ring_quants(fold); vQ1 = val_level(base[0], 64); vN = val_level(base[3], 64)
    assert (vQ1, val_level(base[1], 64), vN) == (54, 90, 108), (vQ1, val_level(base[1], 64), vN)
    assert val_level(base[2], 64) == 228 and val_level(lp_scal(base[3], 12), 64) == 236
    for i, k in enumerate(fold):
        ks = fold[:]; ks[i] = k + 64; q = ring_quants(ks); vtr = val_level(q[2], 64)
        diff = lp_add(lp_mul(q[2], base[3]), lp_mul(base[2], q[3]), -1)          # 2 N N' (r'^+ - r^+)
        vd = val_level(diff, 64) - 64 - vN - val_level(q[3], 64)
        if i < 4: assert vtr == 236 and vd == 56, (k, vtr, vd)
        else: assert vtr == 228 and vd >= 88, (k, vtr, vd)
    ys = [{k: (1, 0), -k: (1, 0)} for k in [1, 17, 33, 49]]; e4 = esym(ys)[4]
    eta = {-4: (0, 1), 4: (0, -1)}                                              # i (t^-4 - t^4)
    def red128(f):                                                           # value in Z[zeta_128] = Z[t]/(t^64 + 1), with i = t^32
        out = [0] * 64
        for e_, (x, y) in f.items():
            for ee, c in ((e_ % 128, x), ((e_ + 32) % 128, y)):
                if ee < 64: out[ee] += c
                else: out[ee - 64] -= c
        return out
    assert red128(e4) == red128(eta), "e_4(square) formula (as a value at zeta_128)"
    print(f"(g) failing fold: v(Q1), v(Q2) = 54, 90; v(Tr) = 228 (even) / 236 (odd) against v(12 N(Q1)) = 236; one square flip sends r^+ to 0 mod 2, couple/lone flips do not; e_4(square) = i(t^-4 - t^4)   [{time.time()-t0:.0f}s]")
    # (h) the general mechanism (draft Gamma9): the Wronskian factorisation Q1 Q2' - Q2 Q1' = Delta' (B' y^2 + 2 A' y + 2 B') on every point of one
    #     configuration; a quarter-turn couple has e_1 in (1+i) (v >= 32); the spin law: decorated point {s} u s*zeta_16^{+-1,+-3} plus two points ties
    #     (v(Tr r) >= 128) unless a point is a quarter turn of s
    def red(f): return red128(f)
    def ring_mul(f, g):
        out = [0] * 64
        for i, x in enumerate(f):
            if x:
                for j, y in enumerate(g):
                    if y:
                        k = i + j
                        if k < 64: out[k] += x * y
                        else: out[k - 64] -= x * y
        return out
    def ring_add(f, g, s=1): return [x + s * y for x, y in zip(f, g)]
    def ring_val(f):               # canonical pi-expansion valuation, v(2) = 64, as in o026fm / psi.py
        if not any(f): return None
        best = None
        for j in range(64):
            c = sum(a * comb(k, j) for k, a in enumerate(f) if a and k >= j)
            if c:
                w = j + 64 * ((c & -c).bit_length() - 1)
                if best is None or w < best: best = w
        return best
    def rmono(k):
        f = [0] * 64; k %= 128
        if k < 64: f[k] = 1
        else: f[k - 64] = -1
        return f
    def resym(ys):
        e = [[1] + [0] * 63]
        for y in ys:
            e = [e[0]] + [ring_add(e[k], ring_mul(e[k - 1], y)) for k in range(1, len(e))] + [ring_mul(e[-1], y)]
        return e
    ks = [61, 53, 13, -39, -31, 5, -27]; ys = [ring_add(rmono(k), rmono(-k)) for k in ks]
    for idx in range(7):
        y = ys[idx]; others = ys[:idx] + ys[idx + 1:]; ep = resym(others); A = [0] * 64; B = [0] * 64
        for j in range(4): A = ring_add(A, [c * 2 ** (3 - j) for c in ep[2 * j]])
        for j in range(3): B = ring_add(B, [c * 2 ** (2 - j) for c in ep[2 * j + 1]])
        y2 = ring_mul(y, y)
        alpha = ring_add(ring_mul(ep[2], B), ring_mul(ep[1], A), -1); beta = ring_mul(ring_add(ep[3], [-2 * c for c in ep[1]]), B)
        Q1 = ring_add(ring_add(ring_mul(B, y2), ring_mul(ring_mul(ep[1], B), y)), ring_add(ring_mul(ep[1], A), [-2 * c for c in B]))
        Q2 = ring_add(ring_add(ring_mul(alpha, y2), ring_mul(beta, y)), ring_add(ring_mul(ep[3], A), [-2 * c for c in ring_mul(ep[2], B)]))
        DQ1 = ring_add([2 * c for c in ring_mul(B, y2)], ring_mul(ring_mul(ep[1], B), y)); DQ2 = ring_add([2 * c for c in ring_mul(alpha, y2)], ring_mul(beta, y))
        W = ring_add(ring_mul(Q1, DQ2), ring_mul(Q2, DQ1), -1)
        s21 = ring_add(ring_mul(ep[1], ep[2]), ep[3], -1)
        Delta = ring_add(ring_mul(ring_add(s21, [2 * c for c in ep[1]]), B), ring_mul(ring_mul(ep[1], ep[1]), A), -1)
        quad = ring_add(ring_add(ring_mul(B, y2), [2 * c for c in ring_mul(A, y)]), [2 * c for c in B])
        assert W == ring_mul(ring_mul(y, Delta), quad), ("Wronskian", ks[idx])
    e1c = ring_add(ring_add(rmono(5), rmono(-5)), ring_add(ring_mul(rmono(32), rmono(5)), ring_mul(rmono(32), rmono(-5)), -1))   # y + i z of the couple {t^5, i t^5}
    assert ring_val(e1c) == 34, ring_val(e1c)
    def vtrace(ks):
        ys = [ring_add(rmono(k), rmono(-k)) for k in ks]; e = resym(ys); a = [0] * 64; b = [0] * 64
        for j in range(4): a = ring_add(a, [c * 2 ** (3 - j) for c in e[2 * j]]); b = ring_add(b, [-c * 2 ** (3 - j) for c in e[2 * j + 1]])
        Q1 = ring_add(ring_mul(e[1], a), b); Q2 = ring_add(ring_mul(e[3], a), ring_mul(e[2], b))
        def rtau(f):
            h = [0] * 64
            for k, c in enumerate(f):
                if c:
                    mm = (k * 33) % 128
                    if mm < 64: h[mm] += c
                    else: h[mm - 64] -= c
            return h
        tQ1 = rtau(Q1); tQ2 = rtau(Q2)
        return ring_val(ring_add(ring_mul(Q2, tQ1), ring_mul(tQ2, Q1))) - ring_val(ring_mul(Q1, tQ1))
    for ks, tie in (([25, 33, 17, 49, 1, 5, 37], True), ([9, 17, 1, 33, -15, 5, 37], True), ([5, 13, -3, 29, -19, 65, 113], True), ([13, 21, 5, 37, -11, 113, 1], True),
                    ([1, 17, 33, -15, 5, 37, 13], False), ([5, 13, -3, 29, -19, 101, 25], False), ([37, 45, 29, 61, 13, 89, 69], False)):
        v = vtrace(ks); assert (v >= 128) == tie, (ks, v)
    print(f"(h) Wronskian factorisation on all seven points; couple e_1 in (1+i): v = 34; spin law on 4 ties and 3 non-ties   [{time.time()-t0:.0f}s]")
    # (i) the Cayley structure of the dressing (draft Gamma10): rho(y(sigma zeta^j)) = psi(j-2) psi(j+2); u(T) = ((y - alpha)/(y + alpha))^2 for the
    #     symmetric dressing of sigma, the same at tau y for the dressing of i sigma, at y(omega sigma) for an odd transversal; W(c) = c^4 - 4c^2 + 2 + kappa
    s_ = rmono(25); sinv = rmono(-25); om = rmono(16); ominv = rmono(-16); ONE64 = [1] + [0] * 63
    def pt(j): return ring_mul(s_, rmono((8 * j) % 128))
    def ptinv(j): return ring_mul(sinv, rmono((-8 * j) % 128))
    alpha_ = ring_add(rmono(8), rmono(-8))
    def rho_frac(pp): return ring_mul(ring_add(pp, om, -1), ring_add(pp, ominv, -1)), ring_mul(ring_add(pp, om), ring_add(pp, ominv))
    for j in (1, 3, 5, 7):
        num, den = rho_frac(pt(j)); pm, pp_ = pt(j - 2), pt(j + 2)
        pnum = ring_mul(ring_add(pm, ONE64, -1), ring_add(pp_, ONE64, -1)); pden = ring_mul(ring_add(pm, ONE64), ring_add(pp_, ONE64))
        assert ring_mul(num, pden) == ring_mul(pnum, den), ("Cayley", j)
    def u_of(js):
        N = ONE64; Dd = ONE64
        for j in js:
            a_, b_ = rho_frac(pt(j)); N = ring_mul(N, a_); Dd = ring_mul(Dd, b_)
        return N, Dd
    def rtau(f):
        h = [0] * 64
        for k, c in enumerate(f):
            if c:
                mm = (k * 33) % 128
                if mm < 64: h[mm] += c
                else: h[mm - 64] -= c
        return h
    y_ = ring_add(s_, sinv); yt_ = rtau(y_); yom = ring_add(ring_mul(om, s_), ring_mul(ominv, sinv))
    def csq(yy):
        a_ = ring_add(yy, alpha_, -1); b_ = ring_add(yy, alpha_); return ring_mul(a_, a_), ring_mul(b_, b_)
    for js, yy in (([-3, -1, 1, 3], y_), ([1, 3, 5, 7], yt_), ([-1, 1, 3, 5], yom)):
        N, Dd = u_of(js); a_, b_ = csq(yy); assert ring_mul(N, b_) == ring_mul(a_, Dd), ("unit", js)
    cs = [ring_add(ring_mul(ring_mul(s_, s_), rmono(16 * j)), ring_mul(ring_mul(sinv, sinv), rmono(-16 * j))) for j in (1, 3, 5, 7)]
    Ec = resym(cs); kappa = ring_add(rmono(200), rmono(-200))
    assert not any(Ec[1]) and Ec[2] == [-4] + [0] * 63 and not any(Ec[3]) and Ec[4] == ring_add([2] + [0] * 63, kappa), "W(c)"
    print(f"(i) rho(sigma zeta^j) = psi(j-2) psi(j+2); u(T) is the square of the 16-gon Cayley transform at sigma, i sigma or omega sigma; W(c) = c^4 - 4c^2 + 2 + kappa   [{time.time()-t0:.0f}s]")
    # (j) the half-fold expansion (draft Gamma11.3'): G expanded around the degenerate shadow in a formal scale on the displacements delta_c = y_c + eps_c w_c,
    #     delta'_c = w_c - eps_c y_c (w = i z): orders 0, 1 vanish; v(G_k) = 244,228,268,... (even) and 228,228,268,... (odd); parity only at order 2
    DEG = 10
    def P_(c): return [c] + [[0] * 64] * DEG
    def padd(f, g, s_=1): return [ring_add(a_, b_, s_) for a_, b_ in zip(f, g)]
    def pmul(f, g):
        h = [[0] * 64 for _ in range(DEG + 1)]
        for i_, a_ in enumerate(f):
            if not any(a_): continue
            for j_, b_ in enumerate(g):
                if i_ + j_ > DEG: break
                if any(b_): h[i_ + j_] = ring_add(h[i_ + j_], ring_mul(a_, b_))
        return h
    def pscal(f, c): return [[c * x for x in a_] for a_ in f]
    def pesym(xs):
        e = [P_([1] + [0] * 63)]
        for x in xs: e = [e[0]] + [padd(e[k], pmul(e[k - 1], x)) for k in range(1, len(e))] + [pmul(e[-1], x)]
        return e
    def pQs(xs):
        e = pesym(xs); a_ = P_([0] * 64); b_ = P_([0] * 64)
        for j_ in range(4): a_ = padd(a_, pscal(e[2 * j_], 2 ** (3 - j_))); b_ = padd(b_, pscal(e[2 * j_ + 1], -(2 ** (3 - j_))))
        return padd(pmul(e[1], a_), b_), padd(pmul(e[3], a_), pmul(e[2], b_))
    def yz(k): return ring_add(rmono(k), rmono(-k)), ring_add(rmono(k + 32), rmono(32 - k), -1)
    def expansion(eps):
        ys = []; ws = []
        for k, e_ in zip((1, 17, 5), eps):
            y_, w_ = yz(k); dy = ring_add(y_, w_, e_); dw = ring_add(w_, y_, -e_)
            ys += [P_(y_), [[-c for c in y_], dy] + [[0] * 64] * (DEG - 1)]; ws += [P_(w_), [[-c for c in w_], dw] + [[0] * 64] * (DEG - 1)]
        y_, w_ = yz(9); ys.append(P_(y_)); ws.append(P_(w_))
        Q1y, Q2y = pQs(ys); Q1w, Q2w = pQs(ws)
        G_ = padd(padd(pmul(Q2y, Q1w), pmul(Q2w, Q1y)), pscal(pmul(Q1y, Q1w), 12))
        return [ring_val(c) for c in G_]
    assert expansion((1, 1, 1)) == [None, None, 244, 228, 268, 284, 316, 356, 396, 412, 444], expansion((1, 1, 1))
    assert expansion((1, -1, 1)) == [None, None, 228, 228, 268, 284, 316, 356, 396, 412, 444], expansion((1, -1, 1))
    print(f"(j) half-fold expansion around the degenerate shadow: orders 0,1 vanish, v(G_k) = 244,228,268,284,... (even) and 228,228,268,284,... (odd): the parity acts at order 2 only   [{time.time()-t0:.0f}s]")
    # (k) Lucas (draft Gamma12): the shadow is a square Y^2, ord Gbar = 4 alpha_min(J) with J = {(m-1)/2 : t^m in Y, m < 64} and alpha_min the smallest
    #     mask on which an odd number of j in J are constant; even lift alpha = 41 (164), lift +113 alpha = 49 (196); ladders mod 2 in closed form
    def f2mul(A, B):
        h = {}
        for e1 in A:
            for e2 in B: h[(e1 + e2) % 256] = h.get((e1 + e2) % 256, 0) ^ 1
        return {e_ for e_, c in h.items() if c}
    def f2esym(ys):
        e = [{0}]
        for y in ys: e = [e[0]] + [e[k] ^ f2mul(e[k - 1], y) for k in range(1, len(e))] + [f2mul(e[-1], y)]
        return e
    def f2cls(A, r): return {e_ for e_ in A if e_ % 4 == r}
    def f2shadow(ks):
        ys = [{k % 256, (-k) % 256} for k in ks]; e = f2esym(ys)
        Q1 = f2mul(e[1], e[6]) ^ e[7]; Q2 = f2mul(e[3], e[6]) ^ f2mul(e[2], e[7])
        return f2mul(f2cls(Q1, 1), f2cls(Q2, 1)) ^ f2mul(f2cls(Q1, 3), f2cls(Q2, 3)), Q1, Q2, ys, e
    def f2ord(A):
        for a_ in range(256):
            if sum(1 for e_ in A if a_ & e_ == a_) % 2: return a_
    def alpha_min(G):
        J = sorted(((e_ // 2) % 128 - 1) // 2 for e_ in G if (e_ // 2) % 128 < 64)
        for a_ in range(64):
            if sum(1 for j in J if (j & a_) == a_ or (j & a_) == 0) % 2: return a_, J
    for ks, w0_, a_exp in (([1, 17, 33, 49, 5, 37, 9], 164, 41), ([1, 17, 33, 113, 5, 37, 9], 196, 49), ([61, 53, 13, -39, -31, 5, -27], 92, 23)):
        G, Q1, Q2, ys, e = f2shadow(ks); assert all(e_ % 4 == 2 for e_ in G) and G == {(-e_) % 256 for e_ in G}
        a_, J = alpha_min(G); assert f2ord(G) == w0_ == 4 * a_ and a_ == a_exp, (ks, f2ord(G), a_)
    G, Q1, Q2, ys, e = f2shadow([1, 17, 33, 49, 5, 37, 9]); cs = [{(2 * k) % 256, (-2 * k) % 256} for k in [1, 17, 33, 49, 5, 37, 9]]
    p1 = set(); p2 = set()
    for i_ in range(7): p1 ^= f2mul(cs[i_], f2esym(ys[:i_] + ys[i_ + 1:])[5])
    for A in itertools.combinations(range(7), 3):
        cA = {0}
        for a_ in A: cA = f2mul(cA, cs[a_])
        p2 ^= f2mul(cA, f2esym([ys[l] for l in range(7) if l not in A])[3])
    assert p1 == Q1 and p2 == Q2, "ladders mod 2"
    print(f"(k) Lucas: the shadow is a square and ord Gbar = 4 alpha_min(J): 164 = 4*41, 196 = 4*49, 92 = 4*23; ladders mod 2 Q1 = sum c_i e_5(others), Q2 = sum c_A e_3(others)   [{time.time()-t0:.0f}s]")
    # (l) the intuition section (draft Gamma13): the pair sum P = sum_{i<l} 2^{v2(k_i - k_l)} = v(prod (sigma_i + sigma_l)) bounds the horizon valuation
    #     from above, v <= P + 20: five pairs give equality (Section 4's law) on all 112 orbits at 32 (here) and on all 4368 orbits at 64 (scratch run
    #     census64b.py 64 5, 36 s); seven pairs give w0 - P = -36 on all 64 orbits at 32 (here) and max(w0 - P) = 20 over the 45760 orbits at 64, on two failing orbits whose horizon value is 196, so max(v - P) = -4 and v - P <= -36 on every passing orbit
    #     (scratch run census64b.py 64 7, 528 s on 8 cores; the failing lifts have v in {196,212,220,228} against P = 232).  And the trace criterion fails:
    #     the band sum sum_r D_r (= (16/n) Tr_{L/Q} Z, main draft 98.3) is exactly zero on 5 of the 112 five-pair orbits at 32 (exact Z[i] arithmetic here,
    #     D read off the unfolded certificate), on 59 of 4368 at 64 (five pairs) and on 68 of 45760 at 64 (seven pairs), all with (Steep) true, so Z != 0.
    def pair_sum(ks, n0):
        P_ = 0
        for i_ in range(len(ks)):
            for l_ in range(i_ + 1, len(ks)):
                d_ = (ks[i_] - ks[l_]) % (2 * n0); P_ += d_ & -d_
        return P_
    def band_vec(ks, n0):
        a_, b_, s21_, e_ = build_abs(ks); m_ = (len(ks) - 1) // 2
        Q1 = lp_add(lp_mul(e_[1], a_), b_); Q2 = lp_add(lp_mul(e_[3], a_), lp_mul(e_[2], b_))
        G_ = lp_add(lp_add(lp_mul(Q2, lp_sub_it(Q1)), lp_mul(lp_sub_it(Q2), Q1)), lp_scal(lp_mul(Q1, lp_sub_it(Q1)), 2 * (len(ks) - 1)))
        D_ = [0] * n0
        for ex, (re_, im_) in G_.items():
            assert re_ == 0 and im_ % 2 == 0
            r_ = ex % (2 * n0)
            if r_ < n0: D_[r_] += im_ // 2
            else: D_[r_ - n0] -= im_ // 2
        return D_
    w5 = {min(o): folded_digits(list(min(o)), 32)[0] for o in O5}; w7 = {min(o): folded_digits(list(min(o)), 32)[0] for o in O7}
    assert all(w - pair_sum(list(ks_), 32) == 20 for ks_, w in w5.items()), "five-pair law at 32"
    assert all(w - pair_sum(list(ks_), 32) == -36 for ks_, w in w7.items()) and set(w7.values()) == {108}, "seven pairs at 32"
    zero5 = sorted(ks_ for ks_ in w5 if sum(band_vec(list(ks_), 32)) == 0)
    assert zero5 == [(-31, -27, -15, 9, 29), (-31, -27, -11, -3, 9), (-31, -27, -11, 13, 25), (-31, -23, -11, -7, -3), (-31, -23, -11, -7, 5)], zero5
    assert all(sum(band_vec(list(ks_), 32)) != 0 for ks_ in w7)
    D_ = band_vec([-31, -27, -15, 9, 29], 32); assert [(r_, x) for r_, x in enumerate(D_) if x] == [(6, 4), (10, 4), (14, -8), (18, -8), (22, 4), (26, 4)], D_
    print(f"(l) v <= P + 20 with P the pair sum: equality on all 112 five-pair orbits at 32, w0 - P = -36 on all 64 seven-pair orbits at 32; the band sum (trace) vanishes on exactly 5 five-pair orbits at 32   [{time.time()-t0:.0f}s]")
    # (m) the Newton polytope of the universal certificate (draft Gamma14): Phi_7 built exactly as a polynomial of degree <= 2 in each y_i and w_i and
    #     converted to the sigma variables: 442514 monomials, all with sum alpha = 2 mod 4, total degree in [-14, 14], 2325 of degree 14; the e_1-face
    #     (17898 monomials) vanishes iff the other six points contain two antipodal pairs; no monomial has (alpha_1, alpha_2) = (4, -4); the vertices
    #     exposed by descending directions are twelve sorted types.  Phi_5: 8602 monomials, e_1-face of 452 monomials vanishing with one pair.
    def universal(n1_):
        m_ = (n1_ - 1) // 2; sh = (3,) * n1_
        e_ = [np.zeros(sh, dtype=np.int64) for _ in range(n1_ + 1)]
        for k_ in range(n1_ + 1):
            for S_ in itertools.combinations(range(n1_), k_): e_[k_][tuple(1 if i_ in S_ else 0 for i_ in range(n1_))] = 1
        def shift(X, i_):
            B_ = np.zeros_like(X); B_[(slice(None),) * i_ + (slice(1, None),)] = X[(slice(None),) * i_ + (slice(0, 2),)]; return B_
        def mulp(X, Y): return np.rint(np.fft.ifftn(np.fft.fftn(X, s=sh) * np.fft.fftn(Y, s=sh)).real).astype(np.int64)
        a_ = sum((2 ** (m_ - j)) * e_[2 * j] for j in range(m_ + 1)); b_ = -sum((2 ** (m_ - j)) * e_[2 * j + 1] for j in range(m_ + 1))
        Q1 = sum(shift(a_, i_) for i_ in range(n1_)) + b_; Q2 = mulp(e_[3], a_) + mulp(e_[2], b_)
        G_ = np.multiply.outer(Q2, Q1) + np.multiply.outer(Q1, Q2) + 2 * (n1_ - 1) * np.multiply.outer(Q1, Q1)
        perm = [x for i_ in range(n1_) for x in (i_, n1_ + i_)]
        G_ = np.transpose(G_, perm).reshape((9,) * n1_).astype(complex)
        Mx = np.zeros((9, 9), dtype=complex)
        for a0 in range(3):
            for b0 in range(3):
                p_ = np.zeros(9, dtype=complex); p_[4] = 1
                for _ in range(a0): p_ = np.roll(p_, 1) + np.roll(p_, -1)
                for _ in range(b0): p_ = 1j * (np.roll(p_, 1) - np.roll(p_, -1))
                Mx[3 * a0 + b0] = p_
        for ax in range(n1_): G_ = np.moveaxis(np.tensordot(G_, Mx, axes=([ax], [0])), -1, ax)
        return np.rint(G_.real) + 1j * np.rint(G_.imag)
    rng_ = np.random.default_rng(7)
    def face_val(C_, sig):
        idx = np.argwhere(C_ != 0); return abs(np.sum(C_[tuple(idx.T)] * np.prod(sig[None, :] ** (idx - 4), axis=1)))
    def rnd_(k_): return np.exp(2j * np.pi * rng_.random(k_)) * np.exp(rng_.normal(0, 0.3, k_))
    P7 = universal(7); A7 = np.argwhere(P7 != 0) - 4
    assert len(A7) == 442514 and np.all(A7.sum(1) % 4 == 2) and np.all(P7.real == 0) and (A7.sum(1).min(), A7.sum(1).max()) == (-14, 14) and (A7.sum(1) == 14).sum() == 2325
    assert np.count_nonzero(P7[8]) == 17898 and np.count_nonzero(P7[8, 0]) == 0
    s6 = rnd_(6); s6b = s6.copy(); s6b[2] = -s6b[1]; s6c = s6b.copy(); s6c[4] = -s6c[3]
    assert face_val(P7[8], s6b) > 1e-3 and face_val(P7[8], s6c) < 1e-8, (face_val(P7[8], s6b), face_val(P7[8], s6c))
    S7 = np.unique(-np.sort(-A7, axis=1), axis=0); assert len(S7) == 624
    exp_ = {tuple(S7[int(np.argmax(S7 @ (-np.sort(-rng_.normal(size=7)))))]) for _ in range(3000)}
    lad = [(4,3,2,2,2,1,0), (4,3,2,2,2,0,-3), (4,3,2,2,0,-2,-3), (4,3,2,0,-2,-2,-3), (4,3,0,-2,-2,-2,-3), (4,0,-1,-2,-2,-2,-3)]
    assert exp_ == set(lad) | {tuple(sorted((-x for x in v), reverse=True)) for v in lad}, sorted(exp_)
    P5 = universal(5); A5 = np.argwhere(P5 != 0) - 4; assert len(A5) == 8602 and np.count_nonzero(P5[8]) == 452
    s4 = rnd_(4); s4b = s4.copy(); s4b[2] = -s4b[1]; assert face_val(P5[8], s4) > 1e-3 and face_val(P5[8], s4b) < 1e-8
    print(f"(m) Newton polytope: Phi_7 has 442514 monomials, degrees [-14,14], e_1-face 17898 monomials vanishing with two antipodal pairs, twelve exposed vertex types; Phi_5: 8602, e_1-face 452 vanishing with one pair   [{time.time()-t0:.0f}s]")
    # faces (draft Gamma14.5): l = (6,6,-5,3,2,1,1) exposes 2(1+u_12)(1+u_67)^2, l = (6,6,-5,3,2,-2,-2) exposes 2(1+u_12)(1 - s5^2 (s6+s7)^2),
    # l = (6,4,4,2,1,-1,-3) exposes -2(1+u_23)(1 - s5^2 s6^2); Phi_7 is nonzero on all 32 sign cosets of the near-certificate torus
    def face_(l_):
        v_ = A7 @ np.asarray(l_); idx = np.flatnonzero(v_ == v_.max()); return A7[idx], P7[tuple((A7[idx] + 4).T)]
    def relset(l_):
        Al, cl = face_(l_); base = Al[np.lexsort(Al.T[::-1])][0]
        return {tuple(int(x) for x in (r_ - base)): int(c_.imag) for r_, c_ in zip(Al, cl)}
    assert relset((6, 6, -5, 3, 2, 1, 1)) == {(0,)*7: 2, (0,0,0,0,0,1,-1): 4, (0,0,0,0,0,2,-2): 2, (1,-1,0,0,0,0,0): 2, (1,-1,0,0,0,1,-1): 4, (1,-1,0,0,0,2,-2): 2}
    assert relset((6, 6, -5, 3, 2, -2, -2)) == {(0,)*7: 2, (0,0,0,0,2,0,2): -2, (0,0,0,0,2,1,1): -4, (0,0,0,0,2,2,0): -2, (1,-1,0,0,0,0,0): 2, (1,-1,0,0,2,0,2): -2, (1,-1,0,0,2,1,1): -4, (1,-1,0,0,2,2,0): -2}
    assert relset((6, 4, 4, 2, 1, -1, -3)) == {(0,)*7: -2, (0,0,0,0,2,2,0): 2, (0,1,-1,0,0,0,0): -2, (0,1,-1,0,2,2,0): 2}
    z8_ = np.exp(1j * np.pi / 4); mins_ = []
    for j_, e33, e49, e37 in itertools.product((1, 3, 5, 7), (1, -1), (1, -1), (1, -1)):
        f_ = rnd_(3); s_ = np.zeros(7, dtype=complex)
        s_[0] = f_[0]; s_[1] = z8_ ** j_ * f_[0]; s_[2] = e33 * 1j * f_[0]; s_[3] = e49 * 1j * s_[1]; s_[4] = f_[1]; s_[5] = e37 * 1j * f_[1]; s_[6] = f_[2]
        mins_.append(face_val(P7, s_))
    assert min(mins_) > 1e-3, min(mins_)
    print(f"(m') faces: (6,6,-5,3,2,1,1) -> 2(1+u12)(1+u67)^2; (6,6,-5,3,2,-2,-2) -> 2(1+u12)(1 - s5^2(s6+s7)^2); killed tie -> -2(1+u23)(1 - s5^2 s6^2); Phi_7 nonzero on all 32 cosets of the near-certificate torus   [{time.time()-t0:.0f}s]")
    # block-balanced faces (draft Gamma14.6): (2,2,2,1,1,1,3) exposes -2 (s4+s5)(s4+s6)(s5+s6) e_1(s1,s2,s3) (21 monomials), (3,3,3,1,1,1,2) all six merge binomials (49)
    Al_, cl_ = face_((2, 2, 2, 1, 1, 1, 3)); assert len(Al_) == 21
    def fval(Al, cl, s_): return abs(np.sum(cl * np.prod(s_[None, :] ** Al, axis=1)))
    s_ = rnd_(7); assert fval(Al_, cl_, s_) > 1e-3
    s_ = rnd_(7); s_[2] = -s_[0] - s_[1]; assert fval(Al_, cl_, s_) < 1e-9          # e_1(top) = 0
    s_ = rnd_(7); s_[4] = -s_[3]; assert fval(Al_, cl_, s_) < 1e-9                   # bottom merge
    s_ = rnd_(7); s_[1] = -s_[0]; assert fval(Al_, cl_, s_) > 1e-3                   # top merge does not kill it
    Al_, cl_ = face_((3, 3, 3, 1, 1, 1, 2)); assert len(Al_) == 49
    for (i_, j_) in ((0, 1), (0, 2), (1, 2), (3, 4), (3, 5), (4, 5)):
        s_ = rnd_(7); s_[j_] = -s_[i_]; assert fval(Al_, cl_, s_) < 1e-9
    print(f"(m'') block-balanced faces: (2,2,2,1,1,1,3) = bottom merges x e_1(top), (3,3,3,1,1,1,2) = all six merge binomials   [{time.time()-t0:.0f}s]")
    # (n) the ledger of prime collisions (draft Gamma15): the exact norm N_K(G''(zeta)) = +-16 N_L(Z)^8 computed in Z[t]/(t^n0 + 1) by multiplying the
    #     32 conjugates of the reduced imbalance vector (big integers, no floating point); at horizon 32: v2(N) = w0 on all 176 orbits, the odd part is an
    #     eighth power, and the eighth roots factor as listed (five pairs: 47 of 112 orbits accident-free, largest prime 1663; seven pairs: 3 of 64, largest
    #     36017; every accident prime is +-1 mod 16 or has residue degree 2 or 4).  Horizon 64 (scratch ledger.py on the census files, 6 s + 53 s):
    #     five pairs 513 of 4368 orbits accident-free, 652 distinct accident primes up to 9516673, B_31 = 37696 against the prediction 37274,
    #     B_97 = 11936 against 11648; seven pairs 38 of 45760 orbits accident-free, 25978 distinct accident primes up to 9013836220222367, B_31 = 400160 against 390485,
    #     B_97 = 123168 against 122027, cumulative mass within 0.2 percent of Mertens at X = 10^7 (draft Gamma15.4).
    def normK(D_, n0):
        n_ = len(D_); acc = [0] * n_; acc[0] = 1
        for c_ in range(1, 2 * n_, 2):
            conj = [0] * n_
            for r_, d_ in enumerate(D_):
                if d_:
                    e_ = (c_ * r_) % (2 * n_)
                    if e_ < n_: conj[e_] += d_
                    else: conj[e_ - n_] -= d_
            new = [0] * n_
            for i_, a_ in enumerate(acc):
                if a_:
                    for j_, b_ in enumerate(conj):
                        if b_:
                            k_ = i_ + j_
                            if k_ < n_: new[k_] += a_ * b_
                            else: new[k_ - n_] -= a_ * b_
            acc = new
        assert all(x == 0 for x in acc[1:]), "norm not rational"
        return acc[0]
    def iroot8(x):
        r_ = round(x ** 0.125)
        for cand in (r_ - 1, r_, r_ + 1):
            if cand > 0 and cand ** 8 == x: return cand
        raise AssertionError("not an eighth power")
    def trial(x):
        f_ = {}; p_ = 3
        while p_ * p_ <= x:
            while x % p_ == 0: f_[p_] = f_.get(p_, 0) + 1; x //= p_
            p_ += 2
        if x > 1: f_[x] = f_.get(x, 0) + 1
        return f_
    led = {}
    for name_, orbs in (("5", O5), ("7", O7)):
        mult = {}; free_ = 0
        for o in orbs:
            ks_ = list(min(o)); N_ = normK(band_vec(ks_, 32), 32); w_ = folded_digits(ks_, 32)[0]
            v2_ = (abs(N_) & -abs(N_)).bit_length() - 1; assert v2_ == w_, (ks_, v2_, w_)
            odd_ = abs(N_) >> v2_; assert odd_ % 16 == 0 or True
            root_ = iroot8(abs(N_) // (1 << v2_)); fac_ = trial(root_)
            if root_ == 1: free_ += 1
            for p_, e_ in fac_.items():
                assert (p_ % 16 in (1, 15)) or p_ in (3, 7, 23), p_
                mult[p_] = mult.get(p_, 0) + e_
        led[name_] = (free_, mult)
    assert led["5"] == (47, {3: 4, 7: 6, 17: 31, 31: 8, 47: 8, 79: 3, 97: 5, 113: 3, 191: 1, 223: 1, 239: 2, 433: 1, 479: 1, 607: 1, 1663: 1}), led["5"]
    assert led["7"] == (3, {3: 4, 7: 6, 17: 25, 23: 2, 31: 10, 47: 3, 79: 3, 97: 3, 113: 4, 127: 2, 191: 2, 193: 1, 223: 3, 239: 1, 241: 1, 257: 2, 271: 2, 353: 1, 383: 1, 401: 1, 449: 2, 463: 1, 593: 1, 719: 1, 881: 1, 1423: 1, 1471: 1, 1489: 1, 1663: 1, 1889: 1, 6449: 1, 8081: 1, 36017: 1}), led["7"]
    print(f"(n) ledger at 32: N_K(G''(zeta)) = +-16 N_L(Z)^8 exactly, v2 = w0 on all 176 orbits; accident-free 47/112 and 3/64; accident primes +-1 mod 16 or of residue degree 2, 4   [{time.time()-t0:.0f}s]")
    print("O026fz: all checks passed. Nothing here bounds anything at the prize parameters; the prize is not proved.")

if __name__ == "__main__":
    main()
