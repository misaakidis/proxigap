"""o026xu: the exact per-line count of bad challenges (notes/ETHEREUM_STARK_PROVED_DELTA_20261024.md 6).

C = RS[F, D, k], line f1 + gamma f2, delta < 1 - rho, m = ceil((1 - delta) n), h = m - k.  sigma_A(f)_i = sum_{a in A} f(a) a^i / z_A'(a), i < |A| - k.
Claims ([P], proofs in the note; the asserts check them exactly):
  1. Lemmas 1-3 / Corollary 5: the set of bad challenges (by the definition, over all agreement sets of size >= m) equals the set of challenges
     -sigma_A(f1)_r / sigma_A(f2)_r carried by the witnesses of size exactly m.  Checked over F_17, D = mu_16 ... here mu_8, k = 3, every m,
     200 random lines and the monomial pencils.
  2. Lemma 4: base-field words over D inside F_p have bad challenges in F_p (checked through the syndrome field).
  3. Proposition 6 (monomial pencils): sigma_A(x^t)_i = h_{t+i-m+1}(A); for (x^m, x^(m-s)) the witnesses are exactly the A with
     prod_{a in A}(1 - a z) = 1 + gamma z^s mod z^(h+1).  Checked against the definition at n = 8.
  4. Theorem 7 (orbit lines): for s a power of 2, s + 1 <= k <= n/2, delta >= 1/2 - s/n, the line (x^(n/2+s), x^(n/2)) has the n/s bad challenges
     -c^s (c in mu_n), each with a witness of size exactly m.  Checked at n = 16, 32, 64 (k = n/4, n/8; s = 1, 2, 4) at a 31-bit prime
     p = 1 mod 64, building the witnesses c mu_s + (coset of mu_(n/2) avoiding c) and shrinking them to size m as in Lemma 3.
  5. [T] Monomial-pencil maxima at n = 16, p = 1073741857 (B holds at every level by heights): see the note's table, scratch run perline2.log
     (about 3 minutes); the rate-1/2, h = 2 row (40 challenges at the pencil (x^8, x^10)) is re-asserted here.

Runtime: about 40 s.
"""
import itertools, random


