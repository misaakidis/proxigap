#!/usr/bin/env python3
"""o026ur -- the adjacency inequality, the second moment over primes, and the phase-matching dichotomy (round note section 183).

OBJECT.  RS[F, mu_N, k], rate 1/2 here (N = 16, k = 8, D = N - k = 8 syndromes), margin a, error sets T of size t = D - a, cores T0 of
size t - 1.  A line is given by its two syndrome vectors (su, sw) in Z[zeta_N]^D (exact, Z[x]/(x^{N/2}+1)); the window of T is
E_j(T; f) = sum_i v_i s_{i+j}(f), V_T(X) = prod_{tau in T}(X - tau) = sum_i v_i X^i, j < D - |T| (the engine of ns1011 / o026ul; it is the
quotient F^{N-k}/col(H_T) in coordinates, lane note on the one-point step).  T is BAD over a field iff its 2 x a window has rank exactly
one with w-row nonzero (equivalently: all 2 x 2 minors vanish and the w-row does not).  Reduction modulo the degree-one prime
p_p = (p, zeta - omega_p), one fixed omega_p of order N per prime p = 1 (mod N).  ACCIDENT at p: bad modulo p_p and not bad over
Q(zeta_N).  e(T0) = number of x not in T0 with T0 u {x} bad (resp. accident: e_acc).  Xi_1(p) = sum_T0 e_acc(e_acc - 1) = ordered accident
pairs at Johnson distance 1; Xi_{>=2}(p) = A(p)(A(p) - 1) - Xi_1(p).

CLAIMS (each an assert):
 S1 [P, checked exactly in Z[zeta_16]]  trichotomy and adjacency inequality over Q(zeta_16): every core of rank 2 has e <= 2, every core of
    rank 1 with nonzero w-row (= bad at margin a+1) has e >= N - t, every other core has e = 0; sum e(e-1) <= t|Bad_t| + (N-t+1)(N-t)|Bad_{t-1}^{(a+1)}|.
    Lines: coordinate (a = 2, 3, 4), two-term M=1 (a = 2), level-2 Klein line of o026gb (a = 2, 3, 4; the one with degenerate cores),
    a generic line with all syndromes single roots of unity (a = 2, 3).  Numbers in TABLE_S1.
 S2 [P, checked over F_p]  the same for 12 random lines over F_p, p in {17, 97, 113, 193}, a in {2, 3} (any field).
 S3 [P, checked]  accident form: at every prime p = 1 mod 16, p < 2^14 (211 primes), for the coordinate (a=2), Klein (a=2, 3) and generic
    (a=2, 3) lines: cores of characteristic-zero rank <= 1 have e_acc = 0; cores of rank 2 mod p have e_p <= 2; cores bad mod p at margin
    a+1 have e_p >= N - t; Xi_1(p) <= t A(p) + (N-t+1)(N-t) A^{(a+1)}(p).  Xi_1 recomputed by direct pair enumeration at every prime with
    A(p) <= 3000.
 S4 [P, checked]  first moments by the height lemma with the proved house bound
    house(U_j) <= sum_i C(t, i) l1(su_{i+j}),  house(m_ij) <= hU_i hW_j + hU_j hW_i   (|sigma(e_m(T))| <= C(t, m)):
    max_sigma |sigma(D_T)| <= bound for every T; log2|N(D_T)| <= 4 log2 ||c(T)||^2 (AM-GM); per octave b = 4..13,
    sum_{p in P_b} A(p) <= sum_T #{p in P_b : p | N(D_T)} <= sum_T floor(log2|N(D_T)| / b).
 S5 [P identity, T numbers]  sum_p A^2 = sum_p A + Xi_1 + Xi_{>=2} over the 211 primes; Xi_{>=2} split by the exact stabiliser H_line of the
    line in Dih_16 (elements sending every minor vector to a root-of-unity multiple; accident status is H-invariant at every prime):
    Xi_orb (far pairs in one H-orbit) <= (|H| - 1) sum_p A, and by the value classes (minor vectors up to a root of unity, which contain the
    orbits): Xi_val <= (max class - 1) sum_p A; Xi_ind = the rest, against its independent-model size.  TABLE_S5 =
    (M, sum A, Xi_1, Xi_>=2, sum A^(a+1), max A, Xi_orb, Xi_val, |H_line|, max class); per-octave rows for the generic line.
 S6 [P, checked]  phase matching on the antipodal-pair families.  Coordinate line, a = 2: D(T) = -e_1(T) = -e_1(Q(T)), Q(T) = the points of
    T whose antipode is not in T, so each family Y_Q = {P u Q : P antipodally closed} has L_Y = 0 and is all-or-none at every prime; the
    matched primes are the p with e_1(Q) in p_p, at most log2 N(e_1 Q) / b per octave; |Q| = 2 has 2-power norm and is never matched.
    Klein line, a = 2: the same decomposition, L_Y computed per family; at every phase-matched (family, prime) the family is all-or-none.
 S8 [P, checked]  the d-point inequality (a'), d = 1, 2, 3: with c_j(U) = #{bad sets at margin a+j of size t-j containing U}, |U| = t-d,
    (d-j) c_j(U) <= 2 C(N-t+d, d-j-1) + (N-t+j-1) c_{j+1}(U) for every U and j < d; hence c_0(U) <= P_d (P_1, P_2, P_3 = 2, 21, 121 at
    (N, t) = (16, 6)) unless U is bad at margin a+d; and Xi_d <= (P_d - 1) C(t,d)|Bad_t| + K_d(K_d - 1)|Bad^{(a+d)}_{t-d}| (form I),
    Xi_d <= (alpha_0 - 1) C(t,d)|Bad_t| + beta_0 C(t-1,d-1) K_d |Bad^{(a+1)}_{t-1}| (form II), K_d = C(N-t+d, d), alpha_0 = 2C(N-t+d,d-1)/d,
    beta_0 = (N-t-1)/d; checked over Q(zeta_16) (coordinate, Klein, generic lines), in accident form at all 211 primes, and on four random
    lines over F_17, F_97.  TABLE_S8.
 S7 [D, instance numbers]  BLS12-381 octave [2^254, 2^255), s = 2^126.857, cell (256, 2), one-class line with the worst one-hot house bound:
    Markov <= 2^131.72 possibly bad primes (fraction 2^-107.82 of 2^239.54); Chebyshev with the proved near pairs d <= D and Xi_ind,>D <= s^2:
    2^18.91, 2^30.87, 2^41.71 for D = 1, 2, 3; independent-model size of Xi_ind 2^233.79 against s^2 = 2^253.71; on the coordinate line the
    value classes (antipodal families and their rotations) carry a coherent far-pair mass ~2^315.75 in the random model.
Runtime: about 1.5 minutes single core (87 s wall, 105 s on a more loaded run), peak 150 MB.  Toy conductor N = 16 and exact formulas only; the prize is not proved.
"""
import os, sys, math, random, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
for d in (HERE, "/home/marios/source/proxigap/experiments"):
    if os.path.exists(os.path.join(d, "ns1011_squeezed_window.py")): sys.path.insert(0, d); break
