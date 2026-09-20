"""O026de -- THE INDUCTION CARRIES THE POINTWISE STABILISER OF THE PENCIL  [P + T].

Lane G, round 17 (G29).  Machine-checks the structural half of the symmetry induction that G28 item 7
asked for, plus the rate table.  Claims asserted below, in order:

 (S) THEOREM S -- only the POINTWISE stabiliser drops the rank.  The certificate system
     lam_gamma(A) = lam_gamma(B) = lam_gamma(YB) = 0 has rank 3 generically.  Write H_pt for the subgroup of
     D_{n'} acting by a SCALAR on the pencil <lam_U, lam_W>.  If both generators lie in the SAME
     sigma-eigenspace the rank drops to 1 (G28's twists).  If they lie in OPPOSITE eigenspaces the line is
     still stable but sigma sends gamma -> -gamma: a free involution on the bad set, which DIVIDES the census.
     Asserted: sigma^*(lam_U + g lam_W) = eta^{m'} (lam_U - g lam_W) in the opposite-eigenspace case.

 (C) THE TRICHOTOMY IS FORCED.  H_pt needs an eigenspace of dim >= 2 inside F[Y]_{<=m'} (d = m'+1).
     (b) reflection sigma: G -> Y^{m'} G(eta^2/Y) has sigma^2 = eta^{2m'} id, and for m' odd BOTH eigenspaces
         have dim exactly (m'+1)/2 >= 2 -- reflections are ALWAYS admissible;
     (c) rotation r_a is diagonal with eigenvalues a^j, so an eigenvector is supported on one residue class
         mod ord(a): dim >= 2 <=> ord(a) <= (m'+1)/2.  That is the comb.  Regime (c) IS the comb lines.
     (a) everything else: H_pt = 1, first moment binom(2n',2m')/q^2 (2^-258.17 at n' = 128, rate 1/2).
     So item 7's list (a)/(b)/(c) is complete: there is no fourth regime.

 (D) LEMMA D -- the descent.  z -> z^2 is compatible with D_{n'}: r_a -> r_{a^2}, s_c -> s_{c^2}, giving a
     surjection p: D_{n'} ->> D_{n'/2} with kernel {1, zeta}, zeta: z -> -z the antipodal rotation -- exactly
     what the fold kills.  REFLECTION TYPE IS PRESERVED: s_c is vertex-type (axis through a label) iff c is a
     square in mu_{n'} iff c^2 is a square in mu_{n'/2}.  eta^2 generates mu_{n'}, hence is a NON-square, so the
     pi-pencil's reflection is edge-type at EVERY octave -- h free mirror classes all the way down, no
     degenerate mirror pair (z = -eta/z would need z^2 = -eta = eta^{n'+1}, a generator, not a square).

 (K) G28's closed form reproduced: K = [t^{m'}]{ (1/4)(1+3t+t^2)^h - (1/4)(1-t+t^2)^h - h t (1+t+t^2)^{h-1} },
     C_1 = binom(n'-1, m'-1).  At n' = 128, rate 1/2: C_1 = 2^123.13 and K_1 = 0.8 K = 2^142.59 (G28 item 8: 2^142.6).

 (R) THE RATE THEOREM [T, conditional on G28's key-vs-value conjecture].  Against B = eps* |F| = 2^126.86
     (n = 2^20, |F| = 2^254.9, eps* = 2^-128) the reflection stratum is OVER budget at rho = 1/2 only:
        rho = 1/2  : n' = 128 -> 2^142.91  OVER (16 bits);  first fits at n' = 64  (rung a ~ 16384)
        rho = 1/4  : n' = 128 -> 2^115.23  under
        rho = 1/8  : n' = 128 -> 2^76.08   under
        rho = 1/16 : n' = 128 -> 2^47.14   under
     Mechanism: both generating functions are PALINDROMIC, so at rate 1/2 (alpha = m'/h = 1) both saddles sit at
     t = 1 and the per-class ratio is exactly F_refl(1)/F_base(1) = 5/4, the maximum; off rate 1/2 the saddle
     moves and the ratio decays to 1.177, 1.096, 1.050.

FENCE.  (S), (C), (D) count no gamma and are independent of G28's distinctness conjecture.  (K) and (R) count
KEYS, and inherit item 8's [C]: keys-vs-values is exact only at n' <= 16 and sampled at n' = 32.  At n' = 8 keys
are known to exceed values heavily (lane C's ns1011 runs at (32,16,5): 18746 certificates on 15599 distinct
directrix lines carrying 16 parameters).  The decisive check -- distinct-gamma count of the explicit family at
(64,32,3), prediction ~ 2.6 C_1 ~ 7e8 -- has not been run.  THE PRIZE IS NOT PROVED.

Run: python3 experiments/o026de_symmetry_induction.py   (~2 s, stdlib only)"""
from math import comb, log2
from fractions import Fraction

