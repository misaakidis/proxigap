"""O026aq -- THE STRUCTURE THEOREM PROVED FOR ALL N, AND THE BORN BOUND ON THE DEEP BRANCH IN CLOSED FORM.

SETTING.  N = 2n, R_N = F2[x]/(x^N - 1), W = 1 + x^n (W^2 = 0), fold R_N -> R_n (x -> x, a ring hom commuting with sigma3),
base lift s (polynomials of degree < n), carry gamma(g) = W-component of c(s(g)) for g c-null in R_n.  Every lift of g is
s(g) + W eps, and c(s(g) + W eps) = W (gamma(g) + g^2 eps + sigma3(eps))  [P].
STRUCTURE THEOREM [P, all N].  K_N = { x^t (1 + W delta) : delta in R_n^{sigma3} }.  Proof by induction on N: the fold of
f in K_N lies in K_n, so f-bar = x^t (1 + W' delta'), W' = 1 + x^{n/2}, delta' sigma3-invariant in R_{n/2}; rotating, t = 0;
g = 1 + W' delta' has g^2 = 1, so a lift is c-null iff gamma(g) in Im(1 + sigma3) = ker(pi), pi = weight parity on each
<3>-orbit of Z/n (the coinvariants).  LEMMA L: pi(gamma(g)) != 0 unless delta' in {0, 1} (the two rotations 1, x^{n/2}).
  (i) CLOSED FORM.  With V = 1 + x^{n/2} in R_N (V^2 = W, V^4 = 0, sigma3(V) = V + V^2 + V^3) and D = s(delta) of degree
      < n/2, c(1 + VD) = V(D + sigma3 D) + V^2(D^2 + sigma3 D) + V^3(D^3 + sigma3 D), and D + sigma3 D = V E with
      E = beta1 + V beta2, beta_q = { 3j mod n/2 : j in L, floor(3j/(n/2)) = q } (L = supp delta), so
         gamma(1 + W' delta) = beta1 + W' beta2 + delta^2 + sigma3(delta) + W'(delta^3 + sigma3(delta))     in R_n.
  (ii) On every +n/2-INVARIANT orbit O (levels k <= m-4 and the orbit {n/4, 3n/4}) pi(W' u)_O = 0, so
      pi(gamma)_O = pi(beta1)_O + pi(delta^2)_O + pi(delta)_O = a_{O'} . carry(O') + 0 + 0 = a_{O'}   (k <= m-4),
      where O' is the orbit of Z/(n/2) whose lift lies in O and carry(O') = #{j in lift(O') : 3j mod n >= n/2} mod 2
      = (sum of the lifts of O') / (n/4) mod 2 = 2^{m-k-3} -+ 1 mod 2 = 1  (the two cosets of <3>: sum = 2^{m-2}(2^{m-k-3} -+ 1)).
  (iii) If every a_{O'} at levels <= m-4 vanishes, delta' lies in the span of the three top orbits {n/8, 3n/8}, {n/4}, {0},
      and gamma lives in the subring F2[x^{n/8}] = R_8: the n = 8 computation is universal, and there pi(gamma) != 0 on all
      six non-rotations.  Hence Lemma L, hence the theorem, |K_N| = n 2^{#orbits(Z/n)} = n^3/2, fold image = rotations.
BORN BOUND ON THE DEEP BRANCH [P, h = 2n >= 64].  d*(S) = max_eps v(gamma + (1 + sigma3) eps) and Im(1 + sigma3) mod w^6 =
span{w^2 + w^3, w^4} =: V6 (n-independent), so d* <= 5 whenever gamma mod w^6 is not in V6.  Mod w^8 the fold to R_8 kills
W', gamma = beta1 + delta^2 + sigma3(delta) is LINEAR in delta', and by Lucas digit 1 = #odd, digit 5 = #(5,7 mod 8):
      gamma_1 = a_+ + a_-,   gamma_5 = a_-     (a_+-: the two level-0 orbits of Z/(n/2), the odd residues 1,3 / 5,7 mod 8),
so every MIXED deep member ((a_+, a_-) != 0) has gamma mod w^6 outside V6: d* <= 5, and d* <= 1 when exactly one class is present.
Run: python3 experiments/o026aq_structure_proof.py [256]   (~2 min; with 256 about 5 min)"""
import sys, os, time, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026ai_kernel_census import kernel, pmul, sig, c, dig, digs, wpow, dstar_pure
from o026_radial_escape import lead_basis, reduce_t
from collections import Counter
random.seed(46)
def orbits_of(n):
    seen = set(); out = []
    for j in range(n):
        if j in seen: continue
        O = []; k = j
        while k not in seen: seen.add(k); O.append(k); k = 3 * k % n
        out.append(tuple(sorted(O)))
    return out
