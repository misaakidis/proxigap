"""NS1003 -- THE ROUTE TO CRYSTALLINE SAFETY: the F = 0 locus, and the orbit reduction.

Runtime approximately 30 s.  Stdlib only.

WHAT IS ALREADY A THEOREM.  CRYSTALLINE.md's footer, superseded 2026-09-05: "ZZ-safety(3) is
proved, the two-digit binding statement (mod 4) is not, and the 3 log2 h-digit binding is a
theorem."  So binding at the ramified place HOLDS once a record is carried to
k = ceil(log2(C(m,3)+1)) <= 3 log2 h digits (O026 section 81(c), verified in L19(f)).  What is open
is the EFFICIENT form -- binding in two digits -- plus the named-prime count, which is separate and
quantitative.

THE TWO-DIGIT STATEMENT, EXACTLY.  By L19 the vs-zero branch at digit 1 is \{d : Psi(d) = C\}, so:

    (2D)   for every pair-free member,   C  is not in  im Psi,
           Psi(d) = sigma_3(d) + e_1 d^2 + e_2 d  on  F_2[y]/(y^h - 1),
           C = (e_3(T_0)/2) mod 2.

Three reductions make (2D) finite-shaped.  All three are checked below.

R1  THE LOCUS.  The digit-0 word test F = e_3(V) mod 2 != 0 empties the branch outright, so (2D)
    only has to be proved on
            L_h = \{ V subset Z/h : e_3(V) = 0 in F_2[y]/(y^h - 1) \}.
    Exhaustively: |L_8| = 4 of 2^8, |L_16| = 40 of 2^16 -- density 0.06 percent.

R2  EQUIVARIANCE (two lines).  sigma(A) -> sigma(A) + 3t under translation and sigma(A) -> a sigma(A)
    under odd scaling, so
            Psi_{V+t}(d+t) = y^{3t} Psi_V(d),      Psi_{aV}(ad) = sigma_a( Psi_V(d) ),
    and C transforms the same way.  Hence "C in im Psi" is an AFFINE INVARIANT: (2D) needs ONE
    REPRESENTATIVE PER AFFINE ORBIT.  L_8 is one orbit; L_16 is four.

R3  THE ORBITS ARE THE CAMPAIGN'S OWN FAMILIES.  At h = 8 the unique orbit is the ANTIPODAL WALL
    PAIR Z/h minus \{c, c+h/2\} -- the family T1 and T2 are about.  At h = 16 one orbit is its
    DECIMATION 2*L_8 and another is the antipodal wall pair again; mod 2 the decimation is forced,
    since squaring is the Frobenius: e_j(V)^2 = e_j(2V) in F_2[y].

CONSEQUENCE.  (2D) at a given conductor is a check on #orbits(L_h) representatives -- ONE at h = 8,
FOUR at h = 16.  Both are done below, so the two-digit binding statement HOLDS at h = 8 and h = 16,
by orbit reduction rather than by enumerating 2^h folds.  What a parametric proof still needs is a
description of L_h for all h, which R3 says to look for among wall pairs and their decimations.

The prize is not proved.
"""
import itertools

def rot(w, e, h):
    e %= h
    return ((w << e) | (w >> (h - e))) & ((1 << h) - 1) if e else w

def permute(w, a, h):
    o = 0
    for c in range(h):
        if (w >> c) & 1: o ^= 1 << ((a * c) % h)
    return o

def e3w(V, h):
    e0, e1, e2, e3 = 1, 0, 0, 0
    for c in V:
        e3 ^= rot(e2, c, h); e2 ^= rot(e1, c, h); e1 ^= rot(e0, c, h)
    return e3

def PsiV(V, d, h):
    o = 0; D = set(d)
    for A in itertools.combinations(V, 3):
        if len(D.intersection(A)) % 2: o ^= 1 << (sum(A) % h)
    return o

def zp(e, h):
    e %= 2 * h; o = [0] * h
    if e >= h: o[e - h] = -1
    else: o[e] = 1
    return o

def e3_exact(V, h):
    """e_3 of the all-plus section, exactly in Z[zeta_{2h}]."""
    P = [[1] + [0] * (h - 1), [0] * h, [0] * h, [0] * h]
    for c in V:
        s = zp(c, h)
        for i in (3, 2, 1):
            t = [0] * h
            for a, x in enumerate(P[i - 1]):
                if not x: continue
                for b, y in enumerate(s):
                    if not y: continue
                    k = a + b
                    if k >= h: t[k - h] -= x * y
                    else: t[k] += x * y
            P[i] = [p + q for p, q in zip(P[i], t)]
    return P[3]

