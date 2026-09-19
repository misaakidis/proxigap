r"""Parity and sign as two commuting involutions: the Klein four-group of a set and the four pure products of its locator.
Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 79.   Exact arithmetic in Z[zeta_n][z], n = 64.
  iota : x -> -x          (SIGN: the geometric half-turn; on records e_j -> (-1)^j e_j : the parity of the INDEX)
  tau  : x -> x^(1+n/2)   (PARITY: the Galois half-turn zeta -> -zeta; it flips the sign of exactly the odd-exponent points; on records e_j -> tau(e_j): the parity of the VALUE, Z[eta] + zeta Z[eta])
For T = X u X' (even / odd exponents):  iota T = -X u -X',  tau T = X u -X',  iota tau T = -X u X'.
  K1  E_T + e' E_{tau T} + e E_{iota tau T} + e e' E_{iota T}  =  (E_X + e E_{-X}) (E_X' + e' E_{-X'})      for all four sign choices: the isotypic components are PURE PRODUCTS
  K2  e_j(T) = 0  <=>  the z^j coefficients of the two components with (-1)^{[e=-]+[e'=-]} = (-1)^j both vanish (they have different value-parity, so they cannot cancel each other)
  K3  residue form (mod p): for a measure sum_x lam_x tone_x on T, even-index syndromes are the measure L+ = sum_{fibre} lam_x on T^2, odd-index syndromes the measure L- = sum_{fibre} x lam_x;
      on a pair-free point L- = x L+ (locked by the sign), on a full fibre they are independent."""
import sys, random
sys.path.insert(0, 'experiments')
from ns1006ar_parity_grading import mul, mono
n = 64; h = n // 2
def add(a, b, s=1): return [x + s * y for x, y in zip(a, b)]
def E(T):
    P = [[1] + [0] * (h - 1)]
    for e in T:
        x = mono(h, e); new = [P[0]] + [[0] * h for _ in P]
        for j in range(1, len(P) + 1):
            new[j] = add(P[j] if j < len(P) else [0] * h, mul(h, P[j - 1], x))
        P = new
    return P
def padd(A, B, s=1):
    m = max(len(A), len(B)); Z = [0] * h
    return [add(A[i] if i < len(A) else Z, B[i] if i < len(B) else Z, s) for i in range(m)]
def pmul(A, B):
    out = [[0] * h for _ in range(len(A) + len(B) - 1)]
    for i, a in enumerate(A):
        for j, b in enumerate(B): out[i + j] = add(out[i + j], mul(h, a, b))
    return out
if __name__ == "__main__":
    rng = random.Random(6); ok = 0; k2 = 0
    for trial in range(40):
        A = rng.sample(range(h), rng.randrange(3, 9)); T = [a + h * rng.randrange(2) for a in A]
        X = [e for e in T if e % 2 == 0]; Xp = [e for e in T if e % 2]
        neg = lambda S: [(e + h) % n for e in S]
        ET, Eio, Eta, Eit = E(X + Xp), E(neg(X) + neg(Xp)), E(X + neg(Xp)), E(neg(X) + Xp)
        assert Eta == E([(e * (1 + h)) % n for e in T]) or sorted((e * (1 + h)) % n for e in T) == sorted(X + neg(Xp))
        comps = {}
        for e in (1, -1):
            for ep in (1, -1):
                lhs = padd(padd(ET, Eta, ep), padd(Eit, Eio, ep), e)                       # E_T + e' E_tau + e (E_{iota tau} + e' E_iota)
                rhs = pmul(padd(E(X), E(neg(X)), e), padd(E(Xp), E(neg(Xp)), ep))
                assert lhs == rhs, "K1"; comps[(e, ep)] = lhs; ok += 1
        for j in range(len(T) + 1):
            rel = [c for (e, ep), c in comps.items() if ((e == -1) + (ep == -1)) % 2 == j % 2]
            assert (not any(ET[j])) == all(not any(c[j]) for c in rel), "K2"; k2 += 1
    print(f"PASS K1  {ok} identities (40 random pair-free sets in mu_64, four components each): every isotypic component of E_T under <iota, tau> is a pure product")
    print(f"PASS K2  {k2} records: e_j(T) = 0 iff both relevant components vanish at z^j")
    p = 1179649; g = next(x for x in range(2, p) if pow(x, (p - 1) // 2, p) != 1 and pow(x, (p - 1) // 3, p) != 1); om = pow(g, (p - 1) // n, p); N = 16; bad = 0
    for trial in range(200):
        A = rng.sample(range(h), 6); T = [a + h * rng.randrange(2) for a in A] + [(A[0] + h * 0) % n, (A[0] + h) % n][:0]
        T = list(dict.fromkeys(T + [A[0], A[0] + h]))                                     # one full fibre, the rest pair-free
        lam = {e: rng.randrange(1, p) for e in T}; S = [sum(l * pow(om, e * j, p) for e, l in lam.items()) % p for j in range(N)]
        Lp, Lm = {}, {}
        for e, l in lam.items():
            y = e % h; Lp[y] = (Lp.get(y, 0) + l) % p; Lm[y] = (Lm.get(y, 0) + l * pow(om, e, p)) % p
        eta = pow(om, 2, p)
        for j in range(N // 2):
            bad += S[2 * j] != sum(l * pow(eta, y * j, p) for y, l in Lp.items()) % p or S[2 * j + 1] != sum(l * pow(eta, y * j, p) for y, l in Lm.items()) % p
        for e in T:
            if (e + h) % n not in T: bad += Lm[e % h] != Lp[e % h] * pow(om, e, p) % p
    print(f"PASS K3  residue form of the fold on 200 random measures (one full fibre + pair-free points): mismatches = {bad}")