import ns1011_squeezed_window as W
import o026gb_mixed_stratum as G

N = 16; K = N // 2; D = N - K; H8 = N // 2          # Z[zeta_16] = Z[x]/(x^8 + 1)
VERB = "-v" in sys.argv

# ---------------------------------------------------------------- exact Z[zeta_N] arithmetic (numpy int64 / python int)
MZ = np.zeros((N, H8, H8), dtype=np.int64)          # MZ[i] @ v = zeta^i * v
for i in range(N):
    for j in range(H8):
        k = i + j; s = 1
        while k >= H8: k -= H8; s = -s
        MZ[i][k, j] = s
MZT = np.ascontiguousarray(np.transpose(MZ, (0, 2, 1)))
SNEG = np.zeros((H8, H8, H8), dtype=np.int64)       # negacyclic product tensor
for i in range(H8):
    for j in range(H8):
        k = i + j
        if k < H8: SNEG[i, j, k] = 1
        else: SNEG[i, j, k - H8] = -1
def zmul(A, B): return np.einsum('ni,nj,ijk->nk', A, B, SNEG)

def mono(e, c=1):
    v = np.zeros(H8, dtype=np.int64); e %= N
    if e >= H8: v[e - H8] = -c
    else: v[e] = c
    return v

# ---------------------------------------------------------------- lines
def line(fam, a, seed=0):
    su = np.zeros((D, H8), dtype=np.int64); sw = np.zeros((D, H8), dtype=np.int64)
    if fam == "klein":
        u, w = G.line_for(N, K); return np.array(u, dtype=np.int64), np.array(w, dtype=np.int64)
    if fam == "generic":
        rnd = random.Random(seed)
        for m in range(D): su[m] = mono(rnd.randrange(N)); sw[m] = mono(rnd.randrange(N))
        return su, sw
    sw[D - 1] = mono(0)
    if fam == "coord": su[D - 1 - a] = mono(0)
    elif fam == "tt": su[D - 2] += mono(0); su[a - 2] += mono(0)          # M = 1: x^{k+1} + x^{N-a+1}
    return su, sw

# ---------------------------------------------------------------- windows of all sets (size t) and cores (size t-1)
def windows(su, sw, t, step):
    cm, cU, cW, sm, sU, sW = [], [], [], [], [], []
    def rec(depth, start, mask, U, Wv):
        if depth == t - 1:
            cm.append(mask); cU.append(U); cW.append(Wv)
            for i in range(start, N):
                U2, W2 = step(U, i), step(Wv, i); sm.append(mask | 1 << i); sU.append(U2); sW.append(W2)
            return
        for i in range(start, N - (t - 1 - depth) + 1):
            rec(depth + 1, i + 1, mask | 1 << i, step(U, i), step(Wv, i))
    rec(0, 0, 0, su, sw)
    return (np.array(cm), np.array(cU), np.array(cW)), (np.array(sm), np.array(sU), np.array(sW))

def step_exact(U, i): return U[1:] - U[:-1] @ MZT[i]
def step_modp(p, pts): return lambda U, i: (U[1:] - pts[i] * U[:-1]) % p

def core_index(cm, sm, t):
    idx = {int(m): j for j, m in enumerate(cm)}
    out = np.empty((len(sm), t), dtype=np.int64)
    for r, m in enumerate(sm):
        m = int(m); bits = [b for b in range(N) if m >> b & 1]
        out[r] = [idx[m ^ (1 << b)] for b in bits]
    return out

def minors_exact(U, Wv):
    L = U.shape[1]; return {(i, j): zmul(U[:, i], Wv[:, j]) - zmul(U[:, j], Wv[:, i]) for i in range(L) for j in range(i + 1, L)}
def minors_modp(U, Wv, p):
    L = U.shape[1]; return {(i, j): (U[:, i] * Wv[:, j] - U[:, j] * Wv[:, i]) % p for i in range(L) for j in range(i + 1, L)}

def classify_exact(U, Wv):
    m = minors_exact(U, Wv)
    mz = np.all([np.all(v == 0, axis=1) for v in m.values()], axis=0)
    wz = np.all(Wv.reshape(len(Wv), -1) == 0, axis=1); uz = np.all(U.reshape(len(U), -1) == 0, axis=1)
    return dict(m=m, mz=mz, wz=wz, rank0=mz & uz & wz, bad=mz & ~wz)
def classify_modp(U, Wv, p):
    m = minors_modp(U, Wv, p)
    mz = np.all([v == 0 for v in m.values()], axis=0)
    wz = np.all(Wv == 0, axis=1); uz = np.all(U == 0, axis=1)
    return dict(mz=mz, wz=wz, rank0=mz & uz & wz, bad=mz & ~wz)

def check_trichotomy(core, e, t, tag):
    """core: classification of cores; e: number of bad extensions per core."""
    r2 = ~core["mz"]; bad1 = core["bad"]; other = core["mz"] & ~core["bad"]
    assert np.all(e[r2] <= 2), (tag, "rank-2 core with >= 3 extensions")
    assert np.all(e[bad1] >= N - t), (tag, "bad core with fewer than N - t extensions")
    assert np.all(e[other] == 0), (tag, "rank <= 1 core with zero w-row or rank 0 has an extension")
    return int(r2.sum()), int(bad1.sum()), int(other.sum())

def evalp(arr, p, omega):
    pw = np.array([pow(omega, j, p) for j in range(H8)], dtype=np.int64)
    return (arr % p) @ pw % p

