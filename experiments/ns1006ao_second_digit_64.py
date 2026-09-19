"""The second-digit lemma at h = 64 (n = 128).
Step 1: all subsets B of Z/64 passing the FIRST digit (every direction represented an even number of times), via the recursion of ns1006v twice:
        B = 2 B0 u (2 B1 + 1),  G_B = 0  <=>  G_B0 = q G_B1  and  F_B0 F_B1 = 0  in F_2[Z/32].   F_B0 F_B1 = 0 forces ord F_B0 + ord F_B1 >= 32; up to the
        translation B -> B + 1 (which swaps the halves) ord F_B0 >= 16, i.e. B0 = P u (P + 16), and then G_B0 = q^16 F_P(q^2), so G_B1 = q^15 F_P(q^2) has only odd
        exponents: with B1 = 2 C0 u (2 C1 + 1) this is  G_C0 = r G_C1  and  F_C0 F_C1 = r^7 F_P  in F_2[Z/16]  -  so P is determined by (C0, C1).
Step 2: for each shadow, the F_2-linear second-digit system in the chirality bits (ns1006am): consistent?  and does a quarter-turn rectangle
        {a, b, a+h/2, b+h/2} with both directions otherwise unoccupied occur (ns1006an)?"""
import sys, itertools, collections
sys.path.insert(0, 'experiments')
from ns1006v_h2_recursion import G, cmul, rot
def rotk(hh, x, k):
    k %= hh; return ((x << k) | (x >> (hh - k))) & ((1 << hh) - 1)
def bits(x): return [i for i in range(x.bit_length()) if x >> i & 1]
def interleave(c0, c1, hh):                    # 2 C0 u (2 C1 + 1) as a bitmask on Z/(2 hh)
    out = 0
    for i in range(hh):
        if c0 >> i & 1: out |= 1 << (2 * i)
        if c1 >> i & 1: out |= 1 << (2 * i + 1)
    return out
def second_digit(A, h):
    t = len(A); M = []; b = []; occ = collections.Counter()
    for c in range(h):
        pairs = [(i, j) for i in range(t) for j in range(i, t) if (A[i] + A[j]) % h == c]
        assert len(pairs) % 2 == 0
        occ[c] = len(pairs); row = 0
        for i, j in pairs:
            if i != j: row ^= (1 << i) | (1 << j)
        M.append(row); b.append((len(pairs) // 2 + sum(1 for i, j in pairs if A[i] + A[j] >= h)) % 2)
    rows = [(m, bb) for m, bb in zip(M, b)]; piv = {}
    consistent = True
    for m, bb in rows:
        for p_, (pm, pb) in piv.items():
            if m >> p_ & 1: m ^= pm; bb ^= pb
        if m: piv[m.bit_length() - 1] = (m, bb)
        elif bb: consistent = False
    S = set(A); rect = False
    for a, c2 in itertools.combinations(A, 2):
        if (a + h // 2) % h in S and (c2 + h // 2) % h in S and (c2 - a) % (h // 2) != 0:
            c = (a + c2) % h
            if occ[c] == 2 and occ[(c + h // 2) % h] == 2: rect = True
    return consistent, rect
if __name__ == "__main__":
    hh = 16; Gs = [G(hh, m) for m in range(1 << hh)]; by = collections.defaultdict(list)
    for m in range(1 << hh): by[Gs[m]].append(m)
    shadows = set()
    for c1 in range(1 << hh):
        for c0 in by.get(rot(hh, Gs[c1]), ()):
            P = rotk(hh, cmul(hh, c0, c1), -7)
            B0 = P | (P << 16); B1 = interleave(c0, c1, hh)
            if not (B0 or B1): continue
            if cmul(32, B0, B1) != 0: continue
            if G(32, B0) != rot(32, G(32, B1)): continue
            B = interleave(B0, B1, 32)
            for s in range(64): shadows.add(rotk(64, B, s))
    # verify, then test
    ok = [B for B in shadows if G(64, B) == 0]
    assert len(ok) == len(shadows)
    classes = {min(rotk(64, B, s) for s in range(64)) for B in shadows}
    print(f"h = 64: {len(shadows)} subsets of Z/64 pass the first digit; {len(classes)} translation classes; sizes {dict(collections.Counter(bin(B).count('1') for B in classes))}")
    res = collections.Counter()
    for B in sorted(classes):
        A = bits(B); cons, rect = second_digit(A, 64); res[(cons, rect)] += 1
    print("second digit  (consistent?, quarter-turn rectangle with unoccupied directions?) -> number of classes:", dict(res))