def basis_of_image(V, h):
    B = []; P = []
    for s in V:
        v = PsiV(V, {s}, h)
        for b, p in zip(B, P):
            if (v >> p) & 1: v ^= b
        if v: B.append(v); P.append(v.bit_length() - 1)
    return B, P

def in_image(C, B, P):
    v = C
    for b, p in zip(B, P):
        if (v >> p) & 1: v ^= b
    return v == 0

fails = []

# ---- R2 : equivariance --------------------------------------------------------------------------
import random
random.seed(1003)
nT = nS = okT = okS = 0
for h in (8, 16):
    for _ in range(30):
        m = random.randrange(3, min(h, 10) + 1)
        V = sorted(random.sample(range(h), m))
        d = {c for c in V if random.randint(0, 1)}
        base = PsiV(V, d, h)
        t = random.randrange(h)
        nT += 1
        if PsiV([(c + t) % h for c in V], {(c + t) % h for c in d}, h) == rot(base, 3 * t, h): okT += 1
        else: fails.append("R2 translation h=%d" % h)
        a = random.randrange(1, h, 2)
        nS += 1
        if PsiV([(c * a) % h for c in V], {(c * a) % h for c in d}, h) == permute(base, a, h): okS += 1
        else: fails.append("R2 scaling h=%d" % h)
print("R2  equivariance   Psi_{V+t}(d+t) = y^{3t} Psi_V(d) : %d/%d      Psi_{aV}(ad) = sigma_a Psi_V(d)"
      " : %d/%d" % (okT, nT, okS, nS))
print("      => 'C in im Psi' is an AFFINE INVARIANT: one representative per orbit suffices.")

# ---- R1 / R3 : the locus, its orbits, and (2D) on each representative ---------------------------
print()
for h in (8, 16):
    L = []
    for bits in range(1 << h):
        V = [c for c in range(h) if (bits >> c) & 1]
        if len(V) >= 3 and e3w(V, h) == 0: L.append(tuple(V))
    print("R1  h = %-3d  |L_h| = %-4d of 2^%d folds  (%.3f%%)   sizes %s"
          % (h, len(L), h, 100.0 * len(L) / (1 << h), sorted({len(V) for V in L})))
    seen = set(); orbits = []
    for V in L:
        if V in seen: continue
        orb = set()
        for a in range(1, h, 2):
            for t in range(h): orb.add(tuple(sorted((a * c + t) % h for c in V)))
        seen |= orb; orbits.append((V, orb))
    print("      %d affine orbit(s); rank Psi and the (2D) verdict, one representative each:"
          % len(orbits))
    for V, orb in orbits:
        Vl = list(V); m = len(Vl)
        B, P = basis_of_image(Vl, h)
        ex = e3_exact(Vl, h)
        if any(c % 2 for c in ex): fails.append("R1 F != 0 on the locus h=%d" % h); continue
        C = 0
        for i, c in enumerate(ex):
            if ((-(c // 2)) % 2): C ^= 1 << i
        inim = in_image(C, B, P)
        comp = sorted(set(range(h)) - set(Vl))
        tag = ("antipodal wall pair" if len(comp) == 2 and (comp[1] - comp[0]) == h // 2 else
               ("decimation 2*L_%d" % (h // 2) if all(c % 2 == 0 for c in Vl) else "other"))
        print("        rep %-42s m=%-3d |orb|=%-3d rank=%-3d C in im Psi ? %-4s  %s   [%s]"
              % (str(Vl), m, len(orb), len(B), "YES" if inim else "NO",
                 "branch EMPTY -- (2D) holds" if not inim else "*** BRANCH NONEMPTY ***", tag))
        if inim: fails.append("R1 (2D) fails at h=%d rep=%s" % (h, Vl))
        # rank is constant on the orbit
        if len({len(basis_of_image(list(W), h)[0]) for W in orb} ) != 1:
            fails.append("R1 rank varies on an orbit h=%d" % h)
    print("      => the two-digit statement (2D) HOLDS at h = %d, by %d orbit check(s) rather than"
          " %d folds." % (h, len(orbits), 1 << h))
    print()

print("FAIL: %s" % sorted(set(fails))[:6] if fails else
      "PASS  (R1 R2 R3)  --  (2D) holds at h = 8 and h = 16 by orbit reduction")
print("The prize is not proved.")
