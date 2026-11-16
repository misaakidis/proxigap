#!/usr/bin/env python3
"""O026 §252: t+2 challenges inside the unique radius need not be one line.

[T] Over mu_8 in F_17, with d=3 and t=2 (so d+2t+1=N), the line
u0 + beta u1 below meets the Reed-Solomon code of degree < 3 at distance
exactly 2 for beta in {2, 7, 10, 15}, and for no other beta in F_17.
The four codewords are

    2  ->  1 +    x + 2 x^2
    7  ->  9 +  5 x +   x^2
   10  ->  9 + 12 x +   x^2
   15  ->  1 + 16 x + 2 x^2

and these are not collinear in beta. The error supports are the four pairs
of product 9 in mu_8; the locator is X^2 - beta X + 9. The syndrome window
has length N-d = 5 = 3t-1, one short of the 3t moments that freeze a node.
Runtime under a second. The prize is not proved.
"""

P = 17
N = 8
D = 3
T = 2
# mu_8 = <9> in F_17
H = [pow(9, i, P) for i in range(N)]

# beta -> (root1, amp1, root2, amp2), each pair multiplying to 9
PAIRS = {
    2: (4, 1, 15, 8),
    7: (16, 3, 8, 10),
    10: (9, 10, 1, 3),
    15: (2, 8, 13, 1),
}


def dft(values):
    """hat f(k) = sum_x f(x) x^{-k}."""
    return [
        sum(values[x] * pow(x, -k, P) for x in H) % P
        for k in range(N)
    ]


def idft(spec):
    scale = pow(N, -1, P)
    return {
        x: sum(spec[k] * pow(x, k, P) for k in range(N)) * scale % P
        for x in H
    }


def build_line():
    errs = []
    for beta in (2, 7, 10, 15):
        r1, a1, r2, a2 = PAIRS[beta]
        err = {x: 0 for x in H}
        err[r1] = a1
        err[r2] = a2
        errs.append(err)
    betas = [2, 7, 10, 15]
    spec0 = [0] * N
    spec1 = [0] * N
    for k in range(D, N):
        ys = [dft(err)[k] for err in errs]
        slope = (ys[1] - ys[0]) * pow(betas[1] - betas[0], -1, P) % P
        intercept = (ys[0] - slope * betas[0]) % P
        assert [ (intercept + slope * beta) % P for beta in betas ] == ys
        spec0[k] = intercept
        spec1[k] = slope
    return idft(spec0), idft(spec1)


def distances(u0, u1):
    """Minimum distance to a degree-<D polynomial, by trying every support."""
    out = []
    for beta in range(P):
        word = {x: (u0[x] + beta * u1[x]) % P for x in H}
        syndrome = dft(word)
        best = N
        if all(syndrome[k] == 0 for k in range(D, N)):
            best = 0
        else:
            from itertools import combinations
            for size in (1, 2):
                for support in combinations(H, size):
                    rows = [
                        [pow(a, -k, P) for a in support]
                        for k in range(D, D + size)
                    ]
                    rhs = [syndrome[k] for k in range(D, D + size)]
                    amps = solve(rows, rhs)
                    if amps is None or any(a == 0 for a in amps):
                        continue
                    if all(
                        sum(amps[j] * pow(support[j], -k, P) for j in range(size)) % P
                        == syndrome[k]
                        for k in range(D, N)
                    ):
                        best = min(best, size)
        out.append(best)
    return out


def solve(rows, rhs):
    """Invert a square system over F_p. Return None if singular."""
    n = len(rows)
    a = [row[:] + [rhs[i]] for i, row in enumerate(rows)]
    for col in range(n):
        pivot = next((r for r in range(col, n) if a[r][col] % P), None)
        if pivot is None:
            return None
        a[col], a[pivot] = a[pivot], a[col]
        inv = pow(a[col][col], -1, P)
        a[col] = [(v * inv) % P for v in a[col]]
        for r in range(n):
            if r != col and a[r][col]:
                factor = a[r][col]
                a[r] = [(a[r][c] - factor * a[col][c]) % P for c in range(n + 1)]
    return [a[i][n] for i in range(n)]


def codeword(beta, u0, u1):
    """Interpolate the degree-<3 word that agrees with the line off the known pair."""
    r1, a1, r2, a2 = PAIRS[beta]
    values = {x: (u0[x] + beta * u1[x]) % P for x in H}
    values[r1] = (values[r1] - a1) % P
    values[r2] = (values[r2] - a2) % P
    xs = H[:D]
    rows = [[pow(x, j, P) for j in range(D)] for x in xs]
    coef = solve(rows, [values[x] for x in xs])
    for x in H:
        assert sum(coef[j] * pow(x, j, P) for j in range(D)) % P == values[x]
    return coef


def main():
    assert (P - 1) % N == 0
    assert D + 2 * T + 1 == N
    assert (N - D) // 3 == 1 and T == 2
    for beta, (r1, a1, r2, a2) in PAIRS.items():
        assert (r1 * r2) % P == 9
        assert (r1 + r2) % P == beta
        assert r1 in H and r2 in H

    u0, u1 = build_line()
    dists = distances(u0, u1)
    close = [beta for beta, dist in enumerate(dists) if dist <= T]
    assert close == [2, 7, 10, 15]
    assert all(dists[beta] == 2 for beta in close)

    coefs = [codeword(beta, u0, u1) for beta in close]
    assert coefs == [[1, 1, 2], [9, 5, 1], [9, 12, 1], [1, 16, 2]]

    # An affine function A + beta B is determined by beta=2 and beta=7.
    # It already fails at beta=10.
    slope = [
        (coefs[1][j] - coefs[0][j]) * pow(7 - 2, -1, P) % P
        for j in range(D)
    ]
    intercept = [(coefs[0][j] - slope[j] * 2) % P for j in range(D)]
    predicted = [(intercept[j] + slope[j] * 10) % P for j in range(D)]
    assert predicted != coefs[2]

    print("o026zf ok")


if __name__ == "__main__":
    main()
