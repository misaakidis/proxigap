# Rigidity at every rung: the universal certificate Phi_{n1} at a configuration C = (t^{k_i}), its exact valuation v_m at every rung
# m (t = zeta_{2m}, v_m(2) = m), the exact order e_m, and the comparison with the explicit "wall" data of the ultrametric
# M_{il} = 2^{v_2(k_i - k_l)}.  Everything in integer Laurent polynomials; valuations by the canonical pi-expansion (exact for
# integer coefficients: j + m v_2(c_j) are pairwise distinct for j < m).
import sys, os, itertools
from math import comb
from collections import Counter, defaultdict
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'refl4_20261002'))
from shadow import lp_mul, lp_add, lp_scal, lp_sub_it

# ---------- dual Laurent polynomials over Z[i]: (value, derivative-part) ----------
def dmul(A, B): return (lp_mul(A[0], B[0]), lp_add(lp_mul(A[0], B[1]), lp_mul(A[1], B[0])))
def dadd(A, B, s=1): return (lp_add(A[0], B[0], s), lp_add(A[1], B[1], s))
def dscal(A, c): return (lp_scal(A[0], c), lp_scal(A[1], c))
def dtau(A): return (lp_sub_it(A[0]), lp_sub_it(A[1]))
def desym(xs):
    e = [({0: (1, 0)}, {})]
    for x in xs:
        e = [e[0]] + [dadd(e[k], dmul(e[k - 1], x)) for k in range(1, len(e))] + [dmul(e[-1], x)]
    return e
def build_general(points):
    """points: list of (k, sign, dual) with sigma = sign * t^k * (1 + dual*eps), eps^2 = 0.  Returns G = 2 i Phi as a dual Laurent poly."""
    n1 = len(points); mm = (n1 - 1) // 2
    ys = []
    for k, s, d in points:
        val = {k: (s, 0), -k: (s, 0)}
        der = {k: (s * d, 0), -k: (-s * d, 0)} if d else {}
        ys.append((val, der))
    e = desym(ys)
    a = ({}, {}); b = ({}, {})
    for j in range(mm + 1):
        a = dadd(a, dscal(e[2 * j], 2 ** (mm - j))); b = dadd(b, dscal(e[2 * j + 1], -(2 ** (mm - j))))
    Q1 = dadd(dmul(e[1], a), b); Q2 = dadd(dmul(e[3], a), dmul(e[2], b))
    tQ1 = dtau(Q1); tQ2 = dtau(Q2)
    return dadd(dadd(dmul(Q2, tQ1), dmul(tQ2, Q1)), dscal(dmul(Q1, tQ1), 2 * (n1 - 1)))
def integer_part(f):
    """G = 2 i * (integer Laurent poly); return that integer poly {exp: int}."""
    out = {}
    for e, (a, b) in f.items():
        assert a == 0 and b % 2 == 0, (e, a, b)
        if b // 2: out[e] = b // 2
    return out
def phi(ks):                       # Phi'' = G/(2i) at the configuration t^{k_i}
    return integer_part(build_general([(k, 1, 0) for k in ks])[0])
def phi_signed(pts):               # pts: list of (k, sign)
    return integer_part(build_general([(k, s, 0) for k, s in pts])[0])
def phi_and_point_derivative(pts, idx):
    """pts: (k, sign); returns (Phi'', sigma_idx d/dsigma_idx Phi'') as integer Laurent polys."""
    G = build_general([(k, s, 1 if j == idx else 0) for j, (k, s) in enumerate(pts)])
    return integer_part(G[0]), integer_part(G[1])

# ---------- valuations ----------
def v2(x):
    return (x & -x).bit_length() - 1
def val_rung(f, m):
    """v_m(f(zeta_{2m})) for an integer Laurent poly f, in units v(2) = m.  None if f(zeta) = 0."""
    g = [0] * m
    for e, c in f.items():
        e %= 2 * m
        if e < m: g[e] += c
        else: g[e - m] -= c
    best = None
    for j in range(m):
        cj = sum(g[k] * comb(k, j) for k in range(j, m))
        if cj:
            w = j + m * v2(cj)
            if best is None or w < best: best = w
    return best
