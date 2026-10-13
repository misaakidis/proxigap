"""o026rz -- the design identity at p and the second digit: for the subgroup H = mu_(2n) of F_p the product prod_(h in H)(1 + z h) = 1 - z^(2n)
says every elementary symmetric function of H vanishes mod p except e_(2n) = -1, so the subset sums over j-subsets have every moment of order
not divisible by 2n equal to zero mod p: the subset sums form a design of strength 2n - 1 modulo p, exactly, for every j.  The silence
indicator is the moment of order p - 1, far beyond the design strength, which is the quantitative form of the field-side wall.  The second
function: the Teichmueller lift omega(h) in Z_p of a subset sum has first digit the silence and second digit x_1 = (sum omega(h)) / p mod p,
given by the Witt addition polynomials, i.e. Pascal's row p divided by p, C(p, i)/p = (-1)^(i-1)/i mod p; a structural silence (a union of
antipodal pairs) has every digit zero since omega(-h) = -omega(h), an accidental silence has x_1 != 0 generically (framework section 239).

Claims.
  (1) [P] for 0 < m with 2n not dividing m, sum over j-subsets S of H of (sum_(h in S) h)^m = 0 mod p (a symmetric function of H of degree m,
          hence a polynomial in e_k(H), of which only e_(2n) = -1 survives mod p, so only degrees divisible by 2n contribute).  [T] p = 17,
          |H| = 16, j = 5; p = 17, |H| = 8, j = 3; p = 97, |H| = 32, j = 4; p = 257, |H| = 16, j = 7: every moment below 2n and the two above
          vanish, the moment 2n does not (15, 8, 24, 168).
  (2) [T] p = 257, |H| = 16, j = 6: exactly 56 = C(8, 3) silent subsets, all unions of three antipodal pairs, all with second digit 0; no
          accidental silence.  [P] a union of antipodal pairs has sum of Teichmueller lifts exactly 0.
  (3) [P] the two-term Witt addition polynomial S_1(a, b) = (a^p + b^p - (a + b)^p)/p = -sum_(0<i<p) (C(p,i)/p) a^i b^(p-i) with
          C(p, i)/p = (-1)^(i-1)/i mod p.  [T] at p = 257.
  (4) [X] (chat claim of this session, never banked) the antipodal pairing identity for the characteristic function in F_p: the two factors of
          an antipodal pair are equal, (1 + 2cos t)^2, not -(1 + 2cos 2t); there is no fold identity for additive characters.
Runtime: about 20 s.
"""
import itertools
import time
from math import comb


def subgroup(p, twon):
    g = next(x for x in range(2, p) if pow(x, twon, p) == 1 and pow(x, twon // 2, p) != 1)
    return [pow(g, a, p) for a in range(twon)]


def moments(p, twon, j, mmax):
    H = subgroup(p, twon)
    return {m: sum(pow(sum(S) % p, m, p) for S in itertools.combinations(H, j)) % p for m in range(1, mmax + 1)}


def teich(h, p, k):
    x = h
    for _ in range(k):
        x = pow(x, p, p ** k)
    return x


def claim_1():
    out = {}
    for (p, twon, j, m2n) in ((17, 16, 5, 15), (17, 8, 3, 8), (97, 32, 4, 24), (257, 16, 7, 168)):
        mo = moments(p, twon, j, twon + 2)
        assert all(mo[m] == 0 for m in range(1, twon + 3) if m % twon), (p, twon, j, mo)
        assert mo[twon] == m2n, (p, twon, mo[twon])
        out[(p, twon, j)] = mo[twon]
    return out


def claim_2():
    p, twon, j = 257, 16, 6
    H = subgroup(p, twon)
    sil = [S for S in itertools.combinations(H, j) if sum(S) % p == 0]
    assert len(sil) == comb(twon // 2, j // 2) == 56
    for S in sil:
        assert all((p - h) in S for h in S)  # union of antipodal pairs
        w = sum(teich(h, p, 2) for h in S) % p ** 2
        assert w == 0
    return len(sil)


def claim_3():
    p, a, b = 257, 5, 9
    lhs = (pow(a, p) + pow(b, p) - pow(a + b, p)) // p
    rhs = -sum(comb(p, i) // p * a ** i * b ** (p - i) for i in range(1, p))
    assert lhs == rhs and all((comb(p, i) // p - pow(-1, i - 1) * pow(i, -1, p)) % p == 0 for i in range(1, p))
    return True


if __name__ == "__main__":
    t0 = time.time()
    c1 = claim_1()
    c2 = claim_2()
    claim_3()
    print(f"(1) design identity: moments vanish mod p off multiples of 2n; moment 2n: {c1}; (2) silent 6-subsets of mu_16 in F_257: {c2} = C(8,3), all structural, second digit 0; (3) Witt polynomial = Pascal row p over p")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
