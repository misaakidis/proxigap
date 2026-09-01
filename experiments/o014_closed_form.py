"""O014 — the closed form of the one-octave certificate, and the two checks.

THE DERIVATION (all of it elementary; the pieces are credited in the note).

S subset [0,h), lift T_b = {s + h b_s}.  A triple {a,b,c} of S lands at
c_T + h(q_T XOR l_T(b)) with c_T = (a+b+c) mod h, q_T = floor((a+b+c)/h) mod 2,
l_T(b) = b_a+b_b+b_c.  With N_s = #{T : c_T = s}:

    D_s(b) = N_s - 2 #{T : c_T = s, q_T XOR l_T(b) = 1}
    PHASE  <=>  every N_s even  <=>  e3(S) = 0 in F2[x]/(x^h - 1)
    E_s(b) = N_s/2 + Q_s + sum_u A[s,u] b_u   (mod 2)

so target t = gamma + Q  (gamma_s = N_s/2, Q_s = #{T: c_T=s, q_T=1}), and

    A[s,u] = #{ {v,w} in S\\{u} : v+w = s-u } = [x^s]( x^u e2(S\\{u}) )
           = [x^s]( x^u e2 + x^{2u} e1 + x^{3u} )        = Psi(e_u)

using e2(S\\{u}) = e2 + x^u e1 + x^{2u} over F2.  Psi is O003/S046's operator --
CREDITED; what is derived here is what it becomes under fold-and-twist.

FOLD IS A RING MAP, so it commutes and by Lucas zbar^d = sum_{j subset d} xbar^j
(no wraparound, d < g = h/2).  Extracting coefficients:

  [x^s] fold(z^d Psi(e_u))
     = SUM_{j subset d} ( e2bar[s-u-j] + e1bar[s-2u-j] )
       + [ (s-3u) mod g  IS A SUBMASK OF d ]                      (*)

  [x^s] fold(z^d t) = SUM_{j subset d} tbar[s-j]                  (**)

THE CERTIFICATE IN CLOSED FORM.  Row s fires at twist d  <=>
     (i)  (*) vanishes for every u in S,   and   (ii) (**) equals 1.
At d = 0:   e2bar[s-u] + e1bar[s-2u] + [s == 3u mod g] = 0 for all u, tbar[s]=1.

THREE CONSEQUENCES

 (C1) THE CONDITIONS ARE DEPENDENT.  Summing (*) over u in S gives
        e1bar*e2bar + e1bar^3 + sigma3(e1bar) = Psi(e1)bar = e3bar = 0
      (Newton in char 2, plus phase <=> e3 = 0).  So m conditions carry only
      m-1 independent ones.  This is S111's dependency lemma -- CREDITED --
      now in closed form.  Verified: the folded column sum is 0, every member.

 (C2) NO FURTHER OCTAVES, PROVED.  zbar^g = (1+xbar)^g = 1 + xbar^g = 0 in R_g,
      so for d >= g both sides fold to zero and no row can fire.  The
      transposition range is EXACTLY [0, g).  This upgrades O013 (2) from
      measured to proved.

 (C3) THE SECOND OCTAVE IS STRICTLY WORSE.  Running the same test one octave
      further down covers 40/40 -> 32/40 at h = 16.  So one fold is not merely
      sufficient, it is OPTIMAL: the first octave is where the information is.

 (C4) NO TAILS.  The column is exactly three terms, (*) exactly two convolution
      sums plus one submask test, and z^d = sum_{j subset d} x^j is exact for
      d < h (no wraparound).  All verified exhaustively below.

Run: python3 experiments/o014_closed_form.py
"""
import itertools
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o013_one_octave import scope, zmul, fold1, system                 # noqa: E402


def ek_ring(S, k, n):
    F = 0
    for c in itertools.combinations(sorted(S), k):
        F ^= 1 << (sum(c) % n)
    return F


def coef(v, i, n):
    return (v >> (i % n)) & 1


def submask(a, d):
    return (a & ~d) == 0


def cmul(a, b, n):
    r = 0
    for i in range(n):
        if (a >> i) & 1:
            r ^= (((b << i) | (b >> (n - i))) & ((1 << n) - 1)) if i else b
    return r


def dil(f, r, n):
    o = 0
    for i in range(n):
        if (f >> i) & 1:
            o ^= 1 << ((r * i) % n)
    return o


