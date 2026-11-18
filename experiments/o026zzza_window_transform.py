"""Phase-locked dyadic window transform.  Exact, under a second.

The window at frequency m is a coset of mu_g, g = gcd(m, N).  The value is
the phase-locked sum W(u)(c, m) = sum_{zeta^g = 1} u(c zeta) (c zeta)^m.

[T] The windows partition the domain: sum over representatives c of W(u)(c, m)
    equals the power sum sum_x u(x) x^m, for random words.
[T] Phase lock: W(u)(c, m) = c^m * sum_zeta u(c zeta) zeta^m.
[T] A monomial x^a is live at every centre or at none, and the live value is
    g * c^{a+m}.
[T] For two live monomials the window roots are -c^{a-b} on the representatives
    c = omega^i, i < N/g, and the number of distinct roots is
    2^{min(v_2(N/g), n - v_2(a-b))} when v_2(a-b) < n, and 1 otherwise.
[T] Monomial trichotomy. Dead: every window is 0. Cancelling: every window is
    nonzero and the windows sum to 0. Coherent: every window equals g and the
    global bin equals N mod p.
[T] Two coherent tones have global root z = -1, and every window vanishes there.
    A cancelling tone against a coherent tone has global root 0, and every
    window of the cancelling tone is nonzero at that root.
[T] A word supported on one coset has one live window, and its ratio is the
    global ratio.
"""

import math
import random


def gcd(a, b):
    return math.gcd(a, b)


def v2(a):
    if a == 0:
        return 10**9
    e = 0
    while a % 2 == 0:
        a //= 2
        e += 1
    return e


def domain(N, p):
    g = next(r for r in range(2, p) if pow(pow(r, (p - 1) // N, p), N // 2, p) == p - 1)
    om = pow(g, (p - 1) // N, p)
    return om, [pow(om, i, p) for i in range(N)]


def windows(u, m, om, N, p):
    g = gcd(m, N)
    M = N // g
    H = [pow(om, (N // g) * j, p) for j in range(g)]
    out = []
    for i in range(M):
        c = pow(om, i, p)
        acc = 0
        local = 0
        for z in H:
            x = c * z % p
            acc = (acc + u[x] * pow(x, m, p)) % p
            local = (local + u[x] * pow(z, m, p)) % p
        out.append((c, acc, local))
    return g, out


def check_partition_and_phase(N, p, trials=20):
    om, X = domain(N, p)
    rng = random.Random(N * p)
    for _ in range(trials):
        u = {x: rng.randrange(p) for x in X}
        for m in range(N):
            g, ws = windows(u, m, om, N, p)
            total = sum(acc for _, acc, _ in ws) % p
            power = sum(u[x] * pow(x, m, p) for x in X) % p
            assert total == power
            for c, acc, local in ws:
                assert acc == c**m * local % p or acc == pow(c, m, p) * local % p


def check_monomial(N, p):
    om, X = domain(N, p)
    for a in range(N):
        u = {x: pow(x, a, p) for x in X}
        for m in range(N):
            g, ws = windows(u, m, om, N, p)
            live = (a + m) % g == 0
            for c, acc, _ in ws:
                expect = (g * pow(c, a + m, p)) % p if live else 0
                assert acc == expect
            total = sum(acc for _, acc, _ in ws) % p
            if not live:
                assert total == 0
            elif (a + m) % N == 0:
                assert all(acc % p == g % p for _, acc, _ in ws)
                assert total == (N * 1) % p
            else:
                assert all(acc % p != 0 for _, acc, _ in ws)
                assert total == 0


def image_size(n, s, delta):
    v = v2(delta)
    if v >= n:
        return 1
    return 2 ** min(n - s, n - v)


def check_two_tone(N, p):
    om, X = domain(N, p)
    n = v2(N)
    assert 1 << n == N
    for s in range(n + 1):
        g = 1 << s
        M = N // g
        for a in range(N):
            for b in range(N):
                m = 0
                # pick a frequency of exact gcd g by using m = g if g < N else 0
                m = g % N
                if gcd(m, N) != g:
                    continue
                if (a + m) % g != 0 or (b + m) % g != 0:
                    continue
                u = {x: pow(x, a, p) for x in X}
                v = {x: pow(x, b, p) for x in X}
                _, wu = windows(u, m, om, N, p)
                _, wv = windows(v, m, om, N, p)
                roots = set()
                for (c, au, _), (_, av, _) in zip(wu, wv):
                    assert av % p != 0 or au % p == 0
                    if av % p == 0:
                        continue
                    roots.add((-au * pow(av, -1, p)) % p)
                    assert (-au * pow(av, -1, p)) % p == (-pow(c, (a - b) % N, p)) % p
                assert len(roots) == image_size(n, s, (a - b) % N)
                Su = sum(au for _, au, _ in wu) % p
                Sv = sum(av for _, av, _ in wv) % p
                def kind(exp):
                    if (exp + m) % g != 0:
                        return "dead"
                    if (exp + m) % N != 0:
                        return "cancelling"
                    return "coherent"
                ku, kv = kind(a), kind(b)
                if ku == "coherent" and kv == "coherent":
                    assert Su % p == N % p and Sv % p == N % p
                    z = p - 1
                    for (_, au, _), (_, av, _) in zip(wu, wv):
                        assert (au + z * av) % p == 0
                if ku == "cancelling" and kv == "coherent":
                    assert Su % p == 0 and Sv % p == N % p
                    for _, au, _ in wu:
                        assert au % p != 0


def check_one_coset(N, p):
    om, X = domain(N, p)
    for s in range(1, v2(N) + 1):
        g = 1 << s
        m = g % N
        if gcd(m, N) != g:
            continue
        H = [pow(om, (N // g) * j, p) for j in range(g)]
        # one coset: the subgroup itself, values not a monomial
        u = {x: 0 for x in X}
        v = {x: 0 for x in X}
        for j, z in enumerate(H):
            u[z] = (j + 1) % p
            v[z] = (2 * j + 3) % p
        _, wu = windows(u, m, om, N, p)
        _, wv = windows(v, m, om, N, p)
        pairs = []
        for (_, au, _), (_, av, _) in zip(wu, wv):
            if au % p or av % p:
                pairs.append((au, av))
        assert len(pairs) == 1
        au, av = pairs[0]
        Su = sum(a for _, a, _ in wu) % p
        Sv = sum(a for _, a, _ in wv) % p
        assert Su == au % p and Sv == av % p
        if av % p and Sv % p:
            assert (-au * pow(av, -1, p)) % p == (-Su * pow(Sv, -1, p)) % p


def main():
    for N, p in ((8, 17), (16, 97)):
        check_partition_and_phase(N, p)
        check_monomial(N, p)
        check_two_tone(N, p)
        check_one_coset(N, p)
    print("PASS")


if __name__ == "__main__":
    main()
