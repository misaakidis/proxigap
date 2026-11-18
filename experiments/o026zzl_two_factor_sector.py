"""Two-factor fold, even/odd criterion, and the sector challenge polynomial (scroll note, sections 48-51).

Exact integer arithmetic. k = 4, four disjoint 3-subsets, the group-ring determinant of section 45.
The same samples as experiments/o026zzk_group_ring_lift.py (seed 1, 400000) at N = 16 and 32.
N = 64 uses 4000000 fresh samples from seed 1.
Claims asserted:
  [P] balance at level N iff both the even part and the odd part are balanced at level N/2
      (0 mismatches on every sample);
  [P] the fold is even iff the (X+1)-adic valuation mod 2 is at least N/2 (0 mismatches);
  [T] N = 16: 296493 even folds, 217 balanced, of which 107 are the zero polynomial;
      one reflection symmetry, no rotation symmetry;
  [T] N = 32: 33435 even folds, 16 balanced, of which 14 are the zero polynomial; no dihedral symmetry;
  [T] N = 64, 4000000 samples: 4982 even folds, 20 balanced, 19 of them the zero polynomial and one of depth 1
      with 52 non-zero coefficients; no dihedral symmetry; the even part is singular alone in 20 samples and the
      odd part alone in 1191;
  [P] for m | N the product over the subgroup <X^m> of (Z - h) reduces to Z^{N/m} - 1 modulo (1 + X^{N/2}),
      and its linear coefficient is the norm of the subgroup; a proper sub-subgroup is not;
  [T] every mu_4-orbit of a 3-subset has balance depth 0 (64 orbits at N = 16, 896 at N = 32).
Runtime: about 7 minutes.
"""
import itertools
from collections import Counter
import numpy as np

PAIRS = ((0, 1), (0, 2), (1, 2))

def specs():
    out = []
    for sigma in itertools.permutations(range(4)):
        inv = sum(sigma[i] > sigma[j] for i in range(4) for j in range(i + 1, 4))
        sgn = 1 if inv % 2 == 0 else -1
        choices = []
        for r, col in enumerate(sigma):
            if col == 0:
                choices.append([(r, 0)])
            elif col == 1:
                choices.append([(r, 1, k) for k in range(3)])
            elif col == 2:
                choices.append([(r, 2, i, j) for i, j in PAIRS])
            else:
                choices.append([(r, 3)])
        for prod in itertools.product(*choices):
            out.append((sgn, prod))
    return out

SPECS = specs()
assert len(SPECS) == 216

def det_coeffs(T, N):
    m = T.shape[0]
    d = np.zeros((m, N), dtype=np.int64)
    rows = np.arange(m)
    for sgn, prod in SPECS:
        exp = np.zeros(m, dtype=np.int64)
        for piece in prod:
            r, kind = piece[0], piece[1]
            if kind == 1:
                exp += T[:, r, piece[2]]
            elif kind == 2:
                exp += T[:, r, piece[2]] + T[:, r, piece[3]]
            elif kind == 3:
                exp += T[:, r, 0] + T[:, r, 1] + T[:, r, 2]
        np.add.at(d, (rows, exp % N), sgn)
    return d

def lucas(N):
    return np.array([[1 if (a & j) == j else 0 for j in range(N)] for a in range(N)], dtype=np.int64)

def sym_kind(sets, N):
    S = {frozenset(s) for s in sets}
    rot = any({frozenset((x + j) % N for x in s) for s in S} == S for j in range(1, N))
    ref = any({frozenset((j - x) % N for x in s) for s in S} == S for j in range(N))
    return "rot" if rot else ("ref" if ref else "none")

