"""Round note §347: at most three near-CA sets through each core (about 30 seconds).

Setting (CONDITIONAL_SAFETY Lemmas 4-5): a pencil Pi of functionals on F[Y]_{<=m+1}, non-degenerate (no functional
of Pi supported on <= m-1 labels of mu_n').  A near-CA set is U in mu_n', |U| = m+1, with Pi inside span{ev_U},
equivalently phi(sigma_U) = 0 for phi in Pi (sigma_U the locator), i.e. U is a common zero of the two polarized
(blossomed) symmetric (m+1)-tensors of Pi.

Claims.
 (a) [P] Contraction.  For a core P (|P| = m-2) the U containing P are P+T with T a 3-set and the cubic locator
     sigma_T in the 2-dimensional kernel {g in F[Y]_{<=3} : sigma_P g in Pi^perp}: a line in P^3 of cubics.  Different
     T on one line are disjoint.  Double counting: |U-sets| C(m+1,3) <= K C(n', m-2), and the mean number of
     completions per base is at most 1 + 3K/(n'-m+2), K the maximum number of U through a core.
 (b) [P] Norm rigidity.  For three disjoint 3-sets of mu_n' (n' = 2^k), collinearity of their cubic locators mod a
     prime above r implies collinearity in characteristic 0 when r > 108^(n'/4): the minors D013, D023 have reduced
     coefficient vectors with |a_k| <= 6 and l1 <= 18, so trace energy S <= 108 and |Norm| <= S^(n'/4); if both vanish
     but rank is 3, the three products are equal and D012 = pi * D'' with D'' anti-invariant under conjugation, so a
     prime of the real subfield (norm r) divides i D'', whose norm is at most 54^(n'/4).  BLS12-381: 108^32 = 2^216.2
     < r = 2^254.86 at n' = 128.
 (c) [T] Census.  Over F_p (p = 2147483777), K(n') = 3 for n' = 16, 32, 64 (here) and n' = 128 (scratch run
     notes/o026_scripts/cubic_lines_20261203/k128.out, about 10 minutes: 5220 lines through 2667 rotation
     representatives, all with exactly 3 disjoint triples, none in a product plane).  A census over one prime bounds
     characteristic 0 from above (mu_n' reduces injectively, collinearity reduces); with (b) it bounds F_r.
 (d) [P]+[T] At the prize (n' = 128, m = 60): mean completions <= 1 + 9/70 = 1.1286, against the 1.560 that (H2)
     asks for and the 1.574 that Delsarte's bound gives.
 (e) [T] End to end at n' = 16, m = 5: adversarial pencils through a K = 3 line have at most 3 U per core.
"""
import itertools, math, random
import numpy as np

R_BLS = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001


# ---------- (b) coefficient structure of the collinearity minors ----------
def reduced(mons, n):
    h = n // 2; a = [0] * h
    for e, s in mons:
        e %= n
        if e >= h: a[e - h] -= s
        else: a[e] += s
    return a

SIGNS = [(1, 2, 1), (2, 0, 1), (0, 1, 1), (2, 1, -1), (0, 2, -1), (1, 0, -1)]

def minor(T, row, n):
    mons = []
    for i, j, s in SIGNS:
        b = sum(T[j])
        if row == 1: terms = list(T[i])
        else: terms = [T[i][0] + T[i][1], T[i][0] + T[i][2], T[i][1] + T[i][2]]
        mons += [(x + b, s) for x in terms]
    return reduced(mons, n)

def check_norm(n, trials, rng):
    trip = list(itertools.combinations(range(n), 3)); worst = 0
    for _ in range(trials):
        T = rng.sample(trip, 3)
        if len(set(T[0]) | set(T[1]) | set(T[2])) < 9: continue
        for row in (1, 2):
            a = minor(T, row, n)
            assert max(map(abs, a)) <= 6 and sum(map(abs, a)) <= 18
            worst = max(worst, sum(x * x for x in a))
    assert worst <= 108
    return worst