def primes_1modN(lo, hi): return [q for q in range(lo - (lo - 1) % N + N if (lo - 1) % N else lo, hi, N) if q > 1 and all(q % r for r in range(2, int(q ** .5) + 1))]
PRIMES = [q for q in W.primes_1modn(N, 1 << 14)]
POP = np.array([bin(i).count("1") for i in range(1 << 16)], dtype=np.int64)

# ---------------------------------------------------------------- S1
def S1():
    out = {}
    for fam, a in [("coord", 2), ("coord", 3), ("coord", 4), ("tt", 2), ("klein", 2), ("klein", 3), ("klein", 4), ("generic", 2), ("generic", 3)]:
        t = D - a; su, sw = line(fam, a)
        (cm, cU, cW), (sm, sU, sW) = windows(su, sw, t, step_exact)
        ci = core_index(cm, sm, t); core = classify_exact(cU, cW); st = classify_exact(sU, sW)
        e = np.bincount(ci[st["bad"]].ravel(), minlength=len(cm))
        r2, b1, oth = check_trichotomy(core, e, t, (fam, a))
        xi1 = int((e * (e - 1)).sum()); nb = int(st["bad"].sum()); nb1 = int(core["bad"].sum())
        bound = t * nb + (N - t + 1) * (N - t) * nb1
        assert xi1 <= bound and int(e.sum()) == t * nb
        out[(fam, a)] = (nb, nb1, xi1, bound, r2, int((e[~core["mz"]] == 2).sum()))
        print("S1 %-7s a=%d t=%d: |Bad_t| = %4d, |Bad_{t-1}^(a+1)| = %3d, Xi_1 = %6d <= %6d; rank-2 cores %d (with 2 extensions %d), "
              "rank<=1 cores %d" % (fam, a, t, nb, nb1, xi1, bound, r2, out[(fam, a)][5], b1 + oth))
    return out

# ---------------------------------------------------------------- S2
def S2():
    rows = []
    for p in (17, 97, 113, 193):
        om = W.order_n_elt(N, p); pts = [pow(om, i, p) for i in range(N)]
        for a in (2, 3):
            for rep in range(3 if p == 17 else 1):
                rnd = random.Random(1000 * p + 10 * a + rep); t = D - a
                su = np.array([rnd.randrange(p) for _ in range(D)], dtype=np.int64); sw = np.array([rnd.randrange(p) for _ in range(D)], dtype=np.int64)
                (cm, cU, cW), (sm, sU, sW) = windows(su, sw, t, step_modp(p, pts))
                ci = core_index(cm, sm, t); core = classify_modp(cU, cW, p); st = classify_modp(sU, sW, p)
                e = np.bincount(ci[st["bad"]].ravel(), minlength=len(cm))
                check_trichotomy(core, e, t, ("random", p, a, rep))
                xi1 = int((e * (e - 1)).sum()); nb = int(st["bad"].sum()); nb1 = int(core["bad"].sum())
                assert xi1 <= t * nb + (N - t + 1) * (N - t) * nb1
                rows.append((p, a, rep, nb, nb1, xi1, t * nb + (N - t + 1) * (N - t) * nb1))
    for r in rows: print("S2 random line over F_%d a=%d #%d: |Bad_t| = %d, |Bad^(a+1)| = %d, Xi_1 = %d <= %d" % r)
    return rows

# ---------------------------------------------------------------- S3 + S4 + S5 + S6 for one line
def bareiss_det(M):
    M = [list(map(int, r)) for r in M]; n = len(M); sign = 1; prev = 1
    for k in range(n - 1):
        if M[k][k] == 0:
            sw_ = next((i for i in range(k + 1, n) if M[i][k] != 0), None)
            if sw_ is None: return 0
            M[k], M[sw_] = M[sw_], M[k]; sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return sign * M[n - 1][n - 1]
def znorm(c): return bareiss_det(sum(int(c[i]) * MZ[i] for i in range(H8)))
EMB = np.array([[np.exp(2j * np.pi * (2 * m + 1) * i / N) for i in range(H8)] for m in range(H8)])

def antipodal_Q(mask):
    return sum(1 << b for b in range(N) if mask >> b & 1 and not (mask >> ((b + H8) % N) & 1))

def dih_maps():
    """the 32 elements of Dih_16 acting on bit positions: rotation b -> b + r, reflection b -> c - b."""
    maps = []
    for r in range(N): maps.append(("rot", r, [(b + r) % N for b in range(N)]))
    for c in range(N): maps.append(("ref", c, [(c - b) % N for b in range(N)]))
    return maps
def apply_map(masks, perm):
    out = np.zeros_like(masks)
    for b in range(N): out |= ((masks >> b) & 1) << perm[b]
    return out
def canon_assoc(C):
    """canonical representative of each row of C (elements of Z[zeta_16]) up to multiplication by a root of unity."""
    best = None
    for m in range(N):
        R = C @ MZT[m]
        key = [tuple(r) for r in R]
        best = key if best is None else [min(x, y) for x, y in zip(best, key)]
    return best
def canon_assoc_multi(mins):
    """canonical representative of the tuple of minors of each set, up to one common root of unity."""
    blocks = [mins[k] for k in sorted(mins)]
    best = None
    for m in range(N):
        key = [tuple(np.concatenate([B[r] @ MZT[m] for B in blocks])) for r in range(len(blocks[0]))]
        best = key if best is None else [min(x, y) for x, y in zip(best, key)]
    return best
def group_ids(keys):
    d = {}; return np.array([d.setdefault(k, len(d)) for k in keys], dtype=np.int64)

def within_group_pairs(acc, gid, ci, ncores, t):
    """far (Johnson distance >= 2) ordered pairs of accidents inside one group: sum n_g(n_g-1) minus the near ones."""
    g = gid[acc]
    if len(g) == 0: return 0
    n = np.bincount(g); allp = int((n * (n - 1)).sum())
    keys = (ci[acc] * (gid.max() + 1) + g[:, None]).ravel()
    _, c = np.unique(keys, return_counts=True); near = int((c * (c - 1)).sum())
    return allp - near

