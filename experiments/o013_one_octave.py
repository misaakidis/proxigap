"""O013 — one fold, one transposition: the certificate is constant-depth.

O012 found a certificate ladder whose stopping time grew (kappa-3).  This round
finds that the growth was an artefact of using only ONE probe.  In char 2 on a
2-power cycle there are exactly two natural operations on R_h = F2[x]/(x^h-1) =
F2[z]/(z^h)  (z = 1+x), and they are adjoint:

    fold      quotient by (x^{h/2}+1) = (z^{h/2})   = TRUNCATION of the
              z-expansion = down one octave
    * z^d     shift up the filtration               = TRANSPOSITION by d

Allowing the transposition collapses the ladder to a single step.

WHAT THIS ROUND ESTABLISHES

 (A) THE ALGEBRA  [T -- one-line identities, verified h = 8..64]
       A1  1 + x^{2^j} = z^{2^j}                  (Lucas: the only harmonics)
       A2  ker(fold) = (z^{h/2})                  (fold = truncation in z)
       A3  (1 + x^{h/4})^2 = 1 + x^{h/2} = ker(fold)
     A3 is the reason there are exactly TWO twist classes and never three:
     with i := x^{h/4} the quarter turn, 1 + x^{h/4} = 1 + i is THE RAMIFIED
     PRIME of Z[i], and A3 is (1+i)^2 = 2i read mod 2.  The fold is the octave,
     the quarter twist is the tritone, and two tritones make an octave.

 (B) THE RANGE IS ONE OCTAVE  [T + M].  For d >= h/2, z^d lies in ker(fold), so
     both sides fold to zero and no certificate can exist.  Measured: every
     firing d is < h/2, at every conductor.

 (C) (ONE OCTAVE) IS COMPLETE  [M].  For every phase member there is a d < h/2
     with fold(z^d A) having a ZERO ROW where fold(z^d t) is 1.
     4/4, 40/40, 80/80, 32/32 at h = 8, 16, 32, 64.  This is kappa-INDEPENDENT:
     it replaces O012's growing kappa-3 ladder with a single step.

 (D) THE RESONANCE LAW  [M].  The UNTWISTED probe fires  <=>  v(e1(S)) = h/2.
     Perfect, member by member, at every conductor.  Since O003 measured
     v(e1) in {h/4, h/2} on every phase member, the census splits into exactly
     two tuning classes: on-resonance (h/2, couples untwisted) and off-resonance
     (h/4, needs the transposition to enter the probe's band).

 (E) THE ECHO DOES NOT RECURSE  [X -- the load-bearing negative].  The folded
     system is NOT the system of a phase member at h/2: 0/40 on the pair, on the
     target, and on the span; and the shadow S mod h/2 is itself a phase member
     only 16/40.  So (ONE OCTAVE) is not an induction hypothesis that reproduces
     itself.  It is flatter than a recursion -- the obstruction is inflated from
     ONE octave, full stop.  Consequently a proof cannot come from induction on
     kappa; it must come from the explicit columns at a single conductor.

VALIDATION (all asserted below, and two of these could have killed the result):
     V1  zmul is really multiplication by (1+x)^d
     V2  the A-identities
     V3  SOUNDNESS: a zero-row hit really does prove t not in im(A)
     V4  NON-TRIVIALITY: coverage SURVIVES when firings whose folded matrix is
         identically zero are discarded.  Those vacuous firings are exactly the
         shallow depth separation v(t) < min_c v(c) (O012's 32/40) rewritten,
         so discarding them is the honest test -- and coverage stays 100%.
     V5  coverage, and d < h/2
     V6  the resonance law, member by member
     V7  the recursion failure

Run: python3 experiments/o013_one_octave.py
"""
import itertools
import os
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o004_certificate_depth import families, census_complement          # noqa: E402
from o012_the_minor import (system, fold1, masks, dep, e3_counts,       # noqa: E402
                            nullspace)


# ------------------------------------------------------------------ the two operations
def rot(v, j, n):
    j %= n
    return ((v << j) | (v >> (n - j))) & ((1 << n) - 1) if j else v


def zmul(v, d, n):
    """z^d * v with z = 1+x: XOR of rot(v, j) over j subset of d (Lucas)."""
    out, j = 0, d
    while True:
        out ^= rot(v, j, n)
        if j == 0:
            break
        j = (j - 1) & d
    return out


def zmul_naive(v, d, n):
    """same thing by repeated multiplication by (1+x) -- the validator."""
    out = v
    for _ in range(d):
        out ^= rot(out, 1, n) ^ out ^ rot(out, 1, n)     # keep it explicit:
        out = out                                        # (placeholder, see below)
    out = v
    for _ in range(d):
        out = out ^ rot(out, 1, n)
    return out


def frob(v, n):
    """squaring in R_h."""
    return sum(1 << ((2 * i) % n) for i in range(n) if (v >> i) & 1) and \
        _xor_bits([(2 * i) % n for i in range(n) if (v >> i) & 1])


def _xor_bits(idx):
    out = 0
    for i in idx:
        out ^= 1 << i
    return out


def in_span(t, cols):
    piv = {}
    for c in cols:
        v = c
        while v:
            b = v.bit_length() - 1
            if b in piv:
                v ^= piv[b]
            else:
                piv[b] = v
                break
    v = t
    while v:
        b = v.bit_length() - 1
        if b not in piv:
            return False
        v ^= piv[b]
    return True


def hit(t, cols, n):
    """(fires?, folded matrix is nonzero?)"""
    ft, fc = fold1(t, n), [fold1(c, n) for c in cols]
    m = n // 2
    rows = [sum(((c >> s) & 1) << j for j, c in enumerate(fc)) for s in range(m)]
    return (any(rows[s] == 0 and (ft >> s) & 1 for s in range(m)), any(fc))


