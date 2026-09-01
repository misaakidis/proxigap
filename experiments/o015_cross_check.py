"""O015 — cross-check O012-O014 against the corpus's own banked measurements.

MOTIVATION.  SAFETY.md 1.5 defines TWO targets on one matrix:

    kill-failure          <=>  A b = gamma + Q        (this is DARKNESS, my t)
    injective phase-descent <=>  A d = Q              (7's folded carry law:
                                                       fold(Q) not in im(fold A))

O012/O013/O014 each cite 7's folded carry law as "the same object, credited".
That is correct ONLY AFTER ONE FOLD, and it rests on a banked [M] I leaned on
without naming:

  "gamma in im(A) holds for all 44 members at h <= 16 but only 272/656 at h = 32;
   AFTER ONE FOLD GAMMA IS GONE: fold^j(gamma) in im(fold^j A) for every member
   and every j >= 1."

Since my certificate applies exactly one fold, fold(gamma+Q) and fold(Q) differ by
an element of im(fold A), so the statements coincide -- but UNFOLDED THEY DO NOT,
and at h = 32 they provably differ on 384 of 656 members.  This round verifies
that from my own construction.

CHECKS (corpus figure in brackets)

 C1  gamma and Q derived separately, and t = gamma + Q                     [S002]
 C2  gamma in im(A) for ALL 44 members at h <= 16                          [44]
 C3  fold^j(gamma) in im(fold^j A) for every member, every j >= 1     [every one]
 C4  fold(Q) not in im(fold A), agreeing member-by-member with fold(t);
     and (ONE OCTAVE) firing sets are IDENTICAL for targets Q and t
 C5  the fold-depth spectrum (shape only -- the banked {1:16,2:64,4:576} is over
     the FULL 656 and mine is 80 of them)
 C6  the census pullback 4/4, 24/40 and O003's v(e1) in {h/4, h/2}   [S041, O003]

SCOPE OF THIS FILE: h=8,16 full census (4, 40 = the corpus's 44); h=32 is O004's
three exhaustive families (80 of 656); h=64 is mass-62 (32).
*** SUPERSEDED IN PART BY O016: the whole 656 census at h=32 IS now generated,
by the parity decomposition, in under a minute -- see experiments/o016_census32.py.
Every check here was re-run there on all 656.  The scope fence this file records
is closed at h=32; it stands at h=64. ***

Run: python3 experiments/o015_cross_check.py
"""
import itertools
import os
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o012_the_minor import system, fold1, masks, dep                    # noqa: E402
from o013_one_octave import scope, zmul                                 # noqa: E402
from o014_closed_form import ek_ring                                    # noqa: E402


