#!/usr/bin/env python3
"""R544 — offset-1 forcing and the odd middle.

Claims tested, all in Z[zeta_n] = Z[x]/(x^h + 1), h = n/2 (exact integer arithmetic):

A) [antichain at index 1, multiset-safe]  e_1(T) = 0  <=>  T is pair-closed (its
   pair-free part U is empty).  One line from ker(Z[x]/(x^n-1) -> Z[zeta]) = (x^h+1).

B) [offset-1 windows are FORCED-PINNED]  The rung-a window at offset 1
   (e_1 = ... = e_{a-1} = 0, cert e_a != 0) admits NO carries:
     rung 2 census = #{T1 <= mu_h : e_1(T1) != 0}    (pairs <-> points, bijective)
     rung 3 census = 0   (cert e_3 dies: T is 4-fold closed, only e_{4k} survive)
     rung 4 census = #{T2 <= mu_{n/4} : e_1(T2) != 0}
     rung 5 census = 0
   i.e. at offset 1 the staircase is exact with zero dust, and odd rungs are empty.

C) [the odd middle, M1]  pair-free U  ==>  e_3(U) != 0 and e_5(U) != 0?
   Counted by mass.  The handoff's open item 3; smallest open instance |U| = 6.
   NOTE m = 5: palindrome gives e_3 = e_5 * sigma(e_2), so a pair-free 5-set with
   e_2 = 0 would force e_3 = 0.  Block D counts those.

D) [interior freedom]  pair-free U with e_2(U) = 0 / e_4(U) = 0, by mass — the
   deep-pencil carries (R504's u >= 1 strata) in their smallest form.

Run:  python3 r544_offset1_forcing_and_odd_middle.py n16
      python3 r544_offset1_forcing_and_odd_middle.py n32   (pair-free only, m <= 8, e_1..e_3)
"""
import sys
from itertools import combinations


def make_ring(n):
    h = n // 2

    def mon_mul_sub(c, vec, out):
        """out -= x^c * vec  in Z[x]/(x^h+1)."""
        c %= n
        s = -1
        if c >= h:
            c -= h
            s = 1
        for i in range(h):
            v = vec[i]
            if v:
                j = i + c
                if j < h:
                    out[j] += s * v
                else:
                    out[j - h] -= s * v

    return h, mon_mul_sub


def enum_subsets(n, J, pair_free_only=False, max_m=None):
    """Yield (subset_tuple, [p_0..p_J]) for subsets of mu_n via DFS.
    p_j = (-1)^j e_j coefficient vectors of prod (1 - t z) truncated at z^J."""
    h, mms = make_ring(n)
    zero = [0] * h
    one = [0] * h
    one[0] = 1
    init = [one[:]] + [zero[:] for _ in range(J)]

    stack = [((), 0, init)]
    while stack:
        subset, nxt, polys = stack.pop()
        yield subset, polys
        if max_m is not None and len(subset) >= max_m:
            continue
        for c in range(nxt, n):
            if pair_free_only and ((c + h) % n) in subset:
                continue
            newp = [row[:] for row in polys]
            for j in range(min(len(subset) + 1, J), 0, -1):
                mms(c, polys[j - 1], newp[j])
            stack.append((subset + (c,), c + 1, newp))


def is_zero(vec):
    return all(v == 0 for v in vec)


def run_n16():
    n, J = 16, 6
    h = n // 2
    # ground truth for the staircase base counts
    def count_e1_nonzero(nn):
        cnt = 0
        for _, polys in enum_subsets(nn, 1):
            if not is_zero(polys[1]):
                cnt += 1
        return cnt

    base_h = count_e1_nonzero(8)   # expect 240
    base_q = count_e1_nonzero(4)   # expect 12

    violA = 0
    rung = {2: 0, 3: 0, 4: 0, 5: 0, 6: 0}
    pf_zero = {2: {}, 3: {}, 4: {}, 5: {}}
    pf_total = {}
    mixed_free = {}   # E) interior rung-2-style window WITH carry: e_2=0, e_1!=0, U nonempty
    total = 0
    for T, polys in enum_subsets(n, J):
        total += 1
        m = len(T)
        Tset = set(T)
        U = [c for c in T if (c + h) % n not in Tset]
        z = [None] + [is_zero(polys[j]) for j in range(1, J + 1)]
        # A
        if z[1] != (len(U) == 0):
            violA += 1
        # B  (rung a: e_1..e_{a-1} = 0, e_a != 0)
        for a in (2, 3, 4, 5, 6):
            if all(z[i] for i in range(1, a)) and not z[a]:
                rung[a] += 1
        # C / D  (pair-free)
        if U and len(U) == m:
            pf_total[m] = pf_total.get(m, 0) + 1
            for j in (2, 3, 4, 5):
                if j <= m and z[j]:
                    pf_zero[j][m] = pf_zero[j].get(m, 0) + 1
        # E  (mixture with carry at an interior window)
        if m >= 2 and z[2] and not z[1] and U:
            u = len(U)
            mixed_free[(m, u)] = mixed_free.get((m, u), 0) + 1

    print(f"n=16: {total} subsets enumerated")
    print(f"A) e_1=0 <=> pair-closed: violations = {violA}  (expect 0)")
    print(f"B) offset-1 rung census: rung2 = {rung[2]} (expect {base_h}), "
          f"rung3 = {rung[3]} (expect 0), rung4 = {rung[4]} (expect {base_q}), "
          f"rung5 = {rung[5]} (expect 0), rung6 = {rung[6]} (expect 0)")
    print(f"   pair-free totals by mass: {dict(sorted(pf_total.items()))}")
    for j in (3, 5):
        print(f"C) pair-free with e_{j} = 0, by mass: {dict(sorted(pf_zero[j].items()))}  (M1: expect empty)")
    for j in (2, 4):
        print(f"D) pair-free with e_{j} = 0, by mass: {dict(sorted(pf_zero[j].items()))}")
    print(f"E) MIXED sets with e_2 = 0, e_1 != 0, carry u >= 1, by (m, u): "
          f"{dict(sorted(mixed_free.items()))}")


def run_n32(max_m=8):
    n, J = 32, 5
    pf_zero = {j: {} for j in range(2, J + 1)}
    pf_total = {}
    for T, polys in enum_subsets(n, J, pair_free_only=True, max_m=max_m):
        m = len(T)
        if m == 0:
            continue
        pf_total[m] = pf_total.get(m, 0) + 1
        for j in range(2, J + 1):
            if j <= m and is_zero(polys[j]):
                pf_zero[j][m] = pf_zero[j].get(m, 0) + 1
    print(f"n=32 pair-free, m <= {max_m}: totals {dict(sorted(pf_total.items()))}")
    for j in (3, 5):
        print(f"C) e_{j} = 0 by mass: {dict(sorted(pf_zero[j].items()))}  (M1: expect empty)")
    for j in (2, 4):
        print(f"D) e_{j} = 0 by mass: {dict(sorted(pf_zero[j].items()))}")


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "n16"
    if which == "n16":
        run_n16()
    else:
        run_n32(int(sys.argv[2]) if len(sys.argv) > 2 else 8)
