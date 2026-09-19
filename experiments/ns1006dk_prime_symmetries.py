r"""(K), the inverse theorem, and the symmetries at a prime.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 148.
G = (Z/n)^x acts on the sheets above p by omega -> omega^g, and on configurations by T -> gT; a configuration C is a coincidence at the sheet g iff gC is one at the base sheet.
  S1  EXACT = TWIST-INVARIANT.  For the chords of the 16-gon and p = 17, 97, 113, 193: a triple is concurrent at ALL 8 sheets iff it is concurrent over C (altitude or
      mirror); an alias is concurrent at k sheets with 1 <= k <= floor((h/2) log2 s / log2 p) < 8.   (R) is about the G-invariant coincidences, (K) about the others
  S2  THE SYMMETRY OF A PRIME IS <MIRROR, FROBENIUS>.  The true coincidences are permuted by every twist (the hidden symmetry of section 3).  The aliases of the drawing
      over a split prime are closed under the mirror g = -1 only (it is the coordinate swap X <-> Y, a symmetry of every drawing), so an alias always lives on an even
      number of sheets; the winding <3> is broken.  At p = 7 (residue degree 2 for n = 16, drawing over F_49) they are closed under exactly <7, -1> = {1, 7, 9, 15}
  S3  the prize prime is split with 2^19 sheets permuted simply transitively by G: (K) does not depend on the generator chosen, and its decomposition group is trivial
"""
import itertools, math, collections
n = 16; h = 8
def triples():
    for b in range(1, n):
        others = [v for v in range(1, n) if v != b]
        for ch2 in itertools.combinations(others, 2):
            o2 = [v for v in others if v not in ch2]
            for ch3 in itertools.combinations(o2, 2):
                chs = ((0, b), ch2, ch3)
                if ch2 < ch3 and len({b % n, sum(ch2) % n, sum(ch3) % n}) == 3 and not all((y - x) % n == n // 2 for x, y in chs): yield chs   # three diameters meet at the centre
def true_triple(chs):
    hh = n // 2
    for i in range(3):
        a, b = chs[i]
        if (b - a) % n == hh:
            o = [chs[k] for k in range(3) if k != i]
            if {(2 * a - o[0][0]) % n, (2 * a - o[0][1]) % n} == set(o[1]): return True
    for ends in itertools.product((0, 1), repeat=3):
        x = [chs[i][ends[i]] for i in range(3)]; xp = [chs[i][1 - ends[i]] for i in range(3)]
        if all((hh + x[(i + 1) % 3] + x[(i + 2) % 3] - x[i] - xp[i]) % n == 0 for i in range(3)): return True
    return False
def canon(chs): return tuple(sorted(tuple(sorted(c)) for c in chs))
def twist(chs, g): return canon([((g * x) % n, (g * y) % n) for x, y in chs])
def S1S2():
    T = list(triples()); truth = {canon(c): true_triple(c) for c in T}
    for p in (17, 97, 113, 193):
        gen = next(x for x in range(2, p) if pow(x, (p - 1) // 2, p) != 1 and all(pow(x, (p - 1) // q, p) != 1 for q in (3, 5, 7, 11, 13) if (p - 1) % q == 0)); w = pow(gen, (p - 1) // n, p)
        dist = collections.Counter(); base = set()
        for chs in T:
            k = 0
            for g in range(1, n, 2):
                P = [pow(w, g * i, p) for i in range(n)]
                c = [P[(x + y) % n] for x, y in chs]; s = [(P[x] + P[y]) % p for x, y in chs]
                D = ((c[1] * s[2] - c[2] * s[1]) - (c[0] * s[2] - c[2] * s[0]) + (c[0] * s[1] - c[1] * s[0])) % p
                if D == 0:
                    k += 1
                    if g == 1 and not truth[canon(chs)]: base.add(canon(chs))
            assert (k == h) == truth[canon(chs)], (p, chs, k)
            if 0 < k < h: dist[k] += 1; assert k <= (h / 2) * math.log2(46) / math.log2(p)
        closed = {g: len({twist(c, g) for c in base} & base) for g in range(3, n, 2)}
        print(f"PASS S1  p = {p}: concurrent at all 8 sheets <=> concurrent over C; aliases by number of sheets: {dict(sorted(dist.items()))};  aliases of the base drawing: {len(base)}, fixed by the twists g = 3..15: {closed}")
        assert closed[15] == len(base) and all(v < len(base) for g, v in closed.items() if g != 15)      # the mirror survives reduction, the winding does not
    trueset = {c for c, t in truth.items() if t}
    assert all({twist(c, g) for c in trueset} == trueset for g in range(3, n, 2))
    print(f"PASS S2a the {len(trueset)} true triples (one chord through the vertex 1) are permuted by every twist")
def S2b():
    p = 7                                                                        # F_49 = F_7[i], i^2 = -1
    mul = lambda a, b: ((a[0] * b[0] - a[1] * b[1]) % p, (a[0] * b[1] + a[1] * b[0]) % p)
    add = lambda a, b: ((a[0] + b[0]) % p, (a[1] + b[1]) % p); sub = lambda a, b: ((a[0] - b[0]) % p, (a[1] - b[1]) % p)
    def pw(a, e):
        r = (1, 0)
        for _ in range(e): r = mul(r, a)
        return r
    w = next(a for a in itertools.product(range(p), repeat=2) if pw(a, 8) == (p - 1, 0))      # a primitive 16th root of unity
    P = [pw(w, i) for i in range(n)]; acc = set()
    for chs in triples():
        if true_triple(chs): continue
        c = [P[(x + y) % n] for x, y in chs]; s = [add(P[x], P[y]) for x, y in chs]
        D = add(sub(sub(mul(c[1], s[2]), mul(c[2], s[1])), sub(mul(c[0], s[2]), mul(c[2], s[0]))), sub(mul(c[0], s[1]), mul(c[1], s[0])))
        if D == (0, 0): acc.add(canon(chs))
    closed = {g: {twist(c, g) for c in acc} == acc for g in range(3, n, 2)}
    assert len(acc) > 0 and [g for g, v in closed.items() if v] == [7, 9, 15]                      # <Frobenius, mirror> = {1, 7, 9, 15}
    print(f"PASS S2b p = 7 (f = 2, drawing over F_49): {len(acc)} aliases; closed under the twist g: {closed}  -- exactly the group generated by Frobenius (7) and the mirror (15)")
def S3():
    r = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
    assert r % (1 << 20) == 1
    print("PASS S3  r = 1 mod 2^20: decomposition group trivial, 2^19 sheets in one G-orbit")
if __name__ == "__main__":
    S1S2(); S2b(); S3()
