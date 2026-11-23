"""R1 test: kernel-bundle splitting (common-kernel dimension n0) versus richness of a line.

usage: python3 r1.py N D e p kind npair nrand
kind = smooth | randS.  Lines: npair lines through random points of two distinct secant planes Pi_E (>= 2 bad),
nrand uniformly random lines. For each line: bad count (distinct z in P^1, CA lines skipped) and n0.
"""
import sys, itertools, random
import numpy as np
from collections import Counter, defaultdict


def batched_rank(M, p):
    """M: (B, r, c) int64 mod p -> ranks (B,)."""
    M = M.copy() % p
    B, r, c = M.shape
    rank = np.zeros(B, dtype=np.int64)
    row = np.zeros(B, dtype=np.int64)  # current pivot row per batch
    ar = np.arange(B)
    for col in range(c):
        # find pivot: first row >= row[b] with nonzero entry
        cand = (M[:, :, col] != 0) & (np.arange(r)[None, :] >= row[:, None])
        has = cand.any(1)
        piv = np.argmax(cand, axis=1)
        idx = ar[has & (row < r)]
        if len(idx) == 0:
            continue
        pr = piv[idx]; rr = row[idx]
        # swap rows pr and rr
        tmp = M[idx, pr].copy(); M[idx, pr] = M[idx, rr]; M[idx, rr] = tmp
        pv = M[idx, rr, col]
        inv = np.array([pow(int(x), p - 2, p) for x in pv], dtype=np.int64)
        M[idx, rr] = M[idx, rr] * inv[:, None] % p
        f = M[idx, :, col].copy()
        f[np.arange(len(idx)), rr] = 0
        M[idx] = (M[idx] - f[:, :, None] * M[idx, rr][:, None, :]) % p
        row[idx] += 1
        rank[idx] += 1
    return rank


def main():
    N, D, e, p = map(int, sys.argv[1:5]); kind = sys.argv[5]
    npair, nrand = int(sys.argv[6]), int(sys.argv[7])
    a = D - e
    if kind == 'smooth':
        w = next(pow(g, (p - 1) // N, p) for g in range(2, p) if pow(pow(g, (p - 1) // N, p), N // 2, p) == p - 1)
        L = [pow(w, i, p) for i in range(N)]
    else:
        L = random.Random(int(kind[4:]) * 7919 + N + p).sample(range(1, p), N)
    nu = np.array([[pow(x, j, p) for j in range(1, D + 1)] for x in L], dtype=np.int64)
    sups = list(itertools.combinations(range(N), e))
    lam = []
    for E in sups:
        c = [1]
        for i in E:
            x = L[i]; nc = [0] * (len(c) + 1)
            for t, v in enumerate(c):
                nc[t] = (nc[t] - x * v) % p; nc[t + 1] = (nc[t + 1] + v) % p
            c = nc
        lam.append(c)
    lam = np.array(lam, dtype=np.int64)  # (M, e+1)
    M = len(sups)
    rng = np.random.default_rng(7)
    gen_n0 = max(0, e + 1 - 2 * a)
    stats = defaultdict(Counter)   # source -> Counter((bad, n0))
    for source, nl in (('pair', npair), ('rand', nrand)):
        done = 0
        while done < nl:
            Bsz = min(max(1, 4_000_000 // (M * a)), nl - done)
            if source == 'rand':
                su = rng.integers(0, p, (Bsz, D)); sv = rng.integers(0, p, (Bsz, D))
            else:
                E1 = rng.integers(0, M, Bsz); E2 = (E1 + rng.integers(1, M, Bsz)) % M
                w1 = rng.integers(1, p, (Bsz, e)); w2 = rng.integers(1, p, (Bsz, e))
                idx = np.array(sups)
                su = np.einsum('be,bed->bd', w1, nu[idx[E1]]) % p
                sv = np.einsum('be,bed->bd', w2, nu[idx[E2]]) % p
            Hu = np.stack([su[:, r:r + e + 1] for r in range(a)], axis=1)  # (B, a, e+1)
            Hv = np.stack([sv[:, r:r + e + 1] for r in range(a)], axis=1)
            A = np.einsum('bri,mi->bmr', Hu, lam) % p
            Bv = np.einsum('bri,mi->bmr', Hv, lam) % p
            zeroA = (A == 0).all(2); zeroB = (Bv == 0).all(2)
            ca = (zeroA & zeroB).any(1)
            rank1 = np.ones(A.shape[:2], dtype=bool)
            for r1 in range(a):
                for r2 in range(r1 + 1, a):
                    rank1 &= ((A[:, :, r1] * Bv[:, :, r2] - A[:, :, r2] * Bv[:, :, r1]) % p == 0)
            bad = rank1 & ~(zeroA & zeroB)
            # z value: from first r with B_r != 0, else infinity
            rB = np.argmax(Bv != 0, axis=2)
            Bsel = np.take_along_axis(Bv, rB[:, :, None], 2)[:, :, 0]
            Asel = np.take_along_axis(A, rB[:, :, None], 2)[:, :, 0]
            invB = np.zeros_like(Bsel)
            nzB = Bsel != 0
            # modular inverse via pow vectorized (Fermat) for nonzero entries
            vals = Bsel[nzB]
            inv = np.ones_like(vals); base = vals.copy(); ex = p - 2
            while ex:
                if ex & 1:
                    inv = inv * base % p
                base = base * base % p; ex >>= 1
            invB[nzB] = inv
            z = np.where(nzB, (-Asel * invB) % p, p)
            nb = np.zeros(len(su), dtype=np.int64)
            for b in range(len(su)):
                if ca[b]:
                    nb[b] = -1; continue
                nb[b] = len(set(z[b][bad[b]].tolist()))
            n0 = (e + 1) - batched_rank(np.concatenate([Hu, Hv], axis=1), p)
            for b in range(len(su)):
                if nb[b] >= 0:
                    stats[source][(int(nb[b]), int(n0[b]))] += 1
            done += len(su)
    print(f"N={N} D={D} e={e} a={a} p={p} {kind} M={M} generic_n0={gen_n0}")
    for source in ('rand', 'pair'):
        c = stats[source]
        tot = sum(c.values())
        byb = defaultdict(Counter)
        for (b, n0), k in c.items():
            byb[b][n0] += k
        print(f"  [{source}] lines={tot}")
        for b in sorted(byb):
            cnt = byb[b]; t = sum(cnt.values())
            frac = 1 - cnt.get(gen_n0, 0) / t
            print(f"    bad={b:3d} lines={t:8d} n0_dist={dict(sorted(cnt.items()))} frac_unbalanced={frac:.4f}")
    sys.stdout.flush()


if __name__ == '__main__':
    main()
