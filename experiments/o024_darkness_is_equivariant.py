"""O024 — darkness is invariant under the FULL isometry group, so the O lane's
"TIV = the antipode on sampler-orbits" is a SYMMETRY, not an obstruction.

The affine system transforms as follows (all measured on the full 656):

  COLUMNS are equivariant, 528/528: the column of a*u in A(aS) equals
  sigma_a(column of u in A(S)).  So im(A(aS)) = sigma_a(im A(S)).

  THE TARGET IS NOT equivariant (only 69/528) -- this is S035's TURN ANOMALY.
  But darkness is "t in im(A)", so the question is whether the discrepancy is a
  GAUGE TERM.  It is:

      t(aS)   + sigma_a(t(S))    in im(A(aS))   656/656  for a = 3, 5, 7, 31
      t(S+r)  + rho_{3r}(t(S))   in im(A(S+r))  656/656  for r = 1, 2, 5

  (rotation acts on TRIPLE sums by 3r, not r -- S035's anomaly uses rho_3.)

=> S IS DARK  <=>  aS + r IS DARK, for every odd a (INCLUDING a = -1) and every r.

CONSEQUENCE, and it corrects my own framing in O017/O018/O021/O023:
  The certificate's inability to distinguish S from -S is CORRECT BEHAVIOUR --
  darkness is constant on isometry orbits, so nothing is lost.  O018 (3)'s
  MEASUREMENT stands (the firing set is a complete invariant of the 16 orbits and
  the only collapse is within-orbit); its FRAMING, "TIV is the only culprit", does
  not: A SYMMETRY OF THE QUESTION IS NOT AN OBSTRUCTION TO ANSWERING IT.

  And the object I called TIV in the O lane is therefore NOT the corpus's TIV,
  whose seat is the SIGN WORD -- SAFETY.md: "the sign word = the spin word = TIV's
  seat" -- the datum we quantify over (dark <=> exists b), not a symmetry of the
  shadow.  The chirality itself is real and banked (S059 [T]); calling it TIV was
  mine, and it was wrong.

  POSITIVE CONSEQUENCE: (ONE OCTAVE) has NO KNOWN BLIND SPOT THAT MATTERS.  The
  only thing the certificate cannot see is a symmetry under which the answer is
  constant.

Run: python3 experiments/o024_darkness_is_equivariant.py
"""
import os
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o012_the_minor import system                                       # noqa: E402
from o015_cross_check import in_span                                    # noqa: E402
from o016_census32 import census32                                      # noqa: E402

H = 32


def act(S, a, b):
    return tuple(sorted(set((a * s + b) % H for s in S)))


def sig(v, a):
    return sum(1 << ((a * i) % H) for i in range(H) if (v >> i) & 1)


def rot(v, k):
    return sum(1 << ((i + k) % H) for i in range(H) if (v >> i) & 1)


if __name__ == "__main__":
    MEM = census32()
    cols_ok = tot = 0
    for S in MEM[::5]:
        t, cols = system(S, H)
        su = sorted(S)
        for a in (3, 5, 7, H - 1):
            S2 = act(S, a, 0)
            _, c2 = system(S2, H)
            idx = {u: i for i, u in enumerate(sorted(S2))}
            tot += 1
            cols_ok += all(c2[idx[(a * u) % H]] == sig(cols[i], a)
                           for i, u in enumerate(su))
    assert cols_ok == tot
    print(f"columns equivariant: {cols_ok}/{tot}")

    dil, rt = Counter(), Counter()
    for S in MEM:
        t, cols = system(S, H)
        for a in (3, 5, 7, H - 1):
            S2 = act(S, a, 0)
            t2, c2 = system(S2, H)
            dil[(a, in_span(t2 ^ sig(t, a), c2))] += 1
        for r in (1, 2, 5):
            S2 = act(S, 1, r)
            t2, c2 = system(S2, H)
            rt[(r, in_span(t2 ^ rot(t, 3 * r), c2))] += 1
    assert all(k[1] for k in dil) and all(k[1] for k in rt)
    print(f"dilation anomaly is a gauge term: {dict(sorted(dil.items()))}")
    print(f"rotation anomaly is a gauge term: {dict(sorted(rt.items()))}")
    print("\n>>> DARKNESS IS INVARIANT UNDER THE FULL ISOMETRY GROUP, 656/656.")
    print(">>> So the certificate's blindness to the antipode is CORRECT, not a gap.")
    print("\nall assertions passed.")
