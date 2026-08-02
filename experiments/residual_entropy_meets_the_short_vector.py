#!/usr/bin/env python3
r"""
residual_entropy_meets_the_short_vector.py
==========================================
Two questions, both asking whether the THERMODYNAMIC vocabulary the corpus already
carries is load-bearing on the w = 2 sporadic sector, or a rename.

CONTEXT.  The corpus's RESIDUAL ENTROPY object (ENTROPY_ROUND2_CORRECTIONS.md, computed
in exceptional_residual_entropy.py) is defined at w = 4, n = 32, m = 8:

    G(z) = #{M subset mu_32 : |M| = 8, (E_1..E_4)(M) == z in F_p^4}
    Lambda_bulk = max_{z != 0} G(z)          -- ground-state energy off the condensate
    N_max_bulk  = #{z != 0 : G(z) = Lambda_bulk}
    residual entropy  S(T -> 0) = log2 N_max_bulk

Its exceptional set at m = 8 is {1217, 1249, 2113, 2273, 2657}, defined ARITHMETICALLY
(block-free difference with matching power sums and monoprime resultant Res = +-2^a p^2).

This session's w = 2 sector produced a completely separate structure:
    Lambda_1 = {c in Z^16 : sum_r c_r zeta_32^r == 0 mod p},  an index-p ideal
    lambda_1(Lambda_1)^2 in {4, 5},  and the measured rule
        lambda_1^2 = 5  =>  N_sp = 0   (12/12)
        N_sp > 0        =>  lambda_1^2 = 4  (8/8), with 2273, 2593, 3137 unexplained.

QUESTION 1 -- DOES THE SHORT VECTOR SEE THE RESIDUAL ENTROPY?
The two definitions share no machinery: one is a w = 4 fibre census with a resultant
condition, the other a w = 2 lattice minimum.  Cross-tabulate them.  The specific thing
to check is 2273, which is a residual-entropy exceptional AND a lambda_1^2 = 4 prime
with N_sp = 0 -- i.e. whether the w = 2 "false positives" are w = 4 true positives.

QUESTION 2 -- IS THE ANNEALED EXCESS A BOLTZMANN FACTOR OR A MULTIPLICITY?
BOLTZMANN.TEMPERATURE.IS.LOG.P pins T = 1/log p.  If the measured quenched-over-annealed
excess X(p) = sum_z N(z)^2 - annealed is thermodynamic, it must move with temperature,
i.e. be a nontrivial power of p.  If it is a fixed combinatorial multiplicity it is
p-flat and the thermodynamic reading of THAT quantity is decoration.  Fit log X vs log p
on the full window, split hot/cold.  Also report the Fano factor

    F(p) = Var_z[N(z)] / E_z[N(z)] = sum_z N(z)^2 / C(n,m) - C(n,m)/p^2

which is 1 for Poisson (ideal random hashing).  F < 1 is sub-Poissonian (hyperuniform-
like, and a free win for the perfect-hash route); F > 1 is clustering.

Everything is exact integer enumeration.  n = 16 and n = 32 full windows, m = 8.
BIT-GAIN ON harith: ZERO -- both questions are about which VOCABULARY is load-bearing.
"""
import itertools, json, os, math
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def isprime(x):
    if x < 2: return False
    if x % 2 == 0: return x == 2
    i = 3
    while i * i <= x:
        if x % i == 0: return False
        i += 2
    return True


def primitive_root(p):
    fac, t = set(), p - 1
    d = 2
    while d * d <= t:
        while t % d == 0:
            fac.add(d); t //= d
        d += 1
    if t > 1: fac.add(t)
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in fac):
            return g
    raise RuntimeError


def norm_ring(b, d):
    """N(sum b_s x^s) in Z[x]/(x^d + 1), exact, Bareiss.  Verbatim from
    experiments/lambda1_predictor_vs_m.py so the two runs are comparable."""
    M = [[0] * d for _ in range(d)]
    for k in range(d):
        for s in range(d):
            if b[s] == 0: continue
            e = s + k
            if e < d: M[e][k] += b[s]
            else:     M[e - d][k] -= b[s]
    A = [r[:] for r in M]; prev = 1; sg = 1
    for i in range(d - 1):
        if A[i][i] == 0:
            piv = next((r for r in range(i + 1, d) if A[r][i] != 0), None)
            if piv is None: return 0
            A[i], A[piv] = A[piv], A[i]; sg = -sg
        for r in range(i + 1, d):
            for c in range(i + 1, d):
                A[r][c] = (A[r][c] * A[i][i] - A[r][i] * A[i][c]) // prev
        prev = A[i][i]
    return sg * A[d - 1][d - 1]


H3 = np.array(list(itertools.product((-1, 0, 1), repeat=8)), dtype=np.int64)
Q3 = (H3 * H3).sum(axis=1)


