"""O016 — the WHOLE h=32 census, generated; and one banked claim refuted by it.

THE GENERATOR.  Split S subset [0,h) by parity: S = 2A  u  (1+2B) with
A,B subset [0,h/2).  Since e_k(2A) = Frob(e_k(A)) and e_k(1+2B) = x^k Frob(e_k(B)),
and e3(S) = e3(S0) + e2(S0)e1(S1) + e1(S0)e2(S1) + e3(S1), grouping by the PARITY
of the exponent and using that Frobenius is injective splits the phase condition
e3(S) = 0 into TWO INDEPENDENT conditions in R_{h/2} (S152's parity pincer, mod 2):

    (E)   e3(A) + y * m_A * e2(B) = 0
    (O)   e2(A) * m_B + y * e3(B) = 0

R_16 = F2[y]/(y^16-1) = F2[z]/(z^16) is a CHAIN RING, so in the z-basis
multiplication is truncated polynomial multiplication and DIVISION IS EASY:
for each B solve (O) for e2(A) -- unique when |B| is odd, a coset of size
2^{v_z(m_B)} otherwise -- and check (E) against a precomputed index.

    2^16 + 2^16 work instead of 2^32.  Runs in under a minute.

This closes the O-lane's largest fence: O012-O015 were verified on O004's three
exhaustive families (80 of 656).  Every claim can now be run on all 656.

WHAT IT GIVES  (all asserted below)

 (1) EXACTLY 656 members -- the corpus's banked count -- independently verified
     by e3(S) = 0 in R_32 on every one, and containing O004's 80 families.
 (2) gamma in im(A) on 272 of them: SAFETY.md 1.5's banked full-census figure,
     272/656, reproduced to the member from a census built by another route.
     This validates the generator and the O-lane's coordinates at once.
 (3) The parity stratification is 40 mono-even + 40 mono-odd + 576 MIXED, so the
     banked fold-depth spectrum {1:16, 2:64, 4:576} is the parity split, and its
     576 is exactly (MK)'s open domain.
 (4) (ONE OCTAVE) holds 656/656; the resonance law holds 656/656; the folded
     carry law holds 656/656; 0 dark; the second octave is strictly worse
     (640/656).  Every O012-O015 claim survives on the full census.

 (5) THE REFUTATION.  O003 banked "v(e1(S)) in {h/4, h/2} on every phase member".
     On the FULL census that is FALSE: the spectrum is
         v(e1) = 2 : 256 |  4 : 64 |  8 : 96 |  16 : 240
     so 320 of 656 sit outside {h/4, h/2} = {8, 16}.  It is TRUE at h <= 16 and
     FALSE at h = 32 -- a scope-limited measurement that generalised wrongly.
     THE RESONANCE LAW ITSELF SURVIVES INTACT: d = 0 fires <=> v(e1) = h/2,
     656/656, and the 240 members with v = 16 are exactly the 240 that fire
     untwisted.  What dies is O013 4's framing of it as "two tuning classes":
     it is a BINARY SPLIT OF A FOUR-VALUED INVARIANT.

Run: python3 experiments/o016_census32.py            (~1 minute)
"""
import os
import sys
import time
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o012_the_minor import system, fold1, masks, dep                    # noqa: E402
from o013_one_octave import zmul, scope                                 # noqa: E402
from o014_closed_form import ek_ring                                    # noqa: E402
from o015_cross_check import gamma_and_Q, in_span, foldj                # noqa: E402

N = 16                      # the half-conductor
MASK = (1 << N) - 1


def mobius16(f):
    """x-basis <-> z-basis (an involution) in R_16."""
    F = f
    for b in range(4):
        F ^= (F >> (1 << b)) & sum(1 << i for i in range(N) if not (i >> b) & 1)
    return F


def zmul16(a, b):
    """truncated polynomial multiplication mod z^16, in the z-basis."""
    r = 0
    while b:
        i = (b & -b).bit_length() - 1
        r ^= (a << i) & MASK
        b &= b - 1
    return r


def zinv16(u):
    """inverse of a unit (bit 0 set): u = 1+w with w nilpotent, u^-1 = sum w^i."""
    assert u & 1
    w, inv, p = u ^ 1, 1, 1
    for _ in range(N):
        p = zmul16(p, w)
        if p == 0:
            break
        inv ^= p
    return inv


def vz16(a):
    return N if a == 0 else (a & -a).bit_length() - 1


def census32(verbose=False):
    """every S subset [0,32) with e3(S) = 0 in F2[x]/(x^32-1)."""
    E2 = [0] * (1 << N)
    E3 = [0] * (1 << N)
    for A in range(1 << N):
        pts = [i for i in range(N) if (A >> i) & 1]
        e2 = e3 = 0
        for i in range(len(pts)):
            for j in range(i + 1, len(pts)):
                e2 ^= 1 << ((pts[i] + pts[j]) % N)
                for k in range(j + 1, len(pts)):
                    e3 ^= 1 << ((pts[i] + pts[j] + pts[k]) % N)
        E2[A], E3[A] = e2, e3
    MZ = [mobius16(A) for A in range(1 << N)]
    E2Z = [mobius16(v) for v in E2]
    E3Z = [mobius16(v) for v in E3]
    Y = mobius16(2)                                   # y, in the z-basis
    byE2 = defaultdict(list)
    for A in range(1 << N):
        byE2[E2Z[A]].append(A)

    found = set()
    for B in range(1 << N):
        mB, e2B, e3B = MZ[B], E2Z[B], E3Z[B]
        rhs = zmul16(Y, e3B)
        if mB == 0:                                   # B empty: (O) is vacuous
            pool = range(1 << N)
        else:
            v = vz16(mB)
            if vz16(rhs) < v:
                continue
            q = zmul16(rhs >> v, zinv16(mB >> v))
            pool = []
            for k in range(1 << v):                   # ann(z^v) = (z^{N-v})
                pool.extend(byE2.get((q ^ (k << (N - v))) & MASK, ()))
        for A in pool:
            if E3Z[A] ^ zmul16(zmul16(Y, MZ[A]), e2B) == 0:
                S = tuple(sorted([2 * i for i in range(N) if (A >> i) & 1] +
                                 [1 + 2 * i for i in range(N) if (B >> i) & 1]))
                if len(S) >= 3:
                    found.add(S)
    return sorted(found)


