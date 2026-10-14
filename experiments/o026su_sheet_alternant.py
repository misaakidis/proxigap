"""o026su -- the orphan equation at the middle layer is the sheet-twisted alternant, i.e. a residue balance between the two sheets.
For an error set E = {t_1..t_e} on the polygon mu_2h (e even), the agreement set's middle record is h_j(E), j = h - e/2, and with V the
Vandermonde and eps_i = t_i^h the sheet signs,

    h_j(E) V(E) = det[ t_i^(h+e/2-1), t_i^(e-2), ..., t_i, 1 ] = det[ eps_i t_i^(e/2-1), t_i^(e-2), ..., 1 ] = -2 det[ [t_i odd] t_i^(e/2-1), t_i^(e-2), ..., 1 ]

and in residue form (Lagrange: h_j(E) = sum_t Res_t x^(j+e-1)/Lambda_E(x), with sum of all residues of x^(e/2-1)/Lambda_E zero since e/2-1 < e-1)

    h_j(E) = 2 sum_(t on the even sheet) Res_(x=t) x^(e/2-1) / prod_(k in E) (x - t_k) :

the middle record is twice the residue sum of x^(e/2-1)/Lambda_E over one sheet, and an orphan at the middle layer is a configuration whose
residues balance between the sheets.  NOTE: these are small error sets (e << h), i.e. agreement sets far from pair-free; the lane's (K1)
concerns e >= h.  Claims:
  (1) [P]/[T] the alternant identity (exact in Z[zeta_2h], e = 4, 6, h = 16, 32) and the residue identity (F_p, p = 97, 193, random E, e = 4, 6).
  (2) [P]/[T] one-sheet error sets vanish identically (first column zero or proportional; equivalently h_j(E) is h-periodic in j and
          h_(h-m) = h_(-m) = 0 for 0 < m < e); a set with exactly one error on a sheet never vanishes (a single residue t^(e/2-1)/... is nonzero).
  (3) [P]/[T] e = 4: beyond one-sheet sets, the exact middle-layer orphans are the multiplicative parallelograms t1 t2 = t3 t4 with {t1,t2} on
          one sheet and {t3,t4} on the other (the divided difference [t3,t4] x/((x-t1)(x-t2)) = 0 reduces to t3 t4 = t1 t2); the same relation
          with a mixed pairing does not vanish; random mixed non-parallelogram sets never vanish (exact, h = 16, 32).
  (4) [T] at p the middle-layer orphans are ALL of this exact kind: exhaustive at h = 16, e = 4, F_97: the 1120 one-sheet triples each have a
          full coset (h - 3) of completions, every mixed triple has at most one (the parallelogram point t1 t2/t3 when it is new), mean 0.933 --
          far above the random density 1/p; at h = 32, F_193 (sampled) the same for e = 4, 5; away from the middle layer the counts are at the
          random density and rise to 2..5 per subset.  The Weil-free bound: on each sheet the equation has degree <= e-2 in any one error, so
          at most 2(e-2) completions per (e-1)-subset at every prime for mixed-sheet sets.
Runtime: a few seconds.
"""
import itertools
import random
import sys
import time
from math import comb

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402


def det_cyc(C, M):
    """determinant of a matrix of Cyc elements by Laplace expansion (small sizes)"""
    n = len(M)
    if n == 1:
        return M[0][0]
    acc = [0] * C.n
    for c in range(n):
        minor = [row[:c] + row[c + 1:] for row in M[1:]]
        term = C.mul(M[0][c], det_cyc(C, minor))
        acc = C.add(acc, term if c % 2 == 0 else C.scal(-1, term))
    return acc


