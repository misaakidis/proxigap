"""Target E': is the level-v / level-(v-1) correlation a Littlewood-Offord effect?

REFORMULATION.  With phi: mu_s -> mu_{s/2}, a -> a^2 (the FRI fold, 2-to-1 with
kernel {+-1}):

    x = 0  is a FIRST-moment match for (A,B)      at level v
    y = 0  is a FIRST-moment match for (A^2,B^2)  at level v-1

So R_3 counts pairs that match at one level AND whose FOLDS match at the next.

THE FIBRE PICTURE.  Fix a folded pair (C,D) in mu_{s/2}^3 with sum C = sum D
(the level-(v-1) condition).  Its preimages are the 8 sign choices
A = (+-u_1, +-u_2, +-u_3) with u_i^2 = c_i, likewise 8 for D.  The unfolded
condition sum A = sum B then reads

    +-u_1 +-u_2 +-u_3  ==  +-v_1 +-v_2 +-v_3   (mod p),

a SIGNED-SUM matching condition -- i.e. exactly a Littlewood-Offord
concentration count.  (Same object as S(c,c') in notes/fold_moment_recursion.md.)

Counting naively: ~(s/2)^6/p folded pairs, each with 64 sign combinations at rate
1/p, gives (s/2)^6/p * 64/p = s^6/p^2 -- the birthday rate exactly.  So NO
correlation arises from the fibre count alone.

PREDICTION.  The correlation, hence the spike, comes from Littlewood-Offord
DEGENERACY: when the u_i, v_j carry additive structure mod p, MANY sign patterns
satisfy the matching condition simultaneously, so one folded pair spawns a whole
cluster of collisions.

  * non-spike prime  -> collisions have distinct folded pairs (~1 sign pattern each)
  * spike prime      -> collisions concentrate on few folded pairs, many each

This measures the distribution of #collisions per folded pair.
"""

from collections import defaultdict

from experiments.targetE_orbits import orbits, setup


def fold_profile(p, s, label):
    obs = orbits(p, s)
    free = [(la, lb) for (_, sz, w, la, lb) in obs if sz == s]
    if not free:
        print(f"--- {label}: p={p} s={s}: no free orbits ---")
        return
    mu_, dlog = setup(p, s)

    # fold: squaring on discrete logs is  L -> 2L mod s, landing in mu_{s/2}
    # canonicalise the folded pair under rotation by mu_{s/2} (shift logs by 2c)
    groups = defaultdict(int)
    for la, lb in free:
        fa = tuple(sorted((2 * L) % s for L in la))
        fb = tuple(sorted((2 * L) % s for L in lb))
        best = None
        for c in range(0, s, 2):
            cand = (tuple(sorted((L + c) % s for L in fa)),
                    tuple(sorted((L + c) % s for L in fb)))
            if best is None or cand < best:
                best = cand
        groups[best] += 1

    sizes = sorted(groups.values(), reverse=True)
    hist = defaultdict(int)
    for v in sizes:
        hist[v] += 1
    print(f"--- {label}: p={p} s={s}  free orbits={len(free)}  "
          f"distinct folded pairs={len(groups)} ---")
    print(f"    orbits per folded pair: {dict(sorted(hist.items()))}")
    print(f"    max cluster={sizes[0]}  mean={len(free)/len(groups):.2f}")


if __name__ == "__main__":
    # s=64: p=7937 is the spike (r2=22.25); 2113 has r2=0.95 (no correlation)
    fold_profile(7937, 64, "SPIKE r2=22.25")
    fold_profile(2113, 64, "CONTROL r2=0.95")
    fold_profile(3329, 64, "MILD r2=2.31")
    fold_profile(9473, 64, "MILD r2=6.42")
