"""The second digit of h_2 as an Artin-Schreier-type equation.  x_i = s_i y_i, y_i = zeta^{a_i} (0 <= a_i < h), s_i = +-1.  With P0 = sum y_i, N = sum_{s_i=-1} y_i:
      2 h_2(T) = (P0 - 2N)^2 + sum y_i^2,   so   h_2(T) = h_2(T_0) - 2 N (P0 - N),
and h_2(T) = 0 mod 4 iff        F_I^2 + F_A F_I = K   in  F_2[q]/(q^h - 1) = F_2[w]/w^h,        K = h_2(T_0)/2 mod 2,
where I (the negative chiralities) is a subset of A.  The left side is F (F + F_A).  In the chain ring, ord(F (F + F_A)) is EVEN when it is < 2 ord F_A
(it equals 2 ord F if ord F < ord F_A, and is >= 2 ord F_A otherwise).   CRITERION: if ord K is odd and < 2 ord F_A, the second digit has no solution,
for ANY F in the ring - a fortiori for subsets of A.   Tested on every first-digit survivor at h = 32 and h = 64."""
import sys, collections
sys.path.insert(0, 'experiments')
def to_w(h, R):
    out = 0
    for k in range(h):
        if R >> k & 1:
            for j in range(h):
                if (k & j) == j: out ^= 1 << j
    return out
def ordw(h, P): return h if P == 0 else (P & -P).bit_length() - 1
def K_of(A, h):
    m = [0] * h
    for i, a in enumerate(A):
        for b in A[i:]:
            s = a + b
            m[s % h] += -1 if s >= h else 1
    assert all(x % 2 == 0 for x in m)
    return sum(1 << c for c in range(h) if (m[c] // 2) % 2)
if __name__ == "__main__":
    from ns1006ao_second_digit_64 import rotk, interleave, bits
    from ns1006v_h2_recursion import G, cmul, rot
    C32 = [(0, 1, 2, 4, 6, 8, 9, 10, 17, 20, 22, 25), (0, 1, 3, 5, 7, 8, 11, 16, 17, 23, 24, 29), (0, 1, 3, 5, 8, 9, 15, 16, 19, 21, 23, 24), (0, 1, 3, 7, 8, 11, 13, 16, 17, 21, 23, 24)]
    hh = 16; Gs = [G(hh, m) for m in range(1 << hh)]; by = collections.defaultdict(list)
    for m in range(1 << hh): by[Gs[m]].append(m)
    sh = set()
    for c1 in range(1 << hh):
        for c0 in by.get(rot(hh, Gs[c1]), ()):
            P = rotk(hh, cmul(hh, c0, c1), -7); B0 = P | (P << 16); B1 = interleave(c0, c1, hh)
            if not (B0 or B1) or cmul(32, B0, B1) != 0 or G(32, B0) != rot(32, G(32, B1)): continue
            B = interleave(B0, B1, 32)
            for s in range(64): sh.add(rotk(64, B, s))
    C64 = [tuple(bits(B)) for B in sorted({min(rotk(64, B, s) for s in range(64)) for B in sh})]
    for h, classes in ((32, C32), (64, C64)):
        stat = collections.Counter()
        for A in classes:
            f = ordw(h, to_w(h, sum(1 << a for a in A))); k = ordw(h, to_w(h, K_of(list(A), h)))
            stat[(len(A), f, k, "criterion applies" if (k % 2 == 1 and k < 2 * f) else "criterion silent")] += 1
        print(f"h = {h}: (set size, ord F_A, ord K, verdict) -> classes:", dict(sorted(stat.items())))
