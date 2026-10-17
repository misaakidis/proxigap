"""o026tb -- the odd shell law and the half-period enhancement at the first turn (framework section 363).
Unsigned configurations as in o026ta: multisets M of Z/h of size h - 1 with multiplicities at most two, records e_j(M) in R = F_2[eps]/eps^h,
y = 1 + eps; T_u = sum over i subset of u of e_i (the Lucas transform, T_u in eps^u R); n_1 = number of odd exponents (with multiplicity).

Claims.
  (1) [P] odd law: for j with b trailing ones and H = 2^b, e_j(M) = y^(sum M) mod eps^H (e_j = e_(H-1) mod eps^H by the Lucas transform and
          e_(H-1)(M) = y^(sum M) e_(h-H)(-M) by reversal, with e_(h-H) = 1 mod eps^H by the even law); so exactly the digits at 1, 2, ..., 2^(b-1)
          below H are free (the bits of sum M), the other digits below H are their products, d(j) = 2^b - b.  [T] exact at h = 8, 16 for every odd j;
          the digits above H take all 2^(h-H) values and the image is the product.
  (2) [P] octave law: if bit s of j is 0 then e_(j+2^s) = e_j mod eps^(2^s), and the digit 2^s of the difference is bit s of n_1; hence a ratio
          e_(j+2^s) = u e_j with u in <y> forces u in <y^(2^s)>, and at the half period u in {1, y^(h/2)}.  [T] exact at h = 8, 16.
  (3) [P] leading-order multiplicativity: T_v = C(n_1, v) eps^v mod eps^(v+1), so by Lucas T_(2^s+u) = T_(2^s) T_u mod eps^(2^s+u+1) for u < 2^s,
          and e_(a+2^s) = e_a e_(2^s) mod eps^(2^s+2).  [T] at the half period the defect delta_u = T_(h/2+u) - T_(h/2) T_u has valuation exactly
          h/2 + u + 1 at its minimum, takes 3, 2, 1 values (h = 8) and 44, 30, 16, 8, 4, 2, 1 values (h = 16) for u = 1 .. h/2 - 1, and is a function
          of M mod h/2 (the fold) at both conductors.  The full factorisation e_j = prod over bits s of j of e_(2^s) is FALSE: at h = 8 only
          0.386 of the configurations have e_3 = e_1 e_2.
  (4) [T] the half-period event e_(a+h/2) in {e_a, y^(h/2) e_a}: fraction 1/5.1 at h = 8 and 1/33.0 at h = 16 for every a (section 362's 1/66 is the
          best single unit; the two admissible units together give 1/33); it is the middle event e_(h/2) in {1, y^(h/2)} up to the fold-coarse
          defect (identical sets for a = 0, 3, 4, 7 at h = 16), and its probability is the product of the conditional digit matches
          0.78 0.73 0.83 0.28 0.66 0.54 0.65 of the seven top digits (the uniform model gives 2^-7 = 1/128): digit h/2 + k of the top half
          depends only on M mod 2^bitlength(k+1) [P], checked for k + 1 <= 8 [T], and these coarse digits are unbalanced.
Runtime: about 4 min (the h = 16 enumeration with residue counts).
"""
import time

import numpy as np


def census(h):
    """rows: e_0 .. e_(h-1) as bit vectors, sum M mod h, counts of residues mod 8."""
    size, mask = h - 1, (1 << h) - 1

    def clmul_vec(A, c):
        r = np.zeros_like(A)
        for k in range(h):
            if (c >> k) & 1:
                r ^= (A << k) & mask
        return r

    def ypow(m):
        v = 1
        for b in range(h.bit_length()):
            if (m >> b) & 1:
                v = int(clmul_vec(np.array([v], dtype=np.uint32), 1 | (1 << (1 << b)))[0])
        return v

    Y = [ypow(m) for m in range(h)]
    W = h + 1 + 8
    states = {0: np.zeros((1, W), dtype=np.uint32)}
    states[0][0, 0] = 1
    for m in range(h):
        new = {}
        remaining = h - 1 - m
        for s, P in states.items():
            for c in (0, 1, 2):
                s2 = s + c
                if s2 > size or size - s2 > 2 * remaining:
                    continue
                Q = P
                for _ in range(c):
                    Q2 = Q.copy()
                    Q2[:, 1:h] ^= clmul_vec(Q[:, :h - 1], Y[m])
                    Q2[:, h] = (Q[:, h] + m) % h
                    Q2[:, h + 1 + (m % 8)] += 1
                    Q = Q2
                new.setdefault(s2, []).append(Q)
        states = {s: np.concatenate(v, axis=0) for s, v in new.items()}
    return states[size], np.array(Y, dtype=np.uint32)


def clmul(A, B, h):
    mask = (1 << h) - 1
    r = np.zeros_like(A)
    for k in range(h):
        r ^= np.where((B >> k) & 1, (A << k) & mask, 0).astype(A.dtype)
    return r


def is_function_of(key, val):
    return len(np.unique(key)) == len(np.unique(key * (1 << 32) + val.astype(np.int64)))


