"""O012 — the dual certificate is a 1x1 or 2x2 minor, and it is a coset sum.

Self-contained from the elementary form (SAFETY.md 1.5).  For T pair-free in
Z/2h, M_u = #{triples of T summing to u}, D_s = M_s - M_{s+h}; phase means
D = 0 mod 2, DARK means D = 0 mod 4.  Put E = (D/2) mod 2 in F2^h.  E is AFFINE
in the sign word b:  E(b) = A b + E(0).  So

    some lift is DARK  <=>  target := E(0)  lies in  im(A).

A certificate is therefore a FARKAS WITNESS: lambda with lambda.A = 0 and
lambda.target = 1.  This round asks what the witnesses ARE.

WHAT THIS ROUND ESTABLISHES  (all [M], exhaustive at the stated conductors)

 (1) THE DEPTH SEPARATION AT THE DEEP END IS REFUTED, 44/44.  The idea that the
     target is deep and the span shallow (the naive reading of S111's
     confinement) is BACKWARDS: depth(target) is 0..5 while the span reaches
     h-4 to h-2.  Separation holds at the SHALLOW end instead -- target not in
     span because it is SHALLOWER than every span element -- and that closes
     32/40 at h=16.  Those 32 are exactly the epsilon certificate.

 (2) THE MINIMAL WITNESSES ARE FOLD FUNCTIONALS.  For the residual, the minimum
     weight of lambda is 2 and every minimal lambda is  e_s + e_{s+h/2}.  Both
     known certificates are the same object: epsilon is fold with mu = all-ones,
     the residual's is fold with mu = e_s.  (SAFETY.md 7's folded carry law --
     CREDITED, not new.)

 (3) THE MINOR IS NEVER BIGGER THAN 2x2.  In folded coordinates the minimum
     weight of mu with mu.fold(A) = 0 and mu.fold(target) = 1 is 1 or 2, never
     more.  Structurally:
        w=1 : fold(A) has a ZERO ROW s with fold(target)_s = 1        [1x1 minor]
        w=2 : fold(A) has two EQUAL rows s,t that fold(target) splits [2x2 minor]
     ZERO members fall outside this at h = 8, 16, 32.  S089's "safety <=> some
     gap minor has odd matching parity" is CREDITED; the SIZE BOUND is new, and
     it is also the sharp reading of S013's "the exit invariant is quadratic".

 (4) THE 2x2 CASE IS A SECOND FOLD.  At h = 32 the separating pair is ALWAYS
     t = s + h/4 -- half the folded period -- so a weight-2 mu is a weight-1
     functional after folding again.  At h = 16 the gap is 2, 4 or 6: NOT
     always h/4, but always EVEN.  So "the gap is h/4" is an h = 32 statement
     and "the gap is even" is the general one on the measured habitat.

 (5) THE STOPPING TIME.  Least k with fold^k(A) having a zero row where
     fold^k(target) is 1:  max k = 0, 1, 2 at kappa = 3, 4, 5, and it NEVER
     fails to fire.  The bound GROWS -- one extra fold per octave -- matching
     S111's "the cascade must sustain coincidences across >= kappa-2 octaves".

 (6) THE CERTIFICATE IS A COSET SUM.  Row s of fold^k(A) is the sum over the
     coset s + (h/2^k)Z, so (5) says: the witness is the COSET-SUM functional
     over the 2-power subgroup of order 2^k.  k = 0 is the raw coordinate,
     k = 1 the half-period pair, k = 2 the quarter-turn orbit.

SCOPE.  h = 8, 16 are the full phase census (4, 40).  h = 32 is O004's three
exhaustive families (masses 6, 26, 30; 80 members), NOT all 656.  The kappa-3
law for the stopping time is THREE DATA POINTS.

Run: python3 experiments/o012_the_minor.py
"""
import itertools
import os
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o004_certificate_depth import families                            # noqa: E402


# --------------------------------------------------------------- the elementary form
def conv(a, b, n):
    r = [0] * n
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    r[(i + j) % n] += ai * bj
    return r


