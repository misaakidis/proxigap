"""O003 — the mass-polynomial depth as the organising invariant.

  (1) COSET-EVENNESS.  v(e1(S)) >= 2^t  <=>  every residue class mod 2^t has
      even count  <=>  S meets every coset of the order-2^(kappa-t) subgroup
      evenly.  Measured: v(e1(S)) in {h/4, h/2} on every phase member.

  (2) im A = Psi(F2^S), Psi = e2*id + e1*Frob + sigma3, and Psi(e1) = e3
      (Newton in char 2), so phase <=> e1(S) in ker Psi.

  (3) THE KERNEL FORMULA (phase members only):  dim ker Psi = kappa + log2 V.
      REFUTED as a general fact about Psi -- arbitrary sets fail widely.

  (4) THE Z4 GAUSS SUM.  G = sum_s i^{D_s} = h - 2w on phase; darkness <=> G
      saturates at h.  The kill image is a coset of im Psi, which is
      all-even-weight (1_H in ker Psi^T, S046), so coset parity is invariant.

  (5) THE COMPLEMENT IDENTITY.  e3(S) = sum_{i+j=3} e_i(full) h_j(T) for
      S = full \\ T -- makes high-mass censuses cheap.

Run: python3 experiments/o003_kernel_and_coset.py
"""
import itertools
import random
from collections import Counter


def masks(N):
    return [sum(1 << i for i in range(N) if not (i >> b) & 1) for b in range(N.bit_length() - 1)]


def dep(F, N, M):
    for b in range(N.bit_length() - 1):
        F ^= (F >> (1 << b)) & M[b]
    return N if F == 0 else (F & -F).bit_length() - 1


def conv(a, b, h):
    r = [0] * h
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    r[(i + j) % h] ^= 1
    return r


def dil(f, r, h):
    g = [0] * h
    for i, c in enumerate(f):
        if c:
            g[(r * i) % h] ^= 1
    return g


def ek(S, k, h):
    f = [0] * h
    for c in itertools.combinations(sorted(S), k):
        f[sum(c) % h] ^= 1
    return f


def rank(vs):
    basis = []
    for v in vs:
        x = sum((1 << i) for i, c in enumerate(v) if c)
        for b in basis:
            if x ^ b < x:
                x ^= b
        if x:
            basis.append(x)
            basis.sort(reverse=True)
    return len(basis)


def psi_cols(S, h, support=None):
    e1, e2 = ek(S, 1, h), ek(S, 2, h)
    cols = []
    for u in (S if support else range(h)):
        e = [0] * h
        e[u] = 1
        cols.append(tuple(a ^ b ^ c for a, b, c in
                          zip(conv(e2, e, h), conv(e1, dil(e, 2, h), h), dil(e, 3, h))))
    return cols


def is_phase(S, h, M2h):
    n = 2 * h
    F = 0
    for a, b, c in itertools.combinations(sorted(S), 3):
        F ^= 1 << ((a + b + c) % n)
    return dep(F, n, M2h) >= h


def v_e1(S, h, Mh):
    return dep(sum(1 << (a % h) for a in S), h, Mh)


def census(h):
    M2h = masks(2 * h)
    return [S for m in range(3, h + 1) for S in itertools.combinations(range(h), m)
            if is_phase(S, h, M2h)]


def check_kernel_formula_general(kappa, trials=400, seed=19):
    """Is dim ker Psi = kappa + log2 V a general fact?  (Answer: NO.)"""
    h, Mh = 2 ** kappa, masks(2 ** kappa)
    random.seed(seed)
    hit = tot = 0
    for _ in range(trials):
        S = tuple(sorted(random.sample(range(h), random.randint(3, h - 1))))
        V = v_e1(S, h, Mh)
        if V == 0 or V >= h:
            continue
        kd = h - rank(psi_cols(S, h))
        tot += 1
        hit += (kd == kappa + (V.bit_length() - 1))
    return hit, tot


if __name__ == "__main__":
    print("1/2/3. the census, in Psi coordinates")
    print("   h    mass  v(e1)  h/4  h/2  dim ker Psi  kappa+log2V  rank imA   n")
    for kappa in (3, 4):
        h, Mh = 2 ** kappa, masks(2 ** kappa)
        tab = Counter()
        for S in census(h):
            V = v_e1(S, h, Mh)
            kd = h - rank(psi_cols(S, h))
            rA = rank(psi_cols(S, h, support=True))
            tab[(len(S), V, kd, kappa + (V.bit_length() - 1), rA)] += 1
        for (m, V, kd, pred, rA), n in sorted(tab.items()):
            flag = "OK" if kd == pred else "<<< MISMATCH"
            print(f"  {h:>3}   {m:>3}   {V:>4}  {h//4:>3}  {h//2:>3}   {kd:>9}  {pred:>10}"
                  f"  {rA:>7}   {n:>3}  {flag}")

    print("\n3. is the kernel formula GENERAL?  (arbitrary sets)")
    for kappa in (3, 4, 5):
        hit, tot = check_kernel_formula_general(kappa)
        print(f"   h={2**kappa}: holds on {hit}/{tot} arbitrary sets"
              f"  -> {'GENERAL' if hit == tot else 'REFUTED as a general fact'}")