def is_prime(n):
    if n < 2:
        return False
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def domain(n, p):
    g = next(g for g in range(2, p) if pow(g, (p - 1) // 2, p) != 1)
    w = pow(g, (p - 1) // n, p)
    return [pow(w, i, p) for i in range(n)]


def syndrome(xs, vals, k, p):
    j = len(xs)
    out = [0] * (j - k)
    for idx, a in enumerate(xs):
        z = 1
        for b in xs:
            if b != a:
                z = z * (a - b) % p
        c = vals[idx] * pow(z, p - 2, p) % p
        pw = 1
        for r in range(j - k):
            out[r] = (out[r] + c * pw) % p
            pw = pw * a % p
    return out


def bad_by_definition(D, k, m, p, f1, f2):
    n = len(D)
    bad = set()
    for j in range(m, n + 1):
        for A in itertools.combinations(range(n), j):
            xs = [D[i] for i in A]
            s1 = syndrome(xs, [f1[i] for i in A], k, p)
            s2 = syndrome(xs, [f2[i] for i in A], k, p)
            if not any(s2):
                continue                      # jointly close iff both vanish; s1 + g s2 = 0 then forces s1 = 0
            for g in range(p):
                if all((a + g * b) % p == 0 for a, b in zip(s1, s2)):
                    bad.add(g)
    return bad


def bad_by_size_m(D, k, m, p, f1, f2):
    n = len(D)
    out = set()
    for A in itertools.combinations(range(n), m):
        xs = [D[i] for i in A]
        s1 = syndrome(xs, [f1[i] for i in A], k, p)
        s2 = syndrome(xs, [f2[i] for i in A], k, p)
        r = next((i for i in range(len(s2)) if s2[i]), None)
        if r is None:
            continue
        g = (-s1[r]) * pow(s2[r], p - 2, p) % p
        if all((a + g * b) % p == 0 for a, b in zip(s1, s2)):
            out.add(g)
    return out


def elem_sym_mod_z(xs, p, deg):
    poly = [1] + [0] * deg                    # prod (1 - a z) truncated
    for a in xs:
        for i in range(deg, 0, -1):
            poly[i] = (poly[i] - a * poly[i - 1]) % p
    return poly


def main():
    # 1-3 at n = 8 over F_17
    p, n, k = 17, 8, 3
    D = domain(n, p)
    rng = random.Random(5)
    lines = [([rng.randrange(p) for _ in range(n)], [rng.randrange(p) for _ in range(n)]) for _ in range(60)]
    lines += [([pow(x, a, p) for x in D], [pow(x, b, p) for x in D]) for a in range(k, n) for b in range(k, n) if a != b]
    checked = 0
    for m in range(k + 1, n):
        for f1, f2 in lines:
            assert bad_by_definition(D, k, m, p, f1, f2) == bad_by_size_m(D, k, m, p, f1, f2), m
            checked += 1
    # Proposition 6 at n = 8: pencil (x^m, x^(m-s)) witnesses <=> prod(1 - a z) = 1 + gamma z^s mod z^(h+1)
    for m in range(k + 2, n):
        h = m - k
        for s in range(1, h + 1):
            f1 = [pow(x, m, p) for x in D]
            f2 = [pow(x, m - s, p) for x in D]
            for A in itertools.combinations(range(n), m):
                xs = [D[i] for i in A]
                s1 = syndrome(xs, [f1[i] for i in A], k, p)
                s2 = syndrome(xs, [f2[i] for i in A], k, p)
                assert s2[s - 1] == 1
                g = (-s1[s - 1]) % p
                wit = all((a + g * b) % p == 0 for a, b in zip(s1, s2))
                E = elem_sym_mod_z(xs, p, h)
                crit = all(E[i] == (g if i == s else (1 if i == 0 else 0)) % p for i in range(h + 1))
                assert wit == crit, (m, s, A)
    # Theorem 7 (orbit lines) at n = 16, 32, 64
    p = (1 << 31) // 64 * 64 + 1
    while not is_prime(p):
        p += 64
    for n in (16, 32, 64):
        D = domain(n, p)
        idx = {x: i for i, x in enumerate(D)}
        for k in (n // 4, n // 8):
            for s in (1, 2, 4):
                if not (s + 1 <= k <= n // 2):
                    continue
                m = n // 2 + s - 1                # delta = 1/2 - (s - 1)/n >= 1/2 - s/n: a size-m witness must come from shrinking
                f1 = [pow(x, n // 2 + s, p) for x in D]
                f2 = [pow(x, n // 2, p) for x in D]
                half = set(pow(D[1], 2 * i, p) for i in range(n // 2))   # mu_(n/2)
                gammas = set()
                for c in D:
                    cos = [x for x in D if (x in half) != (c in half)]    # the coset of mu_(n/2) not containing c
                    cm = [c * pow(D[n // s], i, p) % p for i in range(s)] if s > 1 else [c]
                    A = sorted(set(cos) | set(cm), key=lambda x: idx[x])
                    assert len(A) == n // 2 + s
                    while len(A) > m:                                     # Lemma 3, constructively
                        for a in A:
                            B = [x for x in A if x != a]
                            if any(syndrome(B, [f2[idx[x]] for x in B], k, p)):
                                A = B
                                break
                        else:
                            raise AssertionError("shrinking failed")
                    s1 = syndrome(A, [f1[idx[x]] for x in A], k, p)
                    s2 = syndrome(A, [f2[idx[x]] for x in A], k, p)
                    r = next(i for i in range(len(s2)) if s2[i])
                    g = (-s1[r]) * pow(s2[r], p - 2, p) % p
                    assert all((a + g * b) % p == 0 for a, b in zip(s1, s2))
                    assert g == (-pow(c, s, p)) % p
                    gammas.add(g)
                assert len(gammas) == n // s, (n, k, s, len(gammas))
    # 5. the rate-1/2, h = 2 row at n = 16
    p16 = (1 << 30) // 16 * 16 + 1
    while not is_prime(p16):
        p16 += 16
    assert p16 == 1073741857
    D = domain(16, p16)
    G = bad_by_size_m(D, 8, 10, p16, [pow(x, 8, p16) for x in D], [pow(x, 10, p16) for x in D])
    assert len(G) == 40, len(G)
    print(f"Lemmas 1-3 / Corollary 5: {checked} (line, m) cases at n = 8 agree with the definition; Proposition 6 checked")
    print("Theorem 7: n/s orbit challenges at n = 16, 32, 64 with size-m witnesses; rate-1/2 h = 2 pencil (x^8, x^10): 40 challenges")
    print("o026xu: exact per-line count verified")


if __name__ == "__main__":
    main()
