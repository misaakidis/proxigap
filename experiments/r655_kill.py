# R655 -- THE CORRECTION, THE HALF-CLIQUE MECHANISM, AND THE MOD-4 KILL IN CLOSED FORM.
#
#  CORRECTION FIRST.  R654 §§6(framing), 10, 11 and §12's B152 line measured the WRONG RING.
#  The prize's configuration at conductor 2h is a TERNARY vector of length h in Z[zeta_2h] =
#  Z[x]/(x^h+1); its support is an ARBITRARY S subset Z/h (pair-freeness is spent identifying
#  the signed configuration with that support -- it is NOT a further hypothesis).  Mod 2 the
#  signs vanish and the Boolean phase is
#         S subset Z/h arbitrary,  e_3(S) = 0 in R_h = F2[x]/(x^h-1).
#  Banked counts 4 / 40 / 656 at h = 8 / 16 / 32 (R584, R590, R650/R651, SYNTHESIS §IV) --
#  reproduced below both by brute force and through R654's merge.
#
#  What this script establishes:
#   (1) the census, by brute force and by the merge (h = 8, 16, 32) -- the merge validated at scale
#   (2) the char-0 merge: e_j(T) = P_j + x Q_j over Z, so node injectivity holds over Z as well
#       (R593 §1 exactly), and the rung-3 brackets carry TWO K's whose elimination produces an 8
#   (3) THE MOD-4 KILL IN CLOSED FORM: e_3(U) = 0 mod 4 for some sign word  <=>  Psi(d) = F for
#       some d in V_S, where Psi(d) = sigma_3(d) + e_1 d^2 + e_2 d is F2-LINEAR.  Kills every
#       Boolean survivor at h = 8, 16, 32: B166/B167's rows by a route that never enumerates signs.
#   (4) THE HALF-CLIQUE MECHANISM: every collision contains a coset of a subgroup 2^i Z/h; the
#       coset sum is EXACTLY the single ANF monomial w^{h-2^i}; a collision is two such flat
#       layers cancelling, and the classical "u = v mod 4" is a depth-budget annihilation.
#
from collections import defaultdict, Counter
from itertools import combinations

def rot(a, k, n): k %= n; return ((a << k) | (a >> (n - k))) & ((1 << n) - 1) if k else a
def mul2(a, b, n):
    o = 0
    for i in range(n):
        if (b >> i) & 1: o ^= rot(a, i, n)
    return o
def sig3(a, n):
    o = 0
    for i in range(n):
        if (a >> i) & 1: o ^= 1 << ((3 * i) % n)
    return o
def digits(g, n): return [sum(1 for s in range(n) if (g >> s) & 1 and (s & k) == k) % 2 for k in range(n)]
def e123(S, n):
    a = b = c = 0
    for s in S: c ^= rot(b, s, n); b ^= rot(a, s, n); a ^= 1 << s
    return a, b, c
# ---- integer ring Z[x]/(x^h+1)
def zmul(a, b, h):
    o = [0] * h
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    k = i + j
                    if k < h: o[k] += ai * bj
                    else:     o[k - h] -= ai * bj
    return o
def zmono(s, h):
    o = [0] * h; s %= 2 * h
    if s < h: o[s] = 1
    else:     o[s - h] = -1
    return o
def zelems(pts, h, J=3):
    e = [[0] * h for _ in range(J + 1)]; e[0][0] = 1
    for u in pts:
        for i in range(J, 0, -1):
            t = zmul(e[i - 1], u, h); e[i] = [p + q for p, q in zip(e[i], t)]
    return e

print("=" * 78); print("R655  the correction, the half-clique mechanism, the mod-4 kill"); print("=" * 78)

# ---------------------------------------------------------------- (1) the census
print("\n[1] THE BOOLEAN PHASE (the corrected object): S subset Z/h, e_3(S) = 0 in R_h")
def census_bf(n):
    out = []; e1 = [0] * (1 << n); e2 = [0] * (1 << n); e3 = [0] * (1 << n)
    for mask in range(1, 1 << n):
        lb = mask & -mask; s = lb.bit_length() - 1; r = mask ^ lb
        e1[mask] = e1[r] ^ (1 << s); e2[mask] = e2[r] ^ rot(e1[r], s, n); e3[mask] = e3[r] ^ rot(e2[r], s, n)
        if e3[mask] == 0 and bin(mask).count('1') >= 3: out.append(mask)
    return out