def divexact(P, D):
    P = list(P); dD = len(D) - 1
    if len(P) <= dD: return None
    q = [0] * (len(P) - dD)
    for e in range(len(P) - dD - 1, -1, -1):
        c = P[e + dD]
        if c % D[-1]: return None
        c //= D[-1]; q[e] = c
        for j, d in enumerate(D): P[e + j] -= c * d
    return q if not any(P) else None
def exact_order_and_cofactor(f, m):
    """e_m = multiplicity of t^m + 1 in f, and the cofactor Q with f = (t^m+1)^e Q, as a Laurent poly."""
    lo = min(f); P = [0] * (max(f) - lo + 1)
    for e, g in f.items(): P[e - lo] = g
    D = [1] + [0] * (m - 1) + [1]; e = 0
    while True:
        q = divexact(P, D)
        if q is None: break
        P = q; e += 1
    return e, {i + lo: c for i, c in enumerate(P) if c}

# ---------- the ultrametric and the collision data of a rung ----------
def M(ki, kl): return (1 << 60) if ki == kl else (1 << v2(abs(ki - kl)))
def rung_data(ks, m):
    """Fold to the 2m-gon.  Classes mod m with lifts x, x+m; pair up min(a,b) points per class (merged pairs), the rest are free.
    Returns dict with p (merged pairs), kappa (collisions a*b summed), q = n1 - 2p, pairs [(i,l)], free [indices], reduced multiset."""
    n1 = len(ks); cls = defaultdict(lambda: ([], []))
    for i, k in enumerate(ks):
        x = k % m; lift = (k % (2 * m)) // m
        cls[x][lift].append(i)
    pairs = []; free = []; kappa = 0; red = []
    for x, (A, B) in cls.items():
        kappa += len(A) * len(B)
        for a, b in zip(A, B): pairs.append((a, b))
        rest = A[len(B):] + B[len(A):]
        free += rest
        if rest: red.append(len(rest))
    return {'p': len(pairs), 'kappa': kappa, 'q': n1 - 2 * len(pairs), 'pairs': pairs, 'free': free, 'red': tuple(sorted(red, reverse=True))}
def mn(x, m): return min(x, m)

# explicit valuations of the five-point data at rung m (v_m(2) = m), all pairwise M's assumed != m among the points used:
#   v(y_f +- y_i) = min(M_fi, m) + 2 ;  v(c_i) = 4 ;  v(eps_P) = min(M_P, m) + 2 ;  v(R_5) = 0 (rung >= 32, S_5 theorem)
def vA_first(ks, m, i, free):
    """v_m of A_s = prod_f (y_f^2 - y_i^2) prod_{a<b}(y_fa + y_fb) R_5  (the pair (i, -i) merged, three free points), without v(R_5).
    None when the term vanishes identically: a free point in the class of the pair modulo m (y_f^2 = y_i^2 at zeta_2m)."""
    f = [ks[j] for j in free]
    if any((x - ks[i]) % m == 0 for x in f): return None
    return sum(2 * mn(M(x, ks[i]), m) + 4 for x in f) + sum(mn(M(a, b), m) + 2 for a, b in itertools.combinations(f, 2))
def vA_second(ks, m, i, j, f):
    """v_m of the double-wall coefficient of Phi_5(i,-i,j,-j,f): the 8 pair factors other than the two walls, without v(R_5).
    None when it vanishes identically (f in the class of i or j, or i and j in one class modulo m)."""
    if (ks[f] - ks[i]) % m == 0 or (ks[f] - ks[j]) % m == 0 or (ks[i] - ks[j]) % m == 0: return None
    return 2 * (2 * mn(M(ks[i], ks[j]), m) + 4) + (2 * mn(M(ks[f], ks[i]), m) + 4) + (2 * mn(M(ks[f], ks[j]), m) + 4)

def leading_prediction(ks, m, rd):
    """At a degenerate rung (q in {1,3}) the predicted valuation of the leading Taylor coefficient of Phi'' along t near zeta_{2m},
    divided by the common factor: returns (k0, list of candidate valuations, min, unique?).  Common factor per term: k0*(m log2 m + 2)
    [the eps'] + 8(r-1) [the other merged pairs' c^2]; so we return v(Q(zeta)) predicted = min + 8(r-1) + 2*k0, where
    Phi'' = (t^m+1)^{k0} Q  (each t^m + 1 contributes the m log m, each eps' the extra 2)."""
    r = (len(ks) - 3) // 2
    if rd['q'] == 3:
        cands = [vA_first(ks, m, i, rd['free']) for (i, l) in rd['pairs']]
        k0 = 1
    elif rd['q'] == 1:
        f = rd['free'][0]
        cands = [vA_second(ks, m, i, j, f) for (i, _), (j, _) in itertools.combinations(rd['pairs'], 2)]
        k0 = 2
    else:
        return None
    live = [c for c in cands if c is not None]
    if not live: return k0, cands, None, False          # every term dead: the leading coefficient of order k0 vanishes, e_m > k0
    mnv = min(live)
    return k0, cands, mnv + 8 * (r - 1) + 2 * k0, live.count(mnv) == 1