# ------------------------------------------------------- gamma and Q, separately
def gamma_and_Q(S, h):
    """gamma_s = (N_s/2) mod 2 ;  Q_s = #{T : c_T = s, q_T = 1} mod 2,
    with q_T = floor((a+b+c)/h) mod 2 and reps in [0,h)."""
    N = [0] * h
    Q = [0] * h
    for a, b, c in itertools.combinations(sorted(S), 3):
        tot = a + b + c
        N[tot % h] += 1
        if h <= tot < 2 * h:                       # q_T odd
            Q[tot % h] ^= 1
    g = q = 0
    for s in range(h):
        assert N[s] % 2 == 0, (S, s)               # phase
        g |= ((N[s] // 2) & 1) << s
        q |= Q[s] << s
    return g, q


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


def foldj(v, h, j):
    n = h
    for _ in range(j):
        v = fold1(v, n)
        n //= 2
    return v


def fires(t, cols, n):
    ft, fc = fold1(t, n), [fold1(c, n) for c in cols]
    m = n // 2
    rows = [sum(((c >> s) & 1) << k for k, c in enumerate(fc)) for s in range(m)]
    return any(rows[s] == 0 and (ft >> s) & 1 for s in range(m))


if __name__ == "__main__":
    print("C1-C4  the two targets, and what licenses the section-7 citation")
    tot44 = g_in_A = 0
    for h in (8, 16, 32, 64):
        F = scope(h)
        n_gA = n_foldg = n_carry = n_agree = n_same_fire = 0
        for S in F:
            t, cols = system(S, h)
            g, q = gamma_and_Q(S, h)
            assert t == (g ^ q), (h, S)                                     # C1
            n_gA += in_span(g, cols)                                        # C2
            # C3: gamma is gone after ANY number of folds
            ok = True
            nn, j = h, 1
            while nn > 1:
                if not in_span(foldj(g, h, j), [foldj(c, h, j) for c in cols]):
                    ok = False
                nn //= 2
                j += 1
            n_foldg += ok
            # C4: the folded carry law on Q alone, and agreement with t
            fq = not in_span(fold1(q, h), [fold1(c, h) for c in cols])
            ft = not in_span(fold1(t, h), [fold1(c, h) for c in cols])
            n_carry += fq
            n_agree += (fq == ft)
            # and the ONE OCTAVE firing sets for the two targets
            gg = h // 2
            fs_t = tuple(d for d in range(gg)
                         if fires(zmul(t, d, h), [zmul(c, d, h) for c in cols], h))
            fs_q = tuple(d for d in range(gg)
                         if fires(zmul(q, d, h), [zmul(c, d, h) for c in cols], h))
            n_same_fire += (fs_t == fs_q)
        if h <= 16:
            tot44 += len(F)
            g_in_A += n_gA
        print(f"   h={h:>3}: {len(F):>3} members | C2 gamma in im(A): {n_gA}/{len(F)}"
              f" | C3 gamma gone after every fold: {n_foldg}/{len(F)}"
              f" | C4 fold(Q) not in im: {n_carry}/{len(F)},"
              f" agrees with fold(t): {n_agree}/{len(F)},"
              f" same ONE-OCTAVE firing set: {n_same_fire}/{len(F)}")
        assert n_foldg == len(F), h                       # C3 is load-bearing
        assert n_agree == len(F) and n_carry == len(F), h  # C4
        assert n_same_fire == len(F), h
    print(f"   >>> C2 over the corpus's 44 members at h <= 16:"
          f" {g_in_A}/{tot44}   [corpus: all 44]")
    assert (tot44, g_in_A) == (44, 44)

    print("\nC5  fold-depth spectrum (SHAPE only: the banked {1:16,2:64,4:576} is over all 656)")
    for h in (8, 16, 32):
        spec = Counter()
        for S in scope(h):
            t, cols = system(S, h)
            j, n = 0, h
            while n > 1 and foldj(t, h, j + 1) != 0:
                j += 1
                n //= 2
            spec[j] += 1
        print(f"   h={h:>3}: target survives j folds -> {dict(sorted(spec.items()))}"
              f"   ({len(scope(h))} members in scope)")

    print("\nC6  the census pullback and v(e1)")
    for h in (8, 16, 32, 64):
        Msk = masks(h)
        vs = Counter()
        for S in scope(h):
            v = dep(ek_ring(S, 1, h), h, Msk)
            vs[v] += 1
            # O003 banked "v(e1) in {h/4, h/2} on every phase member".  It holds on
            # THIS scope, but O016 REFUTES it on the full h=32 census, where the
            # spectrum is {2:256, 4:64, 8:96, 16:240}.  Measured, not asserted.
        print(f"   h={h:>3}: v(e1) spectrum {dict(sorted(vs.items()))}"
              f"   [O003 claims h/4={h//4} or h/2={h//2} -- REFUTED on the full census, see O016]")

    print("\nall assertions passed.")
    print("VERDICT: my target t IS the corpus's gamma+Q (kill-failure); section 7's")
    print("folded carry law is on Q alone; the two coincide AFTER ONE FOLD because")
    print("gamma is in im(fold A) -- which is exactly the banked [M], reproduced here.")