def depth_of(row):
    v = row
    dep = 0
    while v.shape[0] >= 2 and np.array_equal(v[: v.shape[0] // 2], v[v.shape[0] // 2 :]):
        dep += 1
        v = v[: v.shape[0] // 2]
    return dep

def census(N, n, seed, batch=20000):
    rng = np.random.default_rng(seed)
    L = lucas(N)
    h, q = N // 2, N // 4
    fold_even = nu_ge = both = a_only = b_only = bal_n = 0
    hist, symh = Counter(), Counter()
    done = 0
    while done < n:
        m = min(batch, n - done)
        T = np.argsort(rng.random((m, N)), axis=1)[:, :12].reshape(m, 4, 3)
        d = det_coeffs(T, N)
        bal = (d[:, :h] == d[:, h:]).all(1)
        fe = ((d[:, :h] + d[:, h:]) % 2 == 0).all(1)
        A, B = d[:, 0::2], d[:, 1::2]
        Ab = (A[:, :q] == A[:, q:]).all(1)
        Bb = (B[:, :q] == B[:, q:]).all(1)
        cY = (d % 2) @ L % 2
        nu = np.where(cY.any(1), cY.argmax(1), N)
        if (bal != (Ab & Bb)).any() or (fe != (nu >= h)).any():
            raise AssertionError((N, int((bal != (Ab & Bb)).sum()), int((fe != (nu >= h)).sum())))
        fold_even += int(fe.sum())
        nu_ge += int((nu >= h).sum())
        both += int((Ab & Bb).sum())
        a_only += int((Ab & ~Bb).sum())
        b_only += int((Bb & ~Ab).sum())
        bal_n += int(bal.sum())
        for j in np.where(bal)[0]:
            sets = tuple(tuple(int(x) for x in row) for row in T[j])
            hist[(depth_of(d[j]), int(not d[j].any()), int(np.count_nonzero(d[j])))] += 1
            symh[sym_kind(sets, N)] += 1
        done += m
        print(f"  N={N} {done}/{n} balanced {bal_n} even-fold {fold_even}", flush=True)
    out = dict(n=n, fold_even=fold_even, nu_ge=nu_ge, both=both, a_only=a_only, b_only=b_only,
               bal=bal_n, hist=dict(hist), sym=dict(symh))
    print(f"N={N} {out}", flush=True)
    return out

def subgroup_poly(N, m):
    M = N // m
    coeff = [np.zeros(N, dtype=np.int64) for _ in range(M + 1)]
    coeff[0][0] = 1
    for b in range(M):
        new = [np.zeros(N, dtype=np.int64) for _ in range(M + 1)]
        shift = (m * b) % N
        for k in range(M + 1):
            if k + 1 <= M:
                new[k + 1] += coeff[k]
            new[k] -= np.roll(coeff[k], shift)
        coeff = new
    return coeff

def balanced(v):
    h = len(v) // 2
    return np.array_equal(v[:h], v[h:])

def check_sector_polynomial():
    for N in (16, 32, 64):
        for m in (2, 4, 8):
            if m >= N:
                continue
            M = N // m
            coeff = subgroup_poly(N, m)
            monic = np.zeros(N, dtype=np.int64)
            monic[0] = 1
            assert np.array_equal(coeff[M], monic), (N, m)
            # Q - (Z^M - 1) is divisible by 1 + X^{N/2}
            for k in range(M + 1):
                diff = coeff[k].copy()
                if k == 0:
                    diff[0] += 1          # subtract the constant term -1 of Z^M - 1
                if k == M:
                    diff[0] -= 1          # subtract the leading 1
                assert balanced(diff), (N, m, k, diff.tolist())
                # c_k (Y^k - 1) = 0, Y = X^m
                assert np.array_equal(np.roll(coeff[k], (m * k) % N), coeff[k]), (N, m, k)
            sigma = coeff[M - 1] * 0
            for b in range(M):
                sigma[(m * b) % N] += 1
            # linear coefficient of Π(Z - h) = Z^M - e1 Z^{M-1} + ... is -e1, and e1 is the norm
            assert np.array_equal(coeff[M - 1], -sigma), (N, m)
            assert np.array_equal(np.roll(sigma, m % N), sigma)
            # a proper sub-subgroup fails the generator-level balance
            half = np.zeros(N, dtype=np.int64)
            for b in range(M // 2):
                half[(2 * m * b) % N] += 1
            assert not np.array_equal(np.roll(half, m % N), half), (N, m)
    print("sector polynomial: PASS", flush=True)

def orbits(N):
    step = N // 4
    seen, blocks = set(), []
    for comb in itertools.combinations(range(N), 3):
        used, parts, ok = set(), [], True
        for s in range(4):
            blk = tuple(sorted((x + s * step) % N for x in comb))
            st = set(blk)
            if len(st) < 3 or st & used:
                ok = False
                break
            used |= st
            parts.append(blk)
        if not ok:
            continue
        key = frozenset(frozenset(b) for b in parts)
        if key in seen:
            continue
        seen.add(key)
        blocks.append(parts)
    return blocks

def check_orbits():
    for N, expect in ((16, 64), (32, 896)):
        parts = orbits(N)
        assert len(parts) == expect, (N, len(parts))
        T = np.array(parts, dtype=np.int64)
        d = det_coeffs(T, N)
        h = N // 2
        assert not (d[:, :h] == d[:, h:]).all(1).any(), N
        # the orbit is a rotation configuration, and the symmetry detector sees it
        assert sym_kind(parts[0], N) == "rot", N
    print("mu_4 orbits: PASS", flush=True)

if __name__ == "__main__":
    check_sector_polynomial()
    check_orbits()
    c16 = census(16, 400_000, 1)
    c32 = census(32, 400_000, 1)
    c64 = census(64, 4_000_000, 1)
    assert c16["bal"] == 217 and c16["fold_even"] == 296493 and c16["nu_ge"] == 296493
    assert c16["a_only"] == 3649 and c16["b_only"] == 4333 and c16["both"] == 217
    assert c16["hist"] == {(4, 1, 0): 107, (1, 0, 16): 77, (1, 0, 8): 21, (1, 0, 12): 4, (2, 0, 16): 3, (1, 0, 4): 5}
    assert c16["sym"] == {"none": 216, "ref": 1}
    assert c32["bal"] == 16 and c32["fold_even"] == 33435 and c32["nu_ge"] == 33435
    assert c32["a_only"] == 155 and c32["b_only"] == 328 and c32["both"] == 16
    assert c32["hist"] == {(5, 1, 0): 14, (1, 0, 22): 1, (1, 0, 28): 1} and c32["sym"] == {"none": 16}
    assert c64["fold_even"] == 4982 and c64["nu_ge"] == 4982 and c64["bal"] == 20 and c64["both"] == 20
    assert c64["a_only"] == 20 and c64["b_only"] == 1191
    assert c64["hist"] == {(6, 1, 0): 19, (1, 0, 52): 1} and c64["sym"] == {"none": 20}
    print("PASS")
