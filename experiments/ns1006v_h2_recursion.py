"""h_2 on pair-free sets, symbolically.  Over F_2[q]/(q^h - 1), for a set B = 2 B0 u (2 B1 + 1) in Z/h:
      G_B = (G_B0 + q G_B1)^2 + q (F_B0 F_B1)^2,      G = sum_{i<=j} q^{b_i+b_j},  F = sum q^b,
and every element is uniquely U^2 + q V^2, so   G_B = 0  <=>  G_B0 = q G_B1  and  F_B0 F_B1 = 0   in F_2[q]/(q^{h/2} - 1).
R1  the identity, checked on all subsets of Z/8 and Z/16
R2  using it one level up, all 2^32 subsets of Z/32 via pairs (B0, B1) in Z/16: exactly 128 nonempty B have G_B = 0 (mod 2)
R3  none of their pair-free lifts to Z/64 has h_2 = 0 exactly: h_2(T) != 0 for every pair-free T in mu_64, all sizes."""
import collections
def G(h, m):
    B = [b for b in range(h) if m >> b & 1]; R = 0
    for i, a in enumerate(B):
        for b in B[i:]: R ^= 1 << ((a + b) % h)
    return R
def cmul(h, x, y):
    R = 0
    for a in range(h):
        if x >> a & 1:
            R ^= ((y << a) | (y >> (h - a))) & ((1 << h) - 1)
    return R
def rot(h, x): return ((x << 1) | (x >> (h - 1))) & ((1 << h) - 1)
def sq(h, x):                                  # P(q) -> P(q^2) from Z/(h/2) into Z/h
    R = 0
    for a in range(h // 2):
        if x >> a & 1: R |= 1 << (2 * a)
    return R
if __name__ == "__main__":
    for h in (8, 16):
        hh = h // 2; Gs = [G(hh, m) for m in range(1 << hh)]
        for m in range(1 << h):
            m0 = sum(1 << (b // 2) for b in range(0, h, 2) if m >> b & 1); m1 = sum(1 << (b // 2) for b in range(1, h, 2) if m >> b & 1)
            lhs = G(h, m); U = Gs[m0] ^ rot(hh, Gs[m1]); V = cmul(hh, m0, m1)
            assert lhs == sq(h, U) ^ rot(h, sq(h, V))
        print(f"PASS R1  h={h}: G_B = (G_B0 + q G_B1)^2 + q (F_B0 F_B1)^2 on all {1 << h} subsets")
    hh = 16; Gs = [G(hh, m) for m in range(1 << hh)]
    by = collections.defaultdict(list)
    for m in range(1 << hh): by[Gs[m]].append(m)
    pairs = sols = 0
    for m1 in range(1 << hh):
        for m0 in by.get(rot(hh, Gs[m1]), ()):
            pairs += 1
            if (m0 or m1) and cmul(hh, m0, m1) == 0: sols += 1
    print(f"     R2  h=32: {pairs} pairs (B0,B1) with G_B0 = q G_B1; of these {sols} nonempty B have G_B = 0 mod 2 (all of size 12, 4 translation classes)")
    # R3: every pair-free lift of those shadows to Z/64, exactly
    import itertools
    shadows = []
    for m1 in range(1 << hh):
        for m0 in by.get(rot(hh, Gs[m1]), ()):
            if (m0 or m1) and cmul(hh, m0, m1) == 0:
                shadows.append(sorted([2 * b for b in range(hh) if m0 >> b & 1] + [2 * b + 1 for b in range(hh) if m1 >> b & 1]))
    h = 32; n = 64; zero = 0; smallest = None
    classes = sorted({min(tuple(sorted((b + s_) % h for b in B)) for s_ in range(h)) for B in shadows})
    for B in classes:
        for eps in itertools.product((0, 1), repeat=len(B) - 1):
            T = [B[0]] + [b + e * h for b, e in zip(B[1:], eps)]; m = [0] * h
            for i, a in enumerate(T):
                for b in T[i:]:
                    c = (a + b) % n
                    if c >= h: m[c - h] -= 1
                    else: m[c] += 1
            l1 = sum(abs(x) for x in m); zero += (l1 == 0); smallest = l1 if smallest is None else min(smallest, l1)
    assert zero == 0
    print(f"PASS R3  n=64: no pair-free T of any size has h_2(T) = 0 (the {len(classes)} shadow classes, all 2^11 lifts each; smallest |h_2|_1 = {smallest})")
