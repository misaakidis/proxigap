"""o026st -- the signature move read at every place, and the fibre (sheet-cube) statistics.  Exact arithmetic in Z[zeta_2h] (coefficient lists,
zeta^h = -1, v(2) = h pi-units) and, for the field side, in F_p with p = 1 mod 2h.

Claims.
  (1) [P]/[T] norm of the record: N_(K/Q)(e_j(T_s)) = 2^(h/2) N_(K+/Q)(Sigma), Sigma = sum_(i<j) (-1)^i |e_i|^2 the alternating energy, for the rigid
          fold at the middle layer (K = Q(zeta_2h), K+ its real subfield): the odd primes of a record are the primes of the real norm of its energy.
  (2) [P]/[T] fibre averages are fold invariants (orthogonality of the Walsh characters chi_J on the sheet cube): for every configuration,
          E_s[e_a(T_s) e_b(T_s)] = [a = b] e_a^(h)(T^2) (the mean square of the list is the folded record) and E_s[e_j(T_s) e_j(T_s^-1)] = C(|T|, j)
          (the mean energy of the list is the number of j-subsets); exact over all 2^m sections of random configurations at h = 16.
  (3) [P]/[T] complement duality on the full polygon (E_D = 1 - X^2h): e_j(T) = (-1)^j h_j(D minus T) for j < 2h, the record of the agreement set is
          the complete symmetric function of the error set (a divided difference of x^(j+e-1) at the error positions); exact at h = 16.
  (4) [P]/[T] two errors: h_j({t1, t2}) = 0 iff (t1/t2)^(j+1) = 1: an orphan is an error pair on a sub-polygon of the layer's period; exact over all
          pairs and layers at h = 16.
  (5) [P]/[T] field side: for p = 1 mod 2h the orphan count over the sheet cube is 2^m - sum_s e_j(T_s)^(p-1) mod p (Fermat), a moment of the
          fibre, hence a universal polynomial in the folded records; checked against the direct count at h = 8, p = 17, 97.
  (6) [T] the deficit 12: the window self-interaction sum_(m+m' = h-2-4r, odd) W_m W_m'/(m m'), W_m = 2/(1 - zeta^m), has valuation 4h - 12 at
          h = 32, 64; removing the single extreme pair (1, h-3) leaves 3h - 2, and the extreme pair alone has 3h - 2: a tie between the
          window's first and last harmonics and its bulk, cancelling to 4h - 12 (the base's deficit 6 is its square root).
Runtime: a few seconds.
"""
import itertools
import random
import sys
import time
from math import comb, gcd

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402


def mulmono(a, e, h):
    e %= 2 * h
    sgn = 1
    if e >= h:
        e -= h
        sgn = -1
    r = [0] * h
    for i, p in enumerate(a):
        if p:
            q = i + e
            if q < h:
                r[q] += sgn * p
            else:
                r[q - h] -= sgn * p
    return r


def records(pts, h):
    E = [[0] * h]
    E[0][0] = 1
    for e, sg in pts:
        ee = e + (h if sg < 0 else 0)
        new = [row[:] for row in E] + [[0] * h]
        for q in range(len(E)):
            new[q + 1] = [p + r for p, r in zip(new[q + 1], mulmono(E[q], ee, h))]
        E = new
    return E


def conj(a, h):
    r = [0] * h
    for i, p in enumerate(a):
        if p:
            if i == 0:
                r[0] += p
            else:
                r[h - i] -= p
    return r


def galois(a, s, h):
    r = [0] * h
    for m, p in enumerate(a):
        if p:
            r = [x + y for x, y in zip(r, mulmono([p] + [0] * (h - 1), s * m, h))]
    return r


