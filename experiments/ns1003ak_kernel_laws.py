#!/usr/bin/env python3
"""
NS1003 section 67 -- the two remaining kernel laws of the section map are theorems, and the general
complement criterion for depth >= 1, machine-checked.

Setting (sections 63-64): A = Z[zeta_{2h}]/2 = F_2[u]/(u^h - 1) = F_2[z]/(z^h), u = 1 + z; the rigid fold
V = [0,h) \\ {0, h/2}, j = h/2 - 1; the section map wbar_v = u^v ebar_{j-1}(V \\ v).
  (G)  ground-state law:  ebar_l(H) has z-order exactly h - 2^{v_2(l)} for 0 < l < h  [shift invariance
       Ebar_H(uX) = Ebar_H(X) gives (1 + u^l) ebar_l(H) = 0, i.e. ebar_l(H) in z^{h - 2^{v_2 l}} A; the exact
       order is the q-binomial evaluation e_l(H) = zeta^{l(l-1)/2}[h,l]_zeta with [h-1,l-1]_zeta a unit].
  (1)  (1 + u^v X) E_{V\\v}(X) = E_H(X)/((1+X)(1+u^{h/2}X)) gives, at X^j,
       ebar_j(V\\v) + u^v ebar_{j-1}(V\\v) = R_H := sum_{l odd, 1<=l<=h/2-1} ebar_l(H), for every v.
  (R)  reflection:  wbar_{-v} = ebar_j(V\\v) (reciprocity), so wbar_v + wbar_{-v} = R_H = (h/4) z^{h-1} = 0 (h >= 8).
  (P)  pairing:  wbar_{h/2-a} = (1 + z^{h/2}) wbar_{-a} (translation by h/2), and wbar_a = z^{h/2-2}(1+z) mod z^{h/2}
       for odd a (from (1+u^{2a}) S_1(a) = z^{h/2}), so wbar_a + wbar_{h/2-a} = z^{h-2}(1+z) for every odd a.
  Hence rank L_V <= h/8 + 2, with equality measured (h = 32, 64).
  (C)  the complement criterion: for any fold-injective T with fold V and W = V^c, completing T to a full
       section S (E_S(X)E_S(-X) = 1 - X^{2h}, so ebar_i(S) in z^{h/2}A for 0 < i < h) gives
       ebar_j(T) = h_j(W) mod z^{h/2}, h_j(W) the j-multiset-sum distribution of W mod h, mod 2.
       So 2 | e_j(T) forces h_j(W) to be antipodally symmetric; for |W| = 2, W = {a,b}, this is
       v_2(j+1) + v_2(a-b) >= log2 h.
Validation only; the proofs are in the note.
"""
import sys, os, random, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ns1003y_ground_state import erec
from ns1003ah_shallow_term import make, order

def v2(x): return (x & -x).bit_length() - 1

def rank_f2(vectors):
    rows = [int(''.join(map(str, v)), 2) for v in vectors if any(v)]
    r = 0
    for bit in range(max((x.bit_length() for x in rows), default=0), 0, -1):
        piv = next((i for i in range(r, len(rows)) if rows[i] >> (bit - 1) & 1), None)
        if piv is None: continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for i in range(len(rows)):
            if i != r and rows[i] >> (bit - 1) & 1: rows[i] ^= rows[r]
        r += 1
    return r

