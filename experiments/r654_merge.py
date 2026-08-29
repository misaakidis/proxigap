# R654 -- THE MERGE: node injectivity in the Boolean ring, and what a collision must be.
#
#  Frame: the Merkle/carry tree read in the Boolean ring R_n = F2[x]/(x^n - 1) = F2[w]/(w^n),
#  w = 1+x, whose w-digits ARE the ANF (Zhegalkin) coefficients of the indicator
#  (digit_k(g) = #{s in supp g : k subset s} mod 2 -- the upward zeta, R653 §2).
#
#  A node is a configuration T (subset of Z/n); its two children are the parity split
#  1_T = alpha^2 + x*beta^2 (the positive-Davio / ANF butterfly step, SYNTHESIS §III),
#  alpha = 1_A, beta = 1_B with T = 2A u (2B+1).  THE MERGE is (alpha,beta) -> alpha^2 + x beta^2.
#
#  What this script establishes (all asserted):
#   (1) THE MERGE LAW      e_j(T) = SUM_{i+i'=j} e_i(A)^2 e_{i'}(B)^2 x^{i'}
#   (2) NODE INJECTIVITY   e_j(T) = P_j^2 + x Q_j^2 with P_j,Q_j in R_{n/2} -- the parity split
#                          is unique, so e_j(T) = 0 <=> P_j = Q_j = 0 (fold-death at a node
#                          <=> fold-death of BOTH components; R593 §1, here mod 2).
#   (3) THE DEFECT IDENTITY  Lambda(S) := e_1e_2 + e_3 = e_1^3 + sigma_3(e_1) = D(e_1(S)):
#                          the merge's non-degeneracy determinant IS the campaign's ANF defect
#                          operator D = cube + sigma_3 (R653 §1).  At |S| = 3 it is the
#                          pair-free determinant prod_{i<j}(u_i+u_j) (CHAIN_PAPER 48b'').
#   (4) THE K-FACTORISATION  E_3 = alpha*K + D(alpha),  O_3 = beta*K + x*D(beta),
#                          K = e_2(A) + x e_2(B).   ONE carry K serves BOTH ANF defects.
#   (5) THE RESONANCE (K-free)  beta*D(alpha) = x*alpha*D(beta),
#                          equivalently  alpha*beta*f = beta*sigma_3(alpha) + x*alpha*sigma_3(beta).
#   (6) THE SIZE LAWS      both children nonempty => |A| = |B| mod 2; both even => exactly one
#                          of |A|,|B| is 2 mod 4; both odd => |A| = |B| mod 4.
#   (7) R590's FAMILY DERIVED   horizon child alpha = w^{m-1} is a FIXED POINT of D, and the
#                          family condition collapses to one valuation inequality
#                          v(e_2(A)) >= m - v(beta), i.e. exactly "u = v mod 4".
#   (8) THE CONTRAST       chain ring: v(gh) = v(g)+v(h), no zero divisors below the top.
#                          flat (Boolean-corner) ring: Frobenius has RANK 1, the merge collapses.
#
from itertools import product
from collections import Counter

# ---------------------------------------------------------------- ring R_n = F2[x]/(x^n-1)
def mul(a, b, n):
    o = 0
    for i in range(n):
        if (b >> i) & 1:
            o ^= ((a << i) | (a >> (n - i))) & ((1 << n) - 1) if i else a
    return o
def xp(k, n): return 1 << (k % n)
def sig3(a, n):
    o = 0
    for i in range(n):
        if (a >> i) & 1: o ^= 1 << ((3 * i) % n)
    return o
def digits(g, n):
    "ANF / w-digits: a_k = #{s in supp g : k subset s} mod 2"
    return [sum(1 for s in range(n) if (g >> s) & 1 and (s & k) == k) % 2 for k in range(n)]
def val(g, n):
    "w-valuation = least ANF digit position"
    d = digits(g, n)
    for k in range(n):
        if d[k]: return k
    return n
def elems(S, n, J=3):
    "locator coefficients e_0..e_J of {x^s : s in S}"
    e = [0] * (J + 1); e[0] = 1
    for s in S:
        m = xp(s, n)
        for i in range(min(J, len(S)), 0, -1): e[i] ^= mul(e[i - 1], m, n)
    return e
def frob(g, m):
    "R_m -> R_{2m}, x_m -> x^2 (Frobenius embedding of the child)"
    o = 0
    for i in range(m):
        if (g >> i) & 1: o |= 1 << (2 * i)
    return o
