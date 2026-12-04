"""Round note §366: polyphase rank above 1 never helps (about two minutes).

Any support is T = S + pi^{-1}(U): U = labels whose whole fibre lies in T, S the defect, s = |S| = sigma M + tau.
Claims.
 (a) [P] If s <= k, subtracting codewords makes u, v vanish on S without changing the bad set; then T is bad at gamma
     iff w' = (u + gamma v)/R_S agrees with a polynomial of degree < k - s on pi^{-1}(U).  Checked exactly on random
     cases at n = 64, M = 4, k = 32 (half constructed to be bad).
 (b) [P] Polyphase split: the rows r < M - tau need label rung b' + sigma (degree bound d_r = k' - sigma - 1), the
     other tau rows one more; the total is M(b' + sigma) + tau = a.
 (c) [P] Projection: for a generic combination theta of the first-class rows, every U bad at gamma for the full line
     is bad at gamma for the rank-1 label line (u'_theta, v'_theta) at label rung (a - tau)/M >= ceil((a+1)/M) - 1
     (theta avoids at most #U hyperplanes; U with v'_theta interpolable pay b' + sigma conditions without gamma).
     Hence a line of any polyphase rank has, per defect S, no more bad challenges than a rank-1 line, which pays
     ceil((a+1)/M) - 3 field-valued conditions (§365).
 (d) [T] Full level, n = 64, M = 4, rung 11, core of 3 points: the orbit pencil has 186 distinct challenges on 189
     supports; adding a generic second polyphase row leaves none, contained in the rank-1 bad set.
Open: the sum over different defects S and supports with fewer than a/M full fibres (spread supports).
"""
import os, sys
here = os.path.dirname(os.path.abspath(__file__))
import random, itertools, functools

