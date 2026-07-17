"""[two-word instance of the Rung Theorem -- statement+proof in rung_theorem.md]
Two-word (general-word) rung verification (roadmap S4.5 repair (a)).

For ARBITRARY r on mu_n:  r(x) = r_e(y) + x r_o(y), y = x^2, and with
A = q0 - r_e, B = q1 - r_o the pair {+-x} contributes
   2 iff A(y) = B(y) = 0            (interleaved agreement at y)
   1 iff A(y)^2 = y B(y)^2, (A,B) != (0,0)   (norm-form / S-point)
so   agr_n(c, r) = 2*agr2((q0,q1),(r_e,r_o)) + S   exactly, and
   Lambda_a(n,m;r) = #{(q0,q1): 2*agr2 + S >= a}.
Even words (r_o = 0) recover the verified one-word rung.

PREDICTIONS (recorded before running):
  P1: the per-member accounting is exact for every list member of every
      word class (pure random, even+odd-noise at k points, k=1,4,16).
  P2: at subcritical a=10, surviving members (if any) have S small and
      large interleaved agreement (condensate = interleaved sector);
      pure-random words give Lambda = 0.
"""
from __future__ import annotations

import sys
import time
from itertools import combinations

import numpy as np
import sympy as sp

sys.path.insert(0, 'notes')
from verify_rung32 import build_domain, interp_coeffs

N = 32
M = 5


def lam_set(r, D, p, m, a):
    out = set()
    n = len(D)
    for S in combinations(range(n), a):
        xs = [D[i] for i in S[:m]]
        ys = [int(r[i]) for i in S[:m]]
        c = interp_coeffs(xs, ys, p, m)
        ok = True
        for i in S[m:]:
            v = 0
            for cf in reversed(c):
                v = (v * D[i] + cf) % p
            if v != int(r[i]):
                ok = False
                break
        if ok:
            out.add(c)
    return out


def word_classes(p, D, rng):
    idx = {x: i for i, x in enumerate(D)}
    neg = [idx[(p - x) % p] for x in D]
    out = {}
    out["random"] = [rng.integers(0, p, N) for _ in range(2)]
    for k in (1, 4, 16):
        ws = []
        for _ in range(2):
            f, r = {}, np.zeros(N, dtype=np.int64)
            for i, x in enumerate(D):
                key = pow(x, 4, p)
                f.setdefault(key, int(rng.integers(0, p)))
                r[i] = f[key]
            # odd-noise at k pair-positions: r(x) += x*eps, r(-x) -= x*eps
            pairs = [(i, neg[i]) for i in range(N) if i < neg[i]]
            chosen = rng.choice(len(pairs), size=k, replace=False)
            for t in chosen:
                i, j = pairs[t]
                eps = int(rng.integers(1, p))
                r[i] = (r[i] + D[i] * eps) % p
                r[j] = (r[j] - D[i] * eps) % p
            ws.append(r)
        out[f"even+odd{k}"] = ws
    return out


def check_word(r, D, p, a):
    n = len(D)
    idx = {x: i for i, x in enumerate(D)}
    inv2 = pow(2, p - 2, p)
    Dh = sorted({x * x % p for x in D})
    re, ro = {}, {}
    for y in Dh:
        x = next(x for x in D if x * x % p == y)
        i, j = idx[x], idx[(p - x) % p]
        re[y] = (int(r[i]) + int(r[j])) * inv2 % p
        ro[y] = (int(r[i]) - int(r[j])) * inv2 % p * pow(x, p - 2, p) % p
    L = lam_set(r, D, p, M, a)
    ok = True
    sector = {"S0": 0, "S>0": 0}
    for c in L:
        q0 = (c[0], c[2], c[4])
        q1 = (c[1], c[3])
        two = Sc = 0
        for y in Dh:
            A = (q0[0] + q0[1] * y + q0[2] * y * y - re[y]) % p
            B = (q1[0] + q1[1] * y - ro[y]) % p
            if A == 0 and B == 0:
                two += 2
            elif (A * A - y * B * B) % p == 0 and (A or B):
                Sc += 1
        direct = sum(1 for i, x in enumerate(D)
                     if sum(cf * pow(x, e, p) for e, cf in enumerate(c)) % p
                     == int(r[i]) % p)
        if two + Sc != direct or direct < a:
            ok = False
        sector["S0" if Sc == 0 else "S>0"] += 1
    return len(L), ok, sector


def main(p, a):
    rng = np.random.default_rng(11)
    D = build_domain(p, N)
    print(f"p={p} (32, m=5, a={a}), two-word rung accounting:")
    for name, ws in word_classes(p, D, rng).items():
        for wi, r in enumerate(ws):
            t0 = time.time()
            sz, ok, sec = check_word(r, D, p, a)
            print(f"  {name:10s} w{wi}: |L|={sz:5d} accounting "
                  f"{'PASS' if ok else 'FAIL'} sectors={sec} "
                  f"[{time.time()-t0:.0f}s]")
            sys.stdout.flush()


if __name__ == "__main__":
    p = int(sys.argv[1]) if len(sys.argv) > 1 else 97
    a = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    main(p, a)