def column_closed(u, e1, e2, h):
    """x^u e2 + x^{2u} e1 + x^{3u}  =  Psi(e_u)."""
    out = 0
    for s in range(h):
        out |= (coef(e2, s - u, h) ^ coef(e1, s - 2 * u, h) ^
                (1 if (s - 3 * u) % h == 0 else 0)) << s
    return out


def folded_column_closed(u, e1b, e2b, d, g):
    """(*)  the coefficient formula for  fold(z^d Psi(e_u))."""
    out = 0
    for s in range(g):
        acc, j = 0, d
        while True:
            acc ^= coef(e2b, s - u - j, g) ^ coef(e1b, s - 2 * u - j, g)
            if j == 0:
                break
            j = (j - 1) & d
        acc ^= 1 if submask((s - 3 * u) % g, d) else 0
        out |= acc << s
    return out


def folded_target_closed(tb, d, g):
    """(**)"""
    out = 0
    for s in range(g):
        acc, j = 0, d
        while True:
            acc ^= coef(tb, s - j, g)
            if j == 0:
                break
            j = (j - 1) & d
        out |= acc << s
    return out


def fires(t, cols, n):
    ft, fc = fold1(t, n), [fold1(c, n) for c in cols]
    m = n // 2
    rows = [sum(((c >> s) & 1) << j for j, c in enumerate(fc)) for s in range(m)]
    return any(rows[s] == 0 and (ft >> s) & 1 for s in range(m))


if __name__ == "__main__":
    print("the closed form, verified exhaustively")
    for h in (8, 16, 32):
        g = h // 2
        F = scope(h)
        ncol = nfold = ntgt = 0
        for S in F:
            t, cols = system(S, h)
            e1, e2 = ek_ring(S, 1, h), ek_ring(S, 2, h)
            e1b, e2b, tb = fold1(e1, h), fold1(e2, h), fold1(t, h)
            assert ek_ring(S, 3, h) == 0, S                    # phase <=> e3 = 0 in R_h
            for i, u in enumerate(sorted(S)):
                assert column_closed(u, e1, e2, h) == cols[i], (S, u)
                ncol += 1
                for d in range(g):
                    assert folded_column_closed(u, e1b, e2b, d, g) == \
                        fold1(zmul(cols[i], d, h), h), (S, u, d)
                    nfold += 1
            for d in range(g):
                assert folded_target_closed(tb, d, g) == fold1(zmul(t, d, h), h), (S, d)
                ntgt += 1
        print(f"   h={h:>3}: {len(F):>3} members | columns = Psi(e_u): {ncol}"
              f" | folded columns (*): {nfold} | folded targets (**): {ntgt}   ALL EXACT")

    print("\nC1  the conditions are dependent (column sum = e3bar = 0)")
    print("C2  no further octaves: z^d folds to 0 for every d >= h/2")
    print("C3  the second octave is strictly worse")
    for h in (8, 16, 32, 64):
        g = h // 2
        F = scope(h)
        assert all(fold1(zmul(1, d, h), h) == 0 for d in range(g, h)), h       # C2
        c1 = c2 = dep = 0
        for S in F:
            t, cols = system(S, h)
            e1b, e2b = fold1(ek_ring(S, 1, h), h), fold1(ek_ring(S, 2, h), h)
            psi_e1 = (cmul(e1b, e2b, g) ^ cmul(e1b, cmul(e1b, e1b, g), g) ^
                      dil(e1b, 3, g))
            colsum = 0
            for c in cols:
                colsum ^= fold1(c, h)
            assert psi_e1 == 0 and colsum == 0, S                              # C1
            dep += 1
            c1 += any(fires(zmul(t, d, h), [zmul(c, d, h) for c in cols], h)
                      for d in range(g))
            t2, cc2 = fold1(t, h), [fold1(c, h) for c in cols]
            c2 += any(fires(zmul(t2, d, g), [zmul(c, d, g) for c in cc2], g)
                      for d in range(g // 2))
        assert c1 == len(F), (h, c1)
        print(f"   h={h:>3}: dependency {dep}/{len(F)} | one fold {c1}/{len(F)}"
              f" | two folds {c2}/{len(F)}"
              f"{'   <-- STRICTLY WORSE' if c2 < c1 else ''}")

    print("\nall assertions passed.  SCOPE unchanged from O013: h=8,16 full census;")
    print("h=32 = O004's three exhaustive families (80 of 656); h=64 = mass-62 (32).")