# ---------- (c) census of lines with pairwise-disjoint triples ----------
def prim(p, n):
    for g in range(2, p):
        z = pow(g, (p - 1) // n, p)
        if pow(z, n // 2, p) != 1: return z

def census(n, p):
    z = prim(p, n); Z = np.array([pow(z, i, p) for i in range(n)], dtype=np.int64)
    tr = np.array(list(itertools.combinations(range(n), 3)), dtype=np.int64); x = Z[tr]
    P = np.stack([(x[:, 0] + x[:, 1] + x[:, 2]) % p,
                  (x[:, 0] * x[:, 1] % p + x[:, 0] * x[:, 2] % p + x[:, 1] * x[:, 2] % p) % p,
                  x[:, 0] * x[:, 1] % p * x[:, 2] % p], 1)
    canon = lambda t: min(tuple(sorted((a + s) % n for a in t)) for s in range(n))
    reps = [i for i, t in enumerate(map(tuple, tr.tolist())) if t[0] == 0 and canon(t) == t]
    A, B, C = [np.uint64(v) for v in (0x9E3779B97F4A7C15, 0xC2B2AE3D27D4EB4F, 0x165667B19E3779F9)]
    stat = {}
    for r in reps:
        sel = np.nonzero(~np.isin(tr, tr[r]).any(1))[0]
        d = (P[sel] - P[r]) % p
        piv = np.where(d[:, 0] != 0, 0, np.where(d[:, 1] != 0, 1, 2))
        v = d[np.arange(len(d)), piv]; inv = np.ones_like(v); b = v.copy(); e = p - 2
        while e:
            if e & 1: inv = inv * b % p
            b = b * b % p; e >>= 1
        dn = d * inv[:, None] % p
        key = dn[:, 0].astype(np.uint64) * A + dn[:, 1].astype(np.uint64) * B + dn[:, 2].astype(np.uint64) * C + piv.astype(np.uint64)
        o = np.argsort(key); ks = key[o]
        for kv in np.unique(ks[np.nonzero(ks[1:] == ks[:-1])[0]]):
            js = sel[o[ks == kv]]; ts = [set(tr[j].tolist()) for j in js]; best = 0
            for k in range(len(ts), 1, -1):
                if any(all(not (ts[a] & ts[b]) for a, b in itertools.combinations(cc, 2))
                       for cc in itertools.combinations(range(len(ts)), k)):
                    best = k; break
            if best:
                key2 = (best + 1, len(set(int(P[j, 2]) for j in js)) == 1)
                stat[key2] = stat.get(key2, 0) + 1
    return len(reps), stat


# ---------- (e) end to end ----------
def end_to_end(rng):
    p = 2**64 - 2**32 + 1  # Goldilocks prime, = 1 mod 2^32
    assert pow(3, p - 1, p) == 1 and (p - 1) % 16 == 0
    n, m = 16, 5
    g = next(g for g in range(2, 99) if pow(pow(g, (p - 1) // n, p), n // 2, p) != 1)
    z = pow(g, (p - 1) // n, p); Z = [pow(z, i, p) for i in range(n)]
    def loc(S):
        c = [1]
        for s in S: c = [(a - Z[s] * b) % p for a, b in zip(c + [0], [0] + c)]
        return c
    def rank(M):
        M = [r[:] for r in M]; rk = 0
        for c in range(len(M[0])):
            piv = next((i for i in range(rk, len(M)) if M[i][c]), None)
            if piv is None: continue
            M[rk], M[piv] = M[piv], M[rk]; iv = pow(M[rk][c], p - 2, p); M[rk] = [v * iv % p for v in M[rk]]
            for i in range(len(M)):
                if i != rk and M[i][c]:
                    f = M[i][c]; M[i] = [(a - f * b) % p for a, b in zip(M[i], M[rk])]
            rk += 1
        return rk
    line = [(0, 1, 8), (2, 9, 10), (3, 5, 7)]  # a K = 3 line at n' = 16
    used = set(sum(line, ())); out = []
    for _ in range(3):
        core = rng.sample([i for i in range(n) if i not in used], 3)
        G = [loc(sorted(core + list(t))) for t in line]
        assert rank(G) == 2  # three collinear locators span a plane of dimension two
        while rank(G) < m: G.append(loc(sorted(rng.sample(range(n), m + 1))))
        S = [U for U in itertools.combinations(range(n), m + 1) if rank(G + [loc(U)]) == m]
        per = {}
        for U in S:
            for Q in itertools.combinations(U, m - 2): per[Q] = per.get(Q, 0) + 1
        assert sum(per.values()) == len(S) * math.comb(m + 1, 3)
        assert per[tuple(sorted(core))] == 3 and max(per.values()) <= 3
        out.append(len(S))
    return out


if __name__ == "__main__":
    rng = random.Random(347)
    # (b)
    lr = math.log2(R_BLS)
    assert 254.85 < lr < 254.86 and (R_BLS - 1) % 2**32 == 0
    assert 32 * math.log2(108) < lr and 32 * math.log2(54) < lr and 64 * math.log2(108) > lr
    print(f"(b) 108^32 = 2^{32*math.log2(108):.1f}, 54^32 = 2^{32*math.log2(54):.1f} < r = 2^{lr:.2f}; level 256 fails")
    print("(b) trace energy worst:", {n: check_norm(n, 20000, rng) for n in (16, 64, 128)})
    # (c)
    p = 2147483777
    expect = {16: (None, {(3, False)}), 32: (155, {(3, False): 180}), 64: (651, {(3, False): 1092})}
    for n in (16, 32, 64):
        reps, stat = census(n, p)
        print(f"(c) n'={n}: reps {reps}, lines {stat}")
        assert set(stat) == {(3, False)}
        if expect[n][0]: assert reps == expect[n][0] and stat == expect[n][1]
    K128 = {(3, False): 5220}  # scratch run, k128.out
    K = 3
    # (d)
    n1, m = 128, 60
    share = K * math.comb(n1, m - 2) * math.comb(m + 1, 2) / (math.comb(m + 1, 3) * math.comb(n1, m - 1))
    assert abs(share - 3 * K / (n1 - m + 2)) < 1e-12
    assert 1 + share < 1.560 < 1 + 1830 / 3188.8
    assert (0.56 * (n1 - m + 2) / 3) > 13 > 3
    print(f"(d) mean completions <= 1 + 9/70 = {1+share:.4f}; (H2) needs 1.560; Delsarte 1.574; K may grow to 13")
    # (e)
    print("(e) |U-sets| on three adversarial pencils:", end_to_end(rng))
    print("ok")
