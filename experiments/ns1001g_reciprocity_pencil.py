r"""NS1001 S20 identity checks (complex floats; exact-structure assertions only, pure Python).

(a) Reciprocity lemma: for two disjoint M-subsets B_1, B_2 of mu_n with distinct products
    w_1 != w_2, write V_j = Fh + w_j*Eh (the pencil through the two locators, indexed by the
    block product).  Then Eh = (-1)^M * Fh^*, where P^*(X) := X^M conj(P)(1/X) is the
    conjugate-reciprocal; hence rho = -Fh/Fh^* is unimodular on |x| = 1.
(b) Fold lemma: rho(-X) == rho(X) identically iff Fh is even (antipodally closed blocks).
(c) Derivative lemma (E constant): X^n - 1 = G(F(X)) forces F' | n X^{n-1}, i.e. F = X^M + b.
Coefficient lists are highest degree first.
"""
import cmath, random

def pmul(a, b):
    out = [0j] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out

def locator(S):
    v = [1 + 0j]
    for s in S:
        v = pmul(v, [1, -s])
    return v

def peval(P, x):
    r = 0j
    for c in P:
        r = r * x + c
    return r

def pderiv(P):
    d = len(P) - 1
    return [c * (d - i) for i, c in enumerate(P[:-1])]

def pdivmod(A, B):
    A = list(A); q = []
    while len(A) >= len(B):
        c = A[0] / B[0]; q.append(c)
        for i in range(len(B)):
            A[i] -= c * B[i]
        A.pop(0)
    return q, A

def conj_recip(P, M):
    P = [0j] * (M + 1 - len(P)) + list(P)
    return [c.conjugate() for c in P[::-1]]

def close(a, b, tol=1e-8):
    return all(abs(x - y) < tol for x, y in zip(a, b)) and len(a) == len(b)

def pencil(B1, B2):
    V1, V2 = locator(B1), locator(B2)
    w1 = 1; w2 = 1
    for b in B1: w1 *= b
    for b in B2: w2 *= b
    Eh = [(y - x) / (w2 - w1) for x, y in zip(V1, V2)]
    Fh = [x - w1 * e for x, e in zip(V1, Eh)]
    return Fh, Eh, w1, w2

def check_reciprocity(n, M, trials=50, seed=1):
    rng = random.Random(seed)
    mu = [cmath.exp(2j * cmath.pi * k / n) for k in range(n)]
    ok = 0
    for _ in range(trials):
        pts = rng.sample(range(n), 2 * M)
        B1, B2 = [mu[i] for i in pts[:M]], [mu[i] for i in pts[M:]]
        w1 = 1; w2 = 1
        for b in B1: w1 *= b
        for b in B2: w2 *= b
        if abs(w1 - w2) < 1e-9:
            continue
        Fh, Eh, _, _ = pencil(B1, B2)
        assert abs(Fh[-1]) < 1e-9, "Fh(0) must vanish"
        rhs = [(-1) ** M * c for c in conj_recip(Fh, M)]
        assert close(Eh, rhs), (Eh, rhs)
        for _ in range(5):
            x = cmath.exp(2j * cmath.pi * rng.random())
            assert abs(abs(peval(Fh, x) / peval(conj_recip(Fh, M), x)) - 1) < 1e-8
        ok += 1
    return ok

def check_fold(n, M):
    mu = [cmath.exp(2j * cmath.pi * k / n) for k in range(n)]
    h = n // 2
    cases = (([mu[0], mu[h], mu[1], mu[1 + h]], [mu[2], mu[2 + h], mu[3], mu[3 + h]], True),
             ([mu[0], mu[1], mu[2], mu[5]], [mu[3], mu[4], mu[6], mu[9]], False))
    for A, C, expect_even in cases:
        Fh, _, _, _ = pencil(A, C)
        odd = Fh[-2::-2]  # odd-power coefficients (deg M even, highest first)
        is_even = all(abs(c) < 1e-9 for c in odd)
        assert is_even == expect_even, (Fh, expect_even)

def check_derivative(n, M):
    F = [1 + 0j] + [0j] * M
    nX = [n + 0j] + [0j] * (n - 1)
    _, r = pdivmod(nX, pderiv(F))
    assert all(abs(c) < 1e-9 for c in r)
    F2 = list(F); F2[-2] = 1
    _, r = pdivmod(nX, pderiv(F2))
    assert not all(abs(c) < 1e-9 for c in r)

if __name__ == "__main__":
    for (n, M) in ((16, 2), (16, 4), (32, 4), (32, 8)):
        k = check_reciprocity(n, M)
        assert k > 0
        print(f"reciprocity n={n} M={M}: {k} random pencils satisfy Eh = (-1)^M Fh^*, rho unimodular")
    check_fold(16, 4); print("fold lemma: antipodally closed blocks <=> Fh even (n=16, M=4)")
    check_derivative(16, 4); print("derivative lemma: F' | nX^{n-1} for the coset pencil, fails for X^M+X")
    print("PASS")
