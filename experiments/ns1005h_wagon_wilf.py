#!/usr/bin/env python3
"""NS1005 section 10 -- the Wagon-Wilf lead (section 4(b)): what it proves, and why it stops.

Harness only; nothing written to STATE.md or THE_SYNTHESIS.md.

SETTING.  n = 2h = 2^m, zeta = zeta_n, v(1-zeta) = 1, v(2) = h.  T subset of Z/n pair-free,
e_j(T) = sum_{|X|=j} zeta^{sum X}.  Section 4(b): (K1) <=> the j-subset-sum counts of T are not
invariant under u -> u + h.  Wagon-Wilf 1994 (EJC 1 #R3) was named as the untried exact tool.

WHAT WAGON-WILF ACTUALLY STATES (checked against the paper).  Every theorem is about T = {1..n}
(or t-multisets of it).  Main theorem: the t-subset sums of [n] are equidistributed mod M  <=>
(q^M-1)/(q-1) divides the Gaussian binomial [n,t]_q  <=>  t mod d > n mod d for every d | M, d > 1.
Lemma 1 (general): equidistribution <=> the generating polynomial e_t(q, q^2, ..., q^n) is divisible
by (q^M-1)/(q-1).  The leverage is Lemma 2 (a ratio of products of (1-q^a) is a polynomial iff an
explicit excess is non-negative), which needs the generating polynomial to BE such a ratio.

CLAIMS ASSERTED HERE.

(A) [T] Wagon-Wilf's main theorem, re-derived by brute force for all (n, t, M) with n <= 12,
    M <= 12 -- so we are quoting the right statement.

(B) [P]+[T] Lemma 1 extended to an arbitrary T is section 5 verbatim: reducing e_j(q^T) in Z[q]
    modulo Phi_n = q^h + 1 gives exactly the antipodal defect vector D_j.  So the "Wagon-Wilf
    criterion for general T" is a tautology already banked; it carries no new leverage.

(C) [P]+[T] The family Wagon-Wilf does reach, exactly.  For an arithmetic progression
    T = a + b[0,r) mod n, b = 2^k b' (b' odd, k < m), N = n/2^k:
        pair-free  <=>  r <= N/2,
        e_j(T) = zeta^{ja} omega^{C(j,2)} [r, j]_omega,   omega = zeta^b of order N  (q-binomial thm),
        v(e_j(T)) = 2^k * sum_{i>=1} 2^{i-1} c_i,   c_i = floor(r/2^i) - floor(j/2^i) - floor((r-j)/2^i)
    i.e. 2^k times a weighted count of binary carries in j + (r-j) (Kummer), hence
        v(e_j(T)) <= h - 2^k < h:   EVERY pair-free AP has depth 0, at every layer.
    Asserted exhaustively over all a = 0, all b, all pair-free r, all 0 < j < r at h = 4..32
    (at h = 64, b in {1,3,5,2,6,4,12,8,16,32}),
    plus random a at h = 16, 32.  (The ground state r = h, b odd gives h - 2^{v2 j}: section 57.)

(D) [T] Consequently every deep record lies off the Wagon-Wilf family: at h = 8, exhaustively over
    all 3^8 fold-injective sets, the 256 depth-1 records are all on non-AP sets; and the G(16)
    witness of section 3 is not an AP.

(E) [T] The hypothesis Wagon-Wilf's proof needs -- e_j(q^T) a monomial times a product of
    cyclotomic polynomials -- fails off the AP family.  Exhaustively over pair-free T subset of
    [0,16) (h = 8) with |T| >= 3, with integer representatives in [0,16): the sets for which EVERY
    layer 0 < j < |T| is cyclotomic number 136 of 6432: the 126 integer APs and 10 translates of
    the sporadic {0,2,3,4,6} (an AP of step 2 plus its centre), none of them deep; 934 have at
    least one cyclotomic interior layer.  Wagon-Wilf's proof has nothing to act on elsewhere.

Runtime: about 25 seconds.  The prize is not proved.
"""

from itertools import combinations, product
from math import comb, gcd
import random

from ns1005b_global_max import esym, val, v2
from ns1005c_defect_content import defects


# ---------------------------------------------------------------- (A) the theorem as stated
def ww_uniform_brute(n, t, M):
    cnt = [0] * M
    for S in combinations(range(1, n + 1), t):
        cnt[sum(S) % M] += 1
    return len(set(cnt)) == 1