# ---------- (S), (C), (D): the pencil, its reflection, and the descent, over a finite field ----------

def pencil_checks(q, nprime, mprime, g):
    """q prime with mu_{2n'} < F_q^*, g a generator.  Returns nothing; asserts (S), (C), (D)."""
    d = mprime + 1
    eta = pow(g, (q - 1) // (2 * nprime), q)
    assert pow(eta, nprime, q) == q - 1, "eta^{n'} = -1"
    assert mprime % 2 == 1, "m' odd (G28's standing hypothesis)"

    # sigma on coefficients: (sigma G)_i = g_{m'-i} eta^{2(m'-i)}
    S = [[0] * d for _ in range(d)]
    for i in range(d):
        S[i][mprime - i] = pow(eta, 2 * (mprime - i), q)
    S2 = [[sum(S[i][k] * S[k][j] for k in range(d)) % q for j in range(d)] for i in range(d)]
    scal = pow(eta, 2 * mprime, q)
    assert all(S2[i][j] == (scal if i == j else 0) for i in range(d) for j in range(d)), \
        "(C) sigma^2 = eta^{2m'} id -- sigma is projectively an involution"

    star = lambda lam: [sum(lam[i] * S[i][j] for i in range(d)) % q for j in range(d)]
    ev = pow(eta, mprime, q)
    lamU = [pow(eta, j, q) for j in range(d)]                                  # ev_eta
    lamW = [0] * d; lamW[0] = 1; lamW[mprime] = pow(eta, mprime, q)            # e_0 + eta^{m'} e_{m'}
    assert star(lamU) == [ev * x % q for x in lamU], "(S) lam_U is a sigma*-eigenvector, eigenvalue eta^{m'}"
    assert star(lamW) == [ev * x % q for x in lamW], "(S) lam_W is a sigma*-eigenvector, eigenvalue eta^{m'}"

    # (S) opposite eigenspaces => the symmetry acts on the line by gamma -> -gamma (free: census divides)
    lamWm = [(-x) % q for x in lamW]                                           # a (-eta^{m'})-eigenvector
    assert star(lamWm) == [ev * x % q for x in lamWm]
    # the genuine opposite-eigenspace pencil, built from the two eigenbases
    plus = [v for v in eigenbasis(S, d, ev, q)]
    minus = [v for v in eigenbasis(S, d, (q - ev) % q, q)]
    assert len(plus) == d // 2 and len(minus) == d // 2, \
        "(C) both sigma*-eigenspaces have dim (m'+1)/2 -- reflections are always admissible"
    u, w = plus[0], minus[0]
    for gam in (1, 2, 3, 5):
        lg = [(u[j] + gam * w[j]) % q for j in range(d)]
        want = [ev * (u[j] - gam * w[j]) % q for j in range(d)]
        assert star(lg) == want, "(S) opposite eigenspaces: sigma acts on the line by gamma -> -gamma"

    # (C) rotations: dim >= 2 <=> ord(a) <= (m'+1)/2
    w_ = pow(g, (q - 1) // nprime, q)
    for e in range(1, nprime):
        a = pow(w_, e, q)
        o = 1; x = a
        while x != 1:
            x = x * a % q; o += 1
        best = max(sum(1 for j in range(d) if j % o == r) for r in range(o))
        assert (best >= 2) == (o <= (mprime + 1) // 2), \
            "(C) rotation r_a admits a >=2-dim eigenspace iff ord(a) <= (m'+1)/2 -- the comb"

    # (D) descent p: D_{n'} ->> D_{n'/2}, kernel {1, zeta}; reflection type preserved
    mu = [pow(w_, j, q) for j in range(nprime)]
    sq = {pow(y, 2, q) for y in mu}
    ker = [y for y in mu if pow(y, 2, q) == 1]
    assert sorted(ker) == sorted([1, q - 1]), "(D) kernel of z -> z^2 on mu_{n'} is {1, -1} = <zeta>"
    half = [pow(pow(g, (q - 1) // (nprime // 2), q), j, q) for j in range(nprime // 2)]
    sqhalf = {pow(y, 2, q) for y in half}
    for c in mu:
        assert ((c in sq) == (pow(c, 2, q) in sqhalf)), \
            "(D) s_c is vertex-type at n' iff s_{c^2} is vertex-type at n'/2 -- reflection type descends"
    assert pow(eta, 2, q) not in sq, "(D) eta^2 generates mu_{n'}, so it is a NON-square: the pi-pencil is edge-type"
    assert (q - eta) not in {pow(z, 2, q) for z in [pow(g, (q - 1) // (2 * nprime) * j, q) for j in range(2 * nprime)]}, \
        "(D) -eta is not a square in mu_{2n'}: no mirror pair degenerates"


def eigenbasis(S, d, mu, q):
    """Basis of the mu-eigenspace of the TRANSPOSE of S (i.e. of sigma* on functionals)."""
    M = [[(S[j][i] - (mu if i == j else 0)) % q for j in range(d)] for i in range(d)]
    M = [r[:] for r in M]
    piv = []; rank = 0
    for c in range(d):
        p = next((r for r in range(rank, d) if M[r][c]), None)
        if p is None:
            continue
        M[rank], M[p] = M[p], M[rank]
        inv = pow(M[rank][c], q - 2, q)
        M[rank] = [x * inv % q for x in M[rank]]
        for r in range(d):
            if r != rank and M[r][c]:
                f = M[r][c]; M[r] = [(M[r][k] - f * M[rank][k]) % q for k in range(d)]
        piv.append(c); rank += 1
    free = [c for c in range(d) if c not in piv]
    basis = []
    for fc in free:
        v = [0] * d; v[fc] = 1
        for r, c in enumerate(piv):
            v[c] = (-M[r][fc]) % q
        basis.append(v)
    return basis


# ---------- (K), (R): the closed form and the rate table ----------

def polymul(a, b, cap):
    r = [0] * min(len(a) + len(b) - 1, cap + 1)
    for i, x in enumerate(a):
        if x == 0 or i > cap:
            continue
        for j, y in enumerate(b):
            if i + j > cap:
                break
            r[i + j] += x * y
    return r


def polypow(p, e, cap):
    r = [1]; b = p[:]
    while e:
        if e & 1:
            r = polymul(r, b, cap)
        b = polymul(b, b, cap); e >>= 1
    return r


def coeff(p, m):
    return p[m] if 0 <= m < len(p) else 0


def K(nprime, mprime):
    """G28 item 5: the number of twist KEYS (before the hole and existence factors)."""
    h = nprime // 2; cap = mprime
    return (Fraction(coeff(polypow([1, 3, 1], h, cap), mprime), 4)
            - Fraction(coeff(polypow([1, -1, 1], h, cap), mprime), 4)
            - h * coeff(polypow([1, 1, 1], h - 1, cap), mprime - 1))


def C1(nprime, mprime):
    return comb(nprime - 1, mprime - 1)


def saddle(F, dF, alpha):
    lo, hi = 1e-9, 1e9
    for _ in range(400):
        t = (lo * hi) ** .5
        lo, hi = (t, hi) if t * dF(t) / F(t) < alpha else (lo, t)
    t = (lo * hi) ** .5
    return F(t) / t ** alpha


def main():
    print("(S)(C)(D) pencil, reflection, descent:")
    for q, np_, mp_, g in ((17, 8, 3, 3), (97, 16, 7, 5)):
        pencil_checks(q, np_, mp_, g)
        print(f"    n'={np_:3d} m'={mp_:2d} over F_{q}: sigma^2 scalar, both generators eta^{{m'}}-eigenvectors, "
              f"eigenspace dims ({(mp_+1)//2},{(mp_+1)//2}), comb bound ord(a) <= {(mp_+1)//2}, "
              f"reflection type descends -- OK")

    print("(K) G28 item 8 reproduced at n' = 128, rate 1/2:")
    c, k = C1(128, 63), float(K(128, 63))
    print(f"    C_1 = 2^{log2(c):.2f}   K_1 = 0.8 K = 2^{log2(0.8*k):.2f}   K/C_1 = {k/c:.3e}")
    assert abs(log2(c) - 123.13) < 0.01, "(K) C_1 = 2^123.13"
    assert abs(log2(0.8 * k) - 142.59) < 0.02, "(K) K_1 = 2^142.6 (G28 item 8)"

    print("(R) the rate theorem, against B = 2^126.86:")
    B, n = 126.86, 2 ** 20
    over = {}
    for rho, want_ratio in ((0.5, 1.2500), (0.25, 1.1767), (0.125, 1.0964), (0.0625, 1.0496)):
        alpha = 2 * (1 - rho)
        vb = saddle(lambda t: (1 + t) ** 2, lambda t: 2 * (1 + t), alpha)
        vr = saddle(lambda t: 1 + 3 * t + t * t, lambda t: 3 + 2 * t, alpha)
        assert abs(vr / vb - want_ratio) < 1e-3, f"(R) per-class saddle ratio at rho={rho}"
        row = []
        for j in (7, 6, 5):
            npx = 2 ** j; mpx = int((1 - rho) * npx) - 1
            lk = log2(float(K(npx, mpx)))
            row.append((npx, lk, lk > B))
        over[rho] = row
        flag = "OVER" if row[0][2] else "under"
        print(f"    rho={rho:<7} per-class ratio {vr/vb:.4f}   n'=128: 2^{row[0][1]:.2f} {flag}   "
              f"n'=64: 2^{row[1][1]:.2f} {'OVER' if row[1][2] else 'under'}")
    assert over[0.5][0][2], "(R) rate 1/2 is OVER budget at n' = 128 (rung 8193)"
    assert not over[0.5][1][2], "(R) rate 1/2 first fits the budget at n' = 64 (rung ~ 16384)"
    for rho in (0.25, 0.125, 0.0625):
        assert not over[rho][0][2], f"(R) rate {rho} is UNDER budget already at n' = 128"
    assert abs(log2(float(K(128, 63))) - 142.91) < 0.02
    assert abs(log2(float(K(64, 31))) - 69.08) < 0.02

    print("(a) first moment for H_pt = 1, rate 1/2, |F| = 2^254.9:")
    fm = log2(comb(256, 126)) - 2 * 254.9
    print(f"    n'=128: binom(2n',2m')/q^2 = 2^{fm:.2f}")
    assert abs(fm + 258.17) < 0.02, "(a) first moment 2^-258.17 at n' = 128"

    print("\nThe reflection stratum costs an octave on the rho = 1/2 menu row and nothing on the other three.")
    print("Keys, not values: (K) and (R) inherit G28 item 8's [C].  THE PRIZE IS NOT PROVED.")


if __name__ == "__main__":
    main()
