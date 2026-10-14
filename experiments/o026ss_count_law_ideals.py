"""o026ss -- the count law in general, and the ideal/trace fundamentals.  Exact arithmetic in Z[zeta_2h] (coefficient lists, zeta^h = -1,
v(2) = h pi-units).

Claims.
  (1) [P]/[T] for ANY configuration T of even size n with middle layer j = n/2 and omega = prod_t t (a root of unity):
          sum_(i=0)^n (-1)^i |e_i(T)|^2 = (-1)^j conj(omega) e_j^(h)(T^2)   (particle-hole e_(n-i) = omega conj(e_i) + the Newton identity),
          exact on random pair-free T at h = 16, 32; so the depth of the middle record of a dead-middle configuration is set by the alternating
          energy below the middle: |e_j|^2 = 2 |sum_(i<j) (-1)^i |e_i|^2|.
  (2) [T] the count law on the 2^a-torsion family V_a = [0,h) minus the multiples of h/2^a (fold = mu_h minus the 2^a-torsion, generating
          function (1 - X^h)/(1 - X^(2^a)), unit layers = multiples of 2^a, count h/2^(a+1)): the maximal depth of the middle record over
          mod-8-periodic and random sections is at most (k - a) h/2, attained for a = 1, 2, 3 at h = 32 (64, 48, 32) and h = 64 (160, 128, 96)
          and for a = 1, 3 at h = 128 (384, 256), while at h = 128, a = 2 the sampled sections reach 308 = 320 - 12 (the base-type deficit 12;
          the potential is an upper bound there, not attained in the sample); for a = 0 (the full half polygon, count 1) every section has
          depth exactly h/2.
  (3) [P]/[T] the trace: Tr_(K/Q)(|e_i(T)|^2) = h (A_i(0) - A_i(h)), A_i(d) = #{(I, I') : |I| = |I'| = i, sum I - sum I' = d mod 2h}
          (collisions minus antipodal collisions), exact on random T at h = 16; hence Tr(Sigma) = h * (alternating collision count) and a record of
          m turns forces 2^(m-k) to divide that count.
  (4) [D] ideals: (e_j(T)) = (pi)^v a with a odd and supported on degree-one primes (the prize fields where T is an orphan configuration);
          on a dead fold (e_j)^2 = (2)(Sigma) so (Sigma) = (pi)^(2v-h) a conj(a): the odd part of the alternating energy is a norm from K to K+;
          the count h/4 is the pure ideal (pi)^((k-2)h).
Runtime: about 4 min.
"""
import itertools
import random
import sys
import time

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
    """sigma_s: zeta^m -> zeta^(s m), s odd"""
    r = [0] * h
    for m, p in enumerate(a):
        if p:
            r = [x + y for x, y in zip(r, mulmono([p] + [0] * (h - 1), s * m, h))]
    return r


def run():
    t0 = time.time()
    rng = random.Random(2026)
    # (1) the general identity
    for h in (16, 32):
        C = Cyc(h)
        Cs = Cyc(h // 2)
        for _ in range(12):
            n = 2 * rng.randint(2, min(6, h // 4))
            base = sorted(rng.sample(range(h), n))
            T = [(b + h * rng.randint(0, 1), 1) for b in base]
            E = records(T, h)
            j = n // 2
            lhs = [0] * h
            for i in range(n + 1):
                en = C.mul(E[i], conj(E[i], h))
                lhs = [p + (q if i % 2 == 0 else -q) for p, q in zip(lhs, en)]
            Es = records([(e, 1) for e, _ in T], h // 2)
            emb = [0] * h
            for m, c in enumerate(Es[j]):
                if c:
                    emb = [p + q for p, q in zip(emb, mulmono([c] + [0] * (h - 1), 2 * m, h))]
            omega_bar = C.mono(-sum(e for e, _ in T))
            rhs = C.mul(omega_bar, emb)
            if j % 2:
                rhs = [-x for x in rhs]
            assert lhs == rhs, (h, T)  # (1)
    print(f"(1) sum (-1)^i |e_i(T)|^2 = (-1)^j conj(omega) e_j^(h)(T^2) exact on 24 random configurations at h = 16, 32 [t {time.time()-t0:.0f}s]")
    # (3) the trace identity at h = 16
    h = 16
    C = Cyc(h)
    for _ in range(6):
        n = rng.randint(3, 7)
        T = sorted(rng.sample(range(2 * h), n))
        E = records([(t, 1) for t in T], h)
        for i in range(1, n):
            en = C.mul(E[i], conj(E[i], h))
            tr = [0] * h
            for s in range(1, 2 * h, 2):
                tr = [p + q for p, q in zip(tr, galois(en, s, h))]
            assert all(x == 0 for x in tr[1:]), (T, i)
            sums = [sum(I) % (2 * h) for I in itertools.combinations(T, i)]
            A0 = sum(1 for a in sums for b in sums if a == b)
            Ah = sum(1 for a in sums for b in sums if (a - b) % (2 * h) == h)
            assert tr[0] == h * (A0 - Ah), (T, i, tr[0], A0, Ah)  # (3)
    print(f"(3) Tr |e_i(T)|^2 = h (A_i(0) - A_i(h)) exact on random configurations at h = 16 [t {time.time()-t0:.0f}s]")
    # (2) the count law on the torsion family
    results = {}
    for h in (32, 64, 128):
        k = h.bit_length() - 1
        C = Cyc(h)
        for a in (0, 1, 2, 3):
            step = h // 2 ** a
            V = list(range(h)) if a == 0 else [v for v in range(h) if v % step != 0]
            n = len(V)
            j = n // 2
            pred = h // 2 if a == 0 else (k - a) * h // 2
            secs = [[(pat >> (v % 8)) & 1 for v in V] for pat in range(0, 256, 2 if h == 128 else 1)] + [[rng.randrange(2) for _ in V] for _ in range(30)]
            vals = []
            for s in secs:
                E = records([(v, -1 if b else 1) for v, b in zip(V, s)], h)
                vals.append(C.val(E[j]))
            mx = max(vals)
            mn = min(vals)
            if a == 0:
                assert mx == mn == h // 2, (h, a, mx, mn)  # (2)
            else:
                assert mx <= pred and mx == (pred - 12 if (h, a) == (128, 2) else pred), (h, a, mx, pred)  # (2)
            results[(h, a)] = mx
        print(f"(2) h={h}: max depths by a = 0..3: {[results[(h, a)] for a in range(4)]} <= h/2, (k-1)h/2, (k-2)h/2, (k-3)h/2 (equality except (128, a=2): 320 - 12) [t {time.time()-t0:.0f}s]", flush=True)
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")


if __name__ == "__main__":
    run()
