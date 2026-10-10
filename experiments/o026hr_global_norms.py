"""o026hr -- the certificate as a global object: exact norms, 2-units, odd accidents, and the product formula (framework section 77).

Claims.
  (1) [P]/[T] Norm_{Q(zeta_2n)/Q}(G) = +-2^{v(G)} * (odd), with v_2(Norm G) = v(G) exactly (the prime above 2 is totally ramified with residue degree 1).
          Computed as the product of the 2n/2 Galois conjugates in Z[zeta_2n]: all 1792 five-point and 1024 seven-point configurations at level 32.
  (2) [T] the certificate is a 2-unit (odd part 1) for 752 of the 1792 five-point configurations at level 32 and for 48 of the 1024 seven-point
          ones; at level 64, 14 of 60 five-point samples.  When it is, G/(2 Vand(eta)) is a global unit and v(G) = log_2 prod_sigma |sigma G| exactly.
  (3) [T] the odd primes dividing Norm(G) at level 32 (conductor 64) are 3, 7, 23 and primes p = +-1 mod 16; each enters with exponent a multiple
          of 2f, f the residue degree of p in Q(zeta_64), i.e. the odd part is a product of squared norms of prime ideals of Q(zeta_32) (G lies in
          Z[zeta_n]); the exponent is exactly 2f, a single prime ideal to the first power, in most cases (all but the f = 2 primes 97, 33 mod 64 and a
          few others).  Accidents at odd primes concentrate on primes of small residue degree.
  (4) [P]/[T] the product formula  log_2 prod_sigma |sigma G| = v(G) + sum_p v_p(G) log_2 N(p): the 2-adic depth is the archimedean size minus the
          odd accidents.  Since odd accidents occur (e.g. 223^8 ~ 2^62 at level 32 with v(G) = 140 = floor + 16), the archimedean product is not
          bounded by 2^{floor + c}: the prize bound is not an archimedean statement, and the budget theorem (toolkit section 29) is this identity
          with the odd accidents dropped.
  (5) [T] when the norm product M~ = -N(q_1)N(q~2)/zeta_{n/2} is a 2-adic square (the split case) it is essentially never a square in the number
          field Q(zeta_{n/2}): a quadratic non-residue at some degree-one prime in 1024/1024 cases at level 32 and 37/38 at level 64 (eight primes
          each).  Hence y = sqrt(M~) generates a quadratic extension split at 2 and T^2 = -d N_{F(y)/F}(D - y): the certificate squared is a global
          relative norm, and the excess is how well the anti-certificate D approximates the 2-adic root y of a global non-square.
  (6) [P] (sections 65, 66, 71) the ramified half of "two Pell angles cannot agree beyond 2n + c digits": if M~ is not a 2-adic square the
          agreement depth n + excess is at most 2n - 12.  The split half is open.
Runtime: about 1 min.
"""
import itertools
import random
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026gv_fold_plane_angle import pell_coords, sigma  # noqa: E402
from o026gw_square_class import is_square, to_K  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1
SMALL = [p for p in range(3, 20000) if all(p % q for q in range(2, int(p ** 0.5) + 1))]


def galois(C, v, a):
    out = [0] * C.n
    for e, c in enumerate(v):
        if c:
            out = C.add(out, C.scal(c, C.mono(a * e)))
    return out


def norm(C, v):
    prod = C.mono(0)
    for a in range(1, 2 * C.n, 2):
        prod = C.mul(prod, galois(C, v, a))
    assert all(c == 0 for c in prod[1:])
    return prod[0]


def odd_part(Nm):
    a = abs(Nm)
    v = v2(a)
    odd = a >> v
    fac, r = {}, odd
    for p in SMALL:
        while r % p == 0:
            fac[p] = fac.get(p, 0) + 1
            r //= p
    return v, odd, fac, r


def order_mod(p, m):
    k, x = 1, p % m
    while x != 1:
        x = x * p % m
        k += 1
    return k


def claims_1234():
    n = 32
    C = Cyc(n)
    units = {5: 0, 7: 0}
    total = {5: 0, 7: 0}
    primes = set()
    example = None
    for N in (5, 7):
        for ks in itertools.combinations(range(1, 64, 4), N):
            if len({k % n for k in ks}) < N:
                continue
            G = C.G(list(ks))
            v, odd, fac, r = odd_part(norm(C, G))
            assert v == C.val(G), ks
            total[N] += 1
            units[N] += odd == 1
            for p, e in fac.items():
                primes.add(p)
                assert e % (2 * order_mod(p, 64)) == 0, (ks, p, e)
                assert p in (3, 7, 23) or p % 16 in (1, 15), (ks, p)
            if N == 7 and 223 in fac and example is None:
                example = (ks, v, fac)
    assert units == {5: 752, 7: 48} and total == {5: 1792, 7: 1024}, (units, total)
    return units, sorted(primes), example


def claim_2_level64():
    C = Cyc(64)
    rng = random.Random(77)
    done = cnt = 0
    while done < 60:
        ks = sorted(rng.sample(range(1, 128, 4), 5))
        if len({k % 64 for k in ks}) < 5:
            continue
        done += 1
        cnt += odd_part(norm(C, C.G(list(ks))))[1] == 1
    assert cnt == 14, cnt
    return cnt


def legendre(a, p):
    a %= p
    return 0 if a == 0 else (1 if pow(a, (p - 1) // 2, p) == 1 else -1)


def claim_5():
    out = {}
    for n, N, nsamp, seed in ((32, 5, None, 1), (64, 7, 150, 4)):
        C, CK = Cyc(n), Cyc(n // 4)
        m = n // 2
        primes = [p for p in SMALL if p % m == 1][:8]
        roots = {}
        for p in primes:
            for g in range(2, p):
                x = pow(g, (p - 1) // m, p)
                if all(pow(x, m // q, p) != 1 for q in (2,)) and pow(x, m, p) == 1:
                    roots[p] = x
                    break
        rng = random.Random(seed)
        allc = [ks for ks in itertools.combinations(range(1, 2 * n, 4), N) if len({k % n for k in ks}) == N]
        sample = allc if nsamp is None else rng.sample(allc, nsamp)
        split = nonres = 0
        for ks in sample:
            q1, q2 = pell_coords(C, ks)
            q2t = C.add(q2, C.scal(N - 1, q1))
            M = C.scal(-1, C.mul(C.mul(C.mul(q1, sigma(C, q1)), C.mul(q2t, sigma(C, q2t))), C.mono(-4)))
            MK = to_K(C, M)
            if not is_square(CK, MK):
                continue
            split += 1
            if any(legendre(sum(c * pow(roots[p], j, p) for j, c in enumerate(MK)), p) == -1 for p in primes):
                nonres += 1
        out[(n, N)] = (split, nonres)
    assert out[(32, 5)] == (1024, 1024), out
    return out


if __name__ == "__main__":
    import time

    t0 = time.time()
    units, primes, example = claims_1234()
    print(f"(1)-(4) level 32: v_2(Norm G) = v(G); 2-units: {units} of (1792, 1024); odd primes {primes} with exponent 2f; example {example}")
    print(f"(2) level 64, five points: {claim_2_level64()} of 60 are 2-units")
    print(f"(5) split cases that are quadratic non-residues at some degree-one prime (split, non-residue): {claim_5()}")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