p = 7681; n = 64; M = 4; k = 32; L = n // M; kp = k // M
g = next(g for g in range(2, p) if pow(pow(g, (p - 1) // n, p), n // 2, p) != 1); w = pow(g, (p - 1) // n, p)
X = [pow(w, i, p) for i in range(n)]; inv = lambda a: pow(a % p, p - 2, p)
z = [pow(x, M, p) for x in X]
fib = {}
for i, zz in enumerate(z): fib.setdefault(zz, []).append(i)
labels = sorted(fib)


def rank(Mx):
    A = [r[:] for r in Mx]; rk = 0
    for c in range(len(A[0]) if A else 0):
        pv = next((i for i in range(rk, len(A)) if A[i][c] % p), None)
        if pv is None: continue
        A[rk], A[pv] = A[pv], A[rk]; iv = inv(A[rk][c]); A[rk] = [x * iv % p for x in A[rk]]
        for i in range(len(A)):
            if i != rk and A[i][c] % p:
                f = A[i][c]; A[i] = [(x - f * y) % p for x, y in zip(A[i], A[rk])]
        rk += 1
    return rk


def agrees(T, word, deg):
    A = [[pow(X[t], j, p) for j in range(deg)] + [word[t]] for t in T]
    return rank([r[:-1] for r in A]) == rank(A)


def interp(S, vals):
    s = len(S); m = [[pow(X[t], j, p) for j in range(s)] + [v] for t, v in zip(S, vals)]
    for col in range(s):
        pv = next(i for i in range(col, s) if m[i][col] % p); m[col], m[pv] = m[pv], m[col]
        iv = inv(m[col][col]); m[col] = [x * iv % p for x in m[col]]
        for i in range(s):
            if i != col and m[i][col] % p:
                f = m[i][col]; m[i] = [(x - f * y) % p for x, y in zip(m[i], m[col])]
    return [m[i][s] for i in range(s)]


def reduction_check(rng, trials):
    ok = tests = 0
    for trial in range(trials):
        N = rng.randrange(kp + 1, L - 1); U = rng.sample(labels, N)
        rest = [i for y in labels if y not in U for i in fib[y]]
        s = rng.randrange(0, min(k, len(rest)) + 1); S = rng.sample(rest, s)
        T = S + [i for y in U for i in fib[y]]
        if len(T) <= k: continue
        if trial % 2 == 0:
            c = [rng.randrange(p) for _ in range(k)]
            word = [sum(c[j] * pow(x, j, p) for j in range(k)) % p for x in X]
            for i in range(n):
                if i not in T: word[i] = rng.randrange(p)
        else:
            word = [rng.randrange(p) for _ in range(n)]
        direct = agrees(T, word, k)
        wn = word[:]
        if s:
            coef = interp(S, [word[t] for t in S])
            wn = [(word[i] - sum(coef[j] * pow(X[i], j, p) for j in range(s))) % p for i in range(n)]
        RS = lambda x: functools.reduce(lambda a, b: a * b % p, [(x - X[t]) % p for t in S], 1)
        wp = [wn[i] * inv(RS(X[i])) % p if i not in S else 0 for i in range(n)]
        red = agrees([i for y in U for i in fib[y]], wp, k - s)
        ok += direct == red; tests += 1
    return ok, tests


def dominance(rng):
    core = fib[1][1:]; outer = [y for y in labels if y != 1]
    Rc = lambda x: functools.reduce(lambda a, b: a * b % p, [(x - X[t]) % p for t in core], 1)
    V = lambda U, x: functools.reduce(lambda a, b: a * b % p, [(x - y) % p for y in U], 1)
    cls = {}
    for U in itertools.combinations(outer, kp + 2):
        pr = functools.reduce(lambda a, b: a * b % p, U, 1); cls.setdefault(pr, []).append(U)
    U0 = max(cls.values(), key=len)[0]
    while True:
        alpha = rng.randrange(2, p)
        if alpha not in fib: break
    f2 = [(-Rc(x) * inv(zz - alpha)) % p for x, zz in zip(X, z)]
    f1 = [Rc(x) * V(U0, zz) % p * inv(zz * (zz - alpha) % p) % p for x, zz in zip(X, z)]
    li = {y: i for i, y in enumerate(labels)}
    G1 = [rng.randrange(p) for _ in range(L)]; G2 = [rng.randrange(p) for _ in range(L)]
    g1 = [(f1[i] + X[i] * Rc(X[i]) % p * G1[li[z[i]]]) % p for i in range(n)]
    g2 = [(f2[i] + X[i] * Rc(X[i]) % p * G2[li[z[i]]]) % p for i in range(n)]
    a = 11
    def lam(T, wd):
        dinv = {}
        for x in T:
            d = 1
            for y in T:
                if y != x: d = d * (X[x] - X[y]) % p
            dinv[x] = inv(d)
        return [sum(wd[x] * pow(X[x], j, p) * dinv[x] for x in T) % p for j in range(a)]
    def bad(u, v):
        res = {}
        for U in itertools.combinations(outer, kp + 2):
            T = core + [i for y in U for i in fib[y]]
            lu, lv = lam(T, u), lam(T, v)
            if not any(lv): continue
            j = next(i for i in range(a) if lv[i]); gm = (-lu[j] * inv(lv[j])) % p
            if all((x + gm * y) % p == 0 for x, y in zip(lu, lv)): res[U] = gm
        return res
    return bad(f1, f2), bad(g1, g2)


if __name__ == "__main__":
    rng = random.Random(366)
    ok, tests = reduction_check(rng, 60)
    print(f"(a) exact reduction: {ok}/{tests}"); assert ok == tests and tests >= 50
    B1, B2 = dominance(rng)
    print(f"(d) rank 1: {len(B1)} bad supports, {len(set(B1.values()))} challenges; rank 2: {len(B2)} bad supports")
    assert len(B1) >= 150 and all(U in B1 and B1[U] == gm for U, gm in B2.items()) and len(set(B2.values())) <= len(set(B1.values()))
    print("ok")
