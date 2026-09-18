"""h_2(T) = 0 over Q-bar  <=>  the t(t+1)/2 chords-and-tangents of T (directions x_i x_j, i <= j) cancel in perpendicular pairs
                          <=>  the representation function of A + A (unordered, with repetition) is n/2-periodic.
For pair-free T the reduction A -> A-bar in Z/h (h = n/2) is injective, and a NECESSARY condition is the characteristic-2 shadow:
   every residue c in Z/h has an EVEN number of representations c = a_i + a_j (i <= j),   i.e.  h_2(q^{A-bar}) = 0 in F_2[q]/(q^h - 1).
This script finds all subsets A-bar of Z/h satisfying the shadow, and then tests whether any choice of lifts (signs) makes h_2 vanish."""
import itertools, sys
def shadow_sets(h):
    out = []
    for mask in range(1, 1 << h):
        A = [a for a in range(h) if mask >> a & 1]
        if A[0] != 0: continue                       # up to translation (h_2 scales by q^{2c})
        R = [0] * h
        for i, a in enumerate(A):
            for b in A[i:]: R[(a + b) % h] ^= 1
        if not any(R): out.append(A)
    return out
def lifts_vanish(h, A):
    n = 2 * h; good = []
    for eps in itertools.product((0, 1), repeat=len(A)):
        if eps[0]: continue
        T = [a + e * h for a, e in zip(A, eps)]
        m = [0] * h
        for i, a in enumerate(T):
            for b in T[i:]:
                c = (a + b) % n
                if c >= h: m[c - h] -= 1
                else: m[c] += 1
        if not any(m): good.append(T)
    return good
if __name__ == "__main__":
    for h in (4, 8, 16):
        S = shadow_sets(h)
        by = {}
        for A in S: by.setdefault(len(A), []).append(A)
        print(f"h={h} (n={2*h}): subsets of Z/h containing 0 with all representation counts even: {len(S)}; by size { {k: len(v) for k, v in sorted(by.items())} }")
        tot = 0
        for A in S:
            if len(A) <= 12:
                g = lifts_vanish(h, A); tot += len(g)
                if g: print("    VANISHES on a pair-free set:", g[:2])
        print(f"    pair-free sets T with h_2(T) = 0 among the lifts tested: {tot}")
        for k, v in sorted(by.items()):
            print(f"    size {k}: e.g. {v[0]}")