def fires(t, cols, n):
    ft, fc = fold1(t, n), [fold1(c, n) for c in cols]
    m = n // 2
    rows = [sum(((c >> s) & 1) << j for j, c in enumerate(fc)) for s in range(m)]
    return any(rows[s] == 0 and (ft >> s) & 1 for s in range(m))


if __name__ == "__main__":
    T0 = time.time()
    H, G = 32, 16
    print("generating the whole h=32 census from the parity decomposition ...")
    MEM = census32()
    print(f"  {len(MEM)} members  [{time.time()-T0:.0f}s]", flush=True)

    # (1) it IS the census
    assert len(MEM) == 656, len(MEM)
    assert all(ek_ring(S, 3, H) == 0 for S in MEM)
    assert set(scope(H)) <= set(MEM)
    assert all(len(S) % 4 == 2 for S in MEM)                    # the mass theorem
    par = Counter("mono-even" if all(a % 2 == 0 for a in S) else
                  "mono-odd" if all(a % 2 for a in S) else "mixed" for S in MEM)
    assert par == Counter({"mixed": 576, "mono-even": 40, "mono-odd": 40}), par
    print(f"  verified: e3(S)=0 on all {len(MEM)}; contains O004's {len(scope(H))} families;"
          f" masses {dict(sorted(Counter(len(S) for S in MEM).items()))}")
    print(f"  parity: {dict(par)}   <-- 576 mixed = the banked fold-depth-4 count")

    # (2)-(5) every O-lane claim, on all 656
    Msk = masks(H)
    dark = gA = foldg = carry = agree = cov1 = cov2 = res = 0
    vtab = Counter()
    for S in MEM:
        t, cols = system(S, H)
        g, q = gamma_and_Q(S, H)
        assert t == (g ^ q)
        dark += in_span(t, cols)
        gA += in_span(g, cols)
        foldg += all(in_span(foldj(g, H, j), [foldj(c, H, j) for c in cols])
                     for j in (1, 2, 3, 4))
        fq = not in_span(fold1(q, H), [fold1(c, H) for c in cols])
        ft = not in_span(fold1(t, H), [fold1(c, H) for c in cols])
        carry += fq
        agree += (fq == ft)
        good = [d for d in range(G) if fires(zmul(t, d, H), [zmul(c, d, H) for c in cols], H)]
        cov1 += bool(good)
        t2, c2 = fold1(t, H), [fold1(c, H) for c in cols]
        cov2 += any(fires(zmul(t2, d, G), [zmul(c, d, G) for c in c2], G) for d in range(G // 2))
        v = dep(ek_ring(S, 1, H), H, Msk)
        vtab[v] += 1
        res += ((0 in good) == (v == H // 2))

    n = len(MEM)
    print(f"\n  DARK                                : {dark}/{n}")
    print(f"  gamma in im(A)   [corpus: 272/656]  : {gA}/{n}")
    print(f"  gamma gone after every fold         : {foldg}/{n}")
    print(f"  folded carry law fold(Q) not in im  : {carry}/{n}; agrees with fold(t): {agree}/{n}")
    print(f"  (ONE OCTAVE) coverage               : {cov1}/{n}")
    print(f"  two folds (O014 C3)                 : {cov2}/{n}   <-- strictly worse")
    print(f"  resonance law (d=0 <=> v = h/2)     : {res}/{n}")
    print(f"  v(e1) spectrum                      : {dict(sorted(vtab.items()))}")

    assert (dark, gA, foldg, carry, agree, cov1, res) == (0, 272, n, n, n, n, n)
    assert cov2 < n, cov2
    # (5) THE REFUTATION of O003's two-value claim, asserted as a fact
    assert set(vtab) == {2, 4, 8, 16}, vtab
    assert sum(c for v, c in vtab.items() if v not in (H // 4, H // 2)) == 320
    assert vtab[H // 2] == 240 and vtab[H // 2] == sum(
        1 for S in MEM
        if 0 in [d for d in range(G)
                 if fires(zmul(system(S, H)[0], d, H),
                          [zmul(c, d, H) for c in system(S, H)[1]], H)])
    print("\n  >>> O003's 'v(e1) in {h/4, h/2} on every phase member' is REFUTED at h=32:")
    print("      320 of 656 sit outside {8, 16}.  True at h <= 16, false here.")
    print("      The RESONANCE LAW survives: d=0 fires <=> v(e1) = h/2, 656/656,")
    print("      and the 240 with v = 16 are exactly the 240 that fire untwisted.")
    print(f"\nall assertions passed  [{time.time()-T0:.0f}s]")