BANKED = {8: 4, 16: 40, 32: 656}
cen = {}
for n in (8, 16):
    cen[n] = census_bf(n)
    assert len(cen[n]) == BANKED[n]
    print(f"   h={n:3d}: {len(cen[n]):4d} collisions (brute force over 2^{n})   [banked {BANKED[n]}]"
          f"  sizes {dict(sorted(Counter(bin(m).count('1') for m in cen[n]).items()))}")
# via the merge: S = 2A u (2B+1), collision <=> E3 = O3 = 0 in R_{h/2}
def census_merge(n):
    m = n // 2; MK = (1 << m) - 1
    def wmul(a, b):
        o = 0
        while b:
            lb = b & -b; k = lb.bit_length() - 1; o ^= (a << k) & MK; b ^= lb
        return o
    Mono = [sum(1 << k for k in range(m) if (k & s) == k) for s in range(m)]
    X = Mono[1]; N = 1 << m
    E1 = [0] * N; E2 = [0] * N; E3 = [0] * N
    for mask in range(1, N):
        lb = mask & -mask; s = lb.bit_length() - 1; r = mask ^ lb; ms = Mono[s]
        E1[mask] = E1[r] ^ ms; E2[mask] = E2[r] ^ wmul(E1[r], ms); E3[mask] = E3[r] ^ wmul(E2[r], ms)
    val = lambda g: (g & -g).bit_length() - 1 if g else m
    def uinv(u):
        inv = 1
        for k in range(1, m):
            if sum(((u >> i) & 1) & ((inv >> (k - i)) & 1) for i in range(1, k + 1)) % 2: inv |= 1 << k
        return inv
    buck = defaultdict(list)
    for B in range(N): buck[E2[B]].append(B)
    out = []
    for A in range(N):
        a = wmul(X, E1[A]); c = E3[A]; ta = val(a)
        if a == 0:
            cos = list(buck.keys()) if c == 0 else []
        else:
            tc = val(c)
            if c != 0 and tc < ta: continue
            g0 = 0 if c == 0 else (wmul(c >> tc, uinv(a >> ta)) << (tc - ta)) & MK
            cos = [g0 ^ (k << (m - ta)) for k in range(1 << ta)] if ta else [g0]
        for g in cos:
            for B in buck.get(g, ()):
                if wmul(E2[A], E1[B]) == wmul(X, E3[B]) and bin(A).count('1') + bin(B).count('1') >= 3:
                    mm = 0
                    for i in range(m):
                        if (A >> i) & 1: mm |= 1 << (2 * i)
                        if (B >> i) & 1: mm |= 1 << (2 * i + 1)
                    out.append(mm)
    return out
for n in (8, 16, 32):
    cm = census_merge(n)
    assert len(cm) == BANKED[n]
    if n in cen: assert sorted(cm) == sorted(cen[n])
    cen[n] = cm
    print(f"   h={n:3d}: {len(cm):4d} via the MERGE (bracket pair at half conductor)"
          + ("  -- identical set to brute force" if n <= 16 else "  -- 2^32 sweep avoided"))

