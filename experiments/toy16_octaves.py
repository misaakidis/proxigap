"""Toy prize at N = 16 (notes/TOY16_PRIZE_20261021.md, section 6b): the octave below and the fold.

(O1) Binomial census of RS[mu_8, 4] (syndromes s_j = sum u(x) x^j, j = 1..4; pencils with <= 2 terms and mu_8 coefficients), every rung,
     characteristic 0 (8 embeddings of Q(zeta_16) modulo P0, so Q(zeta_8) twice over) and at p = 114689 (all embeddings).
(O2) The fold x -> x^2: a word u on mu_8 pulls back to U(x) = u(x^2) on mu_16, whose syndrome is 2*(0, s_1, 0, s_2, 0, s_3, 0, s_4).
     Bad sets of (u, w) at t pull back to fold-closed bad sets at 2t (rung 2a) with the same challenge, so Lambda_16(pull-back, 2a) >=
     Lambda_8(line, a). Recorded: equality, or the extra (non-fold-closed) bad sets at 16.
Usage: python3 toy16_octaves.py          (about 1 minute)
"""
import itertools, sys
import numpy as np

P0, p = 469762049, 114689


def root(q, n):
    for h in range(2, q):
        g = pow(h, (q - 1) // n, q)
        if pow(g, n // 2, q) != 1:
            return g


_SIG = {}


def sigma(q, z, N, t):
    if (q, z, N, t) in _SIG:
        return _SIG[(q, z, N, t)]
    Ts = list(itertools.combinations(range(N), t))
    pw = [pow(z, i, q) for i in range(N)]
    out = np.zeros((len(Ts), t + 1), dtype=np.int64)
    for n_, T in enumerate(Ts):
        c = [1]
        for x in T:
            c = [((c[i - 1] if i else 0) - pw[x] * (c[i] if i < len(c) else 0)) % q for i in range(len(c) + 1)]
        out[n_] = c
    _SIG[(q, z, N, t)] = (Ts, out)
    return Ts, out


def lam(q, zN, N, su, sw, a):
    """zN: image of zeta_N. Terms (j, e) mean coefficient zeta_N^e at syndrome position j. Returns (bad set indices, gammas)."""
    m = N // 2
    t = m - a
    Ts, sig = sigma(q, zN, N, t)
    def win(s):
        A = np.zeros((len(Ts), a), dtype=np.int64)
        for j, e in s:
            c = pow(zN, e % N, q)
            for r in range(1, a + 1):
                i = j - r
                if 0 <= i <= t:
                    A[:, r - 1] = (A[:, r - 1] + c * sig[:, i]) % q
        return A
    A, B = win(su), win(sw)
    ok = np.ones(len(Ts), dtype=bool)
    for r in range(a):
        for r2 in range(r + 1, a):
            ok &= (A[:, r] * B[:, r2] - A[:, r2] * B[:, r]) % q == 0
    idx = np.nonzero(ok & (B != 0).any(axis=1))[0]
    gs = []
    for i in idx:
        r0 = int(np.argmax(B[i] != 0))
        gs.append(int(-A[i, r0] * pow(int(B[i, r0]), q - 2, q) % q))
    return [Ts[i] for i in idx], gs


def char0_and_p(N, su, sw, a):
    """Lambda in characteristic 0 (joint over the embeddings zeta_16 -> g^j mod P0, zeta_N = zeta_16^(16/N)) and max/min over the
    embeddings at p."""
    g0, gp = root(P0, 16), root(p, 16)
    per = []
    for j in range(1, 16, 2):
        z16 = pow(g0, j, P0)
        per.append(lam(P0, pow(z16, 16 // N, P0), N, su, sw, a))
    common = set(map(tuple, per[0][0]))
    for S, _ in per[1:]:
        common &= set(map(tuple, S))
    # characteristic-0 bad sets = bad under every embedding; challenges compared as 8-tuples
    keys = set()
    for T in common:
        keys.add(tuple(G[[tuple(x) for x in S].index(T)] for S, G in per))
    lp = []
    for j in range(1, 16, 2):
        z16 = pow(gp, j, p)
        S, G = lam(p, pow(z16, 16 // N, p), N, su, sw, a)
        lp.append(len(set(G)))
    return len(common), len(keys), max(lp), min(lp)


def binomial_lines(N):
    m = N // 2
    syn = [((j, 0),) for j in range(1, m + 1)] + [((i, 0), (j, d)) for i in range(1, m + 1) for j in range(i + 1, m + 1) for d in range(N)]
    for su in syn:
        for sw in syn:
            if su == sw or (len(su) == 1 and len(sw) == 1 and su[0][0] == sw[0][0]):
                continue
            yield list(su), list(sw)


if __name__ == "__main__":
    N = 8
    lines = list(binomial_lines(N))
    print(f"(O1) N = 8: {len(lines)} binomial pencils (no symmetry reduction)")
    best = {a: (0, None) for a in range(1, 4)}
    fold = {a: {"equal": 0, "same_lambda_extra_sets": 0, "larger": 0, "examples": []} for a in range(1, 4)}
    g0, gp = root(P0, 16), root(p, 16)
    for su, sw in lines:
        for a in range(1, 4):
            S8, G8 = lam(p, pow(gp, 2, p), 8, su, sw, a)
            l8 = len(set(G8))
            if l8 > best[a][0]:
                best[a] = (l8, (su, sw))
            # fold: positions j -> 2j, exponents of zeta_8 -> zeta_16^(2e)
            su16 = [(2 * j, 2 * e) for j, e in su]
            sw16 = [(2 * j, 2 * e) for j, e in sw]
            S16, G16 = lam(p, gp, 16, su16, sw16, 2 * a)
            l16 = len(set(G16))
            assert l16 >= l8
            closed = sum(1 for T in S16 if all((x + 8) % 16 in T for x in T))
            if l16 == l8 and closed == len(S16):
                fold[a]["equal"] += 1
            elif l16 == l8:
                fold[a]["same_lambda_extra_sets"] += 1
            else:
                fold[a]["larger"] += 1
                if len(fold[a]["examples"]) < 3:
                    fold[a]["examples"].append((su, sw, l8, l16, len(S16) - closed))
    for a in range(1, 4):
        l, L = best[a]
        s0, l0, lpmax, lpmin = char0_and_p(8, L[0], L[1], a)
        print(f"  rung {a} (t = {4 - a}): max Lambda at p = {l} on {L}; that line: char 0 {l0} ({s0} sets), at p over embeddings [{lpmin}, {lpmax}]")
    print("(O2) fold x -> x^2: N = 8 line at rung a vs its pull-back on mu_16 at rung 2a")
    for a in range(1, 4):
        f = fold[a]
        print(f"  rung {a} -> {2 * a}: Lambda equal, all bad sets fold-closed {f['equal']}; Lambda equal with extra non-closed sets {f['same_lambda_extra_sets']}; Lambda larger {f['larger']}; examples of larger (su, sw, L8, L16, non-closed sets) {f['examples']}")
