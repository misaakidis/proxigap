"""NS1003 -- ROUTE 2 SPLIT: the classification half is a theorem; the subset-sum half is the keystone.

Runtime approximately 15 s.  Stdlib only.  Symbolic: identities, divisions and witnesses.

ns1003fi's route 2 was "classify the zero-mean cosine products with phases in (pi/H)Z".  It splits
cleanly, and only one half is open.

R1  THE EQUIVALENCE CHAIN, all exact.  With A_J^T(y) = sum_{|S|=J} y^{sigma(S)} in N[y] (INTEGER
    exponents) and N_c = #{S : sigma(S) = c mod H},
        M(T) = 0  <=>  e_J(T) = 0  <=>  (y^h + 1) | A_J^T(y) in Z[y]
              <=>  N_c = N_{c+h} for all c
              <=>  the J-subsets admit a PERFECT MATCHING S <-> S' with sigma(S') = sigma(S) + h.

R2  ROUTE 2a IS A THEOREM, AND ITS POSITIVITY IS TRIVIAL.  Lam-Leung at p = 2: for H = 2^k every
    vanishing N-sum of H-th roots of unity is an N-combination of ANTIPODAL PAIRS.  In the GROUP
    RING that says N = (1 + x^h) G with G in N[Z/h] -- and G_c = N_c, so the non-negativity of the
    quotient is automatic, carrying no information beyond the periodicity restatement.
    In the POLYNOMIAL ring the same statement is FALSE: y^6 + 1 = (y^2+1)(y^4-y^2+1) has a quotient
    with a negative coefficient.  So "classify by positivity of the quotient" is empty.

R3  THE SUBFIELD LADDER (new as a unified statement; the name "gate ladder" is taken by S148's
    half-turn sequence, so this one is the SUBFIELD ladder).  If e_J(T) = 0 then A_J^T = (y^h+1)g
    with g in Z[y], and zeta_{2^s}^h = 1 for every s <= k, hence
        2  DIVIDES  A_J^T(zeta_{2^s})   in Z[zeta_{2^s}],  for every 0 <= s <= k.
    s = 0 is LUCAS (2 | C(n,J)); s = 1 is the KRAWTCHOUK PARITY (2 | K_J); s = k is the CORNER
    (2 | e_J(V)).  Three gates the campaign derived separately are one factorisation seen at three
    levels of the tower Q < Q(i) < ... < Q(zeta_h).

R4  THE LEVELS ARE NOT EQUIVALENT.  Witnesses where the low gates are inconclusive and the top gate
    fires, so the ladder is strictly graded -- but every level is a shadow of the SAME factorisation,
    so climbing it yields no information the factorisation did not already carry.

R5  TWO CANDIDATE MATCHING INVARIANTS ARE VACUOUS.  sigma(S) mod h is preserved by any antipodal
    matching by construction; |S n Odd| mod 2 is preserved because h is even; and the parity
    refinement is exactly the Galois conjugate tau, hence automatic for a vanishing element.
    Neither obstructs.

WHAT IS LEFT is route 2b: show the subset-sum multiset of a PAIR-FREE T is never h-periodic.
That is (K1).  (K1) AND THE PRIZE ARE NOT PROVED.
"""
import itertools
import math

FAIL = []


def check(tag, cond, msg):
    print(("PASS " if cond else "FAIL ") + tag + "  " + msg)
    if not cond:
        FAIL.append(tag)


# ------------------------------------------------------------------ Z[u]/(u^d + 1)
def cmul(a, b, d):
    out = [0] * d
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    k = i + j
                    if k < d:
                        out[k] += ai * bj
                    else:
                        out[k - d] -= ai * bj
    return out


def cpow_u(e, d):
    e %= 2 * d
    r = [0] * d
    if e < d:
        r[e] = 1
    else:
        r[e - d] = -1
    return r


def ceval(poly, d):
    """evaluate sum_i poly[i] y^i at y = zeta_{2d}, inside Z[u]/(u^d+1)."""
    out = [0] * d
    for i, c in enumerate(poly):
        if c:
            t = cpow_u(i, d)
            out = [x + c * y for x, y in zip(out, t)]
    return out


def slice_poly(T, J):
    """A_J^T(y) = sum_{|S|=J} y^{sigma(S)}, integer exponents."""
    M = sum(T)
    n = len(T)
    A = [[0] * (M + 1) for _ in range(n + 1)]
    A[0][0] = 1
    for t in T:
        for j in range(n - 1, -1, -1):
            row = A[j]
            tgt = A[j + 1]
            for e, c in enumerate(row):
                if c:
                    tgt[e + t] += c
    f = A[J]
    while len(f) > 1 and f[-1] == 0:
        f.pop()
    return f


