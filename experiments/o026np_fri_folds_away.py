"""o026np -- the binary state of a FRI and which error patterns fold away: the FRI fold drops the top bit of the domain index (the fold of
M28) and consumes the low bit of the coefficient index (r folds evaluate the multilinear extension at the challenges); an error class has one
bad challenge; and an error set can be erased completely by two folds with tuned values iff after merging at most two lone positions remain,
which is the seed structure: the section 110 orbit's positions fold away, a two-pair seed's do not (mod + fold plane note
MOD_FOLD_PLANE_20261011.md, section M29).

Toy field F_257 (2^8 | p - 1), generator 3.  Layer m: points omega^i (omega of order m), fold pair (i, i + m/2) = (x, -x); the fold of
crystalline/src/fri.rs: f'(x^2) = f_e(x^2) + gamma f_o(x^2).  After two folds an error in class y (positions k = y mod m/4) is
(1/4) sum e(x) (1 + g1/x)(1 + g2/x^2).

Claims.
  (1) [P] Domain: the fold maps index i to i mod m/2 (drops the top bit; fold partners differ only in it); coefficients: a'_j = a_2j + gamma
          a_(2j+1) consumes the low bit, so after r folds the coefficient vector is the multilinear extension
          sum_t a_t prod_{i in bits(t)} gamma_i.  Checked on a toy codeword (32 points, degree 8, three folds).
  (2) [P] One merged error class with values e(x), e(-x) is erased by exactly one challenge, gamma = -x (e(x) + e(-x))/(e(x) - e(-x)) (none
          if e(x) = e(-x)); a lone error at x only by gamma = -x.  So one challenge erases at most all paired classes plus one lone class.
  (3) [P] / [T] Two folds on mu_128: a class of >= 2 positions can be zeroed by tuning one value, a lone position x only on the lines
          g1 = -x or g2 = -x^2.  The orbit's positions (1, 5, 9, 17, 97, 37, 49) merge into three pairs and one lone point after two folds, and
          exactly 257 + 257 - 1 = 513 of the 66,049 challenge pairs erase all seven errors for tuned values (an explicit word folds to 0); a
          two-pair seed (9, 13, 29, 37, 45, 49, 61) keeps three lone points and no challenge pair erases it; a generic set likewise 0.
Runtime: about 2 s.  The prize is not proved.
"""
import collections
import random
import time

p = 257
inv = lambda a: pow(a, p - 2, p)
root = lambda m: pow(3, (p - 1) // m, p)


def evaluate(coeffs, xs):
    return [sum(c * pow(x, e, p) for e, c in enumerate(coeffs)) % p for x in xs]


def fold(layer, gamma):
    m = len(layer)
    h, om = m // 2, root(m)
    out = []
    for i in range(h):
        x = pow(om, i, p)
        lo, hi = layer[i], layer[i + h]
        out.append(((lo + hi) * inv(2) + gamma * (lo - hi) * inv(2) * inv(x)) % p)
    return out


if __name__ == "__main__":
    t0 = time.time()
    rng = random.Random(7)
    # (1) the two sides of the fold
    coeffs = [rng.randrange(p) for _ in range(8)]
    layer = evaluate(coeffs, [pow(root(32), i, p) for i in range(32)])
    gammas = [rng.randrange(p) for _ in range(3)]
    a = coeffs
    for g in gammas:
        layer = fold(layer, g)
        a = [(a[2 * j] + g * a[2 * j + 1]) % p for j in range(len(a) // 2)]
        assert layer == evaluate(a, [pow(root(len(layer)), i, p) for i in range(len(layer))])
    ml = sum(coeffs[t] * (gammas[0] if t & 1 else 1) * (gammas[1] if t & 2 else 1) * (gammas[2] if t & 4 else 1) for t in range(8)) % p
    assert a == [ml]
    print(f"(1) fold = drop the top domain bit and the low coefficient bit; three folds give the multilinear extension {ml} [{time.time() - t0:.0f} s]")
    # (2) the bad challenge of a merged class
    m = 32
    for _ in range(20):
        i = rng.randrange(m // 2)
        e = [0] * m
        e[i], e[i + m // 2] = rng.randrange(1, p), rng.randrange(1, p)
        if e[i] == e[i + m // 2]:
            continue
        x = pow(root(m), i, p)
        g = (-x * (e[i] + e[i + m // 2]) * inv(e[i] - e[i + m // 2])) % p
        assert fold(e, g)[i] == 0 and all(fold(e, h)[i] != 0 for h in range(p) if h != g)
    print(f"(2) a merged error class has exactly one erasing challenge [{time.time() - t0:.0f} s]")
    # (3) which position sets fold away in two folds
    w = root(128)
    weight = lambda k, g1, g2: (1 + g1 * inv(pow(w, k, p))) * (1 + g2 * inv(pow(w, 2 * k, p))) % p

    def erasing_pairs(pos):
        cl = collections.defaultdict(list)
        for k in pos:
            cl[k % 32].append(k)
        lone = [ks[0] for ks in cl.values() if len(ks) == 1]
        A = [(-pow(w, k, p)) % p for k in lone]
        B = [(-pow(w, 2 * k, p)) % p for k in lone]
        return cl, [(g1, g2) for g1 in range(p) for g2 in range(p) if all(g1 == x or g2 == y for x, y in zip(A, B))]
    orbit = [1, 5, 9, 17, 97, 37, 49]
    cl, good = erasing_pairs(orbit)
    assert sorted(len(v) for v in cl.values()) == [1, 2, 2, 2] and len(good) == 513
    g1, g2 = good[100]
    word = [0] * 128
    for ks in cl.values():
        if len(ks) == 1:
            word[ks[0]] = 5
        else:
            word[ks[0]] = 7
            wl = weight(ks[1], g1, g2)
            word[ks[1]] = (-7 * weight(ks[0], g1, g2) * inv(wl)) % p
    assert sum(1 for v in word if v) == 7 and not any(fold(fold(word, g1), g2))
    for pos in ([9, 13, 29, 37, 45, 49, 61], [1, 13, 41, 57, 85, 101, 117]):
        assert erasing_pairs(pos)[1] == []
    print(f"(3) the orbit's 7 errors fold away for 513 of 66,049 challenge pairs; a two-pair seed and a generic set for none [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
