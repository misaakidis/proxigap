"""Lane L2, task (a): the frame of the section 110 orbit's lift cascade at level 64.

Every class set of the orbit is S = c * S0 mod 64 with S0 = (1, 5, 9, 17, 33, 37, 49) and c = 1 mod 4 unique.
Roles: octagon c, 17c, 33c, 49c (= c, c+16, c+32, c+48 mod 64); third pair 5c, 37c; lone point 9c.
Normal form: divide every lifted exponent by k_c mod 128 (the Galois element sending x_c to zeta); the class set becomes S0 with
the point 1 at lift 0, and the six remaining lift bits lam_j (k~_j = j + 64 lam_j) are Galois invariants.
Cascade (claimed): active iff lam33 != lam17 ^ lam49; inactive -> u = 4; active: lam17 = 1 -> 36; lam17 = 0, lam33 = 0 -> 52;
lam17 = 0, lam33 = 1 -> 68 if lam5 == lam37 else 60.
Intrinsic: in a quarter-turn pair {x, i x} call x the leading point.  alpha = [leader of A = {x_c, x_33c} is x_33c],
beta = [leader of B = {x_17c, x_49c} is x_49c], gamma = [x_17c = x_c^17], tau = [leader of T = {x_5c, x_37c} is x_37c].
Then alpha = lam33, beta = lam17 ^ lam49, gamma = 1 - lam17, tau = lam5 ^ lam37.
Also re-runs the naive transfer of M19 (orbit_frame.py) for comparison.
"""
import itertools, sys, time, json
sys.path.insert(0, '/home/marios/source/proxigap/experiments')
from o026gi_coset_law import Cyc
from o026kj_rotation_pencil import energy, skeleton

n, N2, M = 64, 128, 6
S0 = (1, 5, 9, 17, 33, 37, 49)
orient = lambda k, kp: (((k + kp + 2) % N2) >> M) & 1
inv = lambda a, m: pow(a, -1, m)


def cascade_normal(lam):
    act = lam[33] != (lam[17] ^ lam[49])
    if not act:
        return 4
    if lam[17] == 1:
        return 36
    if lam[33] == 0:
        return 52
    return 68 if lam[5] == lam[37] else 60


def cascade_intrinsic(kk, c):
    # kk: dict class -> lifted exponent; c: base class
    cl = lambda j: (j * c) % n
    lead_is_second = lambda p, q: int((kk[q] - kk[p]) % N2 == 96)  # leader of {x_p, x_q} is x_q  iff x_p = i x_q iff k_p = k_q + 32
    alpha = lead_is_second(cl(1), cl(33))
    beta = lead_is_second(cl(17), cl(49))
    tau = lead_is_second(cl(5), cl(37))
    gamma = int(kk[cl(17)] == (17 * kk[cl(1)]) % N2)
    if alpha == beta:
        return 4
    if gamma == 0:
        return 36
    if alpha == 0:
        return 52
    return 68 if tau == 0 else 60


if __name__ == "__main__":
    t0 = time.time()
    C = Cyc(n)
    sets = sorted({tuple(sorted((c * j) % n for j in S0)) for c in range(1, n, 4)})
    assert len(sets) == 16
    rep = (1, 13, 29, 33, 45, 53, 61)
    assert rep in sets
    ok_norm = ok_intr = ok_naive = total = 0
    rows = []
    for cs in sets:
        c = [c for c in range(1, n, 4) if tuple(sorted((c * j) % n for j in S0)) == cs][0]
        E = min(energy(S, n) for S in itertools.combinations(cs, 5))
        sk = skeleton(C, list(cs))
        assert sk == 44
        c0 = min(x for x in cs if all((x + 16 * j) % n in cs for j in range(4)))
        prsT = [(a, b) for a, b in itertools.combinations(cs, 2) if (b - a) % n == n // 2 and a not in [(c0 + 16 * j) % n for j in range(4)]][0]
        urows = []
        for L in range(128):
            ks = [x + n * ((L >> i) & 1) for i, x in enumerate(cs)]
            u = C.val(C.G(ks)) - (28 + n + E) - sk
            urows.append(u)
            kk = dict(zip(cs, ks))
            ic = inv(kk[c], N2)
            lam = {j: (((kk[(j * c) % n] * ic) % N2) - j) // n for j in S0}
            assert lam[1] == 0 and all(((kk[(j * c) % n] * ic) % N2) % n == j for j in S0)
            ok_norm += cascade_normal(lam) == u
            ok_intr += cascade_intrinsic(kk, c) == u
            total += 1
        rows.append(dict(cs=cs, c=c, c0=c0, u=urows))
        # naive transfer (orbit_frame.py, best choice gi=0, gj=1, oi=0)
        u0 = urows[0]
        lb = lambda L, x: (L >> cs.index(x)) & 1
        lk = lambda L, x: x + n * lb(L, x)
        def feats(L):
            A = (c0, (c0 + 32) % n); B = ((c0 + 16) % n, (c0 + 48) % n)
            h = orient(lk(L, A[0]), lk(L, A[1])) ^ orient(lk(L, B[0]), lk(L, B[1]))
            g = lb(L, c0) ^ lb(L, (c0 + 16) % n)
            oo = orient(lk(L, A[0]), lk(L, A[1]))
            o3 = orient(lk(L, prsT[0]), lk(L, prsT[1]))
            return h, g, oo, o3
        h0 = feats(0)[0]; hs = h0 if u0 > 4 else 1 - h0
        for L in range(128):
            h, g, oo, o3 = feats(L)
            pred = 4 if h != hs else (36 if g == 0 else (52 if oo == 0 else (68 if o3 == 0 else 60)))
            ok_naive += pred == urows[L]
        print(cs, 'c =', c, 'c0 =', c0, 'u-hist', {v: urows.count(v) for v in sorted(set(urows))}, f'[{time.time()-t0:.0f}s]', flush=True)
    print('normal-form cascade', ok_norm, '/', total)
    print('intrinsic cascade', ok_intr, '/', total)
    print('naive transfer (M19)', ok_naive, '/', total)
    json.dump(rows, open(__file__.rsplit('/', 1)[0] + '/orbit_u.json', 'w'))
    print(f'runtime {time.time()-t0:.0f}s')