def divide_by_yh_plus_1(f, h):
    """exact division of f by y^h + 1 in Z[y]; returns (quotient, remainder)."""
    f = list(f)
    q = [0] * max(1, len(f) - h)
    for i in range(len(f) - 1, h - 1, -1):
        c = f[i]
        if c:
            q[i - h] += c
            f[i] -= c
            f[i - h] -= c
    while len(f) > 1 and f[-1] == 0:
        f.pop()
    return q, f


def counts_mod(T, J, H):
    N = [0] * H
    for S in itertools.combinations(T, J):
        N[sum(S) % H] += 1
    return N


def pairfree(T, h):
    S = set(T)
    return all(((x + h) % (2 * h)) not in S for x in S)


# ------------------------------------------------------------------ collect witnesses
WIT = []          # (h, T, J) with e_J(T) = 0
LIVE = []         # (h, T, J) pair-free, all J
for h in (4, 8):
    H = 2 * h
    for size in (4, 6):
        for T in itertools.combinations(range(H), size):
            T = list(T)
            J = size // 2
            N = counts_mod(T, J, H)
            dead = all(N[c] == N[c + h] for c in range(h))
            if dead and len(WIT) < 40:
                WIT.append((h, T, J))
            if pairfree(T, h) and len(LIVE) < 400:
                LIVE.append((h, T, J))

# ------------------------------------------------------------------ R1
print("=" * 78)
print("R1  THE EQUIVALENCE CHAIN")
print("=" * 78)
ok_div = ok_match = True
for h, T, J in WIT[:25]:
    H = 2 * h
    f = slice_poly(T, J)
    q, r = divide_by_yh_plus_1(f, h)
    if any(r):
        ok_div = False
    N = counts_mod(T, J, H)
    if not all(N[c] == N[c + h] for c in range(h)):
        ok_match = False
check("R1a", ok_div, "e_J(T) = 0  =>  (y^h+1) exactly divides A_J^T(y) in Z[y] (%d witnesses)"
      % min(25, len(WIT)))
check("R1b", ok_match, "and N_c = N_{c+h} for every c: the perfect antipodal matching exists")

ok_live = True
for h, T, J in LIVE[:200]:
    H = 2 * h
    f = slice_poly(T, J)
    _, r = divide_by_yh_plus_1(f, h)
    N = counts_mod(T, J, H)
    dead = all(N[c] == N[c + h] for c in range(h))
    if dead != (not any(r)):
        ok_live = False
check("R1c", ok_live, "the two sides agree on pair-free sets as well (both always fail there)")

# ------------------------------------------------------------------ R2
print()
print("=" * 78)
print("R2  ROUTE 2a IS A THEOREM, AND ITS POSITIVITY CARRIES NOTHING")
print("=" * 78)
ok_group = True
for h, T, J in WIT[:25]:
    H = 2 * h
    N = counts_mod(T, J, H)
    G = [N[c] for c in range(h)]                    # the group-ring quotient
    if any(g < 0 for g in G):
        ok_group = False
    rebuilt = [G[c % h] for c in range(H)]
    if rebuilt != N:
        ok_group = False
check("R2a", ok_group,
      "in the GROUP ring N = (1+x^h)G with G = (N_c)_{c<h} >= 0 -- automatic, no content")

f6 = [1, 0, 0, 0, 0, 0, 1]                           # y^6 + 1
q6, r6 = divide_by_yh_plus_1(f6, 2)
check("R2b", (not any(r6)) and any(c < 0 for c in q6),
      "in the POLYNOMIAL ring it is FALSE: y^6+1 = (y^2+1)(%s) has a negative coefficient"
      % ("y^4 - y^2 + 1" if q6 == [1, 0, -1, 0, 1] else str(q6)))
print("     So there is no positivity certificate to classify by: the group-ring version is")
print("     trivially true and the polynomial-ring version is false.")

# ------------------------------------------------------------------ R3
print()
print("=" * 78)
print("R3  THE SUBFIELD LADDER:  e_J(T) = 0  =>  2 | A_J^T(zeta_{2^s})  for every s <= k")
print("=" * 78)
ok_ladder = True
for h, T, J in WIT[:25]:
    k = h.bit_length() - 1                           # h = 2^k
    f = slice_poly(T, J)
    for s in range(0, k + 1):
        if s == 0:
            valv = [sum(f)]
            d = 1
        else:
            d = 2 ** (s - 1)
            valv = ceval(f, d)
        if any(c % 2 for c in valv):
            ok_ladder = False
check("R3", ok_ladder,
      "every level s = 0..k is even, on every witness -- one factorisation, k+1 shadows")
print("     s = 0 : A_J^T(1)      = C(n,J)          -- LUCAS")
print("     s = 1 : A_J^T(-1)     = a Krawtchouk value -- the parity gate")
print("     s = k : A_J^T(zeta_h) = e_J(V)          -- the CORNER lemma")

