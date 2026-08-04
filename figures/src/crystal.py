"""Shared machinery for the figures/ suite, mirrored from the experiment
scripts that define the objects:

  * domain, syndromes, shells, tau (cyclotomic kernel type), fold:
    experiments/accidental_zero_quantization.py and
    experiments/r226_quantization_mechanism_adjudication.py, verbatim
    definitions;
  * sporadic/colliding pairs: R159's fibre protocol (fibre_pairs), verbatim;
  * the (32,8,2,193) half-support census (s <= 6): same enumeration as the
    builder's run_cell, vectorized with numpy and validated against the
    banked distribution before use.

Everything is exact integer / F_p arithmetic; results are cached as JSON in
figures/src/cache/ so each figure script is independently re-runnable.
"""
import json
import math
import os
from collections import Counter, defaultdict
from itertools import combinations

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "cache")
FIGDIR = os.path.dirname(HERE)


# ---------------------------------------------------------------- field utils
def prim_root(p):
    f, t_, d = set(), p - 1, 2
    while d * d <= t_:
        while t_ % d == 0:
            f.add(d)
            t_ //= d
        d += 1
    if t_ > 1:
        f.add(t_)
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in f):
            return g


def nth_root(n, p):
    """a primitive n-th root of unity mod p (requires n | p-1)."""
    assert (p - 1) % n == 0
    return pow(prim_root(p), (p - 1) // n, p)


def pow_table(n, p):
    """POW[r][x] = z^{rx} mod p for the primitive n-th root z."""
    z = nth_root(n, p)
    return z, [[pow(z, (r * x) % n, p) for x in range(n)] for r in range(n)]


def syn(delta, POW, p):
    n = len(delta)
    return [sum(delta[x] * POW[r][x] for x in range(n)) % p for r in range(n)]


# ------------------------------------------------------------ crystal algebra
def shells(n):
    """n-th roots of unity by exact order: shell[e] = {r : n/gcd(r,n) = e}."""
    sh = defaultdict(set)
    for r in range(n):
        sh[n // math.gcd(r, n)].add(r)
    return {e: frozenset(v) for e, v in sh.items()}


def tau_2power(delta, n):
    """{e | n, e > 1 : Phi_e | delta^ over Z}, n a 2-power (negacyclic test,
    the V6-validated fast form from accidental_zero_quantization.py)."""
    out = set()
    e = 2
    while e <= n:
        d = e // 2
        red = [0] * d
        for y, c in enumerate(delta):
            red[y % d] += c * (-1 if (y // d) % 2 else 1)
        if not any(red):
            out.add(e)
        e *= 2
    return frozenset(out)


def period(d, n):
    for pr in range(1, n):
        if n % pr:
            continue
        if all(d[i] == d[(i + pr) % n] for i in range(n)):
            return pr
    return n


def foldvec(a):
    """R159's fold, verbatim: fold(a)(y) = a(y) + a(y + m), m = len(a)/2."""
    m = len(a) // 2
    return tuple(a[y] + a[y + m] for y in range(m))


# ------------------------------------------- the n = 16 cell (exact, banked)
def census16(force=False):
    """(16,6,2,97) sporadic differences by R159's fibre protocol, with the
    direct and shell-law accidental-zero counts per distinct delta.
    Validated against the banked numbers before returning."""
    path = os.path.join(CACHE, "census16.json")
    if os.path.exists(path) and not force:
        with open(path) as fh:
            return json.load(fh)
    n, t, q, p = 16, 6, 2, 97
    z, POW = pow_table(n, p)
    fib = defaultdict(list)
    for M in combinations(range(n), t):
        fib[tuple(sum(POW[j][x] for x in M) % p
                  for j in range(1, q + 1))].append(M)
    spor, blk = Counter(), Counter()
    ns = nb = 0
    for mem in fib.values():
        for i in range(len(mem)):
            A = set(mem[i])
            for j in range(i + 1, len(mem)):
                B = set(mem[j])
                d = tuple((1 if x in A else 0) - (1 if x in B else 0)
                          for x in range(n))
                if period(d, n) < n:
                    nb += 1
                    blk[d] += 1
                else:
                    ns += 1
                    spor[d] += 1
    assert nb == 168 and ns == 4520, (nb, ns)          # banked classifier gate
    assert len(spor) == 264, len(spor)                 # banked distinct count
    sh = shells(n)
    window = {1, 2}
    direct, shell_law, mismatches = Counter(), Counter(), 0
    deltas = []
    for d in spor:
        sy = syn(d, POW, p)
        a_direct = sum(1 for r in range(1, n)
                       if r not in window and sy[r] == 0)
        tt = tau_2power(d, n)
        a_shell = sum(len(sh[e] - window) for e in tt)
        mismatches += (a_direct != a_shell)
        direct[a_direct] += 1
        shell_law[a_shell] += 1
        deltas.append(list(d))
    banked = {0: 128, 1: 16, 3: 64, 4: 32, 6: 24}      # R222 / R226 sec B
    assert dict(direct) == banked, dict(direct)
    assert mismatches == 0, mismatches                 # shell law exact at 16
    out = {
        "cell": [n, t, q, p],
        "window": sorted(window),
        "pairs_sporadic": ns, "pairs_block": nb,
        "distinct_sporadic": len(spor),
        "direct": {str(k): v for k, v in sorted(direct.items())},
        "shell_law": {str(k): v for k, v in sorted(shell_law.items())},
        "shell_vs_direct_mismatches": mismatches,
        "sporadic_deltas": deltas,
    }
    os.makedirs(CACHE, exist_ok=True)
    with open(path, "w") as fh:
        json.dump(out, fh)
    return out


# --------------------------------- the (32,8,2,193) half-support census s<=6
def _np_tau_and_block(D):
    """vectorized tau (negacyclic) + block flag for delta rows D (m,32)."""
    m, n = D.shape
    assert n == 32
    in_tau = {}
    for e in (2, 4, 8, 16, 32):
        d0 = e // 2
        v = D.reshape(m, n // d0, d0)
        sgn = np.where(np.arange(n // d0) % 2 == 1, -1, 1)
        red = (v * sgn[None, :, None]).sum(axis=1)
        in_tau[e] = (red == 0).all(axis=1)
    # block iff period < n iff delta equals one of its proper-period shifts
    blk = np.zeros(m, dtype=bool)
    for pr in (1, 2, 4, 8, 16):
        blk |= (D == np.roll(D, pr, axis=1)).all(axis=1)
    return in_tau, blk


def census32(force=False):
    """(32,8,2,193), difference support <= 12 (s <= 6) -- the builder's
    slice, re-enumerated.  Returns direct and shell-law accidental-zero
    distributions for sporadic deltas (and block direct), validated against
    the banked run before caching."""
    path = os.path.join(CACHE, "census32.json")
    if os.path.exists(path) and not force:
        with open(path) as fh:
            return json.load(fh)
    n, q, p, smax = 32, 2, 193, 6
    z, POW = pow_table(n, p)
    POWT = np.array(POW, dtype=np.int64).T          # POWT[x][r]
    window = (1, 2)
    nonforced = np.array([r for r in range(1, n) if r not in window])
    ma_all, mb_all, acc_all = [], [], []
    for s in range(1, smax + 1):
        combos = np.array(list(combinations(range(n), s)), dtype=np.int64)
        Ns = len(combos)
        S = np.empty((Ns, n), dtype=np.int16)
        masks = np.zeros(Ns, dtype=np.int64)
        step = 200000
        for lo in range(0, Ns, step):
            c = combos[lo:lo + step]
            S[lo:lo + step] = POWT[c].sum(axis=1) % p
            masks[lo:lo + step] = (1 << c.astype(np.int64)).sum(axis=1)
        key = S[:, window[0]].astype(np.int64) * p + S[:, window[1]]
        order = np.argsort(key, kind="stable")
        key_s = key[order]
        bounds = np.flatnonzero(np.diff(key_s)) + 1
        starts = np.concatenate(([0], bounds))
        ends = np.concatenate((bounds, [len(key_s)]))
        for a, b in zip(starts, ends):
            g = b - a
            if g < 2:
                continue
            idx = order[a:b]
            mg, Sg = masks[idx], S[idx]
            ii, jj = np.triu_indices(g, 1)
            dis = (mg[ii] & mg[jj]) == 0
            ii, jj = ii[dis], jj[dis]
            if len(ii) == 0:
                continue
            eq = Sg[ii][:, nonforced] == Sg[jj][:, nonforced]
            acc_all.append(eq.sum(axis=1).astype(np.int16))
            ma_all.append(mg[ii])
            mb_all.append(mg[jj])
    ma = np.concatenate(ma_all)
    mb = np.concatenate(mb_all)
    acc = np.concatenate(acc_all)
    # shell-law addends at n = 32 (window {1,2})
    sh = shells(n)
    addend = {e: len(sh[e] - set(window)) for e in (2, 4, 8, 16, 32)}
    direct_sp, shell_sp, direct_bl = Counter(), Counter(), Counter()
    nsp = nbl = 0
    charp_extra = 0
    bits = np.arange(n, dtype=np.int64)
    step = 200000
    for lo in range(0, len(ma), step):
        A = ((ma[lo:lo + step, None] >> bits) & 1).astype(np.int8)
        B = ((mb[lo:lo + step, None] >> bits) & 1).astype(np.int8)
        D = A - B
        in_tau, blk = _np_tau_and_block(D)
        char0 = np.zeros(len(D), dtype=np.int16)
        for e, add in addend.items():
            char0 += np.where(in_tau[e], add, 0)
        a = acc[lo:lo + step]
        sp = ~blk
        nsp += int(sp.sum())
        nbl += int(blk.sum())
        charp_extra += int((a[sp] - char0[sp]).clip(min=0).sum())
        for v, c in zip(*np.unique(a[sp], return_counts=True)):
            direct_sp[int(v)] += int(c)
        for v, c in zip(*np.unique(char0[sp], return_counts=True)):
            shell_sp[int(v)] += int(c)
        for v, c in zip(*np.unique(a[blk], return_counts=True)):
            direct_bl[int(v)] += int(c)
    # ---- validation against the banked builder run (out.txt, commit 6353701)
    banked = {0: 2027552, 1: 733184, 2: 128256, 3: 60928, 4: 8704, 5: 3904,
              6: 736, 7: 39680, 8: 20832, 9: 4320, 10: 4800, 11: 992,
              12: 352, 13: 32, 14: 1584, 15: 208}
    assert nsp == 3036064 and nbl == 412, (nsp, nbl)
    assert dict(direct_sp) == banked, dict(direct_sp)
    out = {
        "cell": [n, 8, q, p], "support_cap": 2 * smax,
        "window": list(window),
        "sporadic_deltas": nsp, "block_deltas": nbl,
        "direct": {str(k): v for k, v in sorted(direct_sp.items())},
        "shell_law": {str(k): v for k, v in sorted(shell_sp.items())},
        "block_direct": {str(k): v for k, v in sorted(direct_bl.items())},
        "charp_only_zero_rows": charp_extra,
    }
    os.makedirs(CACHE, exist_ok=True)
    with open(path, "w") as fh:
        json.dump(out, fh)
    return out


if __name__ == "__main__":
    c16 = census16()
    print("n=16 direct   :", c16["direct"])
    print("n=16 shell law:", c16["shell_law"])
    c32 = census32()
    print("n=32 direct   :", c32["direct"])
    print("n=32 shell law:", c32["shell_law"])
    print("n=32 char-p-only zero rows:", c32["charp_only_zero_rows"])
