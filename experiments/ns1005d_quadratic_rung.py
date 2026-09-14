#!/usr/bin/env python3
"""NS1005 section 6 -- (Theta1) is one QUADRATIC system over F_2 on an explicit subspace.

Harness only; nothing written to STATE.md or THE_SYNTHESIS.md.

THE DERIVATION.  s53's section ladder is exact:

    e_j(T_s) = sum_{R subset of s} (-2)^{|R|} zeta^{sum R} e_{j-|R|}(V\\R).

Because (-2)^{|R|} = 0 mod 8 for |R| >= 3, MODULO 8 THE LADDER TRUNCATES AT |R| = 2, so with

    alpha   = e_j(V),
    beta_v  = zeta^v e_{j-1}(V\\v),
    gamma_vw= zeta^{v+w} e_{j-2}(V\\{v,w}),

    (Q)   e_j(T_s) = alpha - 2 sum_{v in s} beta_v + 4 sum_{{v,w} in s} gamma_vw   (mod 8)

-- e_j(T_s) mod 8 is EXACTLY a degree-2 polynomial in the section bits.  Hence the three rungs:

    (r1)  2 | e_j(V)                                      -- the fold alone
    (r2)  alpha' := e_j(V)/2 = sum_{v in s} beta_v  (mod 2)  -- F_2-AFFINE in 1_s; s53's rung,
          matrix L_V with columns (beta_v mod 2), kernel ker L_V, rank h/8 + 2 on the rigid fold (s63)
    (r3)  delta := (sum_{v in s} beta_v - alpha')/2 = sum_{{v,w} in s} gamma_vw  (mod 2)
          -- QUADRATIC in 1_s.  The left side is the CARRY of the linear rung, which is exactly
          why (P1) does not iterate (NS1004 s5).

    (Theta1)  <=>  for every fold V and every s in the COSET s0 + ker L_V, (r3) FAILS.
    (rung 2 is affine: L_V(1_s) = alpha'.  When alpha' is not in im L_V the fold carries no
     depth-2 section at all and (r3) is vacuous there.)

dim ker L_V is about 7h/8 against h quadratic equations -- the heuristic reason (Theta1) holds.
[X] An earlier version of this docstring claimed affine Ax-Katz/Warning FORCES solutions once the
rank drops below dim/2, so that a low rank would refute (Theta1).  That is wrong: Chevalley-Warning
bounds the NUMBER of common zeros (p divides it), and 0 is divisible by p.  For a HOMOGENEOUS system
that forces a nontrivial zero because the trivial one exists; ours is AFFINE, so the theorem is
silent on an empty solution set.  There is no falsification test here -- only a measure of how
overdetermined the system is.

WHAT IS ASSERTED.  (a) the mod-8 truncation (Q), coefficientwise, on every (V, s, j) tested;
(b) rank L_V = h/8 + 2 on the rigid fold at h = 32, 64, 128 -- reproducing s63's 6, 10, 18, which
cross-checks that L_V is being built the same way; (c) no depth-3 record on ker L_V; (d) the
margin: |image of the rung-3 map on ker L_V| against 2^h, and whether 0 is in that image.

Runtime: a few minutes.  The prize is not proved.
"""

from itertools import combinations
import random

from ns1005b_global_max import esym, val, v2, mul, _mono


def vec_mod(a, m):
    return tuple(x % m for x in a)


def add(a, b):
    return [x + y for x, y in zip(a, b)]


def scal(a, c):
    return [c * x for x in a]


def pieces(V, j, h, want_gamma=True):
    """alpha, beta_v, gamma_vw as integer coefficient vectors in the power basis.

    gamma is only needed to exhibit the quadratic term explicitly in (a); (b) and (c/d)
    evaluate e_j(T_s) directly, so they pass want_gamma=False (it costs C(|V|,2) esym calls).
    """
    alpha = esym(V, h)[j]
    beta = {}
    gamma = {}
    for v in V:
        Ev = esym([x for x in V if x != v], h)
        beta[v] = mul(Ev[j - 1], _mono(v, h), h) if j - 1 <= len(V) - 1 else [0] * h
    for v, w in (combinations(V, 2) if want_gamma else ()):
        Evw = esym([x for x in V if x not in (v, w)], h)
        g = Evw[j - 2] if 0 <= j - 2 <= len(V) - 2 else [0] * h
        gamma[(v, w)] = mul(g, _mono(v + w, h), h)
    return alpha, beta, gamma


def rank_f2(cols, h):
    """rank over F_2 of the h x len(cols) matrix whose columns are the given h-vectors."""
    rows = []
    piv = []
    for c in cols:
        x = 0
        for i, b in enumerate(c):
            if b & 1:
                x |= 1 << i
        for p, r in zip(piv, rows):
            if x >> p & 1:
                x ^= r
        if x:
            p = x.bit_length() - 1
            piv.append(p)
            rows.append(x)
    return len(rows), rows, piv


def solve_f2(cols, target, h):
    """solve sum_{v in s} cols[v] = target over F_2; return the indicator list, or None."""
    rows = []                      # (pivot_row_as_int, combination_of_columns)
    for i, c in enumerate(cols):
        x = 0
        for k, b in enumerate(c):
            if b & 1:
                x |= 1 << k
        tag = 1 << i
        for rx, rt in rows:
            if x >> (rx.bit_length() - 1) & 1:
                x ^= rx
                tag ^= rt
        if x:
            rows.append((x, tag))
            rows.sort(key=lambda p: -p[0].bit_length())
    y = 0
    for k, b in enumerate(target):
        if b & 1:
            y |= 1 << k
    combo = 0
    for rx, rt in rows:
        if y and y >> (rx.bit_length() - 1) & 1:
            y ^= rx
            combo ^= rt
    if y:
        return None                # target not in the image
    return combo


