"""o026ra -- the four-moment form of the mod-2 certificate: section 204's 840 four-tuple terms collapse, by inclusion-exclusion in
characteristic 2, to a bilinear form in four global symmetric functions of the unit parts of the etas and four weighted moments; the first
digit of the lift law is its variation, explicit in seven global series; and the power sums are exponential sums in the atom unit u = 1 + T^4
whose coefficients are Lucas counts of the exponents' bits (framework section 220).

Derivation (all modulo 2, on the ray x_i = (1 + T)^(k_i)).  eta_i = x_i^(-1)(1 + x_i)^2 has order exactly 2 for a chiral point; write
eta_i = T^2 omega_i with omega_i a unit.  Section 204: d_p Q_N = eta_p^2 sum over ordered distinct triples (b, c, d) avoiding p of eta_c^3 eta_d^4
prod_(e not in pbcd) eta_e^2 = T^30 (prod omega)^2 F(p), F(p) = sum_(b,c,d) omega_b^(-2) omega_c omega_d^2.  Inclusion-exclusion over the
coincidences b = c, b = d, c = d (the triple coincidence carries the coefficient 2 and dies; |X| = N - 1 is even) gives, with P_m(p) the power
sums over the points other than p, F(p) = P_(-2) P_1 P_2 + P_(-1) P_2 + P_(-2) P_3 = P_(-1)^2 P_1^3 + P_(-1) P_1^2 + P_(-1)^2 P_3; and
P_m(p) = P_m + omega_p^m with P_m the global power sums.  Expanding in omega_p the cubic and inverse-linear coefficients cancel and

    Psi-bar = T^30 (prod omega)^2 [ K_0 M_0 + K_1 M_1 + K_2 M_2 + K_(-2) M_(-2) ],       M_r = sum_p x_p^(-1) omega_p^r,
    K_0 = P_(-1)^2 P_1^3 + P_1 + P_(-1) P_1^2 + P_(-1)^2 P_3,   K_1 = P_(-1)^2 P_1^2 + 1,   K_2 = P_(-1) (P_(-1) P_1 + 1),   K_(-2) = P_1^3 + P_3.

Lift of a (section 219): omega_a -> omega_a (1 + T^n), x_a^(-1) -> x_a^(-1)(1 + T^n) to first order; only odd power sums and even moments vary,
squares have zero variation, so the first digit is
    O_a = T^30 (prod omega)^2 [ (P_(-1)^2 P_1^2 w + w + P_1^2 w^(-1) + P_(-1)^2 w^3) M_0 + (P_(-1)^2 w + w^(-1)) M_2 + (P_1^2 w + w^3) M_(-2)
                                + x_a^(-1) (K_0 + K_2 w^2 + K_(-2) w^(-2)) ],   w = omega_a.
Exponential sums: with x_i = x u^(j_i), u = 1 + T^4, E = sum_i u^(j_i) = sum_t c_t T^(4t), c_t = #{i : bits(t) within bits(j_i)} mod 2 (Lucas),
and E^- = sum u^(-j_i), E_3^- = sum u^(-3 j_i): P_1 = T^(-2)(x E + x^(-1) E^-), M_0 = x^(-1) E^-, M_1 = T^(-2)(1 + x^(-2) (E^-)^2),
M_2 = T^(-4)(x E + x^(-3) E_3^-).

Claims.
  (1) [P] the four-moment form; [T] equal to the Lucas skeleton on the orbit (1, 5, 9, 17, 33, 37, 49) at 64, its lift (.., 113), and three
          random chiral 7-sets (320 coefficients).
  (2) [P] the variation formula; [T] O_a equals section 219's odd half P_a + C_a for all seven single lifts of the orbit.
  (3) [T] two-stage cancellation on the orbit: the power sums and moments are units, K_2 and K_(-2) have order 40 (P_(-1) P_1 = 1 and
          P_3 = P_1^3 to 40 digits: the seven units behave as one point to that depth), K_0 order 48, K_1 order 80, and the bilinear sum has
          order 134: tiers 40 -> 48 -> 80 -> 134 (plus 30 = 164).  On the three random sets the K orders are (32, 48, 24, 24), (48, 80, 40, 40), (32, 48, 24, 24): always (2m, 3m, m, m) for some m (m = 24, 40, 40 here).
  (4) [P] the exponential-sum forms; [T] on the orbit E = 1 + T^8 + T^32 + T^36 + T^48, the Lucas prediction for j = {0, 1, 2, 4, 8, 9, 12}.
Runtime: about 5 s.
"""
import random
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026qz_odd_half_closed_form import M, MASK, clmul, four_tuple_terms, inv, ord_t, skeleton, xor_all, xpow  # noqa: E402


def pw(a, e):
    if e < 0:
        a, e = inv(a), -e
    r = 1
    while e:
        if e & 1:
            r = clmul(r, a)
        a = clmul(a, a)
        e >>= 1
    return r


