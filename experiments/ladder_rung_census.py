#!/usr/bin/env python3
"""
ladder_rung_census.py  --  Job (2) of the anchored-ladder direction (brainstorm C).

The rung lemma for the downward s-descent is EQUIVALENT to near-equidistribution
of R_3 solutions among the 2^6 lambda-sign classes of the index-2 subgroup
mu_{s/2} < mu_s.  With  1_{a in mu_{s/2}} = (1 + lambda(a))/2  on mu_s  (lambda the
order-2 character of the cyclic group mu_s), expanding the six indicators:

    R_3(mu_{s/2}) = 2^{-6} * sum_{S subseteq [6]} R_3^{lambda_S}(mu_s),
    R_3^{lambda_S} = sum over mu_s-solutions of prod_{i in S} lambda(coord_i).

We measure the twisted counts R_3^{lambda_S} (63 of them, S != empty) and their
EXCESS-only versions R_3^{lambda_S} - D_3^{lambda_S} where D_3^{lambda_S} is the
twisted count restricted to the multiset-diagonal (paired) solutions.

Because coords 1,2,3 are the a-tuple and 4,5,6 the b-tuple, and lambda is a
function of value, R_3^{lambda_S} depends on S only through (i,j)=(|S cap a|,
|S cap b|), and factorises through the (P1,P2)=(sum a, sum a^2) buckets:

    R_3^{lambda_S} = sum_{(P1,P2)} m_i(P1,P2) * m_j(P1,P2),
    m_r(P1,P2)    = sum_{a in mu_s^3 : powersums=(P1,P2)} lambda(a_1)...lambda(a_r).

The diagonal twist uses the SAME per-tuple weights bucketed instead by the
SORTED-VALUE multiset key K (paired solutions <=> b is a permutation of a):

    D_3^{lambda_S} = sum_{K} g_i(K) * g_j(K),
    g_r(K)        = sum_{a with sorted(a)=K} lambda(a_1)...lambda(a_r).

One pass over mu_s^3 fills both bucket tables.  Rung lemma wants, per rung, the
RELATIVE sizes |R_3^{lambda_S} - D_3^{lambda_S}| / excess(mu_s)  to be O(1/log p)
(so that R_3(mu_{s/2}) = (1+O(1/log p)) * 2^{-6} * R_3(mu_s) collapses to the
target 1/8 shrink of the s^3-scaling excess).
"""
import sys
import numpy as np
from math import comb, log
from sympy import isprime, primitive_root

C3 = [comb(3, i) for i in range(4)]  # 1,3,3,1


def find_primes_for_s(s):
    """Primes p = 1 mod s spanning: dense (s >= p^{3/4}), transition (s>=p^{2/3}),
    critical (p ~ s^2), sparse-ish (p ~ s^{2.4})."""
    targets = {
        "dense_p3/4":   s ** (4.0 / 3.0),   # p <= s^{4/3}  <=> s >= p^{3/4}
        "trans_p2/3":   s ** 1.5,           # p <= s^{3/2}  <=> s >= p^{2/3}
        "crit_p~s^2":   float(s * s),
        "crit_2s^2":    float(2 * s * s),
        "sparse_s^2.4": s ** 2.4,
    }
    out = {}
    for name, tgt in targets.items():
        # nearest prime p = 1 mod s at or above tgt (below for dense so s>=p^{3/4})
        best = None
        base = int(tgt)
        base -= base % s
        for k in range(-40, 200):
            p = base + k * s + 1
            if p > s and isprime(p):
                if best is None or abs(p - tgt) < abs(best - tgt):
                    best = p
                if p >= tgt:
                    break
        if best:
            out[name] = best
    # dedupe primes, keep smallest label
    seen = {}
    for name, p in out.items():
        if p not in seen:
            seen[p] = name
    return sorted(seen.items())  # list of (p, label)