def run_line(fam, a, do_s4=False, do_s6=False):
    t = D - a; su, sw = line(fam, a)
    (cm, cU, cW), (sm, sU, sW) = windows(su, sw, t, step_exact)
    ci = core_index(cm, sm, t); core0 = classify_exact(cU, cW); st0 = classify_exact(sU, sW)
    Xp = ~st0["mz"] & ~st0["wz"]; Xp_any = ~st0["mz"]
    M = int(Xp_any.sum())
    pos = {int(m): r for r, m in enumerate(sm)}
    # stabiliser of the accident pattern: elements of Dih_16 (checked at every prime below), and the orbits of the subgroup it forms
    maps = dih_maps(); imgs = [np.array([pos[int(x)] for x in apply_map(sm, perm)]) for _, _, perm in maps]
    keys = canon_assoc_multi(st0["m"]); keys = [k if Xp_any[r] else ("zero",) for r, k in enumerate(keys)]
    cls = group_ids(keys); csz = np.bincount(cls[Xp_any])
    wkey = [tuple(st0["wz"][r:r + 1]) for r in range(len(sm))]
    stab = [i for i in range(len(maps)) if np.array_equal(cls[imgs[i]], cls) and np.array_equal(st0["wz"][imgs[i]], st0["wz"])]
    inv_ok = [True] * len(maps)
    res = dict(A=[], A1=[], Xi1=[], Xi2=[], p=[]); direct = 0; accsets = {}
    for p in PRIMES:
        om = W.order_n_elt(N, p)
        Up, Wp = evalp(sU, p, om), evalp(sW, p, om); cUp, cWp = evalp(cU, p, om), evalp(cW, p, om)
        st = classify_modp(Up, Wp, p); co = classify_modp(cUp, cWp, p)
        acc = st["bad"] & ~st0["bad"]; acc1 = co["bad"] & ~core0["bad"]
        e_acc = np.bincount(ci[acc].ravel(), minlength=len(cm)); e_p = np.bincount(ci[st["bad"]].ravel(), minlength=len(cm))
        assert np.all(e_acc[core0["mz"]] == 0), (fam, a, p, "char-0 rank <= 1 core with an accident extension")
        check_trichotomy(co, e_p, t, (fam, a, p))
        A = int(acc.sum()); A1 = int(acc1.sum()); xi1 = int((e_acc * (e_acc - 1)).sum())
        assert xi1 <= t * A + (N - t + 1) * (N - t) * A1, (fam, a, p)
        if 0 < A <= 3000:
            ms = sm[acc].astype(np.int64); inter = ms[:, None] & ms[None, :]
            pc = POP[inter & 0xFFFF] + POP[(inter >> 16) & 0xFFFF]
            assert int((pc == t - 1).sum()) == xi1, (fam, a, p, "direct pair count"); direct += 1
        for gi in range(len(maps)):
            if inv_ok[gi] and not np.array_equal(acc[imgs[gi]], acc): inv_ok[gi] = False
        res["A"].append(A); res["A1"].append(A1); res["Xi1"].append(xi1); res["Xi2"].append(A * (A - 1) - xi1); res["p"].append(p)
        accsets[p] = acc
    res = {k: np.array(v) for k, v in res.items()}
    out = dict(M=M, direct=direct, sumA=int(res["A"].sum()), sumA2=int((res["A"] ** 2).sum()), Xi1=int(res["Xi1"].sum()),
               Xi2=int(res["Xi2"].sum()), sumA1=int(res["A1"].sum()), maxA=int(res["A"].max()))
    assert out["sumA2"] == out["sumA"] + out["Xi1"] + out["Xi2"]
    Hacc = [maps[i][:2] for i in stab]
    out["acc_invariant"] = all(inv_ok[i] for i in stab)
    # orbits of the accident-stabilising elements (they form a group: closure is checked by the orbit partition being invariant)
    parent = list(range(len(sm)))
    def find(x):
        while parent[x] != x: parent[x] = parent[parent[x]]; x = parent[x]
        return x
    for i in stab:
        if True:
            for r, s in enumerate(imgs[i]):
                ra, rb = find(r), find(int(s))
                if ra != rb: parent[ra] = rb
    orb = group_ids([find(r) for r in range(len(sm))]); osz = np.bincount(orb)
    inv = np.array([1.0 / p for p in PRIMES]); inv2 = inv ** 2
    rate = inv if a == 2 else inv2; rate2 = rate ** 2
    def split_pp(gid): return np.array([within_group_pairs(accsets[p], gid, ci, len(cm), t) for p in PRIMES])
    def split(gid): return int(split_pp(gid).sum())
    out["H"] = Hacc; out["Xi_orb"] = split(orb); out["Xi_ind_orb"] = out["Xi2"] - out["Xi_orb"]; out["max_orbit"] = int(osz.max())
    assert out["Xi_orb"] <= (len(Hacc) - 1) * out["sumA"] and out["Xi_orb"] <= (2 * N - 1) * out["sumA"]
    # static pair counts on X' for the random sizes
    def static_far_cross(gid):
        g = gid[Xp_any]; n = np.bincount(g); within = int((n * (n - 1)).sum())
        c_ext = np.bincount(ci[Xp_any].ravel(), minlength=len(cm)); near = int((c_ext * (c_ext - 1)).sum())
        keys = (ci[Xp_any] * (gid.max() + 1) + g[:, None]).ravel(); _, c = np.unique(keys, return_counts=True)
        near_within = int((c * (c - 1)).sum())
        return M * (M - 1) - near - (within - near_within)
    out["rand_sumA"] = float(M * rate.sum()); out["rand_Xi_ind_orb"] = float(static_far_cross(orb) * rate2.sum())
    out["rand_Xi2"] = float(static_far_cross(np.arange(len(sm))) * rate2.sum())
    if True:
        # orbits of the stabiliser lie inside the value classes (the group acts on D by roots of unity)
        for o in np.unique(orb[Xp_any]):
            assert len(np.unique(cls[(orb == o) & Xp_any])) == 1, (fam, "orbit not inside one value class")
        out["Xi_val"] = split(cls); out["Xi_ind_val"] = out["Xi2"] - out["Xi_val"]; out["max_class"] = int(csz.max()); out["nclass"] = int(len(csz))
        assert out["Xi_orb"] <= out["Xi_val"] <= (out["max_class"] - 1) * out["sumA"]
        out["rand_Xi_ind_val"] = float(static_far_cross(cls) * rate2.sum())
        # per octave: sum A, sum A^2, Xi_1, Xi_val, Xi_ind, and the independent-model sizes of sum A and Xi_ind
        val_pp = split_pp(cls); fc = static_far_cross(cls); octs = []
        for b in range(4, 14):
            sel = np.array([(1 << b) <= p < (1 << (b + 1)) for p in PRIMES])
            if not sel.any(): continue
            A_ = res["A"][sel]; xi2 = res["Xi2"][sel]; xv = val_pp[sel]
            octs.append((b, int(sel.sum()), int(A_.sum()), float(M * rate[sel].sum()), int((A_ ** 2).sum()), int(res["Xi1"][sel].sum()),
                         int(xv.sum()), int((xi2 - xv).sum()), float(fc * rate2[sel].sum())))
        out["oct"] = octs
    if do_s4:
        assert a == 2
        m01 = st0["m"][(0, 1)]
        l1u = np.abs(su).sum(axis=1); l1w = np.abs(sw).sum(axis=1)
        hU = [sum(math.comb(t, i) * int(l1u[i + j]) for i in range(t + 1) if i + j < D) for j in range(a)]
        hW = [sum(math.comb(t, i) * int(l1w[i + j]) for i in range(t + 1) if i + j < D) for j in range(a)]
        Hb = hU[0] * hW[1] + hU[1] * hW[0]
        idx = np.nonzero(Xp_any)[0]
        house = np.abs(m01[idx] @ EMB.T).max(axis=1); assert np.all(house <= Hb + 1e-9), (fam, "house bound")
        norms = [abs(znorm(m01[r])) for r in idx]; assert all(nv > 0 for nv in norms)
        l2 = (m01[idx] ** 2).sum(axis=1)
        lg = np.array([math.log2(nv) for nv in norms])
        assert np.all(lg <= 4 * np.log2(l2) + 1e-9), (fam, "AM-GM height lemma")
        assert np.all(lg <= 8 * np.log2(np.maximum(house, 1e-300)) + 1e-6)
        rows = []; pidx = {p: i for i, p in enumerate(PRIMES)}
        for b in range(4, 14):
            Pb = [p for p in PRIMES if (1 << b) <= p < (1 << (b + 1))]
            sA = int(sum(res["A"][pidx[p]] for p in Pb))
            div = sum(sum(1 for p in Pb if nv % p == 0) for nv in norms)
            hl = int(sum(math.floor(x / b) for x in lg))
            hb = len(idx) * math.floor(8 * math.log2(Hb) / b)
            assert sA <= div <= hl <= hb, (fam, b, sA, div, hl, hb)
            rows.append((b, len(Pb), sA, div, hl, hb))
        out["S4"] = rows; out["Hb"] = Hb; out["maxhouse"] = float(house.max()); out["maxlog2N"] = float(lg.max())
    if do_s6:
        assert a == 2
        m01 = st0["m"][(0, 1)]
        Qs = np.array([antipodal_Q(int(m)) for m in sm])
        fam_of = {}
        for r, q in enumerate(Qs): fam_of.setdefault(int(q), []).append(r)
        nfam = 0; L0 = 0; matched = 0; ranks = {}; maxY = 0; nonconst = 0
        for q, rows_ in fam_of.items():
            rows_ = [r for r in rows_ if Xp[r]]
            if not rows_: continue
            nfam += 1; C = m01[rows_]; diffs = C[1:] - C[0]
            rk = int(np.linalg.matrix_rank(diffs.astype(float))) if len(rows_) > 1 else 0
            ranks[rk] = ranks.get(rk, 0) + 1
            gens = [C[0]] if rk == 0 else [d for d in diffs if np.any(d)]
            if rk == 0: L0 += 1; maxY = max(maxY, len(rows_))
            for p in PRIMES:
                om = W.order_n_elt(N, p); vals = accsets[p][rows_]
                ok = all(int(evalp(g[None, :], p, om)[0]) == 0 for g in gens)
                if rk == 0:
                    assert vals.all() or not vals.any(), (fam, q, p, "L_Y = 0 family not all-or-none")
                    matched += int(vals.all())
                elif ok:
                    v0 = int(evalp(C[0:1], p, om)[0]); assert np.all(evalp(C, p, om) == v0)
                    assert vals.all() or not vals.any(), (fam, q, p, "phase-matched family not all-or-none")
                    matched += 1
            if rk == 0 and bin(q).count("1") == 2:
                nv = abs(znorm(C[0])); assert nv & (nv - 1) == 0, (q, nv)
                assert not any(accsets[p][rows_[0]] for p in PRIMES)
        out["S6"] = dict(nfam=nfam, L0=L0, ranks=ranks, matched=matched, maxY=maxY)
        if fam == "coord":
            for q, rows_ in fam_of.items():
                rows_ = [r for r in rows_ if Xp[r]]
                if not rows_: continue
                assert np.all(m01[rows_] == m01[rows_[0]])                   # D constant on Y_Q: L_Y = 0
                lgN = math.log2(abs(znorm(m01[rows_[0]])))
                for b in range(4, 14):
                    cnt = sum(1 for p in PRIMES if (1 << b) <= p < (1 << (b + 1)) and accsets[p][rows_[0]])
                    assert cnt <= lgN / b + 1e-9, (q, b, cnt, lgN)
    return out

