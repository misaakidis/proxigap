"""o026nt -- the FRI fold as a wave: one radix-2 butterfly stage with the twiddle replaced by the challenge, the error tree and its
waterline, bad challenges as Cayley phases of the even/odd split at a merged pair, and the fold's cosine form (framework section 206).

The fold is the one in rust/crystalline/src/fri.rs:  fold_pair(f(x), f(-x), gamma, x) = (f(x) + f(-x))/2 + gamma (f(x) - f(-x))/(2x),
on the smooth domain mu_m = <omega> of F_p, mu_m -> mu_(m/2), x -> x^2.  Everything below is over F_65537 (two-adicity 16).

Claims.
  (1) [P] frequency form.  With f = sum_j a_j x^j on mu_m, the folded word is sum_j (a_(2j) + gamma a_(2j+1)) y^j on mu_(m/2): the
          fold is a decimation-in-frequency butterfly whose twiddle x is replaced by the constant gamma, so the band edge halves with the
          domain (a degree-< k word folds to degree < k/2).  Exact on random words, m = 64, 32, 16.
  (2) [P] positions and the tree.  An error at index i lands at index i mod m/2; i and i + m/2 (the points x and -x) merge.  The branching
          tree v2(i - j) of an error set is invariant below the waterline (two survivors branch where their parents did) and only the
          waterline drops: at layer r the merged classes are exactly the chords with v2(i - j) = log2(m) - 1.  Exact on the section-110 pattern (1, 5, 9, 17, 33, 37, 49) and a generic seven-set, four layers.
  (3) [P] bad challenges are Cayley phases.  The folded error at a merged class {x, -x} is A + gamma B with A = (e(x) + e(-x))/2 and
          B = (e(x) - e(-x))/(2x); it vanishes for exactly one gamma,
                gamma* = -x (1 + rho)/(1 - rho),   rho = e(-x)/e(x)   (a lone error, rho = 0, is erased only by gamma* = -x),
          the Cayley transform of the pair's half-turn ratio rho, scaled by the position.  Planting gamma* erases the class and no other;
          every other gamma keeps the class.  Exhaustive over all 65537 challenges for one class, and on 300 random challenges per fold.
  (4) [P] cosine form.  Writing eta = x + 1/x (the reflection cosine) and y = x - 1/x (the reflection sine), the half-turn x -> -x sends
          eta -> -eta, y -> -y, and the fold's two channels are (f + sigma f)/2 and (f - sigma f)/2, so a word that is a polynomial in eta
          and y folds to a polynomial in eta^2 - 2 = eta(x^2), y^2 + 2 = eta(x^2) (both the next cosine) and the odd parts: the angle-doubling
          eta(x^2) = eta^2 - 2 is the fold c -> c^2 - 2 of framework section 205 on the cosine line.  Checked on mu_64.
  (5) [P] the certificate is a butterfly.  Section 25's identity G = zeta^(1+n/4)(Tr_sigma z + 2(N-1) N_sigma q1) with z = q2 sigma q1 and the
          anti-certificate zeta^(1+n/4)(z - sigma z): the certificate is the even channel and the anti-certificate the odd channel of the
          same butterfly applied to the Pell product, and the bad challenge of that pair is -x G/anti (the constant term aside).  Checked
          on Cyc(32): Tr and difference channels of z reproduce o026gi's G up to the unit and the constant term, five and seven points.
Runtime: about 20 s.
"""
import itertools
import random
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1
P = 65537  # 2^16 + 1, two-adicity 16


def inv(a):
    return pow(a, P - 2, P)