def firing_set(S, h):
    """(target, columns, all firing d, firing d with a NON-ZERO folded matrix).

    A firing with fold(z^d A) = 0 entirely is sound but says nothing about A, and
    algebraically  fold(z^d A) = 0 <=> every column has depth >= h/2 - d  while
    fold(z^d t) != 0 <=> v(t) < h/2 - d.  So the vacuous family is EXACTLY the
    shallow depth separation v(t) < min_c v(c) -- O012's 32/40, restated in the
    twist language.  Coverage is therefore reported BOTH ways."""
    t, cols = system(S, h)
    out, nonvac = [], []
    for d in range(h):
        f, nz = hit(zmul(t, d, h), [zmul(c, d, h) for c in cols], h)
        if f:
            out.append(d)
            if nz:
                nonvac.append(d)
    return t, cols, out, nonvac


def scope(h):
    if h == 64:
        return [tuple(sorted(S)) for S in census_complement(64, 2)]
    return [tuple(sorted(S)) for S in families(h)]


def phase_members(h):
    out = []
    for m in range(3, h + 1):
        for S in itertools.combinations(range(h), m):
            M = e3_counts(list(S), 2 * h)
            if all((M[s] - M[s + h]) % 2 == 0 for s in range(h)):
                out.append(S)
    return out


def span_key(cols):
    piv = []
    for c in cols:
        v = c
        for p in piv:
            v = min(v, v ^ p)
        if v:
            piv.append(v)
            piv.sort(reverse=True)
    return tuple(piv)


# ------------------------------------------------------------------------- run
if __name__ == "__main__":
    print("V1-V2  the algebra")
    for h in (8, 16, 32, 64):
        assert all(zmul(v, d, h) == zmul_naive(v, d, h)
                   for v in (1, 3, 1 << (h // 2), (1 << h) - 1) for d in range(h)), h
        assert all((1 ^ (1 << (1 << j))) == zmul(1, 1 << j, h)
                   for j in range(h.bit_length() - 1)), h                       # A1
        assert all(fold1(zmul(1 << r, h // 2, h), h) == 0 for r in range(h)), h  # A2
        q = 1 ^ (1 << (h // 4))
        qq = _xor_bits([(2 * i) % h for i in range(h) if (q >> i) & 1])
        assert qq == (1 ^ (1 << (h // 2))), h                                   # A3
        print(f"   h={h:>3}: V1 zmul=(1+x)^d ok | A1 ok | A2 ker(fold)=(z^h/2) ok"
              f" | A3 twist^2 = ker(fold) ok")

    print("\nV3-V6  soundness, non-triviality, coverage, resonance")
    for h in (8, 16, 32, 64):
        Msk = masks(h)
        F = scope(h)
        cov = dark = covnv = 0
        res_ok = 0
        maxd = -1
        tab = Counter()
        for S in F:
            t, cols, good, nonvac = firing_set(S, h)
            cov += bool(good)
            covnv += bool(nonvac)
            if good:
                maxd = max(maxd, max(good))
            # V3 soundness: a hit must imply non-membership (and nothing is dark)
            if good:
                assert not in_span(t, cols), S
            dark += in_span(t, cols)
            # V6 resonance, member by member
            v = dep(sum(1 << (a % h) for a in S), h, Msk)
            res_ok += ((0 in good) == (v == h // 2))
            tab[(len(S), v, 0 in good)] += 1
        n = len(F)
        assert cov == n, (h, cov, n)                     # V5 coverage
        assert covnv == n, (h, covnv, n)                 # V4 NON-VACUOUS coverage
        assert dark == 0, h                              # V3 nothing is dark
        assert maxd < h // 2, (h, maxd)                  # V5 range is one octave
        assert res_ok == n, (h, res_ok, n)               # V6 resonance law
        print(f"   h={h:>3}: {n:>3} members | ONE-OCTAVE coverage {cov}/{n}"
              f" | max firing d = {maxd} (< h/2 = {h//2})"
              f" | resonance law {res_ok}/{n}")
        print(f"          coverage using NON-VACUOUS firings only: {covnv}/{n}"
              f"   (a vacuous firing = the shallow separation v(t) < min_c v(c))")
        print(f"          (mass, v(e1), untwisted fires) -> {dict(sorted(tab.items()))}")

    print("\nV7  the recursion step -- does the folded system live at h/2?")
    for h in (16,):
        small = {}
        for Sp in phase_members(h // 2):
            tp, cp = system(Sp, h // 2)
            small.setdefault((tp, span_key(cp)), []).append(Sp)
        smallt = {k[0] for k in small}
        smalls = {k[1] for k in small}
        pair = tt = ss = shadow = tot = 0
        names = [x for v in small.values() for x in v]
        for S in phase_members(h):
            t, cols = system(S, h)
            ft, fc = fold1(t, h), span_key([fold1(c, h) for c in cols])
            tot += 1
            pair += (ft, fc) in small
            tt += ft in smallt
            ss += fc in smalls
            shadow += tuple(sorted({a % (h // 2) for a in S})) in names
        assert pair == 0 and tt == 0 and ss == 0, (h, pair, tt, ss)
        print(f"   h={h}: {tot} members | folded pair is a smaller system {pair}/{tot}"
              f" | folded target {tt}/{tot} | folded span {ss}/{tot}")
        print(f"          shadow S mod h/2 is itself a phase member: {shadow}/{tot}")
        print("   >>> THE ECHO DOES NOT RECURSE.  (ONE OCTAVE) is flat, not inductive.")

    print("\nall assertions passed.  SCOPE: h=8,16 full census (4, 40); h=32 = O004's")
    print("three exhaustive families (80 of 656); h=64 = the mass-62 family (32).")