def run():
    t0 = time.time()
    out = {}
    for h in (8, 16):
        E, Y = census(h)
        n = E.shape[0]
        mask, L, hh = (1 << h) - 1, h.bit_length() - 1, h // 2
        S, cnt = E[:, h], E[:, h + 1:h + 9]
        n1 = cnt[:, 1::2].sum(axis=1)

        def key_mod(r):
            k = np.zeros(n, dtype=np.int64)
            for c in range(1 << r):
                k = k * 32 + cnt[:, c::(1 << r)].sum(axis=1)
            return k
        # (1) odd law
        for j in range(1, h, 2):
            b = ((j + 1) & -(j + 1)).bit_length() - 1
            H = 1 << b
            assert np.all((E[:, j] & (H - 1)) == (Y[S] & (H - 1))), (h, j)
            assert len(np.unique(E[:, j] >> H)) == 2 ** (h - H) and len(np.unique(E[:, j])) == 2 ** (h - H) * H, (h, j)
        # (2) octave law
        for s in range(L):
            for j in range(h):
                if (j >> s) & 1:
                    continue
                D = E[:, j + (1 << s)] ^ E[:, j]
                assert np.all((D & ((1 << (1 << s)) - 1)) == 0) and np.all(((D >> (1 << s)) & 1) == ((n1 >> s) & 1)), (h, s, j)
        # (3) Lucas transform, leading-order multiplicativity, the defect
        T = np.zeros((n, h), dtype=np.uint32)
        for u in range(h):
            for i in range(h):
                if i & ~u == 0:
                    T[:, u] ^= E[:, i]
        for v in range(h):
            lead = np.array([1 if (v & ~int(x)) == 0 else 0 for x in n1], dtype=np.uint32)  # C(n1, v) mod 2 by Lucas
            assert np.all(((T[:, v] >> v) & 1) == lead) and np.all((T[:, v] & ((1 << v) - 1)) == 0), (h, v)
        nvals, fold = [], []
        for u in range(1, hh):
            d = T[:, hh + u] ^ clmul(T[:, hh], T[:, u], h)
            vals = np.unique(d)
            minv = min([((int(x) & -int(x)).bit_length() - 1) for x in vals if x] or [None])
            assert minv in (None, hh + u + 1), (h, u, minv)
            nvals.append(len(vals))
            fold.append(is_function_of(key_mod(L - 1), d))
        for s in range(L):
            for a in range(h):
                if (a >> s) & 1:
                    continue
                d = E[:, a + (1 << s)] ^ clmul(E[:, a], E[:, 1 << s], h)
                assert np.all((d & ((1 << ((1 << s) + 2)) - 1)) == 0), (h, s, a)
        factor = np.count_nonzero(E[:, 3] == clmul(E[:, 1], E[:, 2], h)) / n
        # (4) the half-period event, the middle event, the digit tower and the conditional matches
        mid = (T[:, hh] == 0) | (T[:, hh] == (1 << hh))
        fracs, same, probs = [], [], None
        for a in range(hh):
            D = E[:, a + hh] ^ E[:, a]
            target = np.where(n1 >= hh, (E[:, a] << hh) & mask, 0).astype(np.uint32)
            ev = D == target
            assert np.array_equal(ev, (D == 0) | (D == ((E[:, a] << hh) & mask)))
            fracs.append(n / ev.sum())
            same.append(np.array_equal(ev, mid))
            for k in range(hh):
                r = (k + 1).bit_length()
                if r <= 3:
                    assert is_function_of(key_mod(r), (D >> (hh + k)) & 1), (h, a, k)
            if a == 0:
                probs, ok = [], np.ones(n, dtype=bool)
                for k in range(1, hh):
                    m = ((D >> (hh + k)) & 1) == ((target >> (hh + k)) & 1)
                    probs.append((m & ok).sum() / ok.sum())
                    ok &= m
        out[h] = (n, nvals, fold, factor, fracs, same, probs)
        print(f"h = {h}: {n} configurations; odd law, octave law, leading-order multiplicativity exact; defect values {nvals}, fold-function {all(fold)}; "
              f"P(e_3 = e_1 e_2) = {factor:.3f}; half-period event 1/{fracs[0]:.1f} (all a: {[round(float(f), 1) for f in fracs]}), equals the middle event {same}; "
              f"conditional digit matches " + " ".join(f"{p:.2f}" for p in probs) + f"; t {time.time() - t0:.0f} s")
    n8, nv8, f8, fac8, fr8, _, _ = out[8]
    n16, nv16, f16, fac16, fr16, same16, p16 = out[16]
    assert n8 == 1016 and nv8 == [3, 2, 1] and all(f8) and abs(fac8 - 0.386) < 0.002 and all(abs(f - 5.1) < 0.1 for f in fr8)
    assert n16 == 4969152 and nv16 == [44, 30, 16, 8, 4, 2, 1] and all(f16) and all(abs(f - 33.0) < 0.1 for f in fr16)
    assert same16 == [True, False, False, True, True, False, False, True]
    assert [round(p, 2) for p in p16] == [0.78, 0.73, 0.83, 0.28, 0.66, 0.54, 0.65]
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")


if __name__ == "__main__":
    run()
