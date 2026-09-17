"""NS1003 -- THE REPRESENTATION DICTIONARY: every SU(n)/spin/rep-theory instrument, evaluated
at this problem's group element, IS an identity the corpus already carries; and the one thing
the prize domain actually supplies.

Runtime approximately 3 s.  Stdlib only.

SETTING.  h = 2^k, H = 2h, zeta = zeta_H, pi = 1 - zeta, v(pi) = 1, v(2) = h.
T subset Z/H with |T| = n.  g = diag(zeta^t : t in T) in U(n), a torus element of order | H.
FOLD-INJECTIVE (pair-free) = no two elements of T differ by h.

D1  e_j(T) IS A FUNDAMENTAL CHARACTER.  e_j(T) = tr Lambda^j(g) = chi_{varpi_j}(g), the character
    of the j-th fundamental representation of type A_{n-1}.  (Banked as a NAMING, R204 /
    notes/exterior_algebra_levels.md:57.)  So (K1) = "the fundamental characters of U(n) do not
    vanish at pair-free 2-power torus elements".

D2  THE WEYL CHARACTER FORMULA IS THE DFT MINOR.  The bialternant
    det(z_a^{mu_b}) = e_j(T) . prod_{a<b}(z_a - z_b), mu = {0..n} \\ {n-j} descending,
    is exactly the corpus's "DFT minor over Vandermonde" (banked, 25 files; Chebotarev/Frenkel,
    123 files).  Weyl adds no information: it IS the banked object.

D3  THE RAMIFICATION LAW.  v(1 - zeta^u) = gcd(u, H) for u != 0 mod H.  Hence the Weyl denominator
    has EXACTLY computable valuation  v(Vandermonde) = sum_{a<b} gcd(t_a - t_b, H).

D4  FOLD-INJECTIVITY IS A ROOT-SYSTEM CONDITION.  The roots of gl_n take values z_a/z_b at g.
    Pair-free <=> NO ROOT TAKES THE VALUE -1 at g <=> the anticommutator X -> gX + Xg is
    invertible <=> Res(P(X), P(-X)) != 0, where P(X) = prod(X - z_a).

D5  THE FOLD IS THE CENTRAL TWIST, NOT THE GALOIS INVOLUTION -- AND ADAMS psi^2 IS THE DESCENT.
    CAUTION, a trap the corpus already flags ("the reading 'sigma realizes zeta -> -zeta' is true
    only on the generator; the correct statement is the position-parity splitting"):
      (a) t -> t+h is the CENTRAL TWIST g -> -g.  It gives e_j(T+h) = (-1)^j e_j(T).  It is NOT a
          field automorphism.
      (b) the Galois involution of K/Q(zeta_h) is tau : zeta -> zeta^{h+1}, which acts on T by
          shifting only the ODD elements by h.  It is THAT tau whose fixed field is Q(zeta_h), and
          the relative norm e_j(T) . tau(e_j(T)) -- not e_j(T)^2 -- is what descends.
    Adams psi^2 is the fold V = T mod h, and E_T(X)E_T(-X) = prod_{v in V}(1 - X^2 zeta_h^v) gives
        (-1)^i e_i(T)^2 + 2 Phi_i(T) = (-1)^i e_i(V),   Phi_i = sum_{p<q, p+q=2i} (-1)^q e_p e_q.
    That is M.frobenius_identity, PROVED, whose banked rider is "the minimal-valuation terms of
    Phi_j ALWAYS tie".  The lambda-ring / Adams import lands here and stops here.

D6  THE HALF-SPIN CHARACTERS ARE E_T(1) AND E_T(-1).  Their product is prod_{v in V}(1-zeta_h^v),
    of valuation exactly 2 sum_{v in V} gcd(v, h).  A special case of D5's identity at X = 1.

D7  WHAT THE PRIZE DOMAIN SUPPLIES (the load-bearing fact).  (K1) is FALSE at every conductor with
    an odd prime factor: for odd p | H the set T = {0, H/p, ..., (p-1)H/p} is pair-free and has
    e_1(T) = 0.  It is true (census) at H = 8 and H = 16.  The 2-power hypothesis is not a
    convenience -- it is the entire content, and its name is Lam-Leung at p = 2.

D8  WHY EVERY IMPORT STOPS AT THE SAME PLACE.  The residue field of pi is F_2, so a sum of r terms
    of equal valuation mu has v > mu IFF r IS EVEN -- never "generically not".  That is L11 of
    THE_OCTAVE_CHAIN restated, and it is the single failure mode of D2, D5 and the binomial form
    alike.

NOTHING BELOW PROVES (K1) OR THE PRIZE.
"""
import math
import random
import itertools
from fractions import Fraction

