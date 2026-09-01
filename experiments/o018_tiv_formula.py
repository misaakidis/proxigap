"""O018 — TIV in the O lane: the group identity, the formula, and the only culprit.

(1) THE GROUP IDENTITY.  <3> = ker chi_(-2) EXACTLY, as sets, in (Z/32)^x:
    both are {a = 1 or 3 mod 8}.  The sampler IS the kernel of TIV's character
    (SAFETY_2ADIC L7, "TIV = chi_(-2)"), here in one line of group theory.
    And -1 = 31 is 7 mod 8, so  -1 in ker chi_2  but  -1 NOT in <3>  -- the comma.

(2) THE CERTIFICATE'S BLINDNESS, exactly.  The (ONE OCTAVE) firing set's
    dilation-invariance group ALWAYS contains ker chi_2 (= {a = +-1 mod 8}
    = +-squares), and -1 lies in it, so
        firing(S) = firing(-S)  on ALL 656 members.
    (O017 6 measured this on 20 orbit representatives; it holds member-wise.)
    The two blindnesses are DIFFERENT index-2 subgroups: the sampler is
    ker chi_(-2), the certificate is (at least) ker chi_2, and they meet in
    {a = 1 mod 8}.  TIV is the direction where both are blind.

(3) TIV IS THE ONLY CULPRIT.  Across the 16 orbits of the full isometry group
    Z/h x| (Z/h)^x, the firing set takes 16 DISTINCT values -- every fibre has
    size 1.  So the certificate separates everything except WITHIN an orbit, and
    within-orbit is exactly the antipode pairing of sampler-orbits.  Nothing else
    collapses.

(4) THE FORMULA: TIV IS CHIRALITY.  The antipode reverses the cyclic gap word,
    verified on all four doublets.  A doublet is a member whose reversed gap word
    is NOT <3>-equivalent to the original; a fixed orbit is one where it is.

(5) THE DOMAIN: the HALF-TURN-SYMMETRIC members.  All 128 members spanned by the
    four doublets satisfy S + h/2 = S.  There are 240 such members; 128 are
    chiral (the doublets) and 112 achiral (inside the 12 fixed orbits).  So TIV
    is carried ONLY by half-turn-symmetric configurations -- the symmetry is
    necessary, not sufficient.

(6) REFUTED, mine.  I proposed that the <3>-class of the colliding-pair
    difference is the TIV coordinate.  It separates 0/4 doublets: all four have
    difference exactly h/2 on BOTH sides.

Run: python3 experiments/o018_tiv_formula.py
"""
import os
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o012_the_minor import system                                       # noqa: E402
from o013_one_octave import zmul                                        # noqa: E402
from o016_census32 import census32, fires                               # noqa: E402

H, G = 32, 16


def act(S, a, b):
    return tuple(sorted(set((a * s + b) % H for s in S)))


def firing(S):
    t, cols = system(S, H)
    return frozenset(d for d in range(G)
                     if fires(zmul(t, d, H), [zmul(c, d, H) for c in cols], H))


def gapword(S):
    su = sorted(S)
    g = [(su[(i + 1) % len(su)] - su[i]) % H for i in range(len(su))]
    return min(tuple(g[i:] + g[:i]) for i in range(len(g)))


def orbits(MEM, units):
    seen, out = set(), []
    for S in MEM:
        if S in seen:
            continue
        o = {act(S, a, b) for a in units for b in range(H)}
        seen |= o
        out.append(sorted(o))
    return out


if __name__ == "__main__":
    MEM = census32()
    samp, x = set(), 1
    for _ in range(H):
        samp.add(x)
        x = (3 * x) % H
    k_m2 = {a for a in range(1, H, 2) if a % 8 in (1, 3)}
    k_2 = {a for a in range(1, H, 2) if a % 8 in (1, 7)}

    # (1) the group identity
    assert samp == k_m2
    assert (H - 1) in k_2 and (H - 1) not in samp
    assert samp & k_2 == {a for a in range(1, H, 2) if a % 8 == 1}
    print(f"(1) <3> == ker chi_(-2): True   -1 in ker chi_2: True   -1 in <3>: False")
    print(f"    <3> cap ker chi_2 = {sorted(samp & k_2)}  (a = 1 mod 8)")

    # (2) blindness, member-wise
    anti = sum(1 for S in MEM if firing(S) == firing(act(S, H - 1, 0)))
    assert anti == len(MEM)
    inv_ok = all(k_2 <= {a for a in range(1, H, 2) if firing(act(S, a, 0)) == firing(S)}
                 for S in MEM[::11])
    assert inv_ok
    print(f"(2) firing(S) == firing(-S) on {anti}/{len(MEM)};"
          f" invariance group contains ker chi_2 on every sampled member")

    # (3) is TIV the only culprit?
    fo = orbits(MEM, range(1, H, 2))
    fs = Counter(firing(o[0]) for o in fo)
    assert len(fo) == len(fs) == 16
    print(f"(3) full orbits {len(fo)}; DISTINCT firing sets {len(fs)};"
          f" fibre sizes {sorted(fs.values())}  -> COMPLETE INVARIANT")

    # (4)-(6) the doublets
    so = orbits(MEM, samp)
    where = {S: i for i, o in enumerate(so) for S in o}
    dbl = [(i, where[act(o[0], H - 1, 0)]) for i, o in enumerate(so)
           if where[act(o[0], H - 1, 0)] > i]
    assert len(so) == 20 and len(dbl) == 4
    for i, j in dbl:
        a, b = gapword(so[i][0]), gapword(so[j][0])
        rev = list(a)[::-1]
        assert a != b
        assert b == min(tuple(rev[k:] + rev[:k]) for k in range(len(rev)))   # (4)
        # (6) my refuted formula: the colliding difference is h/2 on both sides
        for o in (so[i], so[j]):
            su = sorted(o[0])
            t, cols = system(o[0], H)
            d = {(su[q] - su[p]) % H for p in range(len(su))
                 for q in range(p + 1, len(su)) if cols[p] == cols[q]}
            assert d == {H // 2}, (o[0], d)
    print(f"(4) the antipode REVERSES the cyclic gap word: 4/4 doublets;"
          f" the reversal is not <3>-equivalent")
    print(f"(6) REFUTED (mine): the colliding difference is h/2 = {H//2} on BOTH"
          f" sides of all 4 doublets -- it separates 0/4")

    half = [S for S in MEM if act(S, 1, H // 2) == S]
    dm = set()
    for i, j in dbl:
        dm |= set(so[i]) | set(so[j])
    fxm = set()
    for i, o in enumerate(so):
        if where[act(o[0], H - 1, 0)] == i:
            fxm |= set(o)
    assert dm <= set(half)
    print(f"(5) half-turn symmetric (S + h/2 = S): {len(half)}/{len(MEM)};"
          f" the 4 doublets span {len(dm)} members, ALL half-turn symmetric;"
          f" {len(fxm & set(half))} half-turn members sit in the 12 FIXED orbits")
    print("\nall assertions passed.")