# ---------------------------------------------------------------- S8: the d-point inequality (a')
from fractions import Fraction
def dpoint_constants(Nn, t, d):
    """P_d: bound on the bad completions of a (t-d)-set that is not bad at margin a+d (recursion floored at each step);
    alpha0, beta0: the one-step form c_0 <= alpha0 + beta0 c_1; K_d = C(N-t+d, d) all completions."""
    npr = Nn - t; c = 0
    for j in range(d - 1, -1, -1):
        c = (2 * math.comb(npr + d, d - j - 1) + (npr + j - 1) * c) // (d - j)
    alpha0 = Fraction(2 * math.comb(npr + d, d - 1), d); beta0 = Fraction(npr - 1, d)
    return c, alpha0, beta0, math.comb(npr + d, d)
def dpoint_bounds(Nn, t, d, nbad, nb1, nbd):
    P, al, be, Kd = dpoint_constants(Nn, t, d)
    f1 = (P - 1) * math.comb(t, d) * nbad + Kd * (Kd - 1) * nbd
    f2 = (al - 1) * math.comb(t, d) * nbad + be * math.comb(t - 1, d - 1) * Kd * nb1
    return f1, f2

def windows_all(su, sw, t, dmax, step):
    """windows of every subset of size t - dmax .. t, by depth."""
    store = {k: ([], [], []) for k in range(t - dmax, t + 1)}
    def rec(depth, start, mask, U, Wv):
        if depth >= t - dmax:
            m, u, w = store[depth]; m.append(mask); u.append(U); w.append(Wv)
        if depth == t: return
        for i in range(start, N): rec(depth + 1, i + 1, mask | 1 << i, step(U, i), step(Wv, i))
    rec(0, 0, 0, su, sw)
    return {k: (np.array(m), np.array(u), np.array(w)) for k, (m, u, w) in store.items()}

