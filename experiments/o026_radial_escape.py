"""O026 -- THE RADIAL LAW OF THE KILL: the exact escape depth d*(S) = max_b v(F(b)),
its spectrum on the full census, lift-doubling, and the born bound.

THE OBJECT.  Elementary form (SAFETY.md 1.5): T = {s + h*b_s : s in S} in Z/2h is a
pair-free lift of the shadow S in Z/h by the sign word b.  e3(U) in Z[zeta_{2h}],
v(1-zeta) = 1, v(2) = h.  Phase: v(e3) >= h.  Dark: v(e3) >= 2h.  The KILL DEPTH of a
lift is  kd(b) = v(e3(U_b)) - h  = v_z(F(b)),  F(b) = (e3/2) mod 2 in F2[z]/(z^h).
F(b) = A b + t is affine in b (SAFETY.md 1.5 [T]); hence the ESCAPE DEPTH

        d*(S) := max_b kd(b) = max{ d : t in im A + (z^d) }

is S050's class depth  max_x v(Rk + Psi x)  computed on the census.  Safety(3) <=> d* < h.

WHAT THIS HARNESS ASSERTS
 (1) affinity of F in b (sampled) at h = 16, 32.
 (2) the exact d* spectrum: h=8 {0:4}; h=16 {0:32, 5:8}; h=32 {0:512, 1:64, 4:16, 5:48, 10:16}.
 (3) LIFT DOUBLING [P, one line -- the lift is the same element of a totally ramified
     quadratic extension]: d*(2S) = d*(2S+1) = 2 d*(S): 80/80 at 16->32, 1312/1312 at 32->64.
 (4) THE BORN BOUND [M]: every MIXED-parity member has d* <= 5 -- 576/576 at h=32, and on
     every mixed member of the constructible h=64 families (class u pair, spine B u (B+32),
     padding 2S u odd-class) and of the low-mass h=64 census (both parity halves <= 7).
     The born reduction table (v(t), d*) in {(0,0),(1,1),(2,3),(2,4),(2,5),(3,3),(4,4),(4,5),(5,5)}.
 (5) ODD SHALLOW GAPS [M]: no element of im A has valuation 0, 1, 3, 5 or 7 -- every member,
     every conductor tested (the conductor-8 fold of the image has even lead depths only:
     S053/S079's {2,4} mod 8 read at the bottom).
 (6) SAFETY.md 5's pushdown spectrum {1:16, 2:64, 4:576} is the octave binning of (2).

Run: python3 experiments/o026_radial_escape.py [path/to/census64.pkl]   (~3 minutes)
"""
import os, sys, itertools, pickle, time
from collections import Counter
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# ----------------------------------------------------------------- the ring
def superset_zeta(bits, h):
    F = list(bits); b = 1
    while b < h:
        for i in range(h):
            if not (i & b): F[i] ^= F[i | b]
        b <<= 1
    return F

def negacyc(a, b, h):
    r = np.zeros_like(a)
    for i in range(h):
        sh = np.concatenate([-a[:, h - i:], a[:, :h - i]], axis=1) if i else a
        r += sh * b[:, i][:, None]
    return r