def lam_Lambda1(p, z):
    """Exact squared minimum of Lambda_1 = {c in Z^16 : sum c_r z^r = 0 mod p}, over {-1,0,1}^16
    by meet-in-the-middle.  (The minimum is known to be 4 or 5, so the box suffices.)"""
    Z = np.array([pow(z, r, p) for r in range(16)], dtype=np.int64)
    lo = (H3 @ Z[:8]) % p
    hi = (H3 @ Z[8:]) % p
    buck = {}
    for i in range(len(H3)):
        buck.setdefault(int(lo[i]), []).append(i)
    best = None
    for j in np.argsort(Q3):
        tgt = int((-hi[j]) % p)
        for i in buck.get(tgt, ()):
            q = int(Q3[i] + Q3[j])
            if q == 0: continue
            if best is None or q < best[0]:
                best = (q, list(map(int, H3[i])) + list(map(int, H3[j])))
        if best is not None and Q3[j] > best[0]:
            break
    return best


# ---------------------------------------------------------------- fibre census, w = 2
def build_index(n, m):
    C = math.comb(n, m)
    idx = np.empty((C, m), dtype=np.int8)
    it = itertools.combinations(range(n), m)
    pos, CH = 0, 500_000
    while True:
        chunk = list(itertools.islice(it, CH))
        if not chunk: break
        idx[pos:pos + len(chunk)] = chunk
        pos += len(chunk)
    assert pos == C
    return idx