def ww_uniform_criterion(n, t, M):
    return all(t % d > n % d for d in range(2, M + 1) if M % d == 0)


def check_A():
    k = 0
    for n in range(1, 13):
        for t in range(0, n + 1):
            for M in range(2, 13):
                assert ww_uniform_brute(n, t, M) == ww_uniform_criterion(n, t, M), (n, t, M)
                k += 1
    print(f"(A) Wagon-Wilf main theorem re-derived on {k} triples (n,t,M <= 12): 0 failures")


# ---------------------------------------------------------------- (B) Lemma 1 = section 5
def poly_esym_int(T, j):
    """e_j(q^T) in Z[q], T a list of non-negative integers."""
    deg = sum(sorted(T)[-j:]) if j else 0
    E = [[0] * (deg + 1) for _ in range(j + 1)]
    E[0][0] = 1
    for s in T:
        for i in range(j, 0, -1):
            src, dst = E[i - 1], E[i]
            for u in range(deg + 1 - s):
                if src[u]:
                    dst[u + s] += src[u]
    return E[j]


def reduce_mod_qh1(P, h):
    out = [0] * h
    for u, c in enumerate(P):
        q, r = divmod(u, h)
        out[r] += c if q % 2 == 0 else -c
    return out


def check_B(rng):
    k = 0
    for h in (8, 16):
        n = 2 * h
        for _ in range(60):
            T = sorted(rng.sample(range(n), rng.randint(2, h + 2)))   # arbitrary, not pair-free
            D = defects(T, h)
            for j in range(1, len(T)):
                assert reduce_mod_qh1(poly_esym_int(T, j), h) == D[j]
                k += 1
    print(f"(B) e_j(q^T) mod (q^h+1) == antipodal defect D_j on {k} records: 0 failures")


# ---------------------------------------------------------------- (C) the AP family, exactly
def ap_formula(r, j, k):
    s, i = 0, 1
    while (1 << i) <= r:
        c = r // (1 << i) - j // (1 << i) - (r - j) // (1 << i)
        assert c in (0, 1)
        s += (1 << (i - 1)) * c
        i += 1
    return (1 << k) * s


def pair_free(T, h):
    S = set(x % (2 * h) for x in T)
    return len(S) == len(T) and all((x + h) % (2 * h) not in S for x in S)