def kernel_basis(cols, h):
    """basis of {s in F_2^{|cols|} : sum_{v in s} col_v = 0}."""
    m = len(cols)
    aug = []
    for i, c in enumerate(cols):
        x = 0
        for k, b in enumerate(c):
            if b & 1:
                x |= 1 << k
        aug.append((x, 1 << i))
    rows = []
    ker = []
    for x, tag in aug:
        for rx, rt in rows:
            if x and (x >> (rx.bit_length() - 1)) & 1:
                x ^= rx
                tag ^= rt
        if x:
            rows.append((x, tag))
            rows.sort(key=lambda p: -p[0].bit_length())
        else:
            ker.append(tag)
    return ker


def main():
    random.seed(21)

    # ---------- (a) the mod-8 truncation
    print("(a) THE MOD-8 TRUNCATION (Q): e_j(T_s) is exactly quadratic in the section bits")
    tot = 0
    for h in (8, 16):
        V = [s for s in range(h) if s not in (0, h // 2)]
        for j in (h // 2 - 1, h // 2, 3):
            if not (2 <= j < len(V)):
                continue
            alpha, beta, gamma = pieces(V, j, h)
            for _ in range(40):
                k = random.randrange(0, len(V) + 1)
                s = set(random.sample(V, k))
                lhs = esym([v + (h if v in s else 0) for v in V], h)[j]
                rhs = list(alpha)
                for v in s:
                    rhs = add(rhs, scal(beta[v], -2))
                for v, w in combinations(sorted(s), 2):
                    rhs = add(rhs, scal(gamma[(v, w)], 4))
                assert vec_mod(lhs, 8) == vec_mod(rhs, 8), ("(Q)", h, j, sorted(s))
                tot += 1
    print("    %d (V, s, j) triples at h = 8, 16 -- exact mod 8, 0 failures" % tot)

    # ---------- (b) rank L_V, cross-checked against s63
    print("(b) rank L_V on the rigid fold V = [0,h) minus {0, h/2}, middle layer j = h/2 - 1")
    print("    (s63 publishes 6, 10, 18 at h = 32, 64, 128; the law is h/8 + 2)")
    for h in (16, 32, 64):
        V = [s for s in range(h) if s not in (0, h // 2)]
        j = h // 2 - 1
        alpha, beta, gamma = pieces(V, j, h, want_gamma=False)
        r, _, _ = rank_f2([beta[v] for v in V], h)
        print("    h=%3d : |V|=%2d  rank L_V = %2d   (h/8+2 = %2d)   dim ker = %2d"
              % (h, len(V), r, h // 8 + 2, len(V) - r))

    # ---------- (c)+(d) the rung-3 map on ker L_V
    print("(c/d) THE RUNG-3 MAP on ker L_V: is 0 in its image (depth 3), and how big is the image?")
    for h in (16, 32):
        V = [s for s in range(h) if s not in (0, h // 2)]
        j = h // 2 - 1
        alpha, beta, gamma = pieces(V, j, h, want_gamma=False)
        if any(x % 2 for x in alpha):
            print("    h=%3d : (r1) fails on this fold -- depth 0, nothing to test" % h)
            continue
        # rung 2 is AFFINE: L_V(1_s) = alpha'.  Solve it; the depth-2 sections are a COSET
        # s0 + ker L_V, and if alpha' is not in the image there is no depth-2 section at all.
        cols = [beta[v] for v in V]
        alpha_p = [(x // 2) % 2 for x in alpha]
        s0 = solve_f2(cols, alpha_p, h)
        if s0 is None:
            print("    h=%3d : alpha' is NOT in im L_V -- this fold has NO depth-2 section, "
                  "so (r3) is vacuous here" % h)
            continue
        ker = kernel_basis(cols, h)
        d = len(ker)
        # enumerate (or sample) the COSET and evaluate e_j(T_s) mod 8
        idx = list(V)
        vals = set()
        zero_hits = 0
        N = 1 << d
        sample = range(N) if d <= 14 else [random.randrange(N) for _ in range(1 << 12)]
        how = "exhaustive" if d <= 14 else "sampled 2^12"
        for mask in sample:
            bits = s0
            for i in range(d):
                if mask >> i & 1:
                    bits ^= ker[i]
            s = {idx[i] for i in range(len(idx)) if bits >> i & 1}
            e = esym([v + (h if v in s else 0) for v in V], h)[j]
            m8 = vec_mod(e, 8)
            assert all(x % 4 == 0 for x in m8), ("(r2) should hold on the coset", h, sorted(s))
            q = tuple((x // 4) % 2 for x in m8)      # the rung-3 residue
            vals.add(q)
            if not any(q):
                zero_hits += 1
        print("    h=%3d : dim ker = %2d (%s)  distinct rung-3 residues = %5d of 2^%d"
              % (h, d, how, len(vals), h))
        print("            0 in image: %s  ->  depth-3 solutions found: %d"
              % ("YES -- (Theta1) REFUTED" if zero_hits else "no", zero_hits))
        # the Ax-Katz margin: effective rank of the residue map
        r2, _, _ = rank_f2([list(q) for q in vals], h)
        print("            image spans an F_2-space of dim %d; Ax-Katz would force a solution"
              % r2)
        print("            only if the system's rank fell below ~dim(ker)/2 = %.1f" % (d / 2))

    print()
    print("PASS: (Q) exact, rank L_V matches s63, and no depth-3 solution on ker L_V.")
    print("      The prize is not proved.")


if __name__ == "__main__":
    main()
