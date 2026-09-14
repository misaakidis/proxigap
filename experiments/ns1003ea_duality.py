"""NS1003 -- THE RECORD POLYNOMIAL'S DUALITY, AND WHAT IT DECIDES ABOUT (K1).

Runtime approximately 35 s.  Stdlib only.  Written for the question "how would one prove safety,
for Crystalline and for the prize".  Four lemmas, all general -- arbitrary class set, arbitrary
section, every layer, not the wall-pair family -- plus a measurement of how much of (K1) is free.

(K1) says: T fold-injective (no two elements antipodal) => e_j(T) != 0 for every j.  Equivalently
v(e_j(T)) < infinity, i.e. a CEILING on the valuation.  The literature ledger's verdict on that
direction is decisive and is the reason this file exists: Stickelberger, Ax-Katz, McEliece,
Moreno-Moreno and Adolphson-Sperber all give LOWER bounds on v -- obstructions.  An upper bound has
no published source, so it has to come from the object's own symmetry.

E1  THE DUALITY.  Pair each j-subset S with its complement T\\S:

        conj(e_j(T))  =  E . zeta^{-sigma(T)} . e_{t-j}(T),     E = prod eps_c,  sigma(T) = sum T.

    One line, exact, every T, every j, every section.

E2  THE PROFILE IS A PALINDROME.  Conjugation preserves v and E, zeta^{-sigma} are units, so
    v(e_j(T)) = v(e_{t-j}(T)) for every j.  The valuation profile of a record polynomial is
    symmetric about the middle -- for free, no hypothesis.

E3  THE SELF-DUAL LAYER HAS A FORCED PARITY.  When t is EVEN, j = t/2 is its own dual, so
    e_{t/2}(T) is self-conjugate of type m = sigma(T) + h[E = -1], and the conjugation-parity rule
    of ns1003dz (v(x) = m mod 2 when conj(x) = zeta^{-m}x, because K/K+ is ramified of degree 2)
    gives, h being even,

        v(e_{t/2}(T))  ==  sigma(T)   (mod 2),   for EVERY section.

    ns1003dz proved this for the wall pair at its middle layer.  It needs neither the wall pair nor
    fold-injectivity: it is a fact about any even-size class set.

E4  SO THE CRYSTALLINE MERGE'S ONLY AMBIGUITY IS ONE COMBINATORIAL BIT.  Splitting by the
    ramification, e_{t/2} = beta + zeta.alpha with alpha, beta in Z[zeta_h],

        v(e_{t/2})  =  2 min(v_h alpha, v_h beta) + [v_h alpha == v_h beta],

    and the bracket fires exactly when v is odd.  With E3:  THE BRACKET FIRES IFF sigma(T) IS ODD.
    The merge is a deterministic rule, decided in advance by the parity of the sum of the class set.

E5  THE FREE GATE, AND ITS OWN INVOLUTION PROOF.  e_j(T) = 0 forces N_c = N_{c+h} for every c,
    where N_c counts ordered pairs (A,B) of j-subsets with sigma(A) - sigma(B) = c.  Swapping
    (A,B) -> (B,A) is an involution; on c = h it is fixed-point free (A = B would need h = 0), so
    N_h is EVEN, while on c = 0 its fixed points are the binom(t,j) diagonal pairs, so
    N_0 == binom(t,j) mod 2.  Hence

        binom(t,j) ODD  =>  N_0 != N_h  =>  e_j(T) != 0.

    That is the r = 1 case of the Coven-Meyerowitz corollary already banked in
    ns1003aa_tiling_corollary.py (vanishing at r fold levels forces 2^r | binom(t,j)), re-proved
    here by the involution rather than by cyclotomic divisibility.

E6  ALL FOUR SURVIVE THE (K1) HYPOTHESIS -- fold-injective sets are not special for them.

E7  AND HERE IS THE LIMIT OF THE FREE GATE.  binom(t,j) is odd iff j is a submask of t (Kummer),
    so row t has exactly 2^{s(t)} odd entries out of t+1, s(t) the popcount.  The gate decides a
    vanishing fraction of layers as t grows -- at the prize's scale it is worth nothing.  E7
    measures it, and corrects a guess: coverage is 2^popcount(t)/(t+1), which is TOTAL on
    t = 2^r - 1, worth 1/t on t = 2^r, and about HALF at the prize instance t = 2^20 - 2^19 - 8193
    (popcount 18).  So the gate is not weak for lack of reach; it is weak because the layers it
    misses are exactly those with binom(t,j) highly even -- the corner the wall-pair theorem and
    (D) are about.

The prize is not proved.
"""
import random, sys
from math import comb

random.seed(1003)

def rotm(A, e, h):
    e %= 2 * h; neg = e >= h; e %= h; o = [0] * h
    for i in range(h):
        if not A[i]: continue
        k = i + e; c = A[i]
        if k >= h: k -= h; c = -c
        o[k] += -c if neg else c
    return o