def subsets_of_size(mask, k):
    bits = [b for b in range(N) if mask >> b & 1]
    return [sum(1 << b for b in c) for c in itertools.combinations(bits, k)]

def check_dpoint_sets(B, t, dmax, tag):
    """B[j] = boolean array of the bad sets at margin a+j (size t-j), masks in B['m'][j]; checks the recursion, P_d, and both forms."""
    rows = []
    badT = B["m"][0][B[0]]
    for d in range(1, dmax + 1):
        U_masks = B["m"][d]; pos = {int(m): r for r, m in enumerate(U_masks)}
        c = np.zeros((d + 1, len(U_masks)), dtype=np.int64)
        for j in range(d + 1):
            for S in B["m"][j][B[j]]:
                for u in subsets_of_size(int(S), t - d): c[j, pos[u]] += 1
        npr = N - t
        for j in range(d):
            assert np.all((d - j) * c[j] <= 2 * math.comb(npr + d, d - j - 1) + (npr + j - 1) * c[j + 1]), (tag, d, j, "recursion")
        P, al, be, Kd = dpoint_constants(N, t, d)
        assert np.all(c[0][c[d] == 0] <= P), (tag, d, "P_d")
        if len(badT):
            inter = badT[:, None] & badT[None, :]; pc = POP[inter & 0xFFFF] + POP[(inter >> 16) & 0xFFFF]
            xi = int((pc == t - d).sum())
        else: xi = 0
        nbad, nb1, nbd = int(B[0].sum()), int(B[1].sum()), int(B[d].sum())
        f1, f2 = dpoint_bounds(N, t, d, nbad, nb1, nbd)
        assert xi <= f1 and xi <= f2, (tag, d, xi, f1, f2)
        rows.append((d, xi, int(f1), float(f2), int(c[0][c[d] == 0].max()) if np.any(c[d] == 0) else 0, P))
    return rows

def S8(dmax=3):
    out = {}
    # characteristic zero (exact) and accidents at every prime, for the margin-2 lines
    for fam in ("coord", "klein", "generic"):
        a = 2; t = D - a; su, sw = line(fam, a)
        Wd = windows_all(su, sw, t, dmax, step_exact)
        cl0 = {j: classify_exact(Wd[t - j][1], Wd[t - j][2]) for j in range(dmax + 1)}
        B0 = {j: cl0[j]["bad"] for j in range(dmax + 1)}; B0["m"] = {j: Wd[t - j][0] for j in range(dmax + 1)}
        rows0 = check_dpoint_sets(B0, t, dmax, (fam, "char 0"))
        tot = {d: [0, 0, 0.0] for d in range(1, dmax + 1)}
        for p in PRIMES:
            om = W.order_n_elt(N, p)
            Bp = {"m": B0["m"]}
            for j in range(dmax + 1):
                st = classify_modp(evalp(Wd[t - j][1], p, om), evalp(Wd[t - j][2], p, om), p)
                Bp[j] = st["bad"] & ~cl0[j]["bad"]
            if not Bp[0].any(): continue
            for r in check_dpoint_sets(Bp, t, dmax, (fam, p)):
                tot[r[0]][0] += r[1]; tot[r[0]][1] += r[2]; tot[r[0]][2] += r[3]
        out[fam] = (rows0, tot)
        print("S8 %-7s char 0: (d, Xi_d, form I, form II, max c_0 off B_d, P_d) %s; accidents summed over the 211 primes (Xi_d, form I, form II): %s"
              % (fam, rows0, {d: (v[0], v[1], round(v[2], 1)) for d, v in tot.items()}))
    # random lines over F_p (any field)
    rr = []
    for p in (17, 97):
        om = W.order_n_elt(N, p); pts = [pow(om, i, p) for i in range(N)]
        for rep in range(2):
            rnd = random.Random(7 * p + rep); a = 2; t = D - a
            su = np.array([rnd.randrange(p) for _ in range(D)], dtype=np.int64); sw = np.array([rnd.randrange(p) for _ in range(D)], dtype=np.int64)
            Wd = windows_all(su, sw, t, dmax, step_modp(p, pts))
            B = {j: classify_modp(Wd[t - j][1], Wd[t - j][2], p)["bad"] for j in range(dmax + 1)}; B["m"] = {j: Wd[t - j][0] for j in range(dmax + 1)}
            rows = check_dpoint_sets(B, t, dmax, ("random", p, rep)); rr.append((p, rep, rows))
            print("S8 random line over F_%d #%d: (d, Xi_d, form I, form II, max c_0 off B_d, P_d) %s" % (p, rep, rows))
    out["random"] = rr
    return out

