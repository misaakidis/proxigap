"""O026af -- THE ESCAPE-DIGIT LAW [P]: the group ring where the fold is a ring hom, and the three-term carry.

Setting.  T in Z/2h pair-free, e3(T) in Z[zeta_2h] = Z[x]/(x^h+1); w = x - 1, pi = 1 - zeta = -w, (pi^h) = (2).
Write e3(T) = sum_{k<h} a_k w^k with a_k in Z (unique: {w^k} is a Z-basis).  Then
  (V)  v_pi(e3(T)) = min_k (k + h v_2(a_k))            [P: the valuations k + h v_2(a_k) are distinct]
so phase <=> 2 | a_k for all k, dark <=> 4 | a_k for all k, and the escape depth d(T) = min{k : 4 does not divide a_k}.
  (W)  w^h = 2(1 + w^{h/2}) (mod 4) in Z[x]/(x^h+1), h >= 8    [P: C(h,j) = 0 mod 4 for 0<j<h, j != h/2; C(h,h/2) = 2 mod 4]
  (C)  LIFT-AND-CARRY.  Let m_k in Z/4 (k < 2h) be the w-digits of e3(T) in the GROUP RING (Z/4)[x]/(x^{2h}-1).  Then
       a_k = m_k + 2 m_{k+h}  (mod 4) for k < h/2   [and + 2 m_{k+h/2} for h/2 <= k < h].
  (F)  FOLD STABILITY.  (Z/4)[x]/(x^{2h}-1) -> (Z/4)[x]/(x^{2^j}-1) is a ring hom and for k < 2^{j-1} (2^j >= 8) the
       digit m_k is unchanged by it; e3 of the folded multiset depends on multiplicities mod 8.  Hence for h >= 16 the
       digits m_0..m_5 are LIFT-INDEPENDENT functions of the 4-fold S mod 16 (multiplicities mod 8): the ANGULAR CARRY.
  (R)  m_{h+k} mod 2 = wrap_k + digit k of the sign operator L(eps) = e2(S) eps + e1(S) F(eps) + sigma3(eps) in R_h, where
       wrap_k = digit h+k of e3(S) in R_2h = F2[x]/(x^{2h}+1) for the base lift S c [0,h)  -- the dual numbers
       R_2h = R_h[W]/(W^2), W = 1 + x^h: e3(T) = e3(S) + W L(eps).  The wrap is the top-bit carry of the triple sums
       (# triples with integer sum in [h,2h), by sum mod 8) -- RADIAL, not fold-determined; L mod w^6 is 3-fold data.
  (L)  LUCAS TELESCOPE.  For every j, e3(A_j) = e1(A_j) F(e1(B_j)) in R_{h/2^j}, A_j / B_j = bit 0 / bit 1 of the
       multiplicity of S mod h/2^j -- the hypothesis-free form of §33/§37's fold laws.
THE THREE-TERM LAW (h >= 16, k <= 5):   a_k/2 = m_k/2 + wrap_k + L(eps)_k  (mod 2):  angular carry (finite: the 4-fold
mod 8) + radial wrap (the horizon) + sign (finite: the 3-fold).  d*(S) = max_eps v_w(m/2 + wrap + L(eps)); the born bound
says the coset (m/2 + wrap) + Im L never vanishes mod w^6.  The harness measures which term carries the escape.
Run: python3 experiments/o026af_escape_digit_law.py   (~3 min)"""
import sys, os, random, itertools; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026_radial_escape import phase_shadows, dstar, superset_zeta, val, lead_basis, reduce_t
from collections import Counter, defaultdict
random.seed(7)
def C(n, k):
    from math import comb; return comb(n, k)