# ---------------------------------------------------------------- ring Z[x]/(x^h + 1) = Z[zeta_H]

def rmul(a, b, h):
    out = [0] * h
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    k = i + j
                    if k < h:
                        out[k] += ai * bj
                    else:
                        out[k - h] -= ai * bj
    return out


def radd(a, b):
    return [x + y for x, y in zip(a, b)]


def rsub(a, b):
    return [x - y for x, y in zip(a, b)]


def rscal(c, a):
    return [c * x for x in a]


def one(h):
    r = [0] * h
    r[0] = 1
    return r


def zero(h):
    return [0] * h


def zpow(t, h):
    """zeta_H^t as an element of Z[x]/(x^h+1)."""
    t %= 2 * h
    r = [0] * h
    if t < h:
        r[t] = 1
    else:
        r[t - h] = -1
    return r


def val(a, h):
    """pi-adic valuation, pi = 1 - zeta.  v(pi) = 1, v(2) = h."""
    a = list(a)
    v = 0
    while True:
        if all(t == 0 for t in a):
            return math.inf
        S = sum(a)
        if S % 2:
            return v
        q0 = a[0] - S // 2
        q = [0] * h
        q[0] = q0
        run = q0
        for i in range(1, h):
            run += a[i]
            q[i] = run
        a = q
        v += 1


def evec(T, h, dilate=1):
    """coefficients of prod_{t in T} (1 + X zeta^{dilate*t}); returns [e_0, ..., e_n]."""
    E = [one(h)]
    for t in T:
        z = zpow(dilate * t, h)
        new = [zero(h) for _ in range(len(E) + 1)]
        for j, c in enumerate(E):
            new[j] = radd(new[j], c)
            new[j + 1] = radd(new[j + 1], rmul(c, z, h))
        E = new
    return E


def pairfree(T, h):
    S = set(x % (2 * h) for x in T)
    return all(((x + h) % (2 * h)) not in S for x in S)


FAIL = []


def check(tag, cond, msg):
    if cond:
        print("PASS %s  %s" % (tag, msg))
    else:
        print("FAIL %s  %s" % (tag, msg))
        FAIL.append(tag)


random.seed(20260917)

# ---------------------------------------------------------------- D1  fundamental characters
print("=" * 78)
print("D1  e_j(T) = tr Lambda^j(g): the j-th FUNDAMENTAL CHARACTER of type A_{n-1}")
print("=" * 78)

ok = True
tested = 0
for h in (4, 8, 16):
    H = 2 * h
    for _ in range(40):
        n = random.randint(2, min(7, h))
        T = random.sample(range(H), n)
        E = evec(T, h)
        for j in range(n + 1):
            # trace of Lambda^j g = sum over j-subsets of the product of eigenvalues
            acc = zero(h)
            for S in itertools.combinations(T, j):
                p = one(h)
                for t in S:
                    p = rmul(p, zpow(t, h), h)
                acc = radd(acc, p)
            if acc != E[j]:
                ok = False
            tested += 1
check("D1", ok, "tr Lambda^j(g) = e_j(T) on %d (T, j) pairs at h = 4, 8, 16" % tested)
print("     So (K1) reads: the fundamental characters of U(n) do not vanish at pair-free")
print("     2-power torus elements.  This is a NAMING (banked R204), not a new tool.")

# ---------------------------------------------------------------- D2  Weyl = DFT minor
print()
print("=" * 78)
print("D2  THE WEYL CHARACTER FORMULA (bialternant) IS THE BANKED DFT MINOR")
print("=" * 78)


def rdet(M, h):
    n = len(M)
    acc = zero(h)
    for perm in itertools.permutations(range(n)):
        sgn = 1
        seen = list(perm)
        # parity of the permutation
        par = 0
        vis = [False] * n
        for i in range(n):
            if not vis[i]:
                L = 0
                k = i
                while not vis[k]:
                    vis[k] = True
                    k = seen[k]
                    L += 1
                par += L - 1
        sgn = -1 if par % 2 else 1
        p = one(h)
        for i in range(n):
            p = rmul(p, M[i][perm[i]], h)
        acc = radd(acc, rscal(sgn, p))
    return acc