def run():
    t0 = time.time()
    rng = random.Random(2026)
    # (1) the identity in Z[zeta]
    for h in (16, 32):
        C = Cyc(h)
        for e in (4, 6):
            j = h - e // 2
            for _ in range(6):
                idx = sorted(rng.sample(range(2 * h), e))
                # h_j(E) via generating function
                H = [C.mono(0)] + [[0] * h for _ in range(j)]
                for a in idx:
                    for q in range(1, j + 1):
                        H[q] = C.add(H[q], C.mul(C.mono(a), H[q - 1]))
                V = C.mono(0)
                for x, y in itertools.combinations(idx, 2):
                    V = C.mul(V, C.sub(C.mono(x), C.mono(y)))
                lhs = C.mul(H[j], V)
                M1 = [[C.mono(a * (h + e // 2 - 1))] + [C.mono(a * k) for k in range(e - 2, -1, -1)] for a in idx]
                M2 = [[C.scal(-2 if a % 2 else 0, C.mono(a * (e // 2 - 1)))] + [C.mono(a * k) for k in range(e - 2, -1, -1)] for a in idx]
                assert lhs == det_cyc(C, M1) == det_cyc(C, M2), (h, e, idx)  # (1)
    print(f"(1) h_j V = sheet-twisted alternant, exact for e = 4, 6 at h = 16, 32 [t {time.time()-t0:.0f}s]")
    # residue identity in F_p and the parallelogram criterion exactly in Z[zeta]
    for h, pp in ((16, 97), (32, 193)):
        N = 2 * h
        gg = next(x for x in range(2, pp) if all(pow(x, (pp - 1) // q, pp) != 1 for q in (2, 3)))
        omg = pow(gg, (pp - 1) // N, pp)
        pts = [pow(omg, a, pp) for a in range(N)]
        for e in (4, 6):
            j = h - e // 2
            for _ in range(20):
                idx = rng.sample(range(N), e)
                E = [pts[a] for a in idx]
                c = [1] + [0] * j
                for x in E:
                    for q in range(1, j + 1):
                        c[q] = (c[q] + x * c[q - 1]) % pp
                res = 0
                for a, x in zip(idx, E):
                    if a % 2 == 0:
                        den = 1
                        for y in E:
                            if y != x:
                                den = den * (x - y) % pp
                        res = (res + pow(x, e // 2 - 1, pp) * pow(den, pp - 2, pp)) % pp
                assert c[j] == 2 * res % pp, (h, e, idx)  # (1) residue identity
        C = Cyc(h)

        def vanishes(idx, j):
            H = [C.mono(0)] + [[0] * h for _ in range(j)]
            for a in idx:
                for q in range(1, j + 1):
                    H[q] = C.add(H[q], C.mul(C.mono(a), H[q - 1]))
            return all(x == 0 for x in H[j])

        good = bad = 0
        for _ in range(60):
            a, b = rng.sample(range(0, N, 2), 2)
            c0 = rng.randrange(1, N, 2)
            d = (a + b - c0) % N
            if d == c0:
                continue
            assert vanishes([a, b, c0, d], h - 2), (h, a, b, c0, d)  # (3) same-sheet pairing vanishes
            good += 1
            a2, c2 = rng.sample(range(0, N, 2), 2)
            b2 = rng.randrange(1, N, 2)
            d2 = (a2 + b2 - c2) % N          # pairs an even with an odd
            if d2 in (a2, b2, c2):
                continue
            bad += vanishes([a2, b2, c2, d2], h - 2)
        assert good >= 50 and bad == 0, (h, good, bad)  # (3)
        for _ in range(60):
            idx = rng.sample(range(N), 4)
            if len({x % 2 for x in idx}) == 1:
                continue
            if any((idx[i] + idx[k] - idx[l] - idx[m]) % N == 0 for i, k, l, m in itertools.permutations(range(4))):
                continue
            assert not vanishes(idx, h - 2), (h, idx)  # (3) no other exact orphans
        assert vanishes(sorted(rng.sample(range(0, N, 2), 4)), h - 2) and not vanishes(sorted(rng.sample(range(0, N, 2), 3)) + [rng.randrange(1, N, 2)], h - 2)  # (2)
    print(f"residue identity (F_97, F_193) and the parallelogram criterion (exact) hold [t {time.time()-t0:.0f}s]")
    # (2), (3) exhaustive at h = 16, e = 4 over F_97
    h, N, p = 16, 32, 97
    g = next(x for x in range(2, p) if all(pow(x, (p - 1) // q, p) != 1 for q in (2, 3)))
    om = pow(g, (p - 1) // N, p)
    assert pow(om, h, p) == p - 1
    pts = [pow(om, a, p) for a in range(N)]

    def hj(E, j):
        c = [1] + [0] * j
        for t in E:
            for q in range(1, j + 1):
                c[q] = (c[q] + t * c[q - 1]) % p
        return c[j]

    j = h - 2
    full, mixed_max, mixed_total, mixed_n = 0, 0, 0, 0
    for trip in itertools.combinations(range(N), 3):
        cnt = sum(1 for a in range(N) if a not in trip and hj([pts[x] for x in trip] + [pts[a]], j) == 0)
        onesheet = len({x % 2 for x in trip}) == 1
        if onesheet:
            assert cnt == h - 3, (trip, cnt)  # (2): a full coset of completions
            full += 1
        else:
            mixed_max = max(mixed_max, cnt)
            mixed_total += cnt
            mixed_n += 1
    assert full == 2 * comb(h, 3) == 1120 and mixed_max <= 1 and mixed_n == comb(N, 3) - 1120 and mixed_total / mixed_n > 0.9, (full, mixed_max, mixed_n, mixed_total)  # (2), (4)
    print(f"(2)/(3) h = 16, e = 4, F_97: one-sheet triples {full} each with a full coset; mixed triples {mixed_n}, max completions {mixed_max}, "
          f"mean {mixed_total/mixed_n:.3f} (1/p density {(N-3)/p:.3f}) [t {time.time()-t0:.0f}s]")
    # (3), (4) sampled at h = 32, F_193
    h, N, p = 32, 64, 193
    g = next(x for x in range(2, p) if all(pow(x, (p - 1) // q, p) != 1 for q in (2, 3)))
    om = pow(g, (p - 1) // N, p)
    assert pow(om, h, p) == p - 1
    pts = [pow(om, a, p) for a in range(N)]
    out = {}
    for e, j in ((4, h - 2), (5, h - 2), (4, 16), (4, 5)):
        subs = list(itertools.combinations(range(N), e - 1))
        subs = rng.sample(subs, 1500)
        mx_mixed, mx_all = 0, 0
        for sub in subs:
            cnt = sum(1 for a in range(N) if a not in sub and hj([pts[x] for x in sub] + [pts[a]], j) == 0)
            mx_all = max(mx_all, cnt)
            if len({x % 2 for x in sub}) > 1:
                mx_mixed = max(mx_mixed, cnt)
        out[(e, j)] = (mx_mixed, mx_all)
    assert out[(4, h - 2)][0] <= 1 and out[(5, h - 2)][0] <= 1 and out[(4, h - 2)][1] == h - 3 and out[(4, 16)][1] >= 2, out  # (3), (4)
    print(f"(3)/(4) h = 32, F_193 (max completions: mixed-sheet, all): {out}  [t {time.time()-t0:.0f}s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")


if __name__ == "__main__":
    run()
