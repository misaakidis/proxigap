"""o026ho -- why archimedean bounds stop at sqrt p: sqrt p is a tangent product (framework section 74).

All classical; the harness checks the numbers the section uses.  theta_k = k pi / p, k = 1 .. (p - 1)/2, G = Catalan's constant.
Claims.
  (1) [P] classical / [T] prod tan(theta_k) = sqrt p, prod 2 sin(theta_k) = sqrt p, prod 2 cos(theta_k) = 1: the prime sits entirely in the sine
          (the chords, prod_{k=1}^{p-1} |1 - zeta_p^k| = Phi_p(1) = p) and none in the cosine (the holes, Phi_p(-1) = 1).  Primes 3 .. 2000 and 65537.
  (2) [P] asymptotics / [T] the two charts cancel: the arc with |tan| < 1 contributes log = -(G/pi) p + O(log p), the arc with |cot| < 1 contributes
          +(G/pi) p + O(log p), and only (1/2) log p survives; the glued wave of section 70 (nearer chart) has log prod W = -(2G/pi) p + O(log p),
          exponentially small.  Checked with |error| <= log p + 2 for p in {97, 257, 1009, 4099, 65537}.
  (3) [P] classical (Gauss's lemma; Eisenstein) / [T] the fold at p permutes the grid and multiplies the tangent product by the Legendre
          symbol: prod tan(q theta_k) / tan(theta_k) = (q/p) for q = 2, 3, 5, all primes p < 2000 coprime to q; for prize primes
          (8 | p - 1) the fold's sign is +1.
  (4) [P] classical / [T] on the 2-power grid the tangent product is 1: prod_{k odd < n} tan(k pi / 2n) = 1, chords and holes both carrying 2
          (prod |1 - zeta_2n^k| = Phi_2n(1) = 2 = Phi_2n(-1) = prod |1 + zeta_2n^k| over odd k), so the archimedean place sees no size there.
Runtime: a few seconds.
"""
import math

G = 0.915965594177219015


def primes(limit):
    s = [True] * limit
    s[0] = s[1] = False
    for i in range(2, int(limit ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = [False] * len(s[i * i::i])
    return [i for i in range(limit) if s[i]]


def legendre(q, p):
    return 1 if pow(q, (p - 1) // 2, p) == 1 else -1


def claim_1(p):
    th = [k * math.pi / p for k in range(1, (p - 1) // 2 + 1)]
    lt = sum(math.log(math.tan(t)) for t in th)
    ls = sum(math.log(2 * math.sin(t)) for t in th)
    lc = sum(math.log(abs(2 * math.cos(t))) for t in th)
    assert abs(lt - 0.5 * math.log(p)) < 1e-7 and abs(ls - 0.5 * math.log(p)) < 1e-7 and abs(lc) < 1e-7, ("claim 1", p, lt, ls, lc)


def claim_2(p):
    th = [k * math.pi / p for k in range(1, (p - 1) // 2 + 1)]
    low = sum(math.log(math.tan(t)) for t in th if t < math.pi / 4)
    high = sum(math.log(math.tan(t)) for t in th if t > math.pi / 4)
    glued = sum(math.log(min(math.tan(t), 1 / math.tan(t))) for t in th)
    tol = math.log(p) + 2
    assert abs(low + G * p / math.pi) <= tol and abs(high - G * p / math.pi) <= tol, ("claim 2 halves", p, low, high)
    assert abs(glued + 2 * G * p / math.pi) <= tol, ("claim 2 glued", p, glued)
    return low, high, glued


def claim_3(q, p):
    s = 1
    for k in range(1, (p - 1) // 2 + 1):
        s *= 1 if math.tan(q * k * math.pi / p) / math.tan(k * math.pi / p) > 0 else -1
    assert s == legendre(q, p), ("claim 3", q, p)


def claim_4(n):
    odd = range(1, n, 2)
    assert abs(math.prod(math.tan(k * math.pi / (2 * n)) for k in odd) - 1) < 1e-9
    chords = math.prod(abs(2 * math.sin(k * math.pi / (2 * n))) for k in range(1, 2 * n, 2))
    holes = math.prod(abs(2 * math.cos(k * math.pi / (2 * n))) for k in range(1, 2 * n, 2))
    assert abs(chords - 2) < 1e-9 and abs(holes - 2) < 1e-9, ("claim 4", n, chords, holes)


if __name__ == "__main__":
    ps = [p for p in primes(2000) if p > 2]
    for p in ps + [65537]:
        claim_1(p)
    print(f"(1) prod tan = prod 2 sin = sqrt p, prod 2 cos = 1 for {len(ps) + 1} primes (3 .. 1999 and 65537)")
    for p in (97, 257, 1009, 4099, 65537):
        low, high, glued = claim_2(p)
        print(f"(2) p = {p}: chart halves {low:.1f} / {high:.1f} (pred -+{G * p / math.pi:.1f}), net {low + high:.3f} = (1/2) log p = "
              f"{0.5 * math.log(p):.3f}; glued {glued:.1f} (pred {-2 * G * p / math.pi:.1f})")
    for q in (2, 3, 5):
        for p in ps:
            if p != q:
                claim_3(q, p)
    assert all(legendre(2, p) == 1 for p in ps if p % 8 == 1)
    print("(3) fold sign = (q/p) for q = 2, 3, 5 and all odd primes < 2000; +1 whenever 8 | p - 1")
    for n in (8, 16, 64, 256, 1024):
        claim_4(n)
    print("(4) 2-power grid (2n = 16 .. 2048): prod tan over odd k = 1, chord product = hole product = 2")
    print("The prize is not proved.")