ok = True
cnt = 0
for h in (4, 8):
    H = 2 * h
    for _ in range(25):
        n = random.randint(2, 5)
        T = random.sample(range(H), n)
        E = evec(T, h)
        vand = one(h)
        for a in range(n):
            for b in range(a + 1, n):
                vand = rmul(vand, rsub(zpow(T[a], h), zpow(T[b], h)), h)
        for j in range(n + 1):
            mu = sorted(set(range(n + 1)) - {n - j}, reverse=True)
            M = [[zpow(T[a] * mu[b], h) for b in range(n)] for a in range(n)]
            lhs = rdet(M, h)
            rhs = rmul(E[j], vand, h)
            if lhs != rhs:
                ok = False
            cnt += 1
check("D2", ok, "det(z_a^{mu_b}) = e_j(T) . Vandermonde on %d cells (h = 4, 8)" % cnt)
print("     mu = {0..n} \\ {n-j}: the Weyl numerator IS an n x n minor of the H-point DFT matrix.")
print("     Corpus already carries this as 'DFT minor' (25 files) and Chebotarev/Frenkel (123).")

# ---------------------------------------------------------------- D3  the ramification law
print()
print("=" * 78)
print("D3  THE RAMIFICATION LAW  v(1 - zeta^u) = gcd(u, H), AND THE WEYL DENOMINATOR")
print("=" * 78)

ok = True
for h in (4, 8, 16, 32):
    H = 2 * h
    for u in range(1, H):
        got = val(rsub(one(h), zpow(u, h)), h)
        want = math.gcd(u, H)
        if got != want:
            ok = False
            print("     mismatch h=%d u=%d got=%s want=%d" % (h, u, got, want))
check("D3a", ok, "v(1 - zeta^u) = gcd(u, H) for every u != 0, h = 4, 8, 16, 32")

ok = True
cnt = 0
for h in (4, 8, 16):
    H = 2 * h
    for _ in range(30):
        n = random.randint(2, min(6, h))
        T = random.sample(range(H), n)
        vand = one(h)
        for a in range(n):
            for b in range(a + 1, n):
                vand = rmul(vand, rsub(zpow(T[a], h), zpow(T[b], h)), h)
        want = sum(math.gcd((T[a] - T[b]) % H, H) for a in range(n) for b in range(a + 1, n))
        if val(vand, h) != want:
            ok = False
        cnt += 1
check("D3b", ok, "v(Weyl denominator) = sum_{a<b} gcd(t_a - t_b, H) exactly, %d sets" % cnt)

# ---------------------------------------------------------------- D4  the root-system condition
print()
print("=" * 78)
print("D4  FOLD-INJECTIVITY = NO ROOT TAKES THE VALUE -1 = THE ANTICOMMUTATOR IS INVERTIBLE")
print("=" * 78)

ok = True
nf = ni = 0
for h in (4, 8, 16):
    H = 2 * h
    for _ in range(300):
        n = random.randint(2, min(6, h))
        T = random.sample(range(H), n)
        # eigenvalues of X -> gX + Xg on M_n are z_a + z_b; invertible iff none is 0
        anticomm_ok = all(rsub(zero(h), zpow(T[a], h)) != zpow(T[b], h)
                          for a in range(n) for b in range(n))
        # "no root equals -1": z_a / z_b = -1  <=>  t_a - t_b = h
        root_ok = all((T[a] - T[b]) % H != h for a in range(n) for b in range(n))
        pf = pairfree(T, h)
        if not (anticomm_ok == root_ok == pf):
            ok = False
        if pf:
            nf += 1
        else:
            ni += 1
check("D4", ok, "pair-free <=> no root = -1 <=> anticommutator invertible (%d free / %d not)"
      % (nf, ni))
print("     Res(P(X), P(-X)) = 2^n . prod z_a . prod_{a<b}(z_a+z_b)^2, so the hypothesis is one")
print("     polynomial non-vanishing in the SAME e-vector whose non-vanishing is the conclusion.")

# ---------------------------------------------------------------- D5  Galois / Adams descent
print()
print("=" * 78)
print("D5  THE FOLD IS THE CENTRAL TWIST; Gal(K/Q(zeta_h)) IS zeta -> zeta^{h+1}")
print("=" * 78)

def gal(a, h):
    """the ring map zeta -> zeta^{h+1} = -zeta, i.e. x -> -x, on Z[x]/(x^h+1)."""
    return [((-1) ** i) * a[i] for i in range(h)]