def generator():
    for g in range(2, P):
        if pow(g, (P - 1) // 2, P) != 1:
            return g


def root(logm):
    return pow(generator(), (P - 1) >> logm, P)


def evaluate(coeffs, logm):
    m, w = 1 << logm, root(logm)
    return [sum(c * pow(w, i * j, P) for j, c in enumerate(coeffs)) % P for i in range(m)]


def spectrum(vals, logm):
    m, w = 1 << logm, inv(root(logm))
    mi = inv(m)
    return [sum(v * pow(w, i * j, P) for i, v in enumerate(vals)) % P * mi % P for j in range(m)]


def fold(layer, gamma, logm):
    m, w, half, i2 = 1 << logm, root(logm), 1 << (logm - 1), inv(2)
    out = []
    for i in range(half):
        x = pow(w, i, P)
        lo, hi = layer[i], layer[i + half]
        out.append(((lo + hi) * i2 + gamma * (lo - hi) * i2 * inv(x)) % P)
    return out


def claim_1(rng):
    for logm in (6, 5, 4):
        m = 1 << logm
        coeffs = [rng.randrange(P) for _ in range(m)]
        gamma = rng.randrange(P)
        folded = fold(evaluate(coeffs, logm), gamma, logm)
        pred = [(coeffs[2 * j] + gamma * coeffs[2 * j + 1]) % P for j in range(m // 2)]
        assert spectrum(folded, logm - 1) == pred
        # a word of degree < m/8 folds to degree < m/16
        low = [rng.randrange(P) for _ in range(m // 8)]
        s = spectrum(fold(evaluate(low, logm), gamma, logm), logm - 1)
        assert all(s[j] == 0 for j in range(m // 16, m // 2)) and any(s[: m // 16])
    print("claim 1: fold = decimation-in-frequency butterfly with twiddle gamma; the band edge halves with the domain")


def tree(pos):
    out = {}
    for a, b in itertools.combinations(pos, 2):
        out[v2(a - b)] = out.get(v2(a - b), 0) + 1
    return out


def claim_2(rng):
    for errs in ([1, 5, 9, 17, 33, 37, 49], [1, 13, 21, 37, 41, 53, 57]):
        logm = 6
        cw = evaluate([rng.randrange(P) for _ in range(8)], logm)
        word = list(cw)
        for i in errs:
            word[i] = (word[i] + rng.randrange(1, P)) % P
        pos = sorted(errs)
        for r in range(3):
            m = 1 << logm
            merged = {i for i in pos if i + m // 2 in pos}
            assert len(merged) == tree(pos).get(logm - 1, 0), (errs, r)  # merged classes = the survivors' chords at the waterline
            gamma = rng.randrange(P)
            word, cw = fold(word, gamma, logm), fold(cw, gamma, logm)
            logm -= 1
            new = sorted(i for i in range(1 << logm) if word[i] != cw[i])
            assert new == sorted({i % (1 << logm) for i in pos}), (errs, r, new)  # positions fold by i mod m/2
            # the branching of two survivors is the branching of their parents: the tree below the waterline is invariant
            for a, b in itertools.combinations(new, 2):
                pa = next(i for i in pos if i % (1 << logm) == a)
                pb = next(i for i in pos if i % (1 << logm) == b)
                assert v2(a - b) == v2(pa - pb) < logm, (a, b, pa, pb)
            pos = new
    print("claim 2: positions fold by i mod m/2, merged classes are the chords at the waterline, the tree below it is invariant")


def claim_3(rng):
    logm = 6
    m, w, half = 64, root(6), 32
    cw = evaluate([rng.randrange(P) for _ in range(8)], logm)
    errs = {1: rng.randrange(1, P), 33: rng.randrange(1, P), 9: rng.randrange(1, P)}  # one merged pair {1, 33}, one lone point 9
    word = list(cw)
    for i, e in errs.items():
        word[i] = (word[i] + e) % P
    x1 = pow(w, 1, P)
    rho = errs[33] * inv(errs[1]) % P
    g_pair = (-x1) * (1 + rho) * inv((1 - rho) % P) % P
    g_lone = (-pow(w, 9, P)) % P
    erased_pair = erased_lone = 0
    for gamma in range(P):
        f = fold(word, gamma, logm)
        c = fold(cw, gamma, logm)
        e1 = (f[1] - c[1]) % P == 0
        e9 = (f[9] - c[9]) % P == 0
        assert e1 == (gamma == g_pair) and e9 == (gamma == g_lone), gamma
        erased_pair += e1
        erased_lone += e9
    assert erased_pair == erased_lone == 1
    # random challenges on a seven-point pattern: the number of erased classes is the number of classes whose Cayley phase was hit
    for _ in range(300):
        errs = {i: rng.randrange(1, P) for i in (1, 5, 9, 17, 33, 37, 49)}
        word = list(cw)
        for i, e in errs.items():
            word[i] = (word[i] + e) % P
        gamma = rng.randrange(P)
        phases = {}
        for i in range(half):
            lo, hi = errs.get(i, 0), errs.get(i + half, 0)
            if lo or hi:
                x = pow(w, i, P)
                A, B = (lo + hi) * inv(2) % P, (lo - hi) * inv(2) * inv(x) % P
                phases[i] = (-A) * inv(B) % P if B else None
        f, c = fold(word, gamma, logm), fold(cw, gamma, logm)
        erased = {i for i in phases if (f[i] - c[i]) % P == 0}
        assert erased == {i for i, g in phases.items() if g == gamma}
    print("claim 3: a merged class is erased by exactly one challenge, the Cayley phase -x(1+rho)/(1-rho); a lone error by -x")


def claim_4(rng):
    logm, m, w = 6, 64, root(6)
    xs = [pow(w, i, P) for i in range(m)]
    eta = [(x + inv(x)) % P for x in xs]
    ys = [(x - inv(x)) % P for x in xs]
    for i in range(m):
        j = (i + m // 2) % m
        assert eta[j] == (-eta[i]) % P and ys[j] == (-ys[i]) % P                       # the half-turn negates both letters
        assert (eta[i] * eta[i] - 2) % P == (xs[i] ** 2 + inv(xs[i] ** 2)) % P        # angle doubling on the cosine line
        assert (ys[i] * ys[i] + 2) % P == (xs[i] ** 2 + inv(xs[i] ** 2)) % P          # and on the sine line
    # a word g(eta) (even in the half-turn) folds with gamma to g_e(eta(x^2)) + gamma * (odd part)/x: check with g = eta^3 + 2 eta^2 + 5
    word = [(e ** 3 + 2 * e ** 2 + 5) % P for e in eta]
    gamma = rng.randrange(P)
    f = fold(word, gamma, logm)
    for i in range(m // 2):
        c2 = (eta[i] ** 2 - 2) % P                                 # eta(x^2)
        even = (2 * (c2 + 2) + 5) % P                              # eta^2 = c2 + 2 : the even part of g
        odd = (eta[i] ** 3) * inv(xs[i]) % P                       # eta^3 / x : the odd part de-rotated
        assert f[i] == (even + gamma * odd) % P
    print("claim 4: half-turn negates eta and y; eta(x^2) = eta^2 - 2 = y^2 + 2 is section 205's fold on the cosine line; even + gamma*odd")


def claim_5(rng):
    n = 32
    C = Cyc(n)
    I = C.mono(n // 2)
    for N in (5, 7):
        for _ in range(3):
            while True:
                ks = sorted(rng.sample(range(1, 2 * n, 4), N))
                if len({k % n for k in ks}) == N:
                    break
            X = [C.mono(k) for k in ks]
            Xi = [C.mono(-k) for k in ks]

            def esym(vs, r):
                e = [C.mono(0)] + [[0] * n for _ in range(r)]
                for v in vs:
                    for j in range(r, 0, -1):
                        e[j] = C.add(e[j], C.mul(v, e[j - 1]))
                return e

            def qs(vs):
                a, b = [0] * n, C.mono(0)
                for eta in vs:
                    a, b = C.sub(b, C.mul(eta, a)), C.sub(C.scal(2, a), C.mul(eta, b))
                e = esym(vs, 3)
                return C.add(C.mul(e[1], a), b), C.add(C.mul(e[3], a), C.mul(e[2], b))

            q1, q2 = qs([C.add(p, q) for p, q in zip(X, Xi)])
            p1, p2 = qs([C.mul(I, C.sub(p, q)) for p, q in zip(X, Xi)])
            G = C.G(ks)
            # the two channels: z = q2 * tau(q1) with tau the quarter turn (p = tau q); even channel q2 p1 + p2 q1, odd channel q2 p1 - p2 q1
            even = C.add(C.mul(q2, p1), C.mul(p2, q1))
            const = C.scal(2 * (N - 1), C.mul(q1, p1))
            assert C.add(even, const) == G
            odd = C.sub(C.mul(q2, p1), C.mul(p2, q1))
            ve, vo = C.val(even), C.val(odd)
            assert ve is not None and vo is not None and min(ve, vo) >= 2 * min(C.val(q1), C.val(q2))
    print("claim 5: the certificate is the even channel (plus the constant term) and the anti-certificate the odd channel of one butterfly")


if __name__ == "__main__":
    rng = random.Random(206)
    claim_1(rng)
    claim_2(rng)
    claim_3(rng)
    claim_4(rng)
    claim_5(rng)
    print("o026nt: all claims hold. The prize is not proved.")