def run():
    t0 = time.time()
    rng = random.Random(2026)
    # (1) norm identity at h = 16, base and a random section
    h = 16
    C = Cyc(h)
    j = h // 2 - 1
    V = [v for v in range(h) if v not in (0, h // 2)]
    for s in ([0] * len(V), [rng.randrange(2) for _ in V]):
        E = records([(v, -1 if b else 1) for v, b in zip(V, s)], h)
        Sig = [0] * h
        for i in range(j):
            en = C.mul(E[i], conj(E[i], h))
            Sig = [p + (q if i % 2 == 0 else -q) for p, q in zip(Sig, en)]
        Nrec = [1] + [0] * (h - 1)
        for a in range(1, 2 * h, 2):
            Nrec = C.mul(Nrec, galois(E[j], a, h))
        Nsig = [1] + [0] * (h - 1)
        for a in range(1, h, 2):                   # one representative per conjugate pair: a and -a give the same value on K+
            Nsig = C.mul(Nsig, galois(Sig, a, h))
        assert all(x == 0 for x in Nrec[1:]) and all(x == 0 for x in Nsig[1:]) and Nrec[0] == 2 ** (h // 2) * Nsig[0], (s, Nrec[0], Nsig[0])  # (1)
    print(f"(1) N(e_j) = 2^(h/2) N+(Sigma) exact at h = 16 (base and a random section) [t {time.time()-t0:.0f}s]")
    # (2) fibre averages at h = 16, |T| = 7 and 8
    for n in (7, 8):
        base = sorted(rng.sample(range(h), n))
        T = [b + h * rng.randrange(2) for b in base]
        Es = records([(t, 1) for t in T], h // 2)      # folded records in Z[zeta_h]
        acc = {}
        accE = [0] * h
        jj = n // 2
        for pat in range(2 ** n):
            s = [(pat >> i) & 1 for i in range(n)]
            E = records([(t, -1 if b else 1) for t, b in zip(T, s)], h)
            Einv = records([(-t, -1 if b else 1) for t, b in zip(T, s)], h)
            for a in range(n + 1):
                for b in range(a, n + 1):
                    acc[(a, b)] = C.add(acc.get((a, b), [0] * h), C.mul(E[a], E[b]))
            accE = C.add(accE, C.mul(E[jj], Einv[jj]))
        for (a, b), v in acc.items():
            if a != b:
                assert all(x == 0 for x in v), (a, b)
            else:
                emb = [0] * h
                for m, c in enumerate(Es[a]):
                    if c:
                        emb = C.add(emb, [c * x for x in C.mono(2 * m)])
                assert v == [2 ** n * x for x in emb], (a,)  # (2) mean square = fold
        assert accE == [2 ** n * comb(n, jj)] + [0] * (h - 1), accE[:3]  # (2) mean energy = binomial
    print(f"(2) E_s[e_a e_b] = [a=b] e_a(T^2) and E_s[e_j e_j^inv] = C(n, j) exact over all sections, n = 7, 8 at h = 16 [t {time.time()-t0:.0f}s]")
    # (3) complement duality and (4) two errors at h = 16
    D = list(range(2 * h))
    for _ in range(5):
        T = sorted(rng.sample(D, rng.randint(3, 2 * h - 3)))
        Ecomp = [t for t in D if t not in T]
        E = records([(t, 1) for t in T], h)
        # h_j(Ecomp): coefficients of prod 1/(1 - t X)
        H = [[0] * h for _ in range(len(T) + 1)]
        H[0][0] = 1
        for t in Ecomp:
            for q in range(1, len(T) + 1):
                H[q] = C.add(H[q], mulmono(H[q - 1], t, h))
        for q in range(len(T) + 1):
            assert E[q] == ([x if q % 2 == 0 else -x for x in H[q]]), (q,)  # (3)
    for a, b in itertools.combinations(range(2 * h), 2):
        for q in range(1, 2 * h):
            hq = [0] * h
            for i in range(q + 1):
                hq = C.add(hq, C.mono(a * i + b * (q - i)))
            assert (all(x == 0 for x in hq)) == (((a - b) * (q + 1)) % (2 * h) == 0), (a, b, q)  # (4)
    print(f"(3) e_j(T) = (-1)^j h_j(D minus T) exact; (4) h_j({{t1,t2}}) = 0 iff (t1/t2)^(j+1) = 1, all pairs and layers at h = 16 [t {time.time()-t0:.0f}s]")
    # (5) field side at h = 8 (2h = 16), p = 17 and 97
    h8 = 8
    for p in (17, 97):
        g = next(x for x in range(2, p) if pow(x, (p - 1) // 2, p) != 1 and all(pow(x, (p - 1) // q, p) != 1 for q in range(2, p) if (p - 1) % q == 0 and all(q % r for r in range(2, q))))
        om = pow(g, (p - 1) // (2 * h8), p)        # primitive 2h-th root of unity in F_p
        assert pow(om, h8, p) == p - 1
        base = sorted(rng.sample(range(h8), 6))
        T = [b + h8 * rng.randrange(2) for b in base]
        n = len(T)
        jj = 3
        direct = 0
        moment = 0
        for pat in range(2 ** n):
            pts = [(pow(om, t, p) * (p - 1 if (pat >> i) & 1 else 1)) % p for i, t in enumerate(T)]
            e = [1] + [0] * n
            for x in pts:
                for q in range(n, 0, -1):
                    e[q] = (e[q] + x * e[q - 1]) % p
            direct += (e[jj] == 0)
            moment = (moment + pow(e[jj], p - 1, p)) % p
        assert direct % p == (2 ** n - moment) % p, (p, direct, moment)  # (5)
    print(f"(5) orphan count = 2^m - sum_s e_j^(p-1) mod p at h = 8, p = 17, 97 [t {time.time()-t0:.0f}s]")
    # (6) the deficit 12 in the window self-interaction at h = 32, 64
    for h2 in (32, 64):
        C2 = Cyc(h2)
        odd = list(range(1, h2, 2))
        L = 1
        for u in odd:
            L = L * u // gcd(L, u)
        W = {}
        for u in odd:
            w = [0] * h2
            for v in range(h2):
                w = C2.add(w, C2.mono(u * v))
            W[u] = C2.scal(L // u, w)
        exps = [h2 - 2 - 4 * r for r in range(h2 // 4)]

        def ww(pred):
            acc = [0] * h2
            for s2 in exps:
                for m in odd:
                    mp = s2 - m
                    if mp > 0 and mp % 2 and pred(m, mp):
                        acc = C2.add(acc, C2.mul(W[m], W[mp]))
            return acc

        full = C2.val(ww(lambda m, mp: True))
        bulk = C2.val(ww(lambda m, mp: {m, mp} != {1, h2 - 3}))
        extreme = C2.val(ww(lambda m, mp: {m, mp} == {1, h2 - 3}))
        assert (full, bulk, extreme) == (4 * h2 - 12, 3 * h2 - 2, 3 * h2 - 2), (h2, full, bulk, extreme)  # (6)
    print(f"(6) window self-interaction: full 4h-12, bulk 3h-2, extreme pair (1, h-3) 3h-2, at h = 32, 64 [t {time.time()-t0:.0f}s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")


if __name__ == "__main__":
    run()
