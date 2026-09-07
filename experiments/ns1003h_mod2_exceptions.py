#!/usr/bin/env python3
"""NS1003 §36 — the mod-2 exceptional sets: an exact identity and two refuted guesses.

Z[zeta_n]/(2) = F_2[Z/N], N = n/2, so  2 | e_j(T)  iff the group-algebra record
e_j({u^s : s in T mod N}) vanishes in F_2[Z/N].  Since e_j(T) = 0 forces 2 | e_j(T), the
FIRST obstruction to a vanishing record is entirely computable in F_2[Z/N] in O(Nk) time,
and O026 §99 splits as:
   (i)  the group-algebra record does not vanish   -- decided by an O(Nk) computation;
   (ii) it does vanish -- and then one must show e_j(T)/2 is still nonzero.
This harness maps the (ii) family.

(a) EXACT IDENTITY.  If T = A (+) B is a direct sum (every element of T uniquely a+b) then
        E_T(X) = prod_{a in A} E_B(u^a X),
    because prod_{a,b}(1 + u^{a+b} X) = prod_a prod_b (1 + u^b (u^a X)).  Verified exactly.

(b) REFUTED GUESS 1.  "Every exceptional set is periodic."  FALSE.  At N = 8 all 4 offending
    sets have period subgroup of order 2, which suggests a recursion; at N = 16, 400 of the
    452 offending sets have TRIVIAL period subgroup.

(c) REFUTED GUESS 2.  "Every exceptional set is a sumset A (+) B."  FALSE, but it is the
    dominant mechanism: 4 of 4 at N = 8, and 356 of 452 exceptional SETS at N = 16.

So the residue of §99 is a thin, partly-sumset, mostly-aperiodic family sitting at the middle
coefficient -- consistent with NS1003 §§34-35, which localise any long gap to the middle.

Runtime: about 3 minutes.
"""
from itertools import combinations


def records(S, N):
    E = [1] + [0] * len(S)
    k = 0

    def mulu(a, s):
        r = 0
        while a:
            b = a & -a
            r ^= 1 << ((b.bit_length() - 1 + s) % N)
            a ^= b
        return r

    for s in S:
        k += 1
        for i in range(k, 0, -1):
            E[i] ^= mulu(E[i - 1], s)
    return E


def polymul_f2(P, Q, N):
    R = [0] * (len(P) + len(Q) - 1)
    for i, p in enumerate(P):
        if not p:
            continue
        for j, q in enumerate(Q):
            if not q:
                continue
            acc = 0
            a = p
            while a:
                b = a & -a
                va = b.bit_length() - 1
                a ^= b
                c = q
                while c:
                    d = c & -c
                    vc = d.bit_length() - 1
                    c ^= d
                    acc ^= 1 << ((va + vc) % N)
            R[i + j] ^= acc
    return R


def shift_poly(E, a, N):
    """E_B(u^a X): multiply the X^i coefficient by u^{a i}"""
    out = []
    for i, c in enumerate(E):
        acc = 0
        x = c
        while x:
            b = x & -x
            v = b.bit_length() - 1
            x ^= b
            acc ^= 1 << ((v + a * i) % N)
        out.append(acc)
    return out


def periods(S, N):
    Ss = set(S)
    return [d for d in range(N) if {(x + d) % N for x in Ss} == Ss]


def is_sumset(S, N):
    Ss = set(S)
    k = len(S)
    for asz in range(2, k):
        if k % asz:
            continue
        bsz = k // asz
        for A in combinations(range(N), asz):
            if 0 not in A:
                continue
            for B in combinations(sorted(Ss), bsz):
                sums = [(a + b) % N for a in A for b in B]
                if len(set(sums)) == k and set(sums) == Ss:
                    return True
    return False


def main():
    # (a) the sumset identity
    N = 16
    bad = 0
    for asz in (2, 4):
        for A in combinations(range(N), asz):
            if 0 not in A:
                continue
            for bsz in (2, 3):
                for B in combinations(range(N), bsz):
                    sums = [(a + b) % N for a in A for b in B]
                    if len(set(sums)) != asz * bsz:
                        continue
                    lhs = records(sorted(set(sums)), N)
                    EB = records(list(B), N)
                    rhs = [1]
                    for a in A:
                        rhs = polymul_f2(rhs, shift_poly(EB, a, N), N)
                    if lhs != rhs:
                        bad += 1
    print(f"(a) E_(A+B)(X) = prod_a E_B(u^a X) over F_2[Z/16]: mismatches = {bad}")
    assert bad == 0

    for m, exp_vanish, exp_sets, exp_sumsets in ((3, 4, 4, 4), (4, 564, 452, 356)):
        N = 1 << m
        vanish = 0
        sets = set()
        for mask in range(1, 1 << N):
            S = [i for i in range(N) if mask >> i & 1]
            E = records(S, N)
            v = sum(1 for j in range(len(S) + 1) if E[j] == 0)
            if v:
                vanish += v
                sets.add(tuple(S))
        aper = sum(1 for S in sets if len(periods(list(S), N)) == 1)
        ss = sum(1 for S in sets if is_sumset(list(S), N))
        print(f"N={N:2d}: {vanish} vanishing group-algebra records over {len(sets)} sets; "
              f"aperiodic sets {aper}; sumsets {ss}")
        assert (vanish, len(sets), ss) == (exp_vanish, exp_sets, exp_sumsets)
        if N == 8:
            assert aper == 0        # all periodic here -- the misleading small case
        else:
            assert aper > 0         # (b) refuted
            assert ss < len(sets)   # (c) refuted

    print("\nPASS — NS1003 §36 (a); (b) and (c) are refutations.  The prize is not proved.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