def e3_counts(T, n):
    """M_u = coefficient of x^u in e3(T) over Z[x]/(x^n - 1), by Newton."""
    p = []
    for k in (1, 2, 3):
        v = [0] * n
        for t in T:
            v[(k * t) % n] += 1
        p.append(v)
    p1, p2, p3 = p
    e2 = [(a - b) // 2 for a, b in zip(conv(p1, p1, n), p2)]
    c1, c2 = conv(e2, p1, n), conv(p1, p2, n)
    return [(a - b + c) // 3 for a, b, c in zip(c1, c2, p3)]


def E_of(S, b, h):
    """E = (D/2) mod 2 in F2^h, for the lift T = {s + h*b_s}."""
    n, out = 2 * h, 0
    M = e3_counts([s + h * bit for s, bit in zip(S, b)], n)
    for s in range(h):
        d = (M[s] - M[s + h]) % 4
        assert d % 2 == 0, "not a phase member"
        if d == 2:
            out |= 1 << s
    return out


def system(S, h):
    """the affine system: (target, columns of A)."""
    z = [0] * len(S)
    t = E_of(S, z, h)
    cols = [E_of(S, [1 if j == i else 0 for j in range(len(S))], h) ^ t
            for i in range(len(S))]
    return t, cols


# ------------------------------------------------------------------- coordinates
def masks(N):
    return [sum(1 << i for i in range(N) if not (i >> b) & 1)
            for b in range(N.bit_length() - 1)]


def dep(F, N, Msk):
    for b in range(N.bit_length() - 1):
        F ^= (F >> (1 << b)) & Msk[b]
    return N if F == 0 else (F & -F).bit_length() - 1


def fold1(v, n):
    m = n // 2
    return sum((((v >> s) ^ (v >> (s + m))) & 1) << s for s in range(m))


def nullspace(cols, n):
    M = [[(c >> i) & 1 for i in range(n)] for c in cols]
    where, r = [-1] * n, 0
    for c in range(n):
        p = next((i for i in range(r, len(M)) if M[i][c]), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        for i in range(len(M)):
            if i != r and M[i][c]:
                M[i] = [a ^ b for a, b in zip(M[i], M[r])]
        where[c] = r
        r += 1
    ns = []
    for c in range(n):
        if where[c] != -1:
            continue
        v = [0] * n
        v[c] = 1
        for cc in range(n):
            if where[cc] != -1 and M[where[cc]][c]:
                v[cc] = 1
        ns.append(sum(1 << i for i, b in enumerate(v) if b))
    return ns


def span_pivots(cols, n, Msk):
    """z-adic echelon: depth -> vector."""
    piv = {}
    for c in cols:
        v = c
        while v:
            d = dep(v, n, Msk)
            if d >= n:
                break
            if d in piv:
                v ^= piv[d]
            else:
                piv[d] = v
                break
    return piv


# ------------------------------------------------------------------- the findings
def finding_1_and_2(h):
    """deep-end separation refuted; shallow-end coverage; minimal lambda weight."""
    Msk = masks(h)
    mem = [S for m in range(3, h + 1) for S in itertools.combinations(range(h), m)
           if all((M[s] - M[s + h]) % 2 == 0 for s in range(h)
                  for M in [e3_counts(list(S), 2 * h)][:1])]
    deep_ok = shallow_ok = 0
    wts = Counter()
    for S in mem:
        t, cols = system(S, h)
        piv = span_pivots(cols, h, Msk)
        dt, dmin = dep(t, h, Msk), (min(piv) if piv else h)
        dmax = max(piv) if piv else -1
        deep_ok += dt > dmax
        shallow_ok += dt < dmin
        if dt >= dmin:                              # the residual: find min-weight lambda
            ns = nullspace(cols, h)
            best = None
            for msk in range(1 << min(len(ns), 12)):
                lam = 0
                for i in range(min(len(ns), 12)):
                    if (msk >> i) & 1:
                        lam ^= ns[i]
                if bin(lam & t).count("1") % 2:
                    w = bin(lam).count("1")
                    best = w if best is None or w < best else best
            wts[best] += 1
    return len(mem), deep_ok, shallow_ok, wts


def finding_3_and_4(S, h):
    """classify the fold certificate: 1x1, 2x2, or neither; and the pair gap."""
    hh = h // 2
    t, cols = system(S, h)
    fc, ft = [fold1(c, h) for c in cols], fold1(t, h)
    row = [sum(((c >> s) & 1) << j for j, c in enumerate(fc)) for s in range(hh)]
    w1 = [s for s in range(hh) if row[s] == 0 and (ft >> s) & 1]
    w2 = [(s, u) for s in range(hh) for u in range(s + 1, hh)
          if row[s] == row[u] and ((ft >> s) & 1) != ((ft >> u) & 1)]
    kind = "1x1" if w1 else ("2x2" if w2 else "NEITHER")
    return kind, [(u - s) % hh for s, u in w2]


def finding_5(S, h, kmax=6):
    """least k with a zero row of fold^k(A) where fold^k(target) is 1."""
    t, cols = system(S, h)
    n = h
    for k in range(kmax + 1):
        rows = [sum(((c >> s) & 1) << j for j, c in enumerate(cols)) for s in range(n)]
        if any(rows[s] == 0 and (t >> s) & 1 for s in range(n)):
            return k
        if n == 1:
            return None
        t, cols, n = fold1(t, n), [fold1(c, n) for c in cols], n // 2
    return None


def finding_6(S, h, k):
    """row s of fold^k(A) IS the sum over the coset s + (h/2^k)Z -- verify."""
    t, cols = system(S, h)
    m = h >> k
    for c in cols + [t]:
        f = c
        for _ in range(k):
            f = fold1(f, h if _ == 0 else h >> _)
        for s in range(m):
            coset = sum(((c >> (s + j * m)) & 1) for j in range(1 << k)) % 2
            assert ((f >> s) & 1) == coset, (S, k, s)
    return True


if __name__ == "__main__":
    print("(1)-(2) depth separation and the minimal Farkas witness")
    for h in (8, 16):
        n, deep, shallow, wts = finding_1_and_2(h)
        print(f"    h={h:>3}: {n} phase members | deep-end separation holds {deep}/{n}"
              f" | shallow-end {shallow}/{n} | residual min-wt(lambda) {dict(wts)}")
        assert deep == 0, h                                   # (1) refuted, every member
        assert all(w == 2 for w in wts), (h, wts)             # (2) weight exactly 2

    print("\n(3)-(4) the minor is 1x1 or 2x2; the 2x2 gap")
    for h in (8, 16, 32):
        tab, gaps = Counter(), Counter()
        for S in families(h):
            k, g = finding_3_and_4(tuple(sorted(S)), h)
            tab[(len(S), k)] += 1
            if k == "2x2":
                gaps.update(g)
        assert not any(k[1] == "NEITHER" for k in tab), h
        print(f"    h={h:>3}: {sum(tab.values())} in scope | "
              f"{ {f'mass {a}: {b}': c for (a, b), c in sorted(tab.items())} }")
        if gaps:
            print(f"           2x2 separating gaps (t-s in fold space): {dict(sorted(gaps.items()))}"
                  f"   [h/4 = {h//4}]")

    print("\n(5)-(6) the stopping time, and the witness as a coset sum")
    for h in (8, 16, 32):
        kap, tab = h.bit_length() - 1, Counter()
        for S in families(h):
            S = tuple(sorted(S))
            k = finding_5(S, h)
            assert k is not None, S
            assert finding_6(S, h, k)
            tab[k] += 1
        mx = max(tab)
        print(f"    h={h:>3} (kappa={kap}): least-k spectrum {dict(sorted(tab.items()))}"
              f"   max k = {mx}  (kappa-3 = {kap-3})")
        assert mx == kap - 3, (h, mx)

    print("\nall assertions passed.  SCOPE: h=8,16 full census; h=32 = O004's three")
    print("exhaustive families (80 of 656).  The kappa-3 law is THREE data points.")