ok_twist = ok_gal = ok_sq = ok_norm = ok_frob = True
n_sq_bad = 0
cnt = 0
for h in (4, 8, 16):
    H = 2 * h
    for _ in range(60):
        n = random.randint(2, min(7, h))
        T = random.sample(range(H), n)
        E = evec(T, h)
        Etwist = evec([(t + h) % H for t in T], h)          # central twist g -> -g
        Egal = evec([(t + h * (t % 2)) % H for t in T], h)  # Galois tau: zeta -> zeta^{h+1}
        for j in range(n + 1):
            if Etwist[j] != rscal((-1) ** j, E[j]):
                ok_twist = False
            if gal(E[j], h) != Egal[j]:
                ok_gal = False
            sq = rmul(E[j], E[j], h)
            if any(sq[i] for i in range(1, h, 2)):      # in Z[zeta_h] iff odd coeffs vanish
                ok_sq = False
                n_sq_bad += 1
            nrm = rmul(E[j], Egal[j], h)
            if any(nrm[i] for i in range(1, h, 2)):
                ok_norm = False
        V = sorted(set(t % h for t in T))
        if len(V) == n:                                  # fold injective => V is a set of size n
            EV = evec(V, h, dilate=2)                    # e_i(V) with zeta_h = zeta^2
            for i in range(n + 1):
                lhs = rscal((-1) ** i, rmul(E[i], E[i], h))
                phi = zero(h)
                for p in range(0, 2 * i + 1):
                    q = 2 * i - p
                    if p < q <= n and p <= n:
                        phi = radd(phi, rscal((-1) ** q, rmul(E[p], E[q], h)))
                lhs = radd(lhs, rscal(2, phi))
                if lhs != rscal((-1) ** i, EV[i]):
                    ok_frob = False
                cnt += 1
check("D5a", ok_twist, "e_j(T+h) = (-1)^j e_j(T): the fold is the CENTRAL TWIST g -> -g")
check("D5b", ok_gal,
      "the ring map x -> -x equals e_j of (odd elements shifted by h): THAT is Gal(K/Q(zeta_h))")
check("D5c", (not ok_sq) and n_sq_bad > 0,
      "e_j(T)^2 does NOT descend to Z[zeta_h] (%d witnesses) -- the twist is not Galois, so the"
      " square is not the relative norm" % n_sq_bad)
check("D5d", ok_norm,
      "e_j(T) . tau(e_j(T)) DOES lie in Z[zeta_h]: the relative norm is the object that descends")
check("D5e", ok_frob,
      "(-1)^i e_i(T)^2 + 2 Phi_i = (-1)^i e_i(V) on %d cells -- M.frobenius_identity" % cnt)
print("     This is where lambda-ring / Adams psi^2 lands.  Banked rider: 'the minimal-valuation")
print("     terms of Phi_j ALWAYS tie' -- which is why the descent does not close.")

# ---------------------------------------------------------------- D6  half-spin characters
print()
print("=" * 78)
print("D6  THE HALF-SPIN CHARACTERS ARE E_T(1) AND E_T(-1)")
print("=" * 78)

ok = True
cnt = 0
for h in (4, 8, 16):
    H = 2 * h
    for _ in range(60):
        n = random.randint(2, min(6, h))
        T = random.sample(range(H), n)
        E = evec(T, h)
        V = sorted(set(t % h for t in T))
        if len(V) != n or 0 in V:
            continue
        plus = zero(h)
        minus = zero(h)
        for j, c in enumerate(E):
            plus = radd(plus, c)
            minus = radd(minus, rscal((-1) ** j, c))
        prod = rmul(plus, minus, h)
        ref = one(h)
        for vv in V:
            ref = rmul(ref, rsub(one(h), zpow(2 * vv, h)), h)
        want = sum(2 * math.gcd(vv, h) for vv in V)
        if prod != ref or val(prod, h) != want:
            ok = False
        cnt += 1
check("D6", ok, "E_T(1).E_T(-1) = prod_v (1 - zeta_h^v), v = 2 sum_v gcd(v,h), %d sets" % cnt)
print("     Spin adds a product where the problem needs a sum: products never vanish here.")

# ---------------------------------------------------------------- D7  what the domain supplies
print()
print("=" * 78)
print("D7  THE LOAD-BEARING FACT: (K1) IS FALSE AT EVERY CONDUCTOR WITH AN ODD PRIME FACTOR")
print("=" * 78)


def cyclo_e1_is_zero(p, a):
    """T = {0, H/p, ..., (p-1)H/p} in Z/H, H = p*2^a.  e_1(T) = sum_i zeta_p^i = 0 exactly,
    checked by reduction mod Phi_p(y) = 1 + y + ... + y^{p-1}."""
    poly = [1] * p                       # 1 + y + ... + y^{p-1}
    # reduce mod Phi_p: y^{p-1} = -(1 + ... + y^{p-2})
    while len(poly) >= p:
        c = poly.pop()
        for i in range(p - 1):
            poly[i] -= c
    return all(t == 0 for t in poly)