def e3_words(S, h, words):
    """e3(U_b) in Z[x]/(x^h+1) for the rows b of `words`, by Newton: 6e3 = p1^3 - 3 p1 p2 + 2 p3."""
    S = list(S); m = len(S); W = words.shape[0]
    sgn = 1 - 2 * words
    f = np.zeros((W, h), dtype=np.int64); p2 = np.zeros((1, h), dtype=np.int64); p3 = np.zeros((W, h), dtype=np.int64)
    for j, s in enumerate(S):
        f[:, s] += sgn[:, j]
        t = (2 * s) % (2 * h); p2[0, t % h] += (-1) ** (t // h)
        t = (3 * s) % (2 * h); p3[:, t % h] += sgn[:, j] * ((-1) ** (t // h))
    p2 = np.repeat(p2, W, axis=0)
    f2 = negacyc(f, f, h); f3 = negacyc(f2, f, h)
    num = f3 - 3 * negacyc(f, p2, h) + 2 * p3
    assert np.all(num % 6 == 0)
    return num // 6

def val(g, h):
    g = [int(c) for c in g]
    if not any(g): return 10 ** 9
    q = 0
    while all(c % 2 == 0 for c in g): g = [c // 2 for c in g]; q += 1
    Z = superset_zeta([c & 1 for c in g], h)
    return q * h + next(j for j in range(h) if Z[j])

def F_vec(row, h):
    assert all(int(c) % 2 == 0 for c in row)
    Z = superset_zeta([(int(c) // 2) & 1 for c in row], h)
    return sum(b << j for j, b in enumerate(Z))

def system(S, h):
    m = len(S)
    words = np.zeros((m + 1, m), dtype=np.int64)
    for j in range(m): words[j + 1, j] = 1
    E3 = e3_words(S, h, words)
    t = F_vec(E3[0], h)
    return t, [F_vec(E3[j + 1], h) ^ t for j in range(m)]

def lead_basis(cols):
    basis = {}
    for r in cols:
        x = r
        while x:
            d = (x & -x).bit_length() - 1
            if d in basis: x ^= basis[d]
            else: basis[d] = x; break
    return basis

def reduce_t(t, basis):
    x = t
    while x:
        d = (x & -x).bit_length() - 1
        if d in basis: x ^= basis[d]
        else: return d
    return None

def dstar(S, h):
    t, cols = system(S, h); b = lead_basis(cols); d = reduce_t(t, b)
    return (h if d is None else d), t, b

# ---------------------------------------------------------------- censuses
def ek_mod2(S, k, h):
    v = [0] * h
    for c in itertools.combinations(S, k): v[sum(c) % h] ^= 1
    return v

def phase_shadows(h):
    if h == 32:
        from o016_census32 import census32
        return [tuple(S) for S in census32()]
    out = []
    for mask in range(1 << h):
        S = [i for i in range(h) if mask >> i & 1]
        if len(S) >= 3 and not any(ek_mod2(S, 3, h)): out.append(tuple(S))
    return out

def mixed(S): return any(s % 2 for s in S) and any(s % 2 == 0 for s in S)

def families64(mem32):
    h = 64; fam = {}
    fam['lift 2S'] = [tuple(2 * s for s in S) for S in mem32]
    fam['lift 2S+1'] = [tuple(2 * s + 1 for s in S) for S in mem32]
    A = []
    for cls in (0, 1):
        C = [c for c in range(h) if c % 2 == cls]
        for p in range(h):
            if p % 2 == cls: continue
            for g in range(4, h, 4):
                q = (p + g) % h
                if p < q: A.append(tuple(sorted(C + [p, q])))
    fam['class u pair'] = sorted(set(A))
    from o009_spine_structure import spine
    sp = set()
    for f in spine(32):
        B = [i for i in range(32) if f >> i & 1]
        S = tuple(sorted(B + [b + 32 for b in B]))
        if len(S) >= 6: sp.add(S)
    fam['spine B u (B+32)'] = sorted(sp)
    odd = [c for c in range(h) if c % 2]; even = [c for c in range(h) if c % 2 == 0]
    fam['padding 2S u odd'] = [tuple(sorted([2 * s for s in S] + odd)) for S in mem32]
    fam['padding 2S+1 u even'] = [tuple(sorted([2 * s + 1 for s in S] + even)) for S in mem32]
    for k in fam: fam[k] = [S for S in fam[k] if not any(ek_mod2(S, 3, h))]
    return fam

if __name__ == "__main__":
    T0 = time.time()
    rng = np.random.default_rng(0)
    # (1) affinity
    for h in (16, 32):
        for S in phase_shadows(h)[::20]:
            t, cols = system(S, h); m = len(S)
            words = rng.integers(0, 2, size=(4, m), dtype=np.int64)
            E3 = e3_words(S, h, words)
            for i in range(4):
                pred = t
                for j in range(m):
                    if words[i, j]: pred ^= cols[j]
                assert F_vec(E3[i], h) == pred
    print("(1) affinity of F in the sign word: verified (sampled)")
    # (2) spectra
    D = {}
    expect = {8: {0: 4}, 16: {0: 32, 5: 8}, 32: {0: 512, 1: 64, 4: 16, 5: 48, 10: 16}}
    for h in (8, 16, 32):
        mem = phase_shadows(h)
        D[h] = {S: dstar(S, h) for S in mem}
        spec = Counter(d for d, _, _ in D[h].values())
        assert dict(spec) == expect[h], (h, spec)
        print(f"(2) h={h}: {len(mem)} members, d* spectrum {dict(sorted(spec.items()))}, max {max(spec)}, floor(h/3)={h//3}")
    # (3) lift doubling
    m16, m32 = phase_shadows(16), phase_shadows(32)
    ok = sum(D[32][L][0] == 2 * D[16][S][0] for S in m16 for L in (tuple(2 * s for s in S), tuple(2 * s + 1 for s in S)))
    assert ok == 80
    fam = families64(m32)
    D64 = {}
    for name, F in fam.items():
        for S in F: D64[S] = dstar(S, 64)
    ok64 = sum(D64[L][0] == 2 * D[32][S][0] for S in m32 for L in (tuple(2 * s for s in S), tuple(2 * s + 1 for s in S)))
    assert ok64 == 1312
    print(f"(3) lift doubling d*(lift) = 2 d*(base): 80/80 at 16->32, {ok64}/1312 at 32->64")
    # (4) born bound + (5) odd gaps, on everything
    extra = []
    if len(sys.argv) > 1 and os.path.exists(sys.argv[1]):
        extra = [tuple(S) for S in pickle.load(open(sys.argv[1], 'rb')) if tuple(S) not in D64]
        for S in extra: D64[S] = dstar(S, 64)
        print(f"    + low-mass h=64 census from {sys.argv[1]}: {len(extra)} further members")
    born = Counter(); gaps = 0; tot = 0; maxborn = 0
    for h, DD in ((8, D[8]), (16, D[16]), (32, D[32]), (64, D64)):
        for S, (d, t, b) in DD.items():
            tot += 1; gaps += all(j not in b for j in (0, 1, 3, 5, 7))
            if mixed(S):
                vt = (t & -t).bit_length() - 1
                born[(vt, d)] += 1; maxborn = max(maxborn, d)
    assert gaps == tot
    assert maxborn <= 5
    print(f"(4) BORN BOUND: max d* over {sum(born.values())} mixed members (h = 32, 64) = {maxborn} <= 5")
    print(f"    born reduction table (v(t), d*): {dict(sorted(born.items()))}")
    for name, F in fam.items():
        spec = Counter(D64[S][0] for S in F)
        print(f"    h=64 {name:22s}: {len(F):5d} members, d* spectrum {dict(sorted(spec.items()))}")
    if extra:
        spec = Counter(D64[S][0] for S in extra if mixed(S))
        print(f"    h=64 low-mass census (mixed): {sum(spec.values())} members, d* spectrum {dict(sorted(spec.items()))}")
    print(f"(5) ODD SHALLOW GAPS: 0,1,3,5,7 are never valuations of image elements: {gaps}/{tot} members")
    # (6) octave binning reproduces the pushdown spectrum
    h = 32
    bins = Counter()
    for S, (d, _, _) in D[32].items():
        j = max(j for j in range(1, 5) if d < h >> j)    # deepest fold (down to R_2) the certificate survives: d < h/2^j
        bins[j] += 1
    assert dict(bins) == {1: 16, 2: 64, 4: 576}, bins
    print(f"(6) pushdown fold-depth spectrum from d*: {dict(sorted(bins.items()))}  [SAFETY.md 5: {{1:16, 2:64, 4:576}}]")
    print(f"done [{time.time()-T0:.0f}s].  Safety(3) is not proved; the prize is not proved.")
