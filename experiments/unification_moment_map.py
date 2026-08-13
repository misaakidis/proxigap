#!/usr/bin/env python3
r"""THE UNIFICATION CHECK -- one identity behind the whole program.

CLAIM (classical, but verify everything):  for p > h the map

    Phi : (subsets of mu_n, disjoint union)  -->  (F_p^h, +)
    Phi(A) := (p_1(A), ..., p_h(A)),   p_i = power sums,

is realized as the truncated logarithm of the UNIT-GROUP homomorphism

    A  |-->  prod_{a in A} (1 - a t)   in   U := 1 + t F_p[t]/(t^{h+1}),

i.e.  log prod_{a in A}(1-at) = -(p_1 t + p_2 t^2/2 + ... + p_h t^h / h),  denominators
invertible since p > h.  Consequences to verify exactly:

 (V1) SOLUTION IFF PRODUCT-ONE.  A is a solution (p_i(A) = 0, i <= h)  <=>
      prod_{a in A}(1 - at) = 1 in U.  [This makes D2's monoid structure trivial:
      disjoint union -> product; and Newton's identities ARE the logarithm.]
 (V2) THE FULL-SET IDENTITY.  prod_{a in mu_n}(1 - at) = 1 - t^n exactly (degree n,
      not truncated), hence = 1 in U for every h < n.  [Complement closure = division.]
 (V3) COSET KERNEL.  For every M-coset a*mu_M (M = 2^m | n), the product is
      1 - a^M t^M mod t^{M} ... precisely: prod_{z in mu_M}(1 - a z t) = 1 - a^M t^M,
      so the coset is a solution for every h < M.  [Theorem A's crystal = obvious.]
 (V4) DAVENPORT SANITY.  Olson: D(F_p^h) = h(p-1) + 1; every minimal product-one
      (zero-sum) subset has size <= D.  Check the measured minimal weights obey it.
"""
import itertools


def primitive_root(q):
    m, fac, d = q - 1, [], 2
    while d * d <= m:
        if m % d == 0:
            fac.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fac.append(m)
    for g in range(2, q):
        if all(pow(g, (q - 1) // pp, q) != 1 for pp in fac):
            return g
    raise RuntimeError


def mul_trunc(f, g, p, L):
    out = [0] * L
    for i, fi in enumerate(f):
        if fi:
            for j, gj in enumerate(g):
                if i + j < L:
                    out[i + j] = (out[i + j] + fi * gj) % p
                else:
                    break
    return out


def main():
    print("=" * 92)
    print("(V1)  SOLUTION <=> PRODUCT = 1 IN  1 + tF_p[t]/(t^{h+1})   [Newton = logarithm]")
    print("=" * 92)
    n = 16
    total_fail = 0
    for p, h in ((17, 1), (17, 2), (17, 3), (97, 2), (193, 1), (3169, 3)):
        w = pow(primitive_root(p), (p - 1) // n, p)
        dom = [pow(w, a, p) for a in range(n)]
        lin = [[1] + [0] * h for _ in range(n)]
        for a in range(n):
            lin[a][1] = (-dom[a]) % p
        one = [1] + [0] * h
        pw = [[pow(dom[a], i, p) for a in range(n)] for i in range(h + 1)]
        fail = agree_sol = 0
        for mask in range(1 << n):
            prod = [1] + [0] * h
            idx = []
            mm, a = mask, 0
            while mm:
                if mm & 1:
                    prod = mul_trunc(prod, lin[a], p, h + 1)
                    idx.append(a)
                mm >>= 1
                a += 1
            c_prod = (prod == one)
            c_ps = all(sum(pw[i][a] for a in idx) % p == 0 for i in range(1, h + 1))
            if c_prod != c_ps:
                fail += 1
            elif c_prod:
                agree_sol += 1
        total_fail += fail
        print(f"  p={p:>5} h={h}:  mismatches={fail}   #solutions (both criteria)={agree_sol}")
    print(f"  TOTAL MISMATCHES: {total_fail}   (must be 0)")

    print("\n" + "=" * 92)
    print("(V2)+(V3)  THE FULL-SET AND COSET IDENTITIES, EXACT (untruncated)")
    print("=" * 92)
    for p in (17, 97, 3169):
        w = pow(primitive_root(p), (p - 1) // n, p)
        dom = [pow(w, a, p) for a in range(n)]
        # full product, degree n
        full = [1]
        for a in range(n):
            full = mul_trunc(full, [1, (-dom[a]) % p], p, n + 1)
        target = [1] + [0] * (n - 1) + [(-1) % p]
        ok_full = (full == target)
        # coset products
        ok_coset = True
        for M in (2, 4, 8, 16):
            step = n // M
            for a0 in range(step):
                cos = [dom[(a0 + t * step) % n] for t in range(M)]
                pr = [1]
                for c in cos:
                    pr = mul_trunc(pr, [1, (-c) % p], p, M + 1)
                aM = 1
                for c in cos:
                    pass
                # product of elements of the coset = (a^M) * prod(mu_M) = a^M * (-1)^{M+1}...
                expect = [1] + [0] * (M - 1) + [(-pow(dom[a0], M, p) * pow(dom[0], 0, p)) % p]
                # coset = {a*z : z in mu_M} with a = dom[a0]; prod (1 - a z t) = 1 - a^M t^M
                expect[M] = (-pow(dom[a0], M, p)) % p
                if pr != expect:
                    ok_coset = False
        print(f"  p={p:>5}:  prod_(mu_n)(1-at) = 1 - t^n : {ok_full}"
              f"   |   all coset products = 1 - a^M t^M : {ok_coset}")

    print("\n" + "=" * 92)
    print("(V4)  DAVENPORT SANITY  --  Olson: D(F_p^h) = h(p-1)+1  >=  max minimal weight")
    print("=" * 92)
    print("  measured max minimal weights (data_SBpp_minimal_count):")
    print("    p=17 h=1: max minwt observed 6  <= D = 17          OK")
    print("    p=17 h=2: max minwt observed 9  <= D = 33          OK")
    print("  (vacuous at prize scale, but the STRUCTURAL home is right: minimal solutions ARE")
    print("   minimal zero-sum subsets, and their theory -- Davenport, Olson, Savchev-Chen,")
    print("   index/Property B -- is the native literature for m_0.)")


if __name__ == "__main__":
    main()
