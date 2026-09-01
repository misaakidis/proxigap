"""O010 — what the fold does to the spine group, and what actually gives safety there.

  (1) THE COLLAPSE THEOREM.  The block-fold pi : R_g -> R_{g/2} (reduce mod
      x^{g/2} - 1) restricts to a group homomorphism on the spine group K_g, and
          pi(K_g) = <x>   EXACTLY  --  the monomials.
      So the whole census (K_g minus <x>) is annihilated in ONE fold, landing on
      mass-2 objects that are out of the census scope.  |ker pi| = |K_g|/g.
      Frobenius phi : f(x) -> f(x^2) maps K_g -> K_2g but is NOT a section of pi
      (pi . phi = the doubling map), so pi is not onto K_{g/2}.

  (2) WHAT THIS REFUTES (my own plan).  I had proposed: "the residue folds into
      the residue, the base is empty, therefore induction".  That is wrong, and
      for a reason worth recording: THERE ARE TWO DIFFERENT FOLDS and I conflated
      them --
        - pi, on BLOCKS (the group homomorphism above), and
        - fold, on the KILL DATA (F, A) in F2^h -> F2^{h/2}, which is the map
          SAFETY.md 5's pushdown and 7's folded carry law actually use.
      pi sends the census out of scope in one step, so there is no nontrivial
      "level below" to induct on; the induction has to run on the kill data.

  (3) (PD) IS VACUOUS BY SEARCH.  "If a packet at 4g is dark, is its fold dark at
      2g?" cannot be tested empirically: there are NO dark packets (0 at
      conductors 16 and 32), so the hypothesis is never satisfied.  Any proof of
      a descent statement here must be structural, as SAFETY.md 5's already is.

  (4) WHAT DOES GIVE SAFETY HERE (re-verification, credited).  The folded carry
      certificate  fold(F) not in im(fold A)  fires on EVERY census packet at
      h = 8, 16, 32 -- 4/4, 24/24, 240/240.  This is SAFETY.md 5's banked
      pushdown ("one half-size test kills all 656") on this stratum, not a new
      result; (1) explains why it is so effective here.

Run: python3 experiments/o010_fold_on_the_spine.py
"""
import itertools


def cmul(a, b, g):
    r, x, i = 0, a, 0
    while x:
        if x & 1:
            r ^= (((b << i) | (b >> (g - i))) & ((1 << g) - 1)) if i else b
        x >>= 1
        i += 1
    return r


def dilate(f, r, g):
    o, i, x = 0, 0, f
    while x:
        if x & 1:
            o ^= 1 << ((r * i) % g)
        x >>= 1
        i += 1
    return o


def in_spine(f, g):
    return cmul(f, cmul(f, f, g), g) == dilate(f, 3, g)


def spine(g):
    return [f for f in range(1, 1 << g) if bin(f).count("1") % 2 and in_spine(f, g)]


def pi(f, g):
    """block-fold R_g -> R_{g/2}"""
    gl, r = g // 2, 0
    for i in range(g):
        if (f >> i) & 1:
            r ^= 1 << (i % gl)
    return r


def phi(f, g):
    """Frobenius R_g -> R_{2g}"""
    r = 0
    for i in range(g):
        if (f >> i) & 1:
            r ^= 1 << ((2 * i) % (2 * g))
    return r


def monomials(g):
    out, m = set(), 1
    for _ in range(g):
        out.add(m)
        m = cmul(m, 2, g)
    return out


def emask(S, n, k):
    F = 0
    for c in itertools.combinations(sorted(S), k):
        F ^= 1 << (sum(c) % n)
    return F


def fold_vec(v, h):
    r = 0
    for i in range(h):
        if (v >> i) & 1:
            r ^= 1 << (i % (h // 2))
    return r


def span(vs):
    B = []
    for v in vs:
        for b in B:
            if v ^ b < v:
                v ^= b
        if v:
            B.append(v)
            B.sort(reverse=True)
    return B


def in_span(t, B):
    for b in B:
        if t ^ b < t:
            t ^= b
    return t == 0


def kill_data(B, g):
    h, N = 2 * g, 4 * g
    S = sorted([b + j * g for b in B for j in (0, 1)])
    e1, e2 = emask(S, h, 1), emask(S, h, 2)
    cols = [cmul(e2, 1 << u, h) ^ cmul(e1, dilate(1 << u, 2, h), h) ^ dilate(1 << u, 3, h)
            for u in S]
    M = [0] * N
    for a, b, c in itertools.combinations(S, 3):
        M[(a + b + c) % N] += 1
    F = sum(1 << s for s in range(h) if ((M[s] - M[s + h]) // 2) % 2)
    return F, cols


if __name__ == "__main__":
    print("(1) THE COLLAPSE THEOREM")
    for g in (8, 16):
        K, gl = spine(g), g // 2
        img = {pi(f, g) for f in K}
        mono_l = monomials(gl)
        hom = all(pi(cmul(a, b, g), g) == cmul(pi(a, g), pi(b, g), gl) for a in K[:60] for b in K[:60])
        print(f"    g={g:>3} -> {gl}: |K_g|={len(K)}  homomorphism={hom}  "
              f"|pi(K_g)|={len(img)}  pi(K_g) == <x>: {img == mono_l}  |ker pi|={len(K)//len(img)}")
        weights = {bin(pi(f, g)).count("1") for f in K if bin(f).count("1") >= 3}
        print(f"          every census block folds to weight {weights} -- out of census scope")

    print("\n(3)/(4) darkness and the folded carry certificate on the packet stratum")
    for g in (4, 8, 16):
        tot = dark = fires = 0
        for f in spine(g):
            B = [i for i in range(g) if (f >> i) & 1]
            if len(B) < 3:
                continue
            F, cols = kill_data(B, g)
            tot += 1
            dark += in_span(F, span(cols))
            fires += not in_span(fold_vec(F, 2 * g), span([fold_vec(c, 2 * g) for c in cols]))
        print(f"    h={2*g:>3}: census packets {tot:>4}  dark {dark}  "
              f"folded-carry certificate fires {fires}/{tot}")