def section(V, F, h):
    """the record polynomial of the section: coefficients e_0..e_t in Z[zeta_2h]."""
    P = [[0] * h]; P[0][0] = 1
    for c in V:
        e = c + (h if c in F else 0)
        Q = [[0] * h for _ in range(len(P) + 1)]
        for i in range(len(P)):
            Q[i] = [x + y for x, y in zip(Q[i], P[i])]
            Q[i + 1] = [x + y for x, y in zip(Q[i + 1], rotm(P[i], e, h))]
        P = Q
    return P

_CB = {}
def tbits(D, h):
    T = _CB.get(h)
    if T is None: T = _CB[h] = [[comb(c, i) & 1 for c in range(h)] for i in range(h)]
    o = 0
    for i in range(h):
        row = T[i]; s = 0
        for c in range(i, h):
            if row[c]: s ^= D[c] & 1
        if s: o |= 1 << i
    return o

def valof(D, h):
    if not any(D): return float('inf')
    r = 0; E = list(D)
    while all(c % 2 == 0 for c in E): E = [c // 2 for c in E]; r += 1
    t = tbits(E, h)
    return r * h + ((t & -t).bit_length() - 1)

def conj(x, h):
    c = [0] * h; c[0] = x[0]
    for i in range(1, h): c[h - i] -= x[i]
    return c

INF = float('inf')
fails = []

def rand_sets(h, t, cnt, foldinj=False):
    out = []
    tries = 0
    while len(out) < cnt and tries < 60 * cnt:
        tries += 1
        V = sorted(random.sample(range(h), t))
        if foldinj and any((c + h // 2) % h in V for c in V): continue
        out.append(V)
    return out

# ---------------------------------------------------------------- E1/E2/E3/E4
print("E1-E4  the duality, the palindrome, the forced parity, and the deterministic tie")
print("   %-5s %-5s %-7s %-13s %-15s %-15s %-17s"
      % ("h", "t", "cases", "E1 duality", "E2 palindrome", "E3 parity", "E4 tie == sigma odd"))
n1 = 0
for k in (4, 5):
    h = 1 << k; hp = h // 2
    for t in (4, 5, 6, 8, 9, 12):
        d1 = d2 = d3 = d4 = nn = n3 = 0
        for V in rand_sets(h, t, 45):
            F = set(c for c in V if random.randint(0, 1))
            P = section(V, F, h)
            E = 1
            for c in V:
                if c in F: E = -E
            S = sum(V); m = (S + (h if E == -1 else 0)) % (2 * h)
            nn += 1; n1 += 1
            d1 += all(conj(P[j], h) == rotm(P[t - j], -m, h) for j in range(t + 1))
            d2 += all(valof(P[j], h) == valof(P[t - j], h) for j in range(t + 1))
            if t % 2 == 0:
                n3 += 1
                x = P[t // 2]
                if not any(x): continue
                v = valof(x, h)
                d3 += (v % 2 == S % 2)
                va = valof(x[1::2], hp); vb = valof(x[0::2], hp)
                if v != 2 * min(va, vb) + (1 if va == vb else 0): fails.append("E4 rs %d %d" % (k, t))
                d4 += ((va == vb) == (S % 2 == 1))
        if d1 != nn: fails.append("E1 %d %d" % (k, t))
        if d2 != nn: fails.append("E2 %d %d" % (k, t))
        if n3 and (d3 != n3 or d4 != n3): fails.append("E3 %d %d" % (k, t))
        print("   %-5d %-5d %-7d %-13s %-15s %-15s %-17s"
              % (h, t, nn, "%d/%d" % (d1, nn), "%d/%d" % (d2, nn),
                 "%d/%d" % (d3, n3) if n3 else "- (t odd)", "%d/%d" % (d4, n3) if n3 else "-"))
print("   %d cases : %s" % (n1, "PASS" if not any(f[:2] in ("E1", "E2", "E3", "E4") for f in fails) else "FAIL"))
print()

# ---------------------------------------------------------------- E5 the free gate, by involution
print("E5  N_h is EVEN and N_0 == binom(t,j) mod 2, so binom(t,j) odd => e_j(T) != 0")
print("   %-5s %-5s %-5s %-11s %-13s %-15s %-13s"
      % ("h", "t", "j", "binom odd", "N_0 parity", "N_h even", "e_j != 0"))
n5 = 0
for k in (4,):
    h = 1 << k
    for t in (4, 5, 6, 7):
        for V in rand_sets(h, t, 2):
            for j in range(1, t):
                Ss = [sum(V[i] for i in range(t) if (msk >> i) & 1)
                      for msk in range(1 << t) if bin(msk).count("1") == j]
                N0 = sum(1 for a in Ss for b in Ss if (a - b) % (2 * h) == 0)
                Nh = sum(1 for a in Ss for b in Ss if (a - b) % (2 * h) == h)
                cb = comb(t, j); nz = any(section(V, set(), h)[j])
                n5 += 1
                if Nh % 2: fails.append("E5 Nh %d %d %d" % (k, t, j))
                if N0 % 2 != cb % 2: fails.append("E5 N0 %d %d %d" % (k, t, j))
                if cb % 2 and not nz: fails.append("E5 gate %d %d %d" % (k, t, j))
                if t <= 5 and j <= 3:
                    print("   %-5d %-5d %-5d %-11s %-13s %-15s %-13s"
                          % (h, t, j, cb % 2 == 1, "%d == %d" % (N0 % 2, cb % 2), Nh % 2 == 0, nz))
print("   %d (t,j) cells : %s" % (n5, "PASS" if not any(f.startswith("E5") for f in fails) else "FAIL"))
print()

# ---------------------------------------------------------------- E6 fold-injective
print("E6  the same four lemmas on FOLD-INJECTIVE sets -- the (K1) family")
print("   %-5s %-5s %-9s %-13s %-15s %-15s %-15s"
      % ("h", "t", "fold-inj", "E1", "E2", "E3", "E4"))
n6 = 0
for k in (4, 5):
    h = 1 << k; hp = h // 2
    for t in (4, 6, 8):
        d1 = d2 = d3 = d4 = nn = 0
        for V in rand_sets(h, t, 35, foldinj=True):
            F = set(c for c in V if random.randint(0, 1))
            P = section(V, F, h)
            E = 1
            for c in V:
                if c in F: E = -E
            S = sum(V); m = (S + (h if E == -1 else 0)) % (2 * h)
            nn += 1; n6 += 1
            d1 += all(conj(P[j], h) == rotm(P[t - j], -m, h) for j in range(t + 1))
            d2 += all(valof(P[j], h) == valof(P[t - j], h) for j in range(t + 1))
            x = P[t // 2]
            if not any(x): fails.append("E6 zero %d %d" % (k, t)); continue
            v = valof(x, h); d3 += (v % 2 == S % 2)
            va = valof(x[1::2], hp); vb = valof(x[0::2], hp)
            d4 += ((va == vb) == (S % 2 == 1))
        if nn and (d1 != nn or d2 != nn or d3 != nn or d4 != nn): fails.append("E6 %d %d" % (k, t))
        print("   %-5d %-5d %-9d %-13s %-15s %-15s %-15s"
              % (h, t, nn, "%d/%d" % (d1, nn), "%d/%d" % (d2, nn), "%d/%d" % (d3, nn), "%d/%d" % (d4, nn)))
print("   %d fold-injective cases, and no e_{t/2} vanished : %s"
      % (n6, "PASS" if not any(f.startswith("E6") for f in fails) else "FAIL"))
print()

# ---------------------------------------------------------------- E7 how much is free
print("E7  HOW MUCH OF (K1) THE FREE GATE DECIDES:  binom(t,j) odd  <=>  j submask of t")
print("   coverage = 2^popcount(t) / (t+1).  It is the POPCOUNT that decides, not the size of t.")
print("   %-12s %-10s %-14s %-14s %-12s" % ("t", "popcount", "odd entries", "layers t+1", "coverage"))
PRIZE_T = 2**20 - 2**19 - 8193                      # n - k - a* at rho = 1/2, a* = 8193
for t, lab in ((7, "2^3-1"), (8, "2^3"), (1022, "2^10-2"), (1024, "2^10"), (1023, "2^10-1"),
               (PRIZE_T, "prize t")):
    sp = bin(t).count("1"); odd = 1 << sp
    print("   %-12s %-10d %-14d %-14d %-12s" % (lab, sp, odd, t + 1, "%.4g" % (odd / (t + 1))))
    if t <= 1024 and odd != sum(1 for j in range(t + 1) if comb(t, j) & 1): fails.append("E7 %d" % t)
print("   The gate is TOTAL on t = 2^r - 1 and worth 1/t on t = 2^r.  At the prize instance")
print("   t = 2^20 - 2^19 - 8193 = %d has popcount 18, so the gate decides %.1f percent of the"
      % (PRIZE_T, 100 * (1 << bin(PRIZE_T).count("1")) / (PRIZE_T + 1)))
print("   layers -- HALF, not a vanishing fraction.  But it says nothing about WHICH half, and")
print("   the layers it cannot reach are exactly those with binom(t,j) highly even -- the corner")
print("   the wall-pair theorem and (D) are about.  Coverage is not the obstruction; the corner is.")
print()

if fails:
    print("FAILURES:", sorted(set(fails))[:10]); sys.exit(1)
print("PASS  --  the record polynomial is self-dual up to a unit; the valuation profile is a")
print("          palindrome; the self-dual layer's valuation has the parity of sigma(T); and the")
print("          crystalline merge's tie is decided by that one bit.  None of it bounds v.")
print("The prize is not proved.")