# ---------------------------------------------------------------- (2) the char-0 merge
print("\n[2] THE MERGE OVER Z: node injectivity in char 0, and the factor 8")
import random; random.seed(655)
for h in (8, 16):
    hc = h // 2
    for _ in range(20):
        S = [s for s in range(h) if random.random() < 0.5]
        eps = {s: random.choice([1, -1]) for s in S}
        pts = [[eps[s] * v for v in zmono(s, h)] for s in S]
        eT = zelems(pts, h, 3)
        A = [s // 2 for s in S if s % 2 == 0]; B = [(s - 1) // 2 for s in S if s % 2 == 1]
        pA = [[eps[2 * a] * v for v in zmono(a, hc)] for a in A]
        pB = [[eps[2 * b + 1] * v for v in zmono(b, hc)] for b in B]
        eA = zelems(pA, hc, 3); eB = zelems(pB, hc, 3); y = zmono(1, hc)
        P3 = [p + q for p, q in zip(eA[3], zmul(y, zmul(eA[1], eB[2], hc), hc))]
        Q3 = [p + q for p, q in zip(zmul(eA[2], eB[1], hc), zmul(y, eB[3], hc))]
        L = [0] * h
        for i, gi in enumerate(P3):
            k = 2 * i
            if k < h: L[k] += gi
            else:     L[k - h] -= gi
        Lx = [0] * h
        for i, gi in enumerate(Q3):
            k = 2 * i + 1
            if k < h: Lx[k] += gi
            else:     Lx[k - h] -= gi
        assert [p + q for p, q in zip(L, Lx)] == eT[3], "char-0 merge law"
        assert (eT[3] == [0] * h) == (P3 == [0] * hc and Q3 == [0] * hc), "char-0 node injectivity"
        # Lambda = e1e2 - 3e3 = e1*p2 - p3 = U*sq(S) - sigma3(U)
        def Lam(e): return [p - 3 * q for p, q in zip(zmul(e[1], e[2], hc), e[3])]
        def Lam2(e, pts):
            sq = [0] * hc
            for u in pts: sq = [p + q for p, q in zip(sq, zmul(u, u, hc))]
            s3 = [0] * hc
            for i, ai in enumerate(e[1]):
                if ai:
                    k = (3 * i) % (2 * hc)
                    if k < hc: s3[k] += ai
                    else:      s3[k - hc] -= ai
            return [p - q for p, q in zip(zmul(e[1], sq, hc), s3)]
        assert Lam(eA) == Lam2(eA, pA) and Lam(eB) == Lam2(eB, pB), "Lambda = U*sq(S) - sigma3(U)"
        # two K's, and the factor 8 identity
        KE = [p + 3 * q for p, q in zip(eA[2], zmul(y, eB[2], hc))]
        KO = [3 * p + q for p, q in zip(eA[2], zmul(y, eB[2], hc))]
        assert [3 * v for v in P3] == [p - q for p, q in zip(zmul(eA[1], KE, hc), Lam(eA))]
        assert [3 * v for v in Q3] == [p - q for p, q in zip(zmul(eB[1], KO, hc), zmul(y, Lam(eB), hc))]
    print(f"   h={h:3d}: e_j(T) = P_j + x Q_j over Z; e_j(T) = 0 <=> both brackets vanish;"
          f"\n         Lambda = U*sq(S) - sigma3(U);  3P_3 = a*K_E - Lambda(A),  3Q_3 = b*K_O - y*Lambda(B)")
print("   K_E = e2(A) + 3y e2(B),  K_O = 3 e2(A) + y e2(B); eliminating e2 gives the FACTOR 8:")
print("      b*Lambda(A) - 3y*a*Lambda(B) = -8 * a*b*e2(A)      [mod 2 this degenerates to R654's resonance]")

# ---------------------------------------------------------------- (3) the mod-4 kill
print("\n[3] THE MOD-4 KILL IN CLOSED FORM")
print("   eps_s = 1-2d_s  =>  e_3(U) = E0 - 2*sum_s d_s x^s e_2(S\\s)  (mod 4), and")
print("   x^s e_2(S\\s) = e_2 x^s + e_1 x^{2s} + x^{3s}, so with d = sum_{s in D} x^s:")
print("      e_3(U) = 0 mod 4  <=>  Psi(d) = F,   Psi(d) := sigma_3(d) + e_1 d^2 + e_2 d   (F2-LINEAR)")
def solvable(rows, target):
    basis = {}
    for r in rows:
        cur = r
        for p in sorted(basis, reverse=True):
            if (cur >> p) & 1: cur ^= basis[p]
        if cur: basis[cur.bit_length() - 1] = cur
    t = target
    for p in sorted(basis, reverse=True):
        if (t >> p) & 1: t ^= basis[p]
    return t == 0, len(basis)
for h in (8, 16, 32):
    killed = 0; surv = []
    for mm in cen[h]:
        S = [s for s in range(h) if (mm >> s) & 1]
        E = zelems([zmono(s, h) for s in S], h, 3)
        E1 = sum(1 << i for i, c in enumerate(E[1]) if c % 2)
        E2 = sum(1 << i for i, c in enumerate(E[2]) if c % 2)
        assert all(c % 2 == 0 for c in E[3]), "Boolean phase: E0 is even"
        F = sum(1 << i for i, c in enumerate(E[3]) if (c // 2) % 2)
        rows = [mul2(E2, 1 << s, h) ^ mul2(E1, 1 << ((2 * s) % h), h) ^ (1 << ((3 * s) % h)) for s in S]
        # Psi is additive, and the rows are exactly Psi(x^s)
        for s in S:
            a2, b2, _ = e123([t for t in S if t != s], h)
            assert rot(b2, s, h) == rows[S.index(s)], "row = x^s e_2(S minus s)"
        ok, rk = solvable(rows, F)
        if ok: surv.append(S)
        else:  killed += 1
    assert not surv
    print(f"   h={h:3d}: {killed}/{len(cen[h])} Boolean survivors killed mod 4; SURVIVING 0"
          f"   [B166/B167's row, sign enumeration never performed]")

# ---------------------------------------------------------------- (4) the half-clique mechanism
print("\n[4] THE HALF-CLIQUE MECHANISM")
for n in (8, 16, 32):
    for i in range(1, n.bit_length() - 1):
        step = 1 << i
        sub = sum(1 << j for j in range(0, n, step))
        d = digits(sub, n)
        assert [k for k in range(n) if d[k]] == [n - step]
print("   the coset sum of 2^i Z/h is EXACTLY the single ANF monomial w^(h-2^i) -- a socle-side element")
# flatness lemma: e_3 of a coset is a multiple of that monomial (3 is invertible, so H acts
# transitively on the triple-sums), hence FLAT
for n in (8, 16, 32):
    for i in range(1, n.bit_length() - 2):
        step = 1 << i; q = n // step
        H = list(range(0, n, step))
        _, _, c3 = e123(H, n)
        N = ((q - 1) * (q - 2) // 6) % 2
        sub = sum(1 << j for j in range(0, n, step))
        assert c3 == (sub if N else 0), (n, i, N)
print("   FLATNESS LEMMA [P]: e_3(coset of H) = [(q-1)(q-2)/6 mod 2] * (coset sum), q = |H| --")
print("   the triple-sums of a coset are equidistributed (3 is a unit, so H acts transitively)")
for h in (8, 16, 32):
    cs = []
    i = 1
    while (1 << i) <= h // 2:
        step = 1 << i
        for c in range(step): cs.append((i, sum(1 << j for j in range(c, h, step))))
        i += 1
    prof = Counter()
    for m in cen[h]:
        best = None
        for i, cm in cs:
            if cm & ~m == 0 and (best is None or i < best): best = i
        prof[best] += 1
    assert None not in prof, "some collision contains no coset"
    print(f"   h={h:3d}: EVERY one of the {len(cen[h])} collisions contains a coset of some 2^i Z/h"
          f"  (coarsest i: {dict(sorted(prof.items()))};  i=1 = the HALF CLIQUE)")
# the two flat layers, term by term, on the classical family
h = 16; HC = list(range(0, h, 2)); u, v = 1, 5
sub = sum(1 << j for j in range(0, h, 2))
_, e2HC, e3HC = e123(HC, h)
c21 = 0
for a, b in combinations(HC, 2):
    for c in (u, v): c21 ^= 1 << ((a + b + c) % h)
c12 = 0
for a in HC: c12 ^= 1 << ((a + u + v) % h)
assert e3HC == sub and c12 == sub and c21 == 0 and e3HC ^ c21 ^ c12 == 0
print(f"   the classical family, layer by layer (h=16, half clique + {{1,5}}):")
print(f"     3 from the clique -> the coset sum;  2+1 -> 0;  1+2 -> the coset sum;  3 from the pair -> 0")
print(f"     FLAT + FLAT = 0.  The 2+1 layer is (x^u + x^v)*e_2(HC), and it vanishes because")
print(f"     v(x^u+x^v) + v(e_2(HC)) >= h -- a DEPTH BUDGET, which is exactly 'u = v mod 4'.")
print("\n" + "=" * 78); print("all assertions passed"); print("=" * 78)