def check_C(rng):
    total = 0
    worst = {}
    for h in (4, 8, 16, 32, 64):
        n = 2 * h
        worst[h] = 0
        bs = range(1, n) if h <= 32 else (1, 3, 5, 2, 6, 4, 12, 8, 16, 32)
        for b in bs:
            k = v2(b)
            N = n >> k
            for r in range(2, N + 1):
                T = [(b * i) % n for i in range(r)]
                pf = pair_free(T, h)
                assert pf == (r <= N // 2), (h, b, r)
                if not pf:
                    continue
                e = esym(T, h)
                for j in range(1, r):
                    v = val(e[j], h)
                    assert v == ap_formula(r, j, k), (h, b, r, j, v)
                    assert v <= h - (1 << k) < h
                    worst[h] = max(worst[h], v)
                    total += 1
        # ground state: b odd, r = h gives section 57's h - 2^{v2 j}
        e = esym(list(range(h)), h)
        for j in range(1, h):
            assert val(e[j], h) == h - (1 << v2(j))
    for h in (16, 32):
        n = 2 * h
        for _ in range(200):
            a, b = rng.randrange(n), rng.randrange(1, n)
            k = v2(b)
            N = n >> k
            if N < 4:
                continue
            r = rng.randint(2, N // 2)
            T = [(a + b * i) % n for i in range(r)]
            e = esym(T, h)
            for j in range(1, r):
                assert val(e[j], h) == ap_formula(r, j, k)
                total += 1
    print(f"(C) AP closed form v = 2^k sum 2^(i-1) c_i on {total} records, 0 failures; "
          f"max v by h: {worst} (all < h: depth 0)")


# ---------------------------------------------------------------- (D) deep records are off-AP
def is_ap(T, n):
    """T (as residues) is an arithmetic progression a + b[0,r) mod n for some a, b."""
    S = set(T)
    r = len(S)
    if r <= 2:
        return True
    for a in S:
        for b in range(1, n):
            if all((a + b * i) % n in S for i in range(r)):
                return True
    return False


def check_D():
    h, n = 8, 16
    deep = 0
    for signs in product((0, 1, 2), repeat=h):
        T = [u + h * (s - 1) for u, s in enumerate(signs) if s]
        if len(T) < 2:
            continue
        T = [x % n for x in T]
        e = esym(T, h)
        for j in range(1, len(T)):
            v = val(e[j], h)
            if v >= h:
                deep += 1
                assert not is_ap(T, n), T
    assert deep == 256, deep
    W = [2, 6, 11, 12, 13, 16, 21, 23]
    assert pair_free(W, 16) and val(esym(W, 16)[4], 16) >= 28 and not is_ap(W, 32)
    print(f"(D) h = 8 exhaustive: {deep} depth-1 records, all on non-AP sets; "
          f"G(16) witness (v >= 28) is not an AP")


# ---------------------------------------------------------------- (E) cyclotomic hypothesis
_CYC = {}


def pdiv(P, Q):
    """exact division in Z[q] (Q monic); returns quotient or None."""
    P = P[:]
    dq = len(Q) - 1
    if len(P) - 1 < dq:
        return None
    out = [0] * (len(P) - dq)
    for i in range(len(P) - 1, dq - 1, -1):
        c = P[i]
        if c:
            out[i - dq] = c
            for t in range(dq + 1):
                P[i - dq + t] -= c * Q[t]
    return out if not any(P[:dq]) else None


def cyclo(d):
    if d not in _CYC:
        P = [-1] + [0] * (d - 1) + [1]
        for e in range(1, d):
            if d % e == 0:
                P = pdiv(P, cyclo(e))
        _CYC[d] = P
    return _CYC[d]


def phi(d):
    return sum(1 for x in range(1, d + 1) if gcd(x, d) == 1)


_DS = [d for d in range(1, 400) if phi(d) <= 60]


def is_cyclotomic_product(P):
    while P and P[0] == 0:
        P = P[1:]
    while P and P[-1] == 0:
        P = P[:-1]
    if abs(P[0]) != 1 or abs(P[-1]) != 1:
        return False
    rev = P[::-1]
    if rev != P and rev != [-c for c in P]:
        return False                         # cyclotomic products are (anti)reciprocal
    for d in _DS:
        if len(P) == 1:
            break
        Q = cyclo(d)
        while len(P) >= len(Q):
            R = pdiv(P, Q)
            if R is None:
                break
            P = R
    return len(P) == 1


def check_E():
    h, n = 8, 16
    sets = all_cyc = one_cyc = 0
    sporadic = []
    for signs in product((0, 1, 2), repeat=h):
        T = sorted((u + h * (s - 1)) % n for u, s in enumerate(signs) if s)
        if len(T) < 3:
            continue
        sets += 1
        flags = [is_cyclotomic_product(poly_esym_int(T, j)) for j in range(1, len(T))]
        int_ap = len(set(T[i + 1] - T[i] for i in range(len(T) - 1))) == 1
        if int_ap:
            assert all(flags), T                 # q-binomial theorem
        if all(flags):
            all_cyc += 1
            if not int_ap:
                sporadic.append(T)
        if any(flags):
            one_cyc += 1
    # the only non-AP sets with every layer cyclotomic: translates of {0,2,3,4,6}
    assert all([x - T[0] for x in T] == [0, 2, 3, 4, 6] for T in sporadic), sporadic
    for T in sporadic:                           # and none of them is deep
        e = esym(T, h)
        assert all(val(e[j], h) < h for j in range(1, len(T)))
    print(f"(E) h = 8: {sets} pair-free sets |T| >= 3; every layer cyclotomic on {all_cyc} "
          f"= {all_cyc - len(sporadic)} integer APs + {len(sporadic)} translates of {{0,2,3,4,6}} "
          f"(none deep); at least one cyclotomic interior layer on {one_cyc}")
    return sets, all_cyc, one_cyc


def main():
    rng = random.Random(20261002)
    check_A()
    check_B(rng)
    check_C(rng)
    check_D()
    sets, all_cyc, one_cyc = check_E()
    assert (sets, all_cyc, one_cyc) == EXPECT_E, (sets, all_cyc, one_cyc)
    print("all asserts pass.  The prize is not proved.")


EXPECT_E = (6432, 136, 934)

if __name__ == "__main__":
    main()
