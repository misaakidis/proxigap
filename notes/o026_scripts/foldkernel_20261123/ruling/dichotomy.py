"""Check §47(d): on a twisted carrier (syn w_o = c syn w_e, i.e. u_o = c u_e, v_o = c v_e on mu_{N/2}), every bad
support E of the line u + z v at level N has at most one single fibre {x, -x}, located at y = x^2 = c^{-2}.
Control: generic lines (independent u_o, v_o), where singles are unconstrained.
usage: python3 dichotomy.py N k e p trials
"""
import sys, itertools, random

N, k, e, p, trials = map(int, sys.argv[1:6])
D = N - k; a = D - e
g = next(g for g in range(2, p) if pow(pow(g, (p - 1) // N, p), N // 2, p) != 1)
w = pow(g, (p - 1) // N, p)
dom = [pow(w, i, p) for i in range(N)]          # dom[i + N/2] = -dom[i]
rng = random.Random(7)


def pmul(A, B):
    o = [0] * (len(A) + len(B) - 1)
    for i, x in enumerate(A):
        for j, y in enumerate(B):
            o[i + j] = (o[i + j] + x * y) % p
    return o


def syn(word):
    return [sum(word[i] * pow(dom[i], j, p) for i in range(N)) % p for j in range(1, D + 1)]


def bad_pairs(su, sv):
    out = []
    for E in itertools.combinations(range(N), e):
        lam = [1]
        for i in E:
            lam = pmul(lam, [(-dom[i]) % p, 1])
        A = [sum(lam[i] * su[r + i] for i in range(e + 1)) % p for r in range(a)]
        B = [sum(lam[i] * sv[r + i] for i in range(e + 1)) % p for r in range(a)]
        if not any(A) and not any(B):
            return None                                   # CA
        if any((A[r] * B[s] - A[s] * B[r]) % p for r in range(a) for s in range(r + 1, a)):
            continue
        rr = next((r for r in range(a) if B[r]), None)
        z = 'inf' if rr is None else (-A[rr] * pow(B[rr], p - 2, p)) % p
        out.append((z, E))
    return out


def unfold(we, wo):
    h = N // 2
    return [(we[i % h] + dom[i] * wo[i % h]) % p for i in range(N)]


def solve_err(su, sv, z, E):
    """error values on E with syndrome s(z) (unique: |E| <= D); returns the true support."""
    s = [(x + z * y) % p for x, y in zip(su, sv)] if z != 'inf' else sv[:]
    M = [[pow(dom[i], j, p) for i in E] + [s[j - 1]] for j in range(1, D + 1)]
    n = len(E); r = 0; piv = []
    for col in range(n):
        q = next((i for i in range(r, D) if M[i][col] % p), None)
        if q is None: continue
        M[r], M[q] = M[q], M[r]; iv = pow(M[r][col], p - 2, p); M[r] = [v * iv % p for v in M[r]]
        for i in range(D):
            if i != r and M[i][col]:
                f = M[i][col]; M[i] = [(x - f * y) % p for x, y in zip(M[i], M[r])]
        piv.append(col); r += 1
    val = {E[c]: M[i][n] for i, c in enumerate(piv)}
    return tuple(sorted(i for i in E if val.get(i, 0) % p))


def singles(E):
    S = set(E)
    return [i % (N // 2) for i in E if (i + N // 2) % N not in S]


for kind in ('twisted', 'generic'):
    viol = tot = 0; n1hist = {}
    for _ in range(trials):
        c = rng.randrange(1, p)
        ue = [rng.randrange(p) for _ in range(N // 2)]; ve = [rng.randrange(p) for _ in range(N // 2)]
        if kind == 'twisted':
            uo = [c * x % p for x in ue]; vo = [c * x % p for x in ve]
        else:
            uo = [rng.randrange(p) for _ in range(N // 2)]; vo = [rng.randrange(p) for _ in range(N // 2)]
        su, sv = syn(unfold(ue, uo)), syn(unfold(ve, vo))
        bp = bad_pairs(su, sv)
        if bp is None:
            continue
        bp = sorted({(z, solve_err(su, sv, z, E)) for z, E in bp}, key=str)
        y0 = pow(pow(c, 2, p), p - 2, p)
        for z, E in bp:
            s = singles(E); tot += 1
            n1hist[len(s)] = n1hist.get(len(s), 0) + 1
            if kind == 'twisted' and (len(s) > 1 or any(pow(dom[i], 2, p) != y0 for i in s)):
                viol += 1
    print(f"N={N} k={k} e={e} a={a} p={p} {kind}: bad (z,E) pairs={tot} n1-histogram={dict(sorted(n1hist.items()))} violations={viol}", flush=True)