def carry(f, n): return c(f, 2 * n) >> n
def pi(u, orbs): return tuple(sum(u >> j & 1 for j in O) % 2 for O in orbs)
def closed_gamma(L, n):
    half = n // 2; Wp = 1 ^ (1 << half); d = sum(1 << j for j in L); b1 = b2 = 0
    for j in L:
        q, jp = divmod(3 * j, half)
        if q == 1: b1 ^= 1 << jp
        if q == 2: b2 ^= 1 << jp
    d2 = pmul(d, d, n); s3 = sig(d, 3, n)
    return b1 ^ pmul(Wp, b2, n) ^ d2 ^ s3 ^ pmul(Wp, pmul(d2, d, n) ^ s3, n)
def fold8(u, n):
    r = 0
    for j in range(n):
        if u >> j & 1: r ^= 1 << (j % 8)
    return r
def level(O, m): return (O[0] & -O[0]).bit_length() - 1 if O[0] else m
# ================================================================ A + C. closed form, coinvariant rows, carry parities
for n in (8, 16, 32, 64, 128):
    m = n.bit_length() - 1; half = n // 2; Wp = 1 ^ (1 << half)
    orbs, orbs_h = orbits_of(n), orbits_of(half)
    inv = [O for O in orbs if all((j + half) % n in O for j in O)]
    assert len(orbs) == 2 * m - 1 and len(orbs_h) == 2 * m - 3
    # Im(1 + sigma3) = ker(pi): rank n - #orbits, and every (1+sigma3)u has even weight on every orbit
    cols = [(1 << j) ^ (1 << (3 * j % n)) for j in range(n)]
    assert len(lead_basis(cols)) == n - len(orbs) and all(not any(pi(u, orbs)) for u in cols)
    rows = {}; t0 = time.time()
    for a in range(1 << len(orbs_h)):
        L = [j for i, O in enumerate(orbs_h) if a >> i & 1 for j in O]
        d = sum(1 << j for j in L); g = 1 ^ pmul(Wp, d, n); assert c(g, n) == 0
        gam = carry(g, n); assert gam == closed_gamma(L, n), (n, L)
        p = pi(gam, orbs)
        assert any(p) == (d not in (0, 1)), (n, L)                          # Lemma L, measured form
        for O in inv:
            k = level(O, m)
            if k <= m - 4:
                Op = [i for i, Oh in enumerate(orbs_h) if set(Oh) <= set(O)]; assert len(Op) == 1
                assert p[orbs.index(O)] == (a >> Op[0] & 1)                 # identity on the invariant orbits
            else: assert k == m - 2 and p[orbs.index(O)] == 0
        if a and a & (a - 1) == 0: rows[orbs_h[a.bit_length() - 1]] = [O for i, O in enumerate(orbs) if p[i]]
    # the single-orbit rows: top three orbits
    for Oh, R in rows.items():
        k = level(Oh, m - 1) if Oh[0] else None
        if Oh[0] == 0: assert R == []
        elif Oh[0] == n // 4: assert R == [(half,)], (n, Oh, R)
        elif Oh == (n // 8, 3 * n // 8) and m >= 3: assert sorted(R) == sorted([O for O in orbs if level(O, m) == m - 3]), (n, Oh, R)
        else: assert len(R) == 1 and set(Oh) <= set(R[0]), (n, Oh, R)
    # carry parity = (sum of lifts)/(n/4) mod 2; = 1 at levels <= m-4 and for {n/4}; 0 for {n/8, 3n/8} and {0}
    for Oh in orbs_h:
        cnt = sum(1 for j in Oh if (3 * j) // half == 1) % 2
        assert cnt == (sum(Oh) // (n // 4)) % 2
        k = level(Oh, m - 1) if Oh[0] else m
        assert cnt == (1 if (k <= m - 4 or Oh[0] == n // 4) else 0), (n, Oh, cnt)
    print(f"n={n} (N={2*n}): closed form of gamma(1 + W'delta) on all {1 << len(orbs_h)} sigma3-invariant delta'; Im(1+sigma3) = ker pi; "
          f"pi(gamma) != 0 exactly off the two rotations; rows: identity on the {sum(1 for O in inv if level(O, m) <= m-4)} invariant orbits, "
          f"{{n/4}} -> {{n/2}}, {{n/8,3n/8}} -> both level-(m-3) orbits; carry parities as derived;  {time.time()-t0:.1f}s")
# universality of the n = 8 residual case: gamma of a top-three-orbit delta' at n is the n = 8 gamma in x^{n/8}
for n in (32, 64, 128):
    half = n // 2; Wp = 1 ^ (1 << half); top = [(n // 8, 3 * n // 8), (n // 4,), (0,)]
    for a in range(1, 8):
        L = [j for i, O in enumerate(top) if a >> i & 1 for j in O]
        gam = carry(1 ^ pmul(Wp, sum(1 << j for j in L), n), n)
        L8 = [j * 8 // n for j in L]; gam8 = carry(1 ^ pmul(1 ^ (1 << 4), sum(1 << j for j in L8), 8), 8)
        assert gam == sum(1 << (j * n // 8) for j in range(8) if gam8 >> j & 1), (n, L)
print("the top-three-orbit case is the n = 8 computation in the subring F2[x^(n/8)] (n = 32, 64, 128)")
# ================================================================ B. the criterion against the enumerated kernels
for N in (16, 32, 64):
    n = N // 2; K = set(kernel(N)); half = n // 2; Wp = 1 ^ (1 << half); orbs = orbits_of(n); orbs_h = orbits_of(half)
    hit = 0
    for a in range(1 << len(orbs_h)):
        d = sum(1 << j for i, O in enumerate(orbs_h) if a >> i & 1 for j in O); g = 1 ^ pmul(Wp, d, n)
        lifts = {(g ^ e) | (e << n) for e in range(1 << n)} if n <= 16 else None
        has = any(f in K for f in lifts) if lifts is not None else any((f & ((1 << n) - 1) ^ (f >> n)) == g for f in K)
        assert has == (not any(pi(carry(g, n), orbs))), (N, a); hit += has
    assert hit == 2
    print(f"N={N}: a lift of 1 + W'delta' is in K_N iff pi(gamma) = 0, against the enumerated K_N ({len(K)} elements): only the two rotations lift")
# ================================================================ D. the born bound on the deep branch in closed form
V6 = {0, 0b1100, 0b10000, 0b11100}
for n in (8, 16, 32, 64, 128):
    im6 = lead_basis([digs((1 << j) ^ (1 << (3 * j % n)), n, 6) for j in range(n)])
    span = {0}
    for b in im6.values(): span |= {s ^ b for s in span}
    assert span == V6, (n, span)
print("Im(1 + sigma3) mod w^6 = span{w^2 + w^3, w^4} for n = 8..128 (n-independent: (1+sigma3)w^k = w^k(1 + (1+w+w^2)^k))")
ns = [16, 32, 64, 128] + ([256] if '256' in sys.argv else [])
for n in ns:
    m = n.bit_length() - 1; half = n // 2; Wp = 1 ^ (1 << half); orbs_h = orbits_of(half); t0 = time.time()
    plus = orbs_h.index(tuple(sorted(j for j in range(half) if j % 8 in (1, 3)))); minus = orbs_h.index(tuple(sorted(j for j in range(half) if j % 8 in (5, 7))))
    spec = Counter(); lin = {}
    for a in range(1 << len(orbs_h)):
        L = [j for i, O in enumerate(orbs_h) if a >> i & 1 for j in O]
        d = sum(1 << j for j in L); g = 1 ^ pmul(Wp, d, n); gam = carry(g, n)
        b1 = 0
        for j in L:
            q, jp = divmod(3 * j, half)
            if q == 1: b1 ^= 1 << jp
        d8 = fold8(d, n); g8 = fold8(gam, n)
        assert g8 == fold8(b1, n) ^ pmul(d8, d8, 8) ^ sig(d8, 3, 8)              # gamma mod w^8 = beta1 + delta^2 + sigma3 delta
        lin[a] = g8; D = dig(g8, 8)
        ap, am = a >> plus & 1, a >> minus & 1
        if n >= 32: assert (D[1], D[5]) == ((ap + am) % 2, am), (n, L, D)          # the two digits in closed form
        P = [t for t in range(n) if g >> t & 1]
        mixed = any(t % 2 for t in P) and any(t % 2 == 0 for t in P)
        assert mixed == ((ap, am) != (0, 0))
        if len(P) < 3 or not mixed: continue
        assert digs(gam, n, 6) not in V6                                              # strong born bound
        ds = dstar_pure(g, n); spec[(ap, am, ds)] += 1
        assert ds <= (5 if ap == am else 1)
    for _ in range(300):
        a, b = random.randrange(1 << len(orbs_h)), random.randrange(1 << len(orbs_h)); assert lin[a ^ b] == lin[a] ^ lin[b]
    print(f"n={n} (h={2*n}): gamma mod w^8 linear in delta'; every mixed deep member has gamma mod w^6 outside V6 (d* <= 5), d* <= 1 with one "
          f"odd class; spectrum by (a+, a-, d*): {dict(sorted(spec.items()))};  {time.time()-t0:.0f}s")
print("all assertions passed")