rows = []
ok = True
for p in (3, 5, 7, 11, 13):
    for a in (0, 1, 2, 3, 4):
        H = p * 2 ** a
        T = [(i * (H // p)) % H for i in range(p)]
        pf = (H % 2 == 1) or all((((x - y) % H) != H // 2) for x in T for y in T)
        z1 = cyclo_e1_is_zero(p, a)
        rows.append((H, p, pf, z1))
        if not (pf and z1):
            ok = False
check("D7a", ok, "for every odd p and H = p.2^a tested: T = {i.H/p} is pair-free AND e_1(T) = 0")
print("     conductors witnessed: " + ", ".join(str(r[0]) for r in rows[:14]) + ", ...")

# census at H = 8 and H = 16: (K1) holds
def census(h, sample=None):
    H = 2 * h
    bad = []
    seen = 0
    pairs = [(c, c + h) for c in range(h)]
    if sample is None:
        it = itertools.product((None, 0, 1), repeat=h)
    else:
        it = (tuple(random.choice((None, 0, 1)) for _ in range(h)) for _ in range(sample))
    for choice in it:
        T = [pairs[c][ch] for c, ch in enumerate(choice) if ch is not None]
        if len(T) < 2:
            continue
        E = evec(T, h)
        seen += 1
        for j in range(1, len(T)):
            if all(t == 0 for t in E[j]):
                bad.append((tuple(T), j))
    return seen, bad


s8, b8 = census(4)
s16, b16 = census(8)
check("D7b", not b8 and not b16,
      "(K1) holds on the FULL pair-free census: %d sets at H=8, %d at H=16, 0 vanishings"
      % (s8, s16))
s32, b32 = census(16, sample=4000)
check("D7c", not b32, "(K1) holds on %d sampled pair-free sets at H = 32, 0 vanishings" % s32)
print("     So the 2-power hypothesis is the ENTIRE content of (K1), not a convenience.")
print("     Its name in the corpus is Lam-Leung at p = 2: a vanishing sum of 2-power roots of")
print("     unity is a N-combination of antipodal pairs, i.e. N_c = N_{c+h}.")

# ---------------------------------------------------------------- D8  the single failure mode
print()
print("=" * 78)
print("D8  WHY EVERY IMPORT STOPS IN THE SAME PLACE: IN F_2 A TIE IS ALWAYS A CANCELLATION")
print("=" * 78)

ok = True
tally = {}
for h in (4, 8, 16):
    for mu in (0, 1, 2, 3):
        for r in range(1, 7):
            for _ in range(60):
                acc = zero(h)
                for _ in range(r):
                    while True:
                        u = [random.randint(-3, 3) for _ in range(h)]
                        if val(u, h) == 0:
                            break
                    term = u
                    for _ in range(mu):
                        term = rmul(term, rsub(one(h), zpow(1, h)), h)
                    acc = radd(acc, term)
                v = val(acc, h)
                deeper = (v > mu)
                if deeper != (r % 2 == 0):
                    ok = False
                tally[r % 2] = tally.get(r % 2, 0) + 1
check("D8", ok,
      "sum of r terms of valuation mu has v > mu IFF r is even (%d odd-r, %d even-r trials)"
      % (tally.get(1, 0), tally.get(0, 0)))
print("     This is L11 of THE_OCTAVE_CHAIN ('the tropical step is never faithful at a tie').")
print("     D2's minor, D5's Phi_i and the binomial form all fail HERE and only here, and L13")
print("     shows palindromy forces the tie rather than permitting it.")

# ---------------------------------------------------------------- verdict
print()
print("=" * 78)
if FAIL:
    print("FAILURES: " + ", ".join(FAIL))
else:
    print("ALL PASS.  Every classical representation-theoretic instrument -- Weyl character")
    print("formula, lambda-ring/Adams, exterior and spin characters, root-system regularity --")
    print("evaluates at this g to an identity the corpus already carries PROVED, and every one")
    print("of them fails at the same F_2 tie.  The only genuinely load-bearing input is the")
    print("2-power conductor itself (D7), whose name is Lam-Leung at p = 2.")
    print()
    print("(K1), (KS) and the prize are NOT proved.")
print("=" * 78)
raise SystemExit(1 if FAIL else 0)
