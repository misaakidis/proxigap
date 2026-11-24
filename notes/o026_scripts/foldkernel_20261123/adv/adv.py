"""Forcing adversary for RS[F_p, mu_N, N - D] at excess a (e = D - a), syndrome space F_p^D (s_j, j = 1..D).

Fixing challenges lam_1..lam_k and target supports E_1..E_k, the condition  s_u + lam_j s_v in Pi_{E_j}  is LINEAR in
(s_u, s_v): a*k equations, 2D unknowns, so any k <= (2D - 1)/a targets are met by some line (lam = inf means s_v).
The adversary chooses targets and challenges; we measure the total number of distinct bad challenges (non-CA lines)
and the AMPLIFICATION = total - k (bad challenges the adversary did not force).

Target strategies (each run with random challenges):
  random    k random e-subsets
  rot-res   k supports of the form (union of mu_M-cosets) + common residual R, |R| <= a - 1   (fold-structured)
  dih-res   k supports of the form (union of reflection pairs {i, c - i}) + common residual    (dihedral-structured)
  rot-free  as rot-res but each target with its own residual                                  (fold, no common core)
  pencil    k members of a split pencil: E_j = T + (coset of mu_L), T common, challenges = the pencil's own parameters
  near-rot  rot-res with one point of one coset moved (perturbed structure)
  climb     hill climb: start random; repeatedly swap a target for a currently-bad support or a random one, keep if
            the total does not decrease (adversary using the line's own spontaneous hits)
usage: python3 adv.py N D a p trials [seed]
"""
import sys, itertools, random
import numpy as np