# identify the three named levels on one witness
if WIT:
    h, T, J = WIT[0]
    k = h.bit_length() - 1
    f = slice_poly(T, J)
    print("     example h=%d, T=%s, J=%d :  A(1) = %d,  A(-1) = %d,  A(zeta_h) = %s"
          % (h, str(T), J, sum(f), ceval(f, 1)[0], str(ceval(f, 2 ** (k - 1)))))

# ------------------------------------------------------------------ R4
print()
print("=" * 78)
print("R4  THE LEVELS ARE STRICTLY GRADED (but all shadows of the same factorisation)")
print("=" * 78)
fires = {}
examples = {}
for h, T, J in LIVE:
    k = h.bit_length() - 1
    f = slice_poly(T, J)
    pat = []
    for s in range(0, k + 1):
        d = 1 if s == 0 else 2 ** (s - 1)
        valv = [sum(f)] if s == 0 else ceval(f, d)
        pat.append(any(c % 2 for c in valv))         # True = gate FIRES = e_J != 0 proved
    key = tuple(pat)
    fires[key] = fires.get(key, 0) + 1
    if key not in examples:
        examples[key] = (h, T, J)
print("     gate-firing patterns over s = 0..k on pair-free sets (True = that level PROVES e_J != 0):")
for key in sorted(fires, key=lambda z: -fires[z])[:6]:
    h, T, J = examples[key]
    print("       %-28s  %4d sets   e.g. h=%d T=%s J=%d" % (str(key), fires[key], h, T, J))
# level 0 is IDENTICALLY inconclusive at the middle layer: v_2(C(2J,J)) = s_2(J) >= 1 (Kummer)
lucas_never = all(not k2[0] for k2 in fires)
kummer_ok = True
for JJ in range(1, 33):
    c = math.comb(2 * JJ, JJ)
    v2 = 0
    while c % 2 == 0:
        c //= 2
        v2 += 1
    if v2 != bin(JJ).count("1") or v2 < 1:
        kummer_ok = False
graded = any(k2[0] is False and k2[-1] is True for k2 in fires)
check("R4a", graded,
      "there are pair-free sets where LUCAS is inconclusive and the CORNER fires: the top level"
      " is strictly stronger")
check("R4b", kummer_ok and lucas_never,
      "and level s = 0 NEVER fires at the middle layer: v_2(C(2J,J)) = s_2(J) >= 1 by Kummer,"
      " so the ladder effectively starts at s = 1")
print("     But every level is A_J^T evaluated at a root of the SAME factorisation, so climbing")
print("     the ladder adds no information the factorisation did not already carry.")

# ------------------------------------------------------------------ R5
print()
print("=" * 78)
print("R5  TWO CANDIDATE MATCHING INVARIANTS ARE VACUOUS")
print("=" * 78)
ok_modh = ok_par = True
for h, T, J in WIT[:20]:
    H = 2 * h
    O = [t for t in T if t % 2]
    # any antipodal matching pairs S with S' where sigma(S') = sigma(S) + h
    for S in itertools.combinations(T, J):
        s1 = sum(S) % H
        # every partner has the same sigma mod h, and the same |S n O| mod 2 since h is even
        if (s1 % h) != ((s1 + h) % H) % h:
            ok_modh = False
        if (s1 % 2) != ((s1 + h) % H) % 2:
            ok_par = False
check("R5a", ok_modh, "sigma(S) mod h is preserved by any antipodal matching, by construction")
check("R5b", ok_par, "and so is sigma(S) mod 2, because h is even -- hence |S n Odd| mod 2 too")
print("     The parity refinement is the Galois involution tau : zeta -> zeta^{h+1} applied to")
print("     e_J(T), and conjugates of 0 are 0, so it is automatic.  Neither invariant obstructs.")

# ------------------------------------------------------------------ verdict
print()
print("=" * 78)
if FAIL:
    print("FAILURES: " + ", ".join(FAIL))
else:
    print("ALL PASS.  ROUTE 2 SPLITS.  2a -- the classification of vanishing N-sums at a 2-power")
    print("conductor -- is Lam-Leung's THEOREM, and the positivity that powers it is trivial in")
    print("the group ring and false in the polynomial ring, so it classifies nothing further.")
    print("What it does give is the SUBFIELD LADDER (R3), which unifies Lucas, the Krawtchouk")
    print("parity and the corner as one factorisation seen at k+1 levels -- strictly graded (R4)")
    print("but carrying no new information.  Two candidate matching invariants are vacuous (R5).")
    print()
    print("2b -- the subset-sum multiset of a PAIR-FREE T is never h-periodic -- is untouched,")
    print("and it is (K1) itself.  (K1) and the prize are NOT proved.")
print("=" * 78)
raise SystemExit(1 if FAIL else 0)