def census_w2(n, m, p, idx):
    """Exact: for every m-subset, syndrome (E_1, E_2) in F_p^2.  Returns sum N^2, max N, G(0)."""
    g = primitive_root(p)
    z = pow(g, (p - 1) // n, p)
    a = np.array([pow(z, i, p) for i in range(n)], dtype=np.int64)
    b = np.array([pow(z, 2 * i, p) for i in range(n)], dtype=np.int64)
    C = idx.shape[0]
    keys = np.empty(C, dtype=np.int64)
    CH = 2_000_000
    for s in range(0, C, CH):
        e = min(s + CH, C)
        blk = idx[s:e].astype(np.int64)
        s1 = a[blk].sum(axis=1) % p
        s2 = b[blk].sum(axis=1) % p
        keys[s:e] = s1 * p + s2
    cnt = np.bincount(keys, minlength=p * p)
    assert int(cnt.sum()) == C
    return int((cnt.astype(np.int64) ** 2).sum()), int(cnt.max()), int(cnt[0])


def annealed(n, m, p):
    """R13's annealed count for sum_z N(z)^2: C(n,m)^2 / p^2 pairs, corrected for the
    forced-agreement (crystalline) pairs which cost no factor of 1/p.  Computed here as
    the corpus does: sum over overlap size of the independence prediction."""
    C = math.comb(n, m)
    tot = 0.0
    for j in range(m + 1):
        # pairs (M, M') with |M cap M'| = j
        pairs = math.comb(n, j) * math.comb(n - j, m - j) * math.comb(n - m, m - j)
        # E_1, E_2 agree: 2 constraints, satisfied with prob p^-2 unless forced (j = m)
        tot += pairs if j == m else pairs / p ** 2
    return tot


def main():
    print(__doc__)
    out = {}

    # ============================================================ QUESTION 1
    print("=" * 104)
    print("QUESTION 1.  Does the w=2 short vector see the w=4 residual entropy?")
    print("=" * 104)
    re8 = {r["p"]: r for r in json.load(open(os.path.join(HERE, "exceptional_residual_entropy_m8.json")))}
    NSP = {1153, 1217, 1249, 1409, 2113, 2689, 3457, 4001}       # w=2, m=8, N_sp = 1
    n = 32
    W = [p for p in range(n * n, 4 * n * n + 1) if p % n == 1 and isprime(p)]
    print(f"{'p':>6} {'lam1^2':>7} {'|N|/p':>7} | {'Nsp(w2)':>8} | {'Lam_bulk':>9} {'Nmax_bulk':>10} "
          f"{'S_res':>7} | {'exc(arith)':>10}")
    rows = []
    for p in W:
        g = primitive_root(p); zt = pow(g, (p - 1) // n, p)
        q, v = lam_Lambda1(p, zt)
        Np = abs(norm_ring(v, 16)) // p
        r = re8.get(p)
        lb = r["Lam_bulk"] if r else None
        nb = r["Nmax_bulk"] if r else None
        ex = r["exceptional"] if r else None
        S = math.log2(nb) if nb else float("nan")
        nsp = 1 if p in NSP else 0
        rows.append(dict(p=p, lam2=q, Nover=Np, nsp=nsp, Lam_bulk=lb, Nmax_bulk=nb, S_res=S, exc=ex))
        print(f"{p:>6} {q:>7} {Np:>7} | {nsp:>8} | {str(lb):>9} {str(nb):>10} {S:>7.2f} | {str(ex):>10}")

    L4 = [r for r in rows if r["lam2"] == 4]
    L5 = [r for r in rows if r["lam2"] == 5]
    print(f"\n  lambda_1^2 = 4 group: {len(L4)} primes {[r['p'] for r in L4]}")
    print(f"  lambda_1^2 = 5 group: {len(L5)} primes {[r['p'] for r in L5]}")

    for label, key in (("residual-entropy exceptional (Lam_bulk >= 2)", lambda r: (r["Lam_bulk"] or 0) >= 2),
                       ("arithmetic exceptional flag", lambda r: bool(r["exc"])),
                       ("w=2 sporadic N_sp = 1", lambda r: r["nsp"] == 1)):
        hits = [r["p"] for r in rows if key(r)]
        inL4 = [r["p"] for r in L4 if key(r)]
        k, K, N4, N = len(inL4), len(hits), len(L4), len(rows)
        # exact hypergeometric tail: P(all K land in the L4 group)
        pv = math.comb(N4, K) / math.comb(N, K) if K <= N4 else 0.0
        bits = -math.log2(pv) if pv > 0 else float("inf")
        print(f"\n  {label}: {K} primes {hits}")
        print(f"    inside lambda_1^2 = 4 group: {k}/{K}   {inL4}")
        print(f"    P(all K inside | random) = C({N4},{K})/C({N},{K}) = {pv:.4f}   ({bits:.2f} bits)"
              if k == K else f"    NOT contained -- outside: {sorted(set(hits) - set(inL4))}")
    out["q1"] = rows

    # ============================================================ QUESTION 2
    print()
    print("=" * 104)
    print("QUESTION 2.  Is the annealed excess a Boltzmann factor (moves with T = 1/log p)")
    print("             or a fixed combinatorial multiplicity (p-flat)?")
    print("=" * 104)
    out["q2"] = {}
    for n, m, plo, phi in ((16, 8, 256, 1024), (32, 8, 1024, 4096)):
        idx = build_index(n, m)
        C = math.comb(n, m)
        W = [p for p in range(plo, phi + 1) if p % n == 1 and isprime(p)]
        print(f"\n  n = {n}, m = {m}, C(n,m) = {C},  {len(W)} primes in [{plo},{phi}]")
        print(f"  {'p':>6} {'sumN2':>14} {'annealed':>14} {'excess X':>14} {'ratio':>7} "
              f"{'Fano':>7} {'maxN':>7} {'G(0)':>7} {'hot':>4}")
        data = []
        for p in W:
            s2, mx, g0 = census_w2(n, m, p, idx)
            A = annealed(n, m, p)
            X = s2 - A
            mean = C / p ** 2
            fano = s2 / C - mean
            hot = 1 if (n == 32 and p in NSP) else 0
            data.append(dict(p=p, sumN2=s2, ann=A, X=X, ratio=s2 / A, fano=fano, maxN=mx, G0=g0, hot=hot))
            print(f"  {p:>6} {s2:>14} {A:>14.1f} {X:>14.1f} {s2/A:>7.4f} {fano:>7.4f} "
                  f"{mx:>7} {g0:>7} {hot:>4}")

        lp = np.array([math.log(d["p"]) for d in data])
        for tag, sel in (("all", data),
                         ("hot", [d for d in data if d["hot"]]),
                         ("cold", [d for d in data if not d["hot"]])):
            if len(sel) < 3: continue
            x = np.array([math.log(d["p"]) for d in sel])
            yX = np.array([math.log(max(d["X"], 1e-9)) for d in sel])
            yA = np.array([math.log(d["ann"]) for d in sel])
            yF = np.array([d["fano"] for d in sel])
            sX = np.polyfit(x, yX, 1)[0]
            sA = np.polyfit(x, yA, 1)[0]
            sF = np.polyfit(x, yF, 1)[0]
            print(f"    [{tag:>4}] d log X / d log p = {sX:+.3f}   "
                  f"(annealed baseline {sA:+.3f})   d Fano / d log p = {sF:+.3f}")
        print(f"    Fano: min {min(d['fano'] for d in data):.4f}  "
              f"max {max(d['fano'] for d in data):.4f}  "
              f"(Poisson = 1.0000; <1 sub-Poissonian)")
        out["q2"][n] = data

    with open(os.path.join(HERE, "residual_entropy_meets_the_short_vector.json"), "w") as f:
        json.dump(out, f, indent=1, default=float)
    print("\nwrote residual_entropy_meets_the_short_vector.json")


if __name__ == "__main__":
    main()
