#!/usr/bin/env python3
"""
NS1003 section 63 -- the depth-2 sections of the rigid family are the kernel of a linear map.

Section 53's identity gives, modulo 4,  e_j(T_s) = e_j(V) - 2 * sum_{v in s} zeta^v e_{j-1}(V \\ v).
Hence, whenever 4 | e_j(V):   4 | e_j(T_s)  <=>  sum_{v in s} wbar_v = 0  in  F_2[z]/(z^h),
with  wbar_v = zeta^v * e_{j-1}(V \\ v) mod 2  --  an F_2-LINEAR condition on the section s.

For the rigid family  V = [0,h) \\ {0, h/2},  j = h/2 - 1  (the only known depth-2 fold), this harness
computes the map from the formula and asserts, at h = 32 and h = 64:
  - wbar_v = 0 exactly for v = 0 mod 4;  wbar_v = wbar_{-v};  wbar_v constant on v = 2 mod 4;
    wbar_a + wbar_{h/2 - a} constant over odd a;
  - rank 6 at h = 32 and 10 at h = 64 (so 2^-6, 2^-10 of all sections keep depth 2);
  - at h = 32 the kernel prediction agrees with DIRECT exact valuations on all 466 sections |s| <= 2;
  - at h = 64 (conductor 128) kernel sections keep depth 2 but drop below the unsectioned 154, and
    non-kernel sections fall to depth <= 1.
Validation only; (a) is the one-line consequence of section 53, the rest is measured.
"""
import sys, os, itertools, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ns1003y_ground_state import erec, val

def shift_mod2(vec, v, h):
    out = [0]*h
    for i, c in enumerate(vec):
        if c % 2: out[(i+v) % h] ^= 1
    return out

def rank_f2(rows):
    rows = [int("".join(map(str, r)), 2) for r in rows]; r = 0
    top = max(x.bit_length() for x in rows)
    for bit in reversed(range(top)):
        piv = next((i for i, x in enumerate(rows) if i >= r and x >> bit & 1), None)
        if piv is None: continue
        rows[piv], rows[r] = rows[r], rows[piv]
        for i in range(len(rows)):
            if i != r and rows[i] >> bit & 1: rows[i] ^= rows[r]
        r += 1
    return r

def section_map(h):
    V = [x for x in range(h) if x not in (0, h//2)]; j = h//2 - 1
    assert val(erec(V, h)[j], h) >= 2*h
    W = {v: shift_mod2(erec([x for x in V if x != v], h)[j-1], v, h) for v in V}
    return V, j, W

def val_section(V, s, h, j):
    T = sorted([x for x in V if x not in s] + [x+h for x in s]); E = erec(T, h)
    return val(E[j], h) if any(E[j]) else None

def main():
    expected_rank = {32: 6, 64: 10}
    for h in (32, 64):
        V, j, W = section_map(h)
        key = {v: tuple(W[v]) for v in V}
        zero = sorted(v for v in V if not any(W[v]))
        assert zero == [v for v in V if v % 4 == 0], zero
        assert all(key[v] == key[(-v) % h] for v in V)
        assert len({key[v] for v in V if v % 4 == 2}) == 1
        odd = [v for v in V if v % 2]
        assert len({tuple(a ^ b for a, b in zip(W[a], W[(h//2 - a) % h])) for a in odd}) == 1
        rk = rank_f2([W[v] for v in V])
        assert rk == expected_rank[h], (h, rk)
        print(f"h = {h}: kernel singletons = multiples of 4, reflection symmetry, one class at 2 mod 4, "
              f"pairing law, rank {rk} -> a 2^-{rk} fraction of sections keeps depth 2")
        in_kernel = lambda s: not any(sum(W[v][i] for v in s) % 2 for i in range(h))
        if h == 32:      # direct check on every section of size <= 2
            secs = [()] + [(a,) for a in V] + list(itertools.combinations(V, 2)); agree = 0
            for s in secs:
                v = val_section(V, s, h, j)
                assert (v is not None and v >= 2*h) == in_kernel(s), s
                agree += 1
            print(f"   direct exact valuations agree with the kernel prediction on all {agree} sections |s| <= 2")
        if h == 64:      # valuations under sections at conductor 128
            rng = random.Random(5); ker, non = [], []
            while len(ker) < 4 or len(non) < 3:
                s = tuple(v for v in V if rng.randrange(2)); (ker if in_kernel(s) else non).append(s)
            vk = [val_section(V, s, h, j) for s in ker[:4]]; vn = [val_section(V, s, h, j) for s in non[:3]]
            assert all(2*h <= v < 154 for v in vk) and all(v < 2*h for v in vn), (vk, vn)
            print(f"   conductor 128: kernel sections v(e_31) = {vk} (depth 2, below the unsectioned 154); "
                  f"non-kernel {vn} (depth <= 1)")
    print("PASS")

if __name__ == "__main__":
    main()