def four_moment(ks):
    N = len(ks)
    x = [xpow(k) for k in ks]
    xi = [xpow(-k) for k in ks]
    eta = [x[i] ^ xi[i] for i in range(N)]
    assert all(ord_t(e) == 2 for e in eta)
    om = [e >> 2 for e in eta]
    P = {m: xor_all(pw(o, m) for o in om) for m in (-1, 1, 3)}
    Mm = {r: xor_all(clmul(xi[i], pw(om[i], r)) for i in range(N)) for r in (0, 1, 2, -2)}
    Pm1, P1, P3 = P[-1], P[1], P[3]
    K0 = clmul(clmul(Pm1, Pm1), pw(P1, 3)) ^ P1 ^ clmul(Pm1, clmul(P1, P1)) ^ clmul(clmul(Pm1, Pm1), P3)
    K1 = clmul(clmul(Pm1, Pm1), clmul(P1, P1)) ^ 1
    K2 = clmul(Pm1, clmul(Pm1, P1) ^ 1)
    Km2 = pw(P1, 3) ^ P3
    S = clmul(K0, Mm[0]) ^ clmul(K1, Mm[1]) ^ clmul(K2, Mm[2]) ^ clmul(Km2, Mm[-2])
    prod = 1
    for o in om:
        prod = clmul(prod, o)
    res = (clmul(clmul(prod, prod), S) << 30) & MASK
    return res, dict(P=P, Mm=Mm, K=(K0, K1, K2, Km2), om=om, xi=xi, prod=prod, S=S)


def variation(d, a):
    P, Mm, (K0, K1, K2, Km2), om, xi, prod = d['P'], d['Mm'], d['K'], d['om'], d['xi'], d['prod']
    Pm1, P1 = P[-1], P[1]
    w, wi = om[a], inv(om[a])
    dK0 = clmul(clmul(clmul(Pm1, Pm1), clmul(P1, P1)), w) ^ w ^ clmul(clmul(P1, P1), wi) ^ clmul(clmul(Pm1, Pm1), pw(w, 3))
    dK2 = clmul(clmul(Pm1, Pm1), w) ^ wi
    dKm2 = clmul(clmul(P1, P1), w) ^ pw(w, 3)
    Oa = clmul(dK0, Mm[0]) ^ clmul(dK2, Mm[2]) ^ clmul(dKm2, Mm[-2]) ^ clmul(xi[a], K0 ^ clmul(K2, clmul(w, w)) ^ clmul(Km2, pw(w, -2)))
    return (clmul(clmul(prod, prod), Oa) << 30) & MASK


def run(n=64):
    base = [1, 5, 9, 17, 33, 37, 49]
    rng = random.Random(220)
    rand = [sorted(rng.sample(range(1, 2 * n, 4), 7)) for _ in range(3)]
    for ks in [base, base[:6] + [113]] + rand:
        res, d = four_moment(ks)
        assert res == skeleton(ks), ks
        assert all(ord_t(v) == 0 for v in d['P'].values()) and all(ord_t(v) == 0 for v in d['Mm'].values())
    res, d = four_moment(base)
    assert [ord_t(k) for k in d['K']] == [48, 80, 40, 40] and ord_t(d['S']) == 134 and ord_t(res) == 164
    korders = [tuple(ord_t(k) for k in four_moment(ks)[1]['K']) for ks in rand]
    parts = four_tuple_terms(base)
    for a in range(7):
        odd = xor_all(t for (p, b, c, dd), t in parts.items() if p == a or c == a)
        assert variation(d, a) == odd, a
    u, x, xinv = 1 | (1 << 4), xpow(1), xpow(-1)
    js = [(k - 1) // 4 for k in base]
    E = xor_all(pw(u, j) for j in js)
    Em = xor_all(pw(u, -j) for j in js)
    E3m = xor_all(pw(u, -3 * j) for j in js)
    assert sorted(i for i in range(M) if (E >> i) & 1) == [0, 8, 32, 36, 48]
    assert sorted(i for i in range(M) if (E >> i) & 1) == sorted(4 * t for t in range(64) if sum(1 for j in js if t & ~j == 0) % 2)
    mask = (1 << (M - 8)) - 1
    P1, Mm = d['P'][1], d['Mm']
    assert P1 & mask == ((clmul(x, E) ^ clmul(xinv, Em)) >> 2) & mask
    assert Mm[0] & mask == clmul(xinv, Em) & mask
    assert Mm[1] & mask == ((1 ^ clmul(clmul(xinv, xinv), clmul(Em, Em))) >> 2) & mask
    assert Mm[2] & mask == ((clmul(x, E) ^ clmul(pw(xinv, 3), E3m)) >> 4) & mask
    return korders


if __name__ == "__main__":
    t0 = time.time()
    k = run()
    print("(1)-(4) four-moment form = skeleton on five sets; variation = odd half on seven lifts; orbit K orders (48, 80, 40, 40), sum 134; random K orders", k, "; E = Lucas counts")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