# ---------------------------------------------------------------- S7: instance numbers
def lg2C(n, k): return (math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)) / math.log(2)
def S7():
    Nn, a, bR, lam, b = 256, 2, 254.857, 128, 254
    s = bR - lam; t = Nn // 2 - a; phi = Nn // 2
    # primes = 1 mod 256 in [2^254, 2^255) and the sums of 1/p, 1/p^2 by the prime number theorem in progressions [D]
    xs = np.linspace(2.0 ** b, 2.0 ** (b + 1), 200001); dens = 1.0 / (phi * np.log(xs))
    Pi = np.trapezoid(dens, xs); S1_ = np.trapezoid(dens / xs, xs); S2_ = np.trapezoid(dens / xs ** 2, xs)
    lM = lg2C(Nn, t); lM1 = lg2C(Nn, t - 1)
    # generic one-class (one-hot) line: house(D) <= 2 C(t, t/2)^2, extended window <= 2 C(t-1, (t-1)//2)^2
    lH = 1 + 2 * lg2C(t, t // 2); lH1 = 1 + 2 * lg2C(t - 1, (t - 1) // 2)
    kap = (Nn / 2) * lH / b; kap1 = (Nn / 2) * lH1 / b
    markov = lM + math.log2(kap) - s
    cheb_diag = math.log2(1 + t) + lM + math.log2(kap) - 2 * s
    cheb_near = math.log2((Nn - t + 1) * (Nn - t)) + lM1 + math.log2(kap1) - 2 * s
    cheb = math.log2(2 ** cheb_diag + 2 ** cheb_near + 1)
    cheb_orb = math.log2(2 * Nn - 1) + lM + math.log2(kap) - 2 * s                    # Xi_orb <= (2N - 1) sum A
    cheb_all = math.log2(2 ** cheb_diag + 2 ** cheb_near + 2 ** cheb_orb + 1)
    rand_xi2 = 2 * lM + math.log2(S2_)
    # coordinate line (D = e_1): antipodal families Y_Q, |Q| = q = t mod 2, #Q = C(128, q) 2^q, |Y_q| = C(128 - q, (t - q)/2)
    terms = []
    for q in range(2, t + 1, 2):
        lnQ = lg2C(phi, q) + q; lY = lg2C(phi - q, (t - q) // 2)
        nu = math.floor(phi * math.log2(q) / b) if q > 2 else 0          # matched primes per family in the octave, proved (q > 2)
        terms.append((q, lnQ, lY, nu))
    coh_rand = math.log2(sum(2 ** (l + 2 * y - 300) for q, l, y, nu in terms if q > 2)) + 300 + math.log2(S1_)
    coh_rand_rot = coh_rand + math.log2(Nn)          # value classes contain the rotation orbits of the families (free orbits dominate)
    coh_proved = math.log2(sum(nu * 2 ** (l + 2 * y - 300) for q, l, y, nu in terms if nu > 0)) + 300
    qmax = max((x for x in terms if x[0] > 2), key=lambda x: x[1] + 2 * x[2])
    lHc = math.log2(t); kapc = (Nn / 2) * lHc / b
    markov_c = lM + math.log2(kapc) - s
    cheb_c = math.log2(2 ** (math.log2(1 + t + 2 * Nn - 1) + lM + math.log2(kapc) - 2 * s) + 2 ** (coh_rand_rot - 2 * s) + 1)
    lX = {j: lg2C(Nn, t - j) for j in range(4)}
    lHj = {j: 1 + 2 * lg2C(t - j, (t - j) // 2) for j in range(4)}
    kapj = {j: (Nn / 2) * lHj[j] / b for j in range(4)}
    SA = {j: 2 ** (lX[j] + math.log2(kapj[j]) - 300) for j in range(4)}          # first moments, scaled by 2^-300
    cheb_D = {}
    for Dd in (1, 2, 3):
        num = (1 + 2 * Nn - 1) * SA[0]                                              # diagonal + orbit pairs
        for d in range(1, Dd + 1):
            if d == 1: num += t * SA[0] + (Nn - t + 1) * (Nn - t) * SA[1]
            else:
                P, al, be, Kd = dpoint_constants(Nn, t, d)
                f1 = (P - 1) * math.comb(t, d) * SA[0] + Kd * (Kd - 1) * SA[d]
                f2 = float(al - 1) * math.comb(t, d) * SA[0] + float(be) * math.comb(t - 1, d - 1) * Kd * SA[1]
                num += min(f1, f2)
        cheb_D[Dd] = math.log2(2 ** (math.log2(num) + 300 - 2 * s) + 1)
    out = dict(cheb_D1=cheb_D[1], cheb_D2=cheb_D[2], cheb_D3=cheb_D[3], Pd={d: dpoint_constants(Nn, t, d)[0] for d in (1, 2, 3)},
               Pi=math.log2(Pi), S1=math.log2(S1_), S2=math.log2(S2_), lM=lM, lM1=lM1, lH=lH, lH1=lH1, kap=kap, kap1=kap1,
               markov=markov, markov_frac=markov - math.log2(Pi), cheb_diag=cheb_diag, cheb_near=cheb_near, cheb=cheb,
               cheb_frac=cheb - math.log2(Pi), cheb_orb=cheb_orb, cheb_all=cheb_all, cheb_all_frac=cheb_all - math.log2(Pi), rand_xi2=rand_xi2, s2=2 * s, coh_rand=coh_rand, coh_rand_rot=coh_rand_rot, coh_proved=coh_proved,
               qmax=qmax[0], markov_c=markov_c, cheb_c=cheb_c, kapc=kapc)
    return out

if __name__ == "__main__":
    t1 = S1(); t2 = S2()
    T5 = {}
    for fam, a, s4, s6 in [("coord", 2, True, True), ("tt", 2, True, False), ("klein", 2, True, True), ("generic", 2, True, False),
                           ("klein", 3, False, False), ("generic", 3, False, False)]:
        o = run_line(fam, a, s4, s6); T5[(fam, a)] = o
        print("S3/S5 %-7s a=%d: M = %d, sum A = %d (indep. %.1f), sum A^2 = %d = sum A + Xi_1 (%d) + Xi_>=2 (%d; indep. %.1f), sum A^(a+1) = %d, "
              "max A = %d, direct pair checks %d" % (fam, a, o["M"], o["sumA"], o["rand_sumA"], o["sumA2"], o["Xi1"], o["Xi2"], o["rand_Xi2"],
                                                     o["sumA1"], o["maxA"], o["direct"]))
        print("   splits: |H_line| = %d %s (accidents H-invariant at every prime: %s), max orbit %d; Xi_orb = %d (<= (|H|-1) sum A = %d), Xi_ind(orbits) = %d (indep. %.1f)"
              % (len(o["H"]), o["H"] if len(o["H"]) <= 4 else "", o["acc_invariant"], o["max_orbit"], o["Xi_orb"], (len(o["H"]) - 1) * o["sumA"], o["Xi_ind_orb"], o["rand_Xi_ind_orb"]))
        if "Xi_val" in o:
            print("   value classes (minor up to roots of unity): %d classes, max %d; Xi_val = %d, Xi_ind(classes) = %d (indep. %.1f)"
                  % (o["nclass"], o["max_class"], o["Xi_val"], o["Xi_ind_val"], o["rand_Xi_ind_val"]))
        if "oct" in o:
            print("   per octave (b, #P_b, sum A, indep., sum A^2, Xi_1, Xi_val, Xi_ind, indep. Xi_ind):",
                  " ".join("(%d, %d, %d, %.1f, %d, %d, %d, %d, %.1f)" % r for r in o["oct"]))
        if "S4" in o:
            print("   S4 house bound %d (max house %.2f, max log2 N %.2f); per octave (b, #P_b, sum A, sum #p|N, sum floor(log2N/b), |X'|floor(8log2H/b)):"
                  % (o["Hb"], o["maxhouse"], o["maxlog2N"]), " ".join(str(r) for r in o["S4"]))
        if "S6" in o: print("   S6", o["S6"])
    o8 = S8()
    o7 = S7()
    print("S7", {k: (round(v, 2) if isinstance(v, float) else v) for k, v in o7.items()})
    # ------------------------------------------------------------ frozen numbers
    TABLE_S1 = {("coord", 2): (56, 0, 0, 336, 4368, 0), ("coord", 3): (0, 0, 0, 0, 1820, 0), ("coord", 4): (4, 0, 0, 16, 560, 0),
                ("tt", 2): (497, 0, 0, 2982, 4368, 0), ("klein", 2): (796, 138, 17268, 19956, 4230, 1044), ("klein", 3): (138, 16, 2112, 2802, 1804, 0),
                ("klein", 4): (16, 1, 156, 220, 559, 0), ("generic", 2): (0, 0, 0, 0, 4368, 0), ("generic", 3): (0, 0, 0, 0, 1820, 0)}
    assert t1 == TABLE_S1, t1
    assert [r[3:] for r in t2] == [(512, 26, 4258, 5932), (457, 12, 2582, 4062), (502, 21, 3902, 5322), (13, 0, 0, 65), (10, 0, 0, 50), (22, 1, 132, 242),
                                   (100, 2, 260, 820), (0, 0, 0, 0), (96, 2, 300, 796), (0, 0, 0, 0), (39, 0, 42, 234), (0, 0, 0, 0)], t2
    TABLE_S5 = {("coord", 2): (7952, 560, 0, 179920, 0, 416, 8400, 26832, 16, 240), ("tt", 2): (7511, 0, 0, 0, 0, 0, 0, 0, 4, 1008),
                ("klein", 2): (7212, 254, 454, 29110, 1, 170, 0, 170, 1, 102), ("generic", 2): (8008, 1237, 2574, 209070, 9, 434, 0, 0, 1, 2),
                ("klein", 3): (4230, 1, 0, 0, 0, 1, 0, 0, 1, 4), ("generic", 3): (4368, 9, 0, 56, 0, 8, 0, 0, 1, 1)}
    for key, exp in TABLE_S5.items():
        o = T5[key]
        assert (o["M"], o["sumA"], o["Xi1"], o["Xi2"], o["sumA1"], o["maxA"], o["Xi_orb"], o["Xi_val"], len(o["H"]), o["max_class"]) == exp, (key, o)
    assert T5[("coord", 2)]["Xi_orb"] == 15 * T5[("coord", 2)]["sumA"]                 # whole rotation orbits are accidents
    assert sorted(T5[("tt", 2)]["H"]) == [("ref", 0), ("ref", 8), ("rot", 0), ("rot", 8)]
    g_oct = [(r[0], r[2], r[4], r[5], r[7]) for r in T5[("generic", 2)]["oct"]]
    assert g_oct == [(4, 434, 188356, 2182, 185740), (6, 175, 15425, 308, 14942), (7, 83, 3445, 42, 3320), (8, 120, 2958, 0, 2838), (9, 109, 1559, 42, 1408),
                     (10, 87, 599, 0, 512), (11, 85, 285, 0, 200), (12, 65, 131, 0, 66), (13, 79, 123, 0, 44)], g_oct
    assert T5[("coord", 2)]["S6"] == dict(nfam=3024, L0=3024, ranks={0: 3024}, matched=272, maxY=15)
    assert T5[("klein", 2)]["S6"] == dict(nfam=2916, L0=1698, ranks={0: 1698, 3: 894, 6: 98, 2: 226}, matched=86, maxY=1)
    TABLE_S8 = {"coord": [(1, 0, 336, 336.0, 1, 2), (2, 840, 16800, 9240.0, 6, 21), (3, 0, 134400, 57120.0, 6, 121)],
                "klein": [(1, 17268, 19956, 18438.0, 2, 2), (2, 84308, 307440, 336270.0, 16, 21), (3, 187414, 1991910, 1995960.0, 75, 121)]}
    for fam, rows in TABLE_S8.items(): assert o8[fam][0] == rows, (fam, o8[fam][0])
    acc8 = {fam: {d: (v[0], v[1], round(v[2], 1)) for d, v in o8[fam][1].items()} for fam in ("coord", "klein", "generic")}
    assert acc8 == {"coord": {1: (0, 3360, 3360.0), 2: (17088, 168000, 92400.0), 3: (52608, 1344000, 571200.0)},
                    "klein": {1: (454, 1634, 1623.0), 2: (2958, 76200, 43395.0), 3: (9364, 609600, 267660.0)},
                    "generic": {1: (2574, 8412, 8313.0), 2: (16850, 371100, 217470.0), 3: (63892, 2968800, 1338960.0)}}, acc8
    assert [r[2][1][4] for r in o8["random"]] == [20, 15, 5, 12]                         # max c_0 off B_2 against P_2 = 21
    r2 = lambda x: round(x, 2)
    assert (r2(o7["cheb_D1"]), r2(o7["cheb_D2"]), r2(o7["cheb_D3"])) == (18.91, 30.87, 41.71), o7
    assert (r2(o7["markov"]), r2(o7["markov_frac"]), r2(o7["Pi"]), r2(o7["rand_xi2"]), r2(o7["s2"])) == (131.72, -107.82, 239.54, 233.79, 253.71)
    assert (r2(o7["coh_rand_rot"]), r2(o7["cheb_c"]), r2(o7["markov_c"]), o7["qmax"]) == (315.75, 62.03, 126.58, 42)
    assert o7["Pd"] == {1: 2, 2: 261, 3: 17161}
    print("ALL CHECKS PASSED")