def R5_valuation_at(pts, m):
    """pts: five (k, sign).  v_m(R_5) = v_m(Phi_5(pts)) - sum_{a<b} v_m(y_a + y_b), the pair factors evaluated exactly.
    y_a + y_b for the signed points as Laurent polys; valuations computed exactly, None if a factor vanishes."""
    f = phi_signed(pts); vf = val_rung(f, m)
    if vf is None: return None
    tot = 0
    for (ka, sa), (kb, sb) in itertools.combinations(pts, 2):
        y = {}
        for k, s in ((ka, sa), (kb, sb)):
            for e in (k, -k): y[e] = y.get(e, 0) + s
        y = {e: c for e, c in y.items() if c}
        vy = val_rung(y, m) if y else None
        if vy is None: return None
        tot += vy
    return vf - tot

# ---------- multi-dual numbers: one nilpotent eps_a per marked point; element = {frozenset(indices): Laurent poly} ----------
def mmul(A, B):
    out = {}
    for sa, fa in A.items():
        for sb, fb in B.items():
            if sa & sb: continue
            s = sa | sb; out[s] = lp_add(out[s], lp_mul(fa, fb)) if s in out else lp_mul(fa, fb)
    return {s: f for s, f in out.items() if f}
def madd(A, B, sg=1):
    out = dict(A)
    for s, f in B.items(): out[s] = lp_add(out[s], f, sg) if s in out else (f if sg == 1 else lp_scal(f, -1))
    return {s: f for s, f in out.items() if f}
def mscal(A, c): return {s: lp_scal(f, c) for s, f in A.items()}
def mtau(A): return {s: lp_sub_it(f) for s, f in A.items()}
def mesym(xs):
    one = {frozenset(): {0: (1, 0)}}
    e = [one]
    for x in xs:
        e = [e[0]] + [madd(e[k], mmul(e[k - 1], x)) for k in range(1, len(e))] + [mmul(e[-1], x)]
    return e
def build_multi(points):
    """points: list of (k, sign, label or None): sigma = sign t^k (1 + eps_label).  Returns G = 2i Phi as multi-dual."""
    n1 = len(points); mm = (n1 - 1) // 2
    ys = []
    for k, s, lab in points:
        y = {frozenset(): {k: (s, 0), -k: (s, 0)}}
        if lab is not None: y[frozenset([lab])] = {k: (s, 0), -k: (-s, 0)}
        ys.append(y)
    e = mesym(ys)
    a = {}; b = {}
    for j in range(mm + 1):
        a = madd(a, mscal(e[2 * j], 2 ** (mm - j))); b = madd(b, mscal(e[2 * j + 1], -(2 ** (mm - j))))
    Q1 = madd(mmul(e[1], a), b); Q2 = madd(mmul(e[3], a), mmul(e[2], b))
    tQ1 = mtau(Q1); tQ2 = mtau(Q2)
    return madd(madd(mmul(Q2, tQ1), mmul(tQ2, Q1)), mscal(mmul(Q1, tQ1), 2 * (n1 - 1)))
def wall_coefficient(pts, merged):
    """pts: list of (k, sign); merged: list of indices l whose point is moved off its wall as sigma_l (1 + eps_l).
    Returns the integer Laurent poly  prod_l (sigma_l d/dsigma_l) Phi''  at pts  (mixed first derivative in every eps_l)."""
    labs = {l: a for a, l in enumerate(merged)}
    G = build_multi([(k, s, labs.get(j)) for j, (k, s) in enumerate(pts)])
    key = frozenset(range(len(merged)))
    return integer_part(G.get(key, {}))
def v_w(k, m):
    """v_m(sigma - 1/sigma) for sigma = +-t^k:  v(t^{2k} - 1) = 2 for k odd, m >= 4."""
    return 2