def split(T):
    "the two children of a node"
    return [c // 2 for c in T if c % 2 == 0], [(c - 1) // 2 for c in T if c % 2 == 1]

import random
random.seed(654)
print("=" * 78)
print("R654  THE MERGE -- node injectivity in the Boolean ring")
print("=" * 78)

# ---------------------------------------------------------------- (1)(2) merge law + split
print("\n[1-2] THE MERGE LAW and NODE INJECTIVITY")
for n in (16, 32, 64):
    m = n // 2; x = xp(1, m); J = 6
    for _ in range(40):
        T = [c for c in range(n) if random.random() < 0.4]
        A, B = split(T)
        eT, eA, eB = elems(T, n, J), elems(A, m, J), elems(B, m, J)
        # merge law
        for j in range(J + 1):
            acc = 0
            for i in range(j + 1):
                acc ^= mul(mul(frob(eA[j - i], m), frob(eB[i], m), n), xp(i, n), n)
            assert acc == eT[j], ("merge law", n, j)
        # node injectivity: e_j(T) = P_j^2 + x Q_j^2 with P_j,Q_j in R_m
        for j in range(J + 1):
            P = Q = 0
            for i in range(j + 1):
                t = mul(eA[j - i], eB[i], m)
                if i % 2 == 0: P ^= mul(t, xp(i // 2, m), m)
                else:          Q ^= mul(t, xp((i - 1) // 2, m), m)
            assert eT[j] == frob(P, m) ^ mul(xp(1, n), frob(Q, m), n), ("split", n, j)
            assert (eT[j] == 0) == (P == 0 and Q == 0), ("injectivity", n, j)
    print(f"   n={n:3d}: merge law + parity split + 'e_j(T)=0 <=> both brackets die'  OK")

# the split of the ring itself is a bijection: (P,Q) -> P^2 + x Q^2
n, m = 16, 8
img = {frob(P, m) ^ mul(xp(1, n), frob(Q, m), n) for P in range(1 << m) for Q in range(1 << m)}
assert len(img) == 1 << n
print(f"   (P,Q) -> P^2 + x Q^2 is a BIJECTION R_8^2 -> R_16 ({len(img)} = 2^16 images)")
# digit reading of the merge: even ANF digits <- alpha+beta, odd ANF digits <- beta
for _ in range(200):
    a, b = random.getrandbits(m), random.getrandbits(m)
    f = mul(a, a, n and n) if False else (frob(a, m) ^ mul(xp(1, n), frob(b, m), n))
    df, dab, db = digits(f, n), digits(a ^ b, m), digits(b, m)
    assert [df[2 * k] for k in range(m)] == dab and [df[2 * k + 1] for k in range(m)] == db
print("   ANF reading: parent's EVEN digits = digits(alpha+beta), ODD digits = digits(beta)")
print("   => the merge is a perfect digit interleave; a window of depth J reads depth J/2 in each child")

# ---------------------------------------------------------------- (3) the defect identity
print("\n[3] THE MERGE DETERMINANT IS THE ANF DEFECT OPERATOR")
def D(g, n): return mul(mul(g, g, n), g, n) ^ sig3(g, n)
for n in (16, 32, 64):
    for _ in range(60):
        S = [c for c in range(n) if random.random() < 0.4]
        e = elems(S, n, 3)
        assert mul(e[1], e[2], n) ^ e[3] == D(e[1], n), ("Lambda=D(e1)", n)
    # at |S| = 3 it is the pair-free determinant prod (u_i + u_j) -- but MOD 2 no factor ever
    # vanishes (distinct monomials); the product dies only by DEPTH OVERFLOW of the valuations.
    lowbit = lambda d: d & (-d)
    worst = 0
    for _ in range(200):
        S = random.sample(range(n), 3)
        e = elems(S, n, 3)
        pr = 1
        for i in range(3):
            for j in range(i + 1, 3): pr = mul(pr, xp(S[i], n) ^ xp(S[j], n), n)
        assert mul(e[1], e[2], n) ^ e[3] == pr
        budget = sum(lowbit((S[i] - S[j]) % n) for i in range(3) for j in range(i + 1, 3))
        assert (pr == 0) == (budget >= n), "depth-overflow criterion"
        if all((S[i] - S[j]) % n != n // 2 for i in range(3) for j in range(i + 1, 3)):
            worst = max(worst, budget)
    print(f"   n={n:3d}: Lambda = e1e2+e3 = e1^3 + sigma3(e1) = D(e1);  at |S|=3 = prod(u_i+u_j),"
          f"  zero <=> sum of pairwise depths >= n  (pair-free max seen {worst} <= 3n/4 = {3*n//4})")
# D always lands in the maximal ideal
assert all(val(D(random.getrandbits(32), 32), 32) >= 1 for _ in range(200))
print("   D(g) is always a NON-UNIT (augmentation eps(D g) = eps(g)^3 + eps(g) = 0)")

# ---------------------------------------------------------------- (4)(5) K and the resonance
print("\n[4-5] THE K-FACTORISATION and THE RESONANCE")
for n in (16, 32, 64):
    m = n // 2; x = xp(1, m)
    for _ in range(60):
        T = [c for c in range(n) if random.random() < 0.4]
        A, B = split(T); eA, eB = elems(A, m), elems(B, m)
        a, b = eA[1], eB[1]
        K = eA[2] ^ mul(x, eB[2], m)
        E3 = eA[3] ^ mul(x, mul(a, eB[2], m), m)
        O3 = mul(eA[2], b, m) ^ mul(x, eB[3], m)
        assert E3 == mul(a, K, m) ^ D(a, m) and O3 == mul(b, K, m) ^ mul(x, D(b, m), m)
        # K-free resonance is implied by E3 = O3 = 0
        assert mul(b, E3, m) ^ mul(a, O3, m) == mul(b, D(a, m), m) ^ mul(x, mul(a, D(b, m), m), m)
        # closed form in the parent
        f = mul(a, a, m) ^ mul(x, mul(b, b, m), m)
        assert mul(b, D(a, m), m) ^ mul(x, mul(a, D(b, m), m), m) == \
               mul(mul(a, b, m), f, m) ^ mul(b, sig3(a, m), m) ^ mul(x, mul(a, sig3(b, m), m), m)
    print(f"   n={n:3d}: E3 = aK + D(a),  O3 = bK + x D(b),  K = e2(A) + x e2(B);"
          f"  resonance b D(a) = x a D(b)  OK")

# ---------------------------------------------------------------- (6) exhaustive + size laws
print("\n[6] EXHAUSTIVE at n = 16 (all 2^16 supports) -- the laws, and the B166 cross-check")
n, m = 16, 8; x = xp(1, m)
coll = []
for mask in range(1 << n):
    S = [c for c in range(n) if (mask >> c) & 1]
    if len(S) >= 3 and elems(S, n, 3)[3] == 0: coll.append(S)
print(f"   e_3-collisions with |S| >= 3 : {len(coll)}   (banked: 40 at cyclic order 16, R650/B166)")
assert len(coll) == 40
print(f"   sizes: {dict(sorted(Counter(len(S) for S in coll).items()))}"
      f"   (the 24 at mass 10 = h/2+2 are R590's family)")
assert not any(all((c + 8) % 16 not in S for c in S) for S in coll), "some collision is pair-free"
print("   pair-free among them: 0  (B166 rigidity at this conductor, reproduced)")
viol = Counter(); both = 0
for T in coll:
    A, B = split(T); eA, eB = elems(A, m), elems(B, m); a, b = eA[1], eB[1]
    K = eA[2] ^ mul(x, eB[2], m)
    E3 = eA[3] ^ mul(x, mul(a, eB[2], m), m); O3 = mul(eA[2], b, m) ^ mul(x, eB[3], m)
    if E3 or O3: viol["brackets"] += 1
    if mul(b, D(a, m), m) != mul(x, mul(a, D(b, m), m), m): viol["resonance"] += 1
    if mul(a, K, m) != D(a, m) or mul(b, K, m) != mul(x, D(b, m), m): viol["K-equations"] += 1
    if any((c + 4) % 8 in A for c in A) or any((c + 4) % 8 in B for c in B):
        pass  # pair-freeness of the parent is not assumed here
    if A and B:
        both += 1
        if len(A) % 2 != len(B) % 2: viol["parity law"] += 1
        elif len(A) % 2 == 0 and len(A) % 4 == len(B) % 4: viol["even 4-law"] += 1
        elif len(A) % 2 == 1 and len(A) % 4 != len(B) % 4: viol["odd 4-law"] += 1
assert not viol, viol
print(f"   both-proper: {both};  violations of brackets / K-equations / resonance / size laws: NONE")
print(f"   (|A|,|B|) profile: {dict(sorted(Counter((len(split(T)[0]), len(split(T)[1])) for T in coll).items()))}")
# pair-freeness descends to both children (one line, used by the induction)
for _ in range(500):
    T = [c for c in range(n) if random.random() < 0.4]
    if any((c + n // 2) % n in T for c in T): continue
    A, B = split(T)
    assert not any((c + m // 2) % m in A for c in A) and not any((c + m // 2) % m in B for c in B)
print("   pair-freeness descends to BOTH children (checked)")

# ---------------------------------------------------------------- (7) R590's family derived
print("\n[7] THE HORIZON CHILD AND R590's FAMILY, DERIVED FROM THE MERGE")
for m in (8, 16, 32, 64):
    alpha = sum(1 << a for a in range(m))          # full parity class
    assert val(alpha, m) == m - 1 and D(alpha, m) == alpha
    e2A = elems(list(range(m)), m, 2)[2]
    assert val(e2A, m) == m - 2
    ok = True
    for b1 in range(min(m, 8)):
        for b2 in range(b1 + 1, m):
            beta = xp(b1, m) ^ xp(b2, m); d = b2 - b1
            K = e2A ^ mul(xp(1, m), xp(b1 + b2, m), m)
            E3 = mul(alpha, K, m) ^ D(alpha, m)
            O3 = mul(beta, K, m) ^ mul(xp(1, m), D(beta, m), m)
            predicted = (val(e2A, m) >= m - val(beta, m))          # one valuation inequality
            if (E3 == 0 and O3 == 0) != predicted: ok = False
            if predicted != (d % 2 == 0): ok = False                # = "u = v mod 4"
    print(f"   m={m:3d}: D(w^{{m-1}}) = w^{{m-1}} (horizon child is a FIXED POINT of D);"
          f" v(e2(full class)) = m-2; family <=> v(e2(A)) >= m - v(beta) <=> u=v mod 4 : {ok}")
    assert ok

# ---------------------------------------------------------------- (8) the contrast
print("\n[8] WHY THE SAME EQUATION IS HARD DEEP AND EASY FLAT")
n = 32
for _ in range(300):
    g, h = random.getrandbits(n), random.getrandbits(n)
    if g and h and val(g, n) + val(h, n) < n:
        assert val(mul(g, h, n), n) == val(g, n) + val(h, n)
print("   deep (chain) ring: v(gh) = v(g) + v(h) EXACTLY; gh = 0 costs v(g)+v(h) >= n --")
print("   a two-term bracket can only die by an exact valuation tie.")
K = 5; N = 1 << K
def fmul(a, b):                                    # XOR-convolution, F2[(Z/2)^K]
    o = 0
    for i in range(N):
        if (b >> i) & 1:
            for j in range(N):
                if (a >> j) & 1: o ^= 1 << (i ^ j)
    return o
sq = {fmul(g, g) for g in range(1 << 8)}
assert sq <= {0, 1}
t = (1 << 0) ^ (1 << 1)                            # t = 1 + y_1, a degree-1 nilpotent
assert fmul(t, t) == 0 and t != 0
print(f"   flat (Boolean-corner) ring: Frobenius has RANK 1 (g^2 = eps(g)*1, image {{0,1}}),")
print("   and t^2 = 0 for t = 1+y: annihilation costs ONE degree, not full depth.")
print("   Same bracket equation; the ring it must vanish in is what differs.")

# ---------------------------------------------------------------- (9) the logarithmic defect
# In the w-basis R_m = F2[w]/(w^m) is a truncated polynomial ring: division is a power series.
print("\n[9] THE LOGARITHMIC DEFECT L(g) = D(g)/g, AND THE DEPTH TRADE-OFF")
def to_w(g, n): return digits(g, n)
def from_w(d, n):
    g = 0
    for s in range(n):
        if sum(d[k] for k in range(n) if (k & s) == s) % 2: g |= 1 << s
    return g
def wmul(u, v, n):
    o = [0] * n
    for i, ui in enumerate(u):
        if ui:
            for j, vj in enumerate(v):
                if vj and i + j < n: o[i + j] ^= 1
    return o
def wdiv(h, g, n):
    "exact quotient h/g in F2[w]/(w^n); returns None if v(h) < v(g). Defined mod w^{n-v(g)}."
    t = next((k for k in range(n) if g[k]), n)
    s = next((k for k in range(n) if h[k]), n)
    if s < t: return None
    gu = g[t:] + [0] * t                       # unit part
    inv = [0] * n; inv[0] = 1                  # invert the unit by Newton/series
    for k in range(1, n):
        inv[k] = sum(gu[i] * inv[k - i] for i in range(1, k + 1)) % 2
    return wmul(h[t:] + [0] * t, inv, n)
for n in (16, 32):
    for _ in range(60):
        g = random.getrandbits(n)
        if g == 0: continue
        q = wdiv(to_w(D(g, n), n), to_w(g, n), n)
        assert q is not None, "D(g) is always divisible by g"
        assert wmul(q, to_w(g, n), n) == to_w(D(g, n), n)
    # the three basic values
    assert from_w(wdiv(to_w(D(xp(3, n), n), n), to_w(xp(3, n), n), n), n) == 0
    d0 = 6; b = 1 ^ xp(d0, n)
    assert from_w(wdiv(to_w(D(b, n), n), to_w(b, n), n), n) == xp(d0, n)
    hz = sum(1 << a for a in range(n))
    assert from_w(wdiv(to_w(D(hz, n), n), to_w(hz, n), n), n) == 1
    print(f"   n={n:3d}: D(g) in (g) always;  L(x^c) = 0,  L(1+x^d) = x^d,  L(w^{{n-1}}) = 1")

n, m = 16, 8
print("   depth profile of the 40 collisions  (v = w-valuation = first live ANF digit):")
prof = Counter()
for T in coll:
    A, B = split(T); a, b = elems(A, m)[1], elems(B, m)[1]
    ta = val(a, m) if a else m; tb = val(b, m) if b else m
    prof[(min(ta, tb), max(ta, tb))] += 1
    if a and b:
        La = wdiv(to_w(D(a, m), m), to_w(a, m), m)
        Lb = wdiv(to_w(D(b, m), m), to_w(b, m), m)
        xLb = wmul(to_w(xp(1, m), m), Lb, m)
        dep = m - max(ta, tb)                    # the congruence is imposed only to this depth
        assert La[:dep] == xLb[:dep], "L(alpha) = x L(beta) mod w^{m-max(v)}"
print(f"     (v(alpha),v(beta)) sorted : {dict(sorted(prof.items()))}")
print("     every both-proper collision satisfies  L(alpha) = x L(beta)  mod w^{m-max(v)}")
print("   DEPTH TRADE-OFF: a child of valuation t imposes its ANF congruence only to depth m-t;")
print("   the horizon child (t = m-1) imposes NOTHING at the ANF layer -- all its content is carry.")

# ---------------------------------------------------------------- (10) the depth cap
print("\n[10] WHAT PAIR-FREENESS DOES: THE DEPTH CAP")
for m in (8, 16, 32):
    # v(g) >= m/2  <=>  supp(g) is antipodally closed   (Ann(w^{m/2}) = (w^{m/2}))
    for _ in range(400):
        g = random.getrandbits(m)
        if g == 0: continue
        inv = all((((g >> s) & 1) == ((g >> ((s + m // 2) % m)) & 1)) for s in range(m))
        assert (val(g, m) >= m // 2) == inv
    print(f"   m={m:3d}: v(g) >= m/2  <=>  supp(g) is a union of antipodal pairs"
          f"   [Ann(w^(m/2)) = (w^(m/2))]")
# hence: pair-free child => v <= m/2 - 1
for m in (8, 16):
    mx = 0
    for choice in product(range(3), repeat=m // 2):
        A = [c for c in range(m // 2) if choice[c] == 1] + [c + m // 2 for c in range(m // 2) if choice[c] == 2]
        if A: mx = max(mx, val(elems(A, m, 1)[1], m))
    assert mx == m // 2 - 1
    print(f"   m={m:3d}: max v(e_1(A)) over NONEMPTY PAIR-FREE A = {mx} = m/2 - 1"
          f"   (attained; unrestricted max is m-1)")
print("   => for a pair-free node the ANF resonance is imposed to depth >= m/2 + 1 (over half the word);")
print("      the 40 collisions above all evade it with max(v) in {m-1, empty} -- an antipodally")
print("      invariant child, which is exactly what pair-freeness forbids.")

# ---------------------------------------------------------------- (11) B166 re-derived
print("\n[11] THE PAIR-FREE CENSUS AT CONDUCTOR 32, VIA THE MERGE (B166's row, new route)")
m = 16; x1 = xp(1, m)
pf = []
for choice in product(range(3), repeat=m // 2):
    A = [c for c in range(m // 2) if choice[c] == 1] + [c + m // 2 for c in range(m // 2) if choice[c] == 2]
    pf.append(A)
print(f"   pair-free subsets of Z/{m}: {len(pf)}  ->  pair-free T in Z/32: {len(pf)**2}"
      f" (the split is a bijection)")
data = []
for A in pf:
    e = elems(A, m, 3); a = e[1]
    L = wdiv(to_w(D(a, m), m), to_w(a, m), m) if a else None
    data.append((A, e, a, L))
# one-sided nodes: A empty => need D(beta) = 0 ; symmetrically for B empty
os_all = [B for (B, e, b, L) in data if b and D(b, m) == 0]
onesided = 2 * sum(1 for B in os_all if len(B) >= 3)
print(f"   one-sided nodes (a child empty): need D(child) = 0 -- pair-free solutions {2*len(os_all)},"
      f" of mass >= 3: {onesided}")
print(f"     (the D-kernel on pair-free children is exactly the single points: {sorted(len(B) for B in os_all)[:4]}...)")
# both-proper: hash-join on the first 9 digits of L (necessary since max v <= 7)
from collections import defaultdict
buckets = defaultdict(list)
for idx, (B, e, b, L) in enumerate(data):
    if b: buckets[tuple(wmul(to_w(x1, m), L, m)[:9])].append(idx)
cand = hits = 0; allhits = []
for (A, eA, a, La) in data:
    if not a: continue
    for idx in buckets.get(tuple(La[:9]), ()):
        B, eB, b, Lb = data[idx]
        cand += 1
        K = eA[2] ^ mul(x1, eB[2], m)
        if mul(a, K, m) == D(a, m) and mul(b, K, m) == mul(x1, D(b, m), m):
            allhits.append((A, B))
            if len(A) + len(B) >= 3: hits += 1
print(f"   both-proper: pairs passing the resonance prefix {cand}; closing the carry equation too:"
      f" {len(allhits)}; of mass >= 3: {hits}")
print(f"     (all {len(allhits)} carry-closers are |A| = |B| = 1, i.e. mass 2 -- e_3 vacuous:"
      f" the |U| <= 1 degenerate stratum of CHAIN_PAPER 48b'')")
assert hits == 0 and onesided == 0
assert all(len(A) == 1 and len(B) == 1 for A, B in allhits)
print(f"   => ZERO rung-3 collisions of mass >= 3 over ALL {len(pf)**2} pair-free configurations")
print("      at conductor 32 -- the Boolean layer is already empty on the pair-free stratum there.")
print("      B166's row reproduced by a route that never counts: depth cap + one resonance.")

# ---------------------------------------------------------------- (12) the rung ladder
print("\n[12] THE RUNG LADDER: how many terms each channel has")
for n in (16, 32, 64):
    m = n // 2; x1 = xp(1, m)
    for _ in range(50):
        T = [c for c in range(n) if random.random() < 0.4]
        A, B = split(T); eA, eB = elems(A, m, 3), elems(B, m, 3)
        a, b = eA[1], eB[1]
        # rung 1: one term per channel
        assert eA[1] == a and eB[1] == b
        assert (elems(T, n, 1)[1] == 0) == (a == 0 and b == 0)
        # rung 2: P_2 = K (the carry itself), Q_2 = alpha*beta
        K = eA[2] ^ mul(x1, eB[2], m)
        assert elems(T, n, 2)[2] == frob(K, m) ^ mul(xp(1, n), frob(mul(a, b, m), m), n)
    print(f"   n={n:3d}: rung1 (P,Q) = (alpha, beta) -- dies only if T is empty (the termination lemma);"
          f"\n         rung2 (P,Q) = (K, alpha*beta) -- K is the CARRY itself")
# rung 2 never dies on pair-free nodes: the depth budget forbids alpha*beta = 0
for m in (8, 16):
    worst = 0
    for cA in product(range(3), repeat=m // 2):
        A = [c for c in range(m // 2) if cA[c] == 1] + [c + m // 2 for c in range(m // 2) if cA[c] == 2]
        if A: worst = max(worst, val(elems(A, m, 1)[1], m))
    assert 2 * worst == m - 2 < m
    print(f"   m={m:3d}: pair-free children have v <= {worst}, so v(alpha)+v(beta) <= {2*worst} < {m}:"
          f"  alpha*beta != 0, rung 2 NEVER dies  [B152, in one line]")
print("   => rung 3 is the FIRST rung with two terms in each channel -- the first mortal rung,")
print("      exactly R593 §2's bracket pair, here in the Boolean ring.")

print("\n" + "=" * 78)
print("all assertions passed")
print("=" * 78)