def census(p, s):
    g = int(primitive_root(p))
    # mu_s elements and lambda values.  mu_s = <h> with h = g^d, d=(p-1)/s.
    d = (p - 1) // s
    h = pow(g, d, p)
    vals = np.empty(s, dtype=np.int64)
    lam = np.empty(s, dtype=np.int64)
    x = 1
    for k in range(s):
        vals[k] = x
        lam[k] = 1 if (k % 2 == 0) else -1  # order-2 char: index parity
        x = (x * h) % p
    # mu_{s/2} = even-index elements (the squares)
    valsq = vals * vals % p

    # accumulate m_r bucketed by (P1,P2) and g_r bucketed by sorted-key.
    # loop over a1, vectorise (a2,a3)
    from collections import defaultdict
    powbuf = defaultdict(lambda: np.zeros(4, dtype=np.int64))
    srtbuf = defaultdict(lambda: np.zeros(4, dtype=np.int64))

    a2 = vals.reshape(s, 1)
    a3 = vals.reshape(1, s)
    l2 = lam.reshape(s, 1)
    l3 = lam.reshape(1, s)
    sq2 = valsq.reshape(s, 1)
    sq3 = valsq.reshape(1, s)

    for k1 in range(s):
        a1 = int(vals[k1]); l1 = int(lam[k1]); sq1 = int(valsq[k1])
        P1 = (a1 + a2 + a3) % p          # (s,s)
        P2 = (sq1 + sq2 + sq3) % p       # (s,s)
        t1 = l1 * l2 * np.ones_like(a3)          # lambda1*lambda2 -> t2 actually below
        # per-tuple weights t0,t1,t2,t3
        w0 = np.ones((s, s), dtype=np.int64)
        w1 = (l1 * np.ones((s, s), dtype=np.int64))
        w2 = (l1 * l2) * np.ones((1, s), dtype=np.int64)
        w3 = (l1 * l2 * l3)
        # broadcast to (s,s)
        w1 = np.broadcast_to(w1, (s, s))
        w2 = np.broadcast_to(w2, (s, s))
        w3 = np.broadcast_to(w3, (s, s))

        powkey = (P1.astype(np.int64) * p + P2.astype(np.int64)).ravel()
        # sorted key of (a1,a2,a3): encode sorted values
        A1 = np.full((s, s), a1, dtype=np.int64)
        A2 = np.broadcast_to(a2, (s, s))
        A3 = np.broadcast_to(a3, (s, s))
        smin = np.minimum(np.minimum(A1, A2), A3)
        smax = np.maximum(np.maximum(A1, A2), A3)
        smid = A1 + A2 + A3 - smin - smax
        srtkey = (smin * p + smid) * p + smax
        srtkey = srtkey.ravel()

        w = np.stack([w0.ravel(), w1.ravel(), w2.ravel(), w3.ravel()], axis=1)

        # group by powkey
        for key, wvec in _group(powkey, w):
            powbuf[key] += wvec
        for key, wvec in _group(srtkey, w):
            srtbuf[key] += wvec

    # assemble R[i,j] and D[i,j]
    M = np.zeros((s * 0 + 4, 4), dtype=np.float64)
    Dm = np.zeros((4, 4), dtype=np.float64)
    for key, vec in powbuf.items():
        M += np.outer(vec, vec)
    for key, vec in srtbuf.items():
        Dm += np.outer(vec, vec)
    return M, Dm


def _group(keys, w):
    order = np.argsort(keys, kind="stable")
    ks = keys[order]; ws = w[order]
    uniq, idx = np.unique(ks, return_index=True)
    sums = np.add.reduceat(ws, idx, axis=0)
    return zip(uniq.tolist(), sums)


def analyse(p, s, label):
    M, Dm = census(p, s)
    R3 = M[0, 0]
    D3 = 6 * s ** 3 - 9 * s ** 2 + 4 * s
    N3 = s ** 6 / p ** 2
    excess = R3 - D3
    # R_3(mu_{s/2}) reconstruction check
    R_half = 0.0
    for i in range(4):
        for j in range(4):
            R_half += C3[i] * C3[j] * M[i, j]
    R_half /= 64.0
    # direct excess of mu_{s/2}: D3(s/2)
    D3h = 6 * (s // 2) ** 3 - 9 * (s // 2) ** 2 + 4 * (s // 2)
    excess_half = R_half - D3h

    # twisted relative sizes (i,j)!=(0,0), weighted by multiplicity C3[i]C3[j]
    rel_R = []
    rel_exc = []
    worst = (0, 0, 0.0)
    for i in range(4):
        for j in range(4):
            if i == 0 and j == 0:
                continue
            Rij = M[i, j]
            Dij = Dm[i, j]
            eij = Rij - Dij
            rel_R.append(abs(Rij) / R3 if R3 else 0)
            if abs(excess) > 1e-9:
                r = abs(eij) / abs(excess)
                rel_exc.append(r)
                if r > worst[2]:
                    worst = (i, j, r)
    return {
        "p": p, "s": s, "label": label,
        "rho": s / p ** 0.5,
        "R3": R3, "D3": D3, "N3": N3, "excess": excess,
        "excess/s3": excess / s ** 3,
        "N3/s3": N3 / s ** 3,
        "R_half_recon": R_half, "excess_half": excess_half,
        "shrink": excess_half / excess if abs(excess) > 1e-9 else float("nan"),
        "max_rel_R": max(rel_R) if rel_R else 0,
        "max_rel_exc": max(rel_exc) if rel_exc else float("nan"),
        "worst_ij": worst,
    }


def main():
    ss = [int(x) for x in sys.argv[1:]] or [64, 128, 256]
    print(f"{'s':>4} {'p':>8} {'label':>13} {'rho':>5} "
          f"{'R3':>12} {'exc':>10} {'exc/s3':>7} {'N3/s3':>8} "
          f"{'shrink':>7} {'mxRelR':>7} {'mxRelE':>7} {'wij':>6}")
    for s in ss:
        for p, label in find_primes_for_s(s):
            try:
                r = analyse(p, s, label)
            except Exception as e:
                print(f"{s:>4} {p:>8} {label:>13}  ERR {e}")
                continue
            wij = f"{r['worst_ij'][0]}{r['worst_ij'][1]}"
            print(f"{s:>4} {p:>8} {label:>13} {r['rho']:>5.2f} "
                  f"{r['R3']:>12.0f} {r['excess']:>10.0f} {r['excess/s3']:>7.3f} "
                  f"{r['N3/s3']:>8.3f} {r['shrink']:>7.3f} "
                  f"{r['max_rel_R']:>7.4f} {r['max_rel_exc']:>7.3f} {wij:>6}")
        print()


if __name__ == "__main__":
    main()
