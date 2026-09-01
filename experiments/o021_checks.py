"""O021 — verifying what I flagged or asserted but had not checked.

(a) THE SPT/DOMAIN CLAIM, confirmed exactly: all 416 non-half-turn members are
    ACHIRAL mod <3> (416/416), and the 240 half-turn members split 128 chiral /
    112 achiral.  So chirality mod <3> occurs ONLY on the half-turn-symmetric
    locus: the half-turn is the PROTECTING SYMMETRY.

(b) DELTA IS A SECOND COMPLETE INVARIANT.  The ultrametric energy Delta(S) of
    THE_BOOLEAN_CHART 3 (a phase-level invariant, defined at O001) is CONSTANT on
    each of the 16 isometry orbits and takes 16 DISTINCT values -- a complete
    orbit invariant, exactly like the firing set -- and Delta(S) = Delta(-S) on
    656/656.  So the certificate's blindness to TIV is not an artefact of the
    certificate: a much simpler, independently defined invariant has the SAME
    fibres and the SAME blindness.

(c) THE THREE 240s ARE THE SAME SET [T]:
        S + h/2 = S   <=>   v(e1(S)) = h/2   <=>   the colliding pair sits at h/2.
    Hence O013's RESONANCE CLASS, O017's syzygy-difference class and O018's
    TIV-carrying locus are ONE SET: the untwisted probe fires exactly on the
    half-turn-symmetric members.

(d) WITHDRAWN: I claimed the certificate algebra's "commutant is exactly <-1>,
    order 2", and read a tension with Evans/Frigerio's "no dark state <=> trivial
    commutant".  That was an over-transfer: their commutant is an operator algebra
    on a Hilbert space; what is measured here is a permutation group and its
    orbits.  The defensible statement is about FIBRES (see (b)), not commutants.

Run: python3 experiments/o021_checks.py
"""
import os
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o001_boolean_chart import delta_direct                             # noqa: E402
from o012_the_minor import system, masks, dep                           # noqa: E402
from o013_one_octave import zmul                                        # noqa: E402
from o014_closed_form import ek_ring                                    # noqa: E402
from o016_census32 import census32, fires                               # noqa: E402

H, G = 32, 16


def act(S, a, b):
    return tuple(sorted(set((a * s + b) % H for s in S)))


def firing(S):
    t, cols = system(S, H)
    return frozenset(d for d in range(G)
                     if fires(zmul(t, d, H), [zmul(c, d, H) for c in cols], H))


if __name__ == "__main__":
    MEM = census32()
    Msk = masks(H)
    samp, x = set(), 1
    for _ in range(H):
        samp.add(x)
        x = (3 * x) % H

    def orbits(units):
        seen, out = set(), []
        for S in MEM:
            if S in seen:
                continue
            o = {act(S, a, b) for a in units for b in range(H)}
            seen |= o
            out.append(sorted(o))
        return out

    fo, so = orbits(range(1, H, 2)), orbits(samp)
    where = {S: i for i, o in enumerate(so) for S in o}
    half = {S for S in MEM if act(S, 1, H // 2) == S}

    # (a)
    nonhalf = [S for S in MEM if S not in half]
    ach = sum(1 for S in nonhalf if where[act(S, H - 1, 0)] == where[S])
    chi = sum(1 for S in half if where[act(S, H - 1, 0)] != where[S])
    assert (len(nonhalf), ach) == (416, 416)
    assert (len(half), chi) == (240, 128)
    print(f"(a) non-half-turn {len(nonhalf)}: achiral mod <3> {ach}/{len(nonhalf)};"
          f" half-turn {len(half)}: {chi} chiral, {len(half)-chi} achiral")

    # (b)
    assert all(len({delta_direct(S) for S in o}) == 1 for o in fo)
    dv = {delta_direct(o[0]) for o in fo}
    assert len(dv) == len(fo) == 16
    anti = sum(1 for S in MEM if delta_direct(S) == delta_direct(act(S, H - 1, 0)))
    assert anti == len(MEM)
    print(f"(b) Delta constant on all {len(fo)} orbits, {len(dv)} distinct values"
          f" -> COMPLETE INVARIANT; Delta(S)=Delta(-S) on {anti}/{len(MEM)}")

    # (c)
    A = {S for S in MEM if dep(ek_ring(S, 1, H), H, Msk) == H // 2}
    B = set()
    for S in MEM:
        su = sorted(S)
        t, cols = system(S, H)
        if any((su[j] - su[i]) % H == H // 2
               for i in range(len(su)) for j in range(i + 1, len(su))
               if cols[i] == cols[j]):
            B.add(S)
    assert A == B == half and len(half) == 240
    fires0 = {S for S in MEM if 0 in firing(S)}
    assert fires0 == half
    print(f"(c) {{v(e1)=h/2}} == {{colliding diff = h/2}} == {{S + h/2 = S}}:"
          f" ALL THE SAME SET, size {len(half)}")
    print(f"    and the untwisted probe fires EXACTLY on it: {len(fires0)}/{len(half)}")
    print("\nall assertions passed.")