# ---------------- integer group-ring / cyclotomic arithmetic (lists of ints)
def e3_int(T, mod, neg=False):
    """e3 of the set T as an element of Z[x]/(x^mod - 1) (neg=False) or Z[x]/(x^mod + 1) (neg=True), monomial basis."""
    r = [0] * mod
    for c in itertools.combinations(T, 3):
        s = sum(c)
        if neg: r[s % mod] += (-1) ** ((s // mod) % 2)
        else: r[s % mod] += 1
    return r
def wdigits(coef, top):
    """w-digits a_k = sum_s coef_s C(s,k) (over Z) for k < top, monomial exponents s in [0, len(coef))."""
    return [sum(c * C(s, k) for s, c in enumerate(coef) if c) for k in range(top)]
def e3_multiset(mu, mod):
    """e3 of the multiset with multiplicity function mu on Z/mod, over Z, monomial basis."""
    r = [0] * mod; pts = [u for u in range(mod) if mu[u]]
    for u, v, z in itertools.combinations(pts, 3): r[(u + v + z) % mod] += mu[u] * mu[v] * mu[z]
    for u in pts:
        for v in pts:
            if v != u: r[(2 * u + v) % mod] += C(mu[u], 2) * mu[v]
        r[(3 * u) % mod] += C(mu[u], 3)
    return r
def fold_mu(T, mod):
    mu = [0] * mod
    for t in T: mu[t % mod] += 1
    return mu
# ---------------- F2 polynomial helpers on bitmasks in R_n = F2[x]/(x^n-1)
def pmul(u, v, n):
    r = 0
    for i in range(n):
        if u >> i & 1:
            r ^= ((v << i) | (v >> (n - i))) & ((1 << n) - 1)
    return r
def sig(u, k, n):
    r = 0
    for i in range(n):
        if u >> i & 1: r ^= 1 << ((k * i) % n)
    return r
def ek(S, k, n):
    r = 0
    for c in itertools.combinations(S, k): r ^= 1 << (sum(c) % n)
    return r
def digits(u, n, top):
    Z = superset_zeta([u >> i & 1 for i in range(n)], n)
    return sum(Z[k] << k for k in range(top))
def vw(u, n):
    Z = superset_zeta([u >> i & 1 for i in range(n)], n)
    return next((k for k in range(n) if Z[k]), n)
# ================================================================ (W)
for h in (8, 16, 32, 64):
    d = wdigits([0] * h, h); tgt = [0] * h
    # (x-1)^h mod (x^h+1): expand binomially with signs
    coef = [0] * h
    for j in range(h + 1):
        s = j; c = C(h, j) * (-1) ** (h - j)
        coef[s % h] += c * ((-1) ** (s // h))
    a = wdigits(coef, h)
    assert all(v % 4 == 0 for k, v in enumerate(a) if k not in (0, h // 2)) and a[0] % 4 == 2 and a[h // 2] % 4 == 2, (h, a[:8])
print("(W) w^h = 2(1 + w^{h/2}) mod 4 in Z[x]/(x^h+1): h = 8..64")
# ================================================================ (V), (C): random T
for h in (8, 16, 32, 64):
    for _ in range(40):
        m = random.randint(3, min(2 * h, 14)); T = sorted(random.sample(range(2 * h), m))
        a = wdigits(e3_int(T, h, neg=True), h)
        mm = wdigits(e3_int(T, 2 * h), 2 * h)
        for k in range(h):
            pred = mm[k] + 2 * mm[k + h] + (2 * mm[k + h // 2] if k >= h // 2 else 0)
            assert (a[k] - pred) % 4 == 0, (h, T, k)
        # (V) against the harness's own valuation
        vform = min(k + h * ((a[k] & -a[k]).bit_length() - 1) for k in range(h) if a[k]) if any(a) else 10 ** 9
        assert vform == val(e3_int(T, h, neg=True), h)
print("(V) v_pi(e3) = min_k (k + h v2(a_k)); (C) a_k = m_k + 2 m_{k+h} (+ 2 m_{k+h/2} for k >= h/2) mod 4: h = 8..64, 160 random T")
# ================================================================ (F): fold stability and multiplicity mod 8
for h in (32, 64):
    for _ in range(40):
        m = random.randint(3, 14); T = sorted(random.sample(range(2 * h), m))
        mm = wdigits(e3_int(T, 2 * h), 8)
        for j in (3, 4, 5):
            mod = 1 << j; mf = wdigits(e3_multiset(fold_mu(T, mod), mod), min(8, mod // 2))
            assert all((mm[k] - mf[k]) % 4 == 0 for k in range(mod // 2 if mod < 16 else 8)), (h, T, j)
mu = [random.randint(0, 11) for _ in range(16)]; mu8 = [m % 8 for m in mu]
assert all((p - q) % 4 == 0 for p, q in zip(wdigits(e3_multiset(mu, 16), 6), wdigits(e3_multiset(mu8, 16), 6)))
print("(F) m_k (k < 2^{j-1}) is the digit of e3 of the 2^j-fold multiset; multiplicities matter mod 8 only")
# ================================================================ (R), (L) on the census
mem = {16: phase_shadows(16), 32: phase_shadows(32)}
for h in (16, 32):
    for S in mem[h]:
        n = h; e1, e2 = ek(S, 1, n), ek(S, 2, n)
        for _ in range(3):
            eps = [random.randint(0, 1) for _ in S]; T = sorted(s + h * e for s, e in zip(S, eps))
            mm = wdigits(e3_int(T, 2 * h), 2 * h)
            eh = sum(1 << s for s, e in zip(S, eps) if e)
            L = pmul(e2, eh, n) ^ pmul(e1, sig(eh, 2, n), n) ^ sig(eh, 3, n)
            Ld = superset_zeta([L >> i & 1 for i in range(n)], n)
            wrap = wdigits(e3_int(list(S), 2 * h), 2 * h)   # base lift: S c [0,h) inside Z/2h
            assert all(mm[k] % 2 == 0 for k in range(h)) and all((mm[h + k] - wrap[h + k] - Ld[k]) % 2 == 0 for k in range(h)), (h, S, eps)
        # (L) Lucas telescope at every rung
        for j in range(1, h.bit_length()):
            mod = h >> j; mu_ = fold_mu(S, mod)
            A = [u for u in range(mod) if mu_[u] & 1]; B = [u for u in range(mod) if mu_[u] & 2]
            lhs = ek(A, 3, mod); rhs = pmul(ek(A, 1, mod), sig(ek(B, 1, mod), 2, mod), mod)
            assert lhs == rhs, (h, S, j)
print("(R) m_{h+k} = wrap_k + digit k of L(eps) (dual numbers R_2h = R_h[W]/W^2); (L) Lucas telescope at every rung: h = 16, 32 census")
# ================================================================ the three terms on the census
def three_terms(S, h):
    """(angular carry m/2, wrap, Im L) all mod w^6, as 6-bit ints / basis; angular and L from the 4-/3-fold only."""
    mu16 = fold_mu(S, 16); mu8 = fold_mu(S, 8)
    m = wdigits(e3_multiset([v % 8 for v in mu16], 16), 6); assert all(v % 2 == 0 for v in m)
    ang = sum(((v // 2) & 1) << k for k, v in enumerate(m))
    wr = wdigits(e3_int(list(S), 2 * h), h + 6); wrap = sum((wr[h + k] & 1) << k for k in range(6))
    A3 = [u for u in range(8) if mu8[u] & 1]; B3 = [u for u in range(8) if mu8[u] & 2]
    e1 = ek(A3, 1, 8); e2 = ek(A3, 2, 8) ^ sig(ek(B3, 1, 8), 2, 8)
    cols = [digits(pmul(e2, 1 << u, 8) ^ pmul(e1, 1 << (2 * u % 8), 8) ^ (1 << (3 * u % 8)), 8, 6) for u in range(8) if mu8[u]]
    return ang, wrap, lead_basis(cols)
def depth(c, basis):
    d = reduce_t(c, basis); return 6 if d is None else d
spec = Counter(); who = Counter(); rank = Counter()
for h in (16, 32):
    for S in mem[h]:
        ang, wrap, V = three_terms(S, h)
        d = depth(ang ^ wrap, V); dtrue = dstar(S, h)[0]
        assert (dtrue >= 6 and d == 6) or dtrue == d, (h, S, dtrue, d)
        spec[(h, dtrue)] += 1; rank[(h, len(V))] += 1
        who[(h, dtrue, 'ang' if depth(ang, V) == dtrue else '-', 'wrap' if depth(wrap, V) == dtrue else '-',
             'ang=0' if ang == 0 else ('ang in ImL' if depth(ang, V) == 6 else 'ang out'),
             'wrap=0' if wrap == 0 else ('wrap in ImL' if depth(wrap, V) == 6 else 'wrap out'))] += 1
print("d*(S) = depth of (angular carry + wrap) against Im L mod w^6 reproduces the census:", dict(sorted(spec.items())))
print("rank of Im L mod w^6:", dict(sorted(rank.items())))
print("who carries the escape (h, d*, angular alone gives d*?, wrap alone gives d*?, angular status, wrap status):")
for k, v in sorted(who.items()): print("   ", k, v)
# is the wrap (or the intrinsic coset) determined by a finite fold?  h = 32 census grouped by the 4-fold multiset; h = 64 families by the 5-fold.
from o026_radial_escape import families64
fam = families64(mem[32]); mem64 = [S for F in fam.values() for S in F]
for h, pool, mod in ((32, mem[32], 16), (64, mem64, 32), (64, mem64, 16)):
    bywrap = defaultdict(set); bycoset = defaultdict(set); byd = defaultdict(set)
    for S in pool:
        ang, wrap, V = three_terms(S, h); key = tuple(fold_mu(S, mod))
        bywrap[key].add(wrap)
        # canonical coset representative: reduce ang^wrap fully against V
        x = ang ^ wrap
        for dd in sorted(V): 
            if x >> dd & 1: x ^= V[dd]
        bycoset[key].add((x, tuple(sorted(V.values()))))
        byd[key].add(dstar(S, h)[0])
    print(f"h={h}, grouped by the {mod}-fold multiset: {len(bywrap)} classes; wrap constant in {sum(len(v)==1 for v in bywrap.values())}, "
          f"coset constant in {sum(len(v)==1 for v in bycoset.values())}, d* constant in {sum(len(v)==1 for v in byd.values())}")
# ================================================================ the finite side in closed form: e2 a unit, L(x^t) mod w^6, the digit-0 kill
lead = Counter(); k0 = Counter()
for h in (16, 32):
    for S in mem[h]:
        n = h; e1, e2 = ek(S, 1, n), ek(S, 2, n); D2 = superset_zeta([e2 >> i & 1 for i in range(n)], n)
        assert D2[0] == 1 and len(S) % 4 == 2 and sum(s % 2 for s in S) % 2 == 0          # e2 a unit; |S| = 2 mod 4; |S_odd| even [M]
        n0, n1, n2, n3 = [sum(1 for s in S if s % 4 == r) for r in range(4)]
        assert D2[1] == 0 and D2[2] == (n0 * n2 + C(n1, 2) + C(n3, 2)) % 2 and D2[3] == (n0 * n3 + n1 * n2) % 2 == 0   # (e2)_1 = |S_odd|, (e2)_2, (e2)_3 class-size forms
        gens = {t: digits(pmul(e2, 1 << t, n) ^ pmul(e1, 1 << (2 * t % n), n) ^ (1 << (3 * t % n)), n, 6) for t in S}
        for t, g in gens.items():                                                            # digit 1 of L(x^t) = (e2)_1 = 0; digit 2 = (e2)_2 + t  when v(e1) >= 3
            assert g & 1 == 0 and (g >> 1) & 1 == D2[1]
            if vw(e1, n) >= 3: assert (g >> 2) & 1 == (D2[2] + t) % 2
        lead[(h, tuple(sorted(lead_basis(list(gens.values())).keys())))] += 1
        crossing = sum(1 for c in itertools.combinations(S, 3) if h <= sum(c) < 2 * h)
        k0[(h, dstar(S, h)[0] == 0, crossing % 2)] += 1
assert all(set(v) <= {2, 4} for (_, v) in lead) and all(z == c for (_, z, c) in k0)
print("finite side: e2 is a unit, (e2)_1 = |S_odd| = 0, (e2)_3 = n0 n3 + n1 n2 = 0, L(x^t) has digit 1 = 0 and digit 2 = (e2)_2 + t;")
print("   Im L mod w^6 lead digits:", dict(sorted(lead.items())), ";  d* = 0 <=> an odd number of horizon-crossing triples:", dict(sorted(k0.items())))
# ================================================================ THE WRAP LAW: the carry quotient of the integer triple polynomial
def polydiv_exact(num, den):
    num = num[:]; q = [0] * (len(num) - len(den) + 1)
    for i in range(len(q) - 1, -1, -1):
        c = num[i + len(den) - 1]; assert c % den[-1] == 0; q[i] = c // den[-1]
        for j, d in enumerate(den): num[i + j] -= q[i] * d
    assert all(v == 0 for v in num); return q
okw = Counter()
for h in (16, 32):
    for S in mem[h]:
        n = len(S); P = [0] * (3 * h); Nc = [0] * h
        for c in itertools.combinations(S, 3):
            s = sum(c); Nc[s % h] += 1
            for k in range(s + 1): P[k] += C(s, k)
        N = [sum(Nc[s] * C(s, k) for s in range(h)) for k in range(3 * h)]
        den = [C(h, i) for i in range(h + 1)]; den[0] -= 1
        Q = polydiv_exact([p - q for p, q in zip(P, N)], den)
        wrap = [sum(C(sum(c) - h, k) for c in itertools.combinations(S, 3) if h <= sum(c) < 2 * h) % 2 for k in range(h)]
        assert all(Q[k] % 2 == wrap[k] for k in range(h))
        p1 = sum(S); p2 = sum(t * t for t in S); M1 = sum(Nc[s] * s for s in range(h)); M2 = sum(Nc[s] * s * s for s in range(h))
        s1 = C(n - 1, 2) * p1; s2 = C(n - 1, 2) * p2 + (n - 2) * (p1 * p1 - p2)
        assert (s1 - M1) % h == 0 and ((s1 - M1) // h) % 2 == wrap[0] and (s2 - M2) % (2 * h) == 0 and ((s2 - M2) // (2 * h)) % 2 == wrap[1]
        okw[h] += 1
print("WRAP LAW: P_T - N = ((1+w)^h - 1) Q, wrap_k = Q_k mod 2; wrap_0 = (sum sigma - sum N_s s)/h, wrap_1 = (sum sigma^2 - sum N_s s^2)/2h (mod 2):", dict(okw))
# ================================================================ THE INTEGER MOMENT LAW and the triorthogonal translation
okm = Counter()
for h in (16, 32):
    m = h.bit_length() - 1
    for S in mem[h]:
        n = h; e1, e2 = ek(S, 1, n), ek(S, 2, n)
        Pk = [sum(C(sum(c), k) for c in itertools.combinations(S, 3)) for k in range(h + 6)]
        assert all(p % 2 == 0 for p in Pk[:h])
        base = [((Pk[k] // 2) & 1) ^ (Pk[h + k] & 1) for k in range(6)]
        for _ in range(3):
            eps = [random.randint(0, 1) for _ in S]; eh = sum(1 << s for s, e in zip(S, eps) if e)
            L = pmul(e2, eh, n) ^ pmul(e1, sig(eh, 2, n), n) ^ sig(eh, 3, n); Ld = superset_zeta([L >> i & 1 for i in range(n)], n)
            vec = [base[k] ^ Ld[k] for k in range(6)]
            T = [s_ + h * e for s_, e in zip(S, eps)]; d = val(e3_int(T, h, neg=True), h) - h
            dpred = next((k for k in range(6) if vec[k]), 6)
            assert (d >= 6 and dpred == 6) or d == dpred, (h, S, eps, d, dpred)
        # triorthogonal translation: v(e1) >= 2^J  <=>  the first J bit-columns of S have every AND-overlap even (Lucas)
        odd = [A for A in range(h) if sum(1 for t in S if all(t >> i & 1 for i in range(m) if A >> i & 1)) % 2]
        assert vw(e1, n) == (odd[0] if odd else n) and (not odd or odd[0] & (odd[0] - 1) == 0), (h, S, odd[:3], vw(e1, n))
        # phase  <=>  every AND-overlap of the bit-columns of the triple-sum matrix (bits 0..m-1 of t1+t2+t3) is even
        cols = [[(sum(c) >> i) & 1 for c in itertools.combinations(S, 3)] for i in range(m)]
        assert all(sum(all(col[r] for col in (cols[i] for i in range(m) if A >> i & 1)) for r in range(len(cols[0]))) % 2 == 0 for A in range(1 << m))
        okm[h] += 1
print("INTEGER MOMENT LAW: escape_k = floor(P_k/2) + P_{h+k} + L(eps)_k, P_j = sum_triples C(t1+t2+t3, j);  v(e1) = 2^J <=> first J bit-columns J-orthogonal;  phase <=> triple-sum bit-columns totally orthogonal:", dict(okm))
print("all assertions passed")