def kernel_laws(h):
    to_z, zmul, add, upow = make(h)
    j = h // 2 - 1; V = [x for x in range(h) if x not in (0, h // 2)]
    eb = [to_z(c) for c in erec(list(range(h)), h)]
    # (G)
    for l in range(1, h):
        assert order(eb[l]) == h - 2 ** v2(l), (h, l, order(eb[l]))
    RH = [0] * h
    for l in range(1, h // 2, 2): RH = add(RH, eb[l])
    assert not any(RH), "R_H must vanish"
    W = {}
    for v in V:
        E = erec([x for x in V if x != v], h)
        ejm1, ej = to_z(E[j - 1]), to_z(E[j])
        W[v] = zmul(upow(v), ejm1)
        assert add(ej, zmul(upow(v), ejm1)) == RH, "identity (1)"          # (1)
    assert all(W[v] == W[(-v) % h] for v in V), "reflection"               # (R)
    one_zh2 = [1 if i in (0, h // 2) else 0 for i in range(h)]
    low = [0] * h; low[h // 2 - 2] = 1; low[h // 2 - 1] = 1
    C = [0] * h; C[h - 2] = 1; C[h - 1] = 1
    for a in V:
        assert W[(h // 2 - a) % h] == zmul(one_zh2, W[(-a) % h]), "translation law"
        if a % 2:
            assert W[a][:h // 2] == low[:h // 2], "low part of an odd class"
            assert add(W[a], W[(h // 2 - a) % h]) == C, "pairing constant"   # (P)
    rk = rank_f2([W[v] for v in V])
    assert rk <= h // 8 + 2, rk
    print(f"h = {h}: (G) orders h - 2^v2(l) for all l; R_H = 0; identity (1) on {len(V)} v; reflection; translation; "
          f"pairing constant z^(h-2)(1+z); rank L_V = {rk} (bound h/8+2 = {h // 8 + 2})", flush=True)
    return rk == h // 8 + 2

def hj_mod2(Wset, j, h):
    """coefficients of X^0..X^j of prod_{w in W} 1/(1+u^w X) in F_2[u]/(u^h-1): the multiset-sum distributions."""
    P = [[0] * h for _ in range(j + 1)]; P[0][0] = 1
    for w in Wset:
        Q = [[0] * h for _ in range(j + 1)]
        for d in range(j + 1):
            for k in range(d + 1):
                src = P[d - k]; sh = (w * k) % h
                for r in range(h):
                    if src[r]: Q[d][(r + sh) % h] ^= 1
        P = Q
    return P

def complement_criterion(h, wmax, sections, rng):
    to_z, zmul, add, upow = make(h)
    stats = {"tested": 0, "even": 0, "crit": 0}
    for w in range(1, wmax + 1):
        for Wset in itertools.combinations(range(h), w):
            V = [x for x in range(h) if x not in Wset]
            Hj = hj_mod2(Wset, len(V) - 1, h)
            crit = [all(Hj[jj][r] == Hj[jj][(r + h // 2) % h] for r in range(h)) for jj in range(len(V))]
            shallow = [to_z(Hj[jj])[:h // 2] for jj in range(len(V))]
            if w == 2:
                a, b = Wset
                for jj in range(1, len(V)):
                    assert crit[jj] == (v2(jj + 1) + v2((a - b) % h) >= h.bit_length() - 1), (Wset, jj)
            secs = [()] + [tuple(sorted(rng.sample(V, rng.randrange(1, len(V) + 1)))) for _ in range(sections)]
            for s in secs:
                T = [x + h if x in s else x for x in V]
                E = erec(T, h)
                for jj in range(1, len(V)):
                    stats["tested"] += 1
                    ez = to_z(E[jj])
                    assert ez[:h // 2] == shallow[jj], "ebar_j(T) = h_j(W) mod z^{h/2}"
                    if all(c % 2 == 0 for c in E[jj]):
                        stats["even"] += 1
                        assert crit[jj], "depth >= 1 without the complement criterion"
                    stats["crit"] += crit[jj]
    print(f"h = {h}, |W| <= {wmax}, {sections} random sections per fold: {stats['tested']} records; "
          f"ebar_j(T) = h_j(W) mod z^(h/2) always; {stats['even']} records with 2 | e_j, all satisfying the criterion "
          f"({stats['crit']} record slots satisfy it); |W| = 2 formula exact", flush=True)

if __name__ == "__main__":
    rng = random.Random(3)
    eq = [kernel_laws(h) for h in (8, 16, 32, 64)]
    assert eq[2] and eq[3], "rank equality at h = 32, 64"
    complement_criterion(16, 3, 4, rng)
    complement_criterion(32, 2, 3, rng)
    print("PASS: ground-state law, identity (1), reflection and pairing theorems, rank <= h/8+2 (= at 32, 64), "
          "the complement criterion and its |W| = 2 form")