N, D, a, p, TR = map(int, sys.argv[1:6])
SEED = int(sys.argv[6]) if len(sys.argv) > 6 else 1
KINDS = (sys.argv[7].split(',') if len(sys.argv) > 7 else ['random', 'rot-res', 'rot-free', 'dih-res', 'near-rot', 'pencil'])
e = D - a
K = (2 * D - 1) // a                      # forcible targets
rng = random.Random(SEED)
g = next(g for g in range(2, p) if pow(pow(g, (p - 1) // N, p), N // 2, p) != 1)
w = pow(g, (p - 1) // N, p)
dom = [pow(w, i, p) for i in range(N)]
subs = list(itertools.combinations(range(N), e))
index = {S: k for k, S in enumerate(subs)}


def locator(S):
    c = [1]
    for i in S:
        nc = [0] * (len(c) + 1)
        for t, co in enumerate(c):
            nc[t + 1] = (nc[t + 1] + co) % p
            nc[t] = (nc[t] - dom[i] * co) % p
        c = nc
    return c


L = np.array([locator(S) for S in subs], dtype=np.int64)      # (n, e+1)


def moments(s):
    out = np.zeros((len(subs), a), dtype=np.int64)
    for r in range(a):
        acc = np.zeros(len(subs), dtype=np.int64)
        for i in range(e + 1):
            acc = (acc + L[:, i] * int(s[r + i])) % p
        out[:, r] = acc
    return out


def bad(su, sv):
    """dict lam -> list of support indices; None if CA (both endpoints in one Pi_E)."""
    A, B = moments(su), moments(sv)
    if (np.all(A == 0, axis=1) & np.all(B == 0, axis=1)).any():
        return None
    ok = np.ones(len(subs), dtype=bool)
    for r1 in range(a):
        for r2 in range(r1 + 1, a):
            ok &= (A[:, r1] * B[:, r2] - A[:, r2] * B[:, r1]) % p == 0
    out = {}
    for k in np.nonzero(ok)[0]:
        rr = next((r for r in range(a) if B[k, r]), None)
        lam = 'inf' if rr is None else int((-A[k, rr] * pow(int(B[k, rr]), p - 2, p)) % p)
        out.setdefault(lam, []).append(int(k))
    return out


def nullspace(Mx):
    Mx = [list(map(int, r)) for r in Mx]
    n = 2 * D
    piv = []; r = 0
    for c in range(n):
        s = next((i for i in range(r, len(Mx)) if Mx[i][c] % p), None)
        if s is None:
            continue
        Mx[r], Mx[s] = Mx[s], Mx[r]
        iv = pow(Mx[r][c], p - 2, p)
        Mx[r] = [x * iv % p for x in Mx[r]]
        for i in range(len(Mx)):
            if i != r and Mx[i][c] % p:
                f = Mx[i][c]
                Mx[i] = [(x - f * y) % p for x, y in zip(Mx[i], Mx[r])]
        piv.append(c); r += 1
        if r == len(Mx):
            break
    free = [c for c in range(n) if c not in piv]
    basis = []
    for fc in free:
        v = [0] * n; v[fc] = 1
        for i, pc in enumerate(piv):
            v[pc] = (-Mx[i][fc]) % p
        basis.append(v)
    return basis


def force(targets, lams):
    """lines through the targets at the given challenges; returns (su, sv) or None."""
    rows = []
    for S, lam in zip(targets, lams):
        c = locator(S)
        for r in range(a):
            row = [0] * (2 * D)
            for i in range(e + 1):
                if lam == 'inf':
                    row[D + r + i] = c[i]
                else:
                    row[r + i] = c[i]; row[D + r + i] = c[i] * lam % p
            rows.append(row)
    B = nullspace(rows)
    if not B:
        return None
    v = [0] * (2 * D)
    for b in B:
        t = rng.randrange(1, p)
        v = [(x + t * y) % p for x, y in zip(v, b)]
    return v[:D], v[D:], len(B)


def rand_lams(k):
    ls = ['inf', 0] + rng.sample(range(1, p), k - 2)
    return ls[:k]


def cosets(M):
    step = N // M
    return [tuple(sorted((i + step * t) % N for t in range(M))) for i in range(step)]


def struct_targets(k, kind):
    """k distinct e-subsets: unions of orbits + residual."""
    out = set(); tries = 0
    R = tuple(sorted(rng.sample(range(N), (e % 2) if kind != 'rot-free' else 0)))
    while len(out) < k and tries < 10000:
        tries += 1
        if kind in ('rot-res', 'near-rot', 'rot-free'):
            orbits = cosets(2)
        else:
            c = rng.randrange(N) if not out else c0
            orbits = [tuple(sorted({i, (c - i) % N})) for i in range(N)]
            orbits = list(set(o for o in orbits if len(o) == 2))
        if not out and kind == 'dih-res':
            c0 = c
        res = R if kind != 'rot-free' else tuple(sorted(rng.sample(range(N), e % 2 + 2 * rng.randint(0, (a - 1) // 2))))
        need = (e - len(res)) // 2
        pool = [o for o in orbits if not set(o) & set(res)]
        if len(pool) < need:
            continue
        S = set(res)
        for o in rng.sample(pool, need):
            S |= set(o)
        if len(S) != e:
            continue
        out.add(tuple(sorted(S)))
    out = list(out)
    if kind == 'near-rot' and out:
        S = list(out[0]); i = rng.randrange(e)
        cand = [x for x in range(N) if x not in S]
        S[i] = rng.choice(cand); out[0] = tuple(sorted(S))
    return out


def pencil_targets(k):
    """E = T + coset of mu_Lp ; the pencil Lambda_T (x^Lp - beta); challenge = beta."""
    Lp = 2 if e % 2 else 2
    t = e - Lp
    T = tuple(sorted(rng.sample(range(N), t)))
    cs = [c for c in cosets(Lp) if not set(c) & set(T)]
    rng.shuffle(cs)
    tg, ls = [], []
    for c in cs[:k]:
        tg.append(tuple(sorted(set(T) | set(c))))
        ls.append(pow(dom[c[0]], Lp, p))
    return tg, ls


LF = {}
def radius(su, sv):
    for f in range(e, min(D, N)):
        if f not in LF:
            Sf = list(itertools.combinations(range(N), f))
            LF[f] = (Sf, np.array([locator(S) for S in Sf], dtype=np.int64))
        Sf, Lf = LF[f]
        ok = np.ones(len(Sf), dtype=bool)
        for s in (su, sv):
            for r in range(D - f):
                acc = np.zeros(len(Sf), dtype=np.int64)
                for i in range(f + 1):
                    acc = (acc + Lf[:, i] * int(s[r + i])) % p
                ok &= acc == 0
        if ok.any():
            return f
    return D


def run_one(kind):
    if kind == 'random':
        tg = [tuple(sorted(rng.sample(range(N), e))) for _ in range(K)]; ls = rand_lams(K)
    elif kind == 'pencil':
        tg, ls = pencil_targets(K)
    else:
        tg = struct_targets(K, kind); ls = rand_lams(len(tg))
    if len(set(tg)) < len(tg):
        return None
    f = force(tg, ls)
    if f is None:
        return None
    su, sv, dim = f
    b = bad(su, sv)
    if b is None:
        return ('CA', dim)
    return (len(b), dim, len(tg), radius(su, sv))


def climb(steps):
    tg = [tuple(sorted(rng.sample(range(N), e))) for _ in range(K)]; ls = rand_lams(K)
    best = -1
    for _ in range(steps):
        f = force(tg, ls)
        b = bad(f[0], f[1]) if f else None
        tot = len(b) if b else -1
        if tot >= best:
            best = tot; cur = (list(tg), list(ls), b)
        tg, ls, b = list(cur[0]), list(cur[1]), cur[2]
        j = rng.randrange(K)
        extra = [(lam, ks) for lam, ks in (b or {}).items() if lam not in ls]
        if extra and rng.random() < 0.5:
            lam, ks = rng.choice(extra); tg[j] = subs[rng.choice(ks)]; ls[j] = lam
        else:
            tg[j] = tuple(sorted(rng.sample(range(N), e)))
            if ls[j] not in ('inf', 0):
                ls[j] = rng.randrange(1, p)
        if len(set(tg)) < K or len(set(map(str, ls))) < K:
            tg, ls = list(cur[0]), list(cur[1])
    return best


print(f"N={N} D={D} a={a} e={e} p={p} forcible k={K} free count 2(D-2)/(a-1)={2*(D-2)/(a-1):.2f} "
      f"glass per line C(N,e)/p^(a-1)={len(subs)/p**(a-1):.2e}", flush=True)
for kind in KINDS:
    hist = {}; ca = 0
    for _ in range(TR):
        r = run_one(kind)
        if r is None:
            continue
        if r[0] == 'CA':
            ca += 1; continue
        amp = (r[0] - r[2], 'f=%d' % r[3])
        hist[amp] = hist.get(amp, 0) + 1
    print(f"  {kind:9s} amplification hist {dict(sorted(hist.items(), key=str))}  CA={ca}", flush=True)
cl = [climb(60) for _ in range(max(1, TR // 20))]
print(f"  climb     best totals {sorted(cl)[-5:]} (forced {K})", flush=True)
