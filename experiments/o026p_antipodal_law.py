"""O026p -- THE ANTIPODAL LAW: the sum of a phase member is a rotation times w^(2^J), and the halves are classified.

Everything in the y-basis lists of o026b (ek), depths in the w-basis (depth).  h = conductor of the shadow S,
n = h/2 the conductor of the halves A = S_even/2, B = (S_odd-1)/2;  a = e1(A), b = e1(B) in R_n; alpha = v'(a), beta = v'(b).

MEASURED on the full census h = 8, 16, 32 (mass >= 6) and the four constructible families at h = 64:
  (M1) v(e1(S)) is a POWER OF TWO: {4} at 8, {4,8} at 16, {2,4,8,16} at 32, {4,8,16,32} at 64.
  (M2) for v = v(e1(S)) < h/2:  e1(S) = y^r w^v  (mod w^{2v})  -- the unit part is a single rotation to v digits;
       equivalently S mod 2v has EXACTLY ONE antipodal pair {r, r+v} of odd residue classes.
  (M3) at every level j <= J = log2 v, exactly one residue class mod 2^j has size = 2 mod 4, the rest = 0 mod 4;
       the lineage of 2-mod-4 classes has sum depths v, v/2, ..., 1 and bottoms out in an odd-odd set.
  (M4) the shallower half carries the depth: v = 2 min(alpha,beta), and the deeper half is at least twice as deep.
PROVED here (verified below):
  (P1) e1(S) = y^r w^v mod w^{2v}  <=>  [the shallower half X has e1(X) = y^rho w'^{v/2} mod w'^v  and  the other half has depth >= v].
       (the law descends to the shallower half, with "the sibling is twice as deep")
  (P2) Lemma B (O026 §11) read structurally: for a phase pair with both halves even and beta < alpha:
       either beta = 1, or alpha >= n-3;  and  alpha >= n-3  <=>  A is a union of an EVEN number of residue classes mod 4 of Z/n
       (ANF: only the top three Moebius digits survive; a single class has depth exactly n-4).  So EVERY phase member with even
       halves has a half with an odd number of odd elements, or a half that is empty, a class mod 2, a cross pair of classes mod 4
       (alpha = n-3), or all of Z/n.  Census at h=32: (alpha,beta) in {(4,1),(15,2),(15,4),(13,8),(15,8),(empty,8)} and mirror.
  (P3) in the class-union case the other half B is NEAR-PHASE:  e3(B) = y^{-1} b e2(A)  with e2(A) explicit
       (e2(Z/n) = w^{n-2},  e2(class mod 2) = w^{n-4} rot,  e2(cross pair of classes mod 4) = w^{n-6} unit), so e3(B) = 0 mod w^{n-6+beta};
       A = Z/n and beta >= 2  =>  e3(B) = 0 (B is a phase member at conductor n: the padding family);
       A = a class mod 2  =>  beta = 1.
  (P4) case beta = 1 gives v(e1(S)) = 2 and (M2) outright.
NEGATIVES (measured): the antipodal law is NOT level-local (phase multisets at conductor 2v with 3, 5, ... odd antipodal pairs exist),
  and "sigma3(u)/u is a square mod w^v" alone does not force u to be a rotation (a subgroup of index 2^{v/2-2} passes).
Run: python3 experiments/o026p_antipodal_law.py   (~2 min, needs the h=32 census generator)"""
import sys, os, random, itertools; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026b_spine_defect import ek, depth, add, mul, ymul, superset_zeta
from o026_radial_escape import phase_shadows, families64
from collections import Counter
random.seed(3)

def yrot(r, n): return [1 if i == r % n else 0 for i in range(n)]
def wpow(k, n):
    """w^k in the y-basis: (1+y)^k"""
    v = [0] * n
    for j in range(k + 1):
        # binomial(k,j) mod 2 = [j subset k]
        if (j & k) == j: v[j % n] ^= 1
    return v
def vw(f, n): return depth(f, n) if any(f) else 99
def halves(S): return [s // 2 for s in S if s % 2 == 0], [s // 2 for s in S if s % 2]
def is_rot_times_w(f, v, n):
    """f = y^r w^v (mod w^{2v})?  returns r or None"""
    for r in range(n):
        g = add(f, mul(yrot(r, n), wpow(v, n), n))
        if vw(g, n) >= 2 * v: return r
    return None

mem = {8: phase_shadows(8), 16: phase_shadows(16), 32: phase_shadows(32)}
fam = families64(mem[32]); mem[64] = sorted(set(S for F in fam.values() for S in F))

# ---------------------------------------------------------------- (M1)-(M4) on the census and the families
spec = {}; ab = Counter(); lineage_ok = 0; lineage_tot = 0
for h, M in mem.items():
    vs = Counter()
    for S in M:
        if len(S) < 6: continue
        n = h // 2; A, B = halves(S); a, b = ek(A, 1, n), ek(B, 1, n)
        v = vw(ek(S, 1, h), h); vs[v] += 1
        assert v & (v - 1) == 0, (h, S, v)                                            # (M1)
        al, be = vw(a, n), vw(b, n)
        assert (len(A) % 4, len(B) % 4) in ((0, 2), (2, 0))
        shallow = min(al, be); deep = max(al, be)
        assert v == 2 * shallow                                                       # (M4)
        if v < h // 2:
            assert deep >= v, (h, S, al, be)                                          # (M4)
            r = is_rot_times_w(ek(S, 1, h), v, h); assert r is not None               # (M2)
            J = v.bit_length() - 1
            for j in range(J + 1):                                                    # (M3)
                sizes = Counter(s % (1 << j) for s in S)
                assert sorted(sizes[x] % 4 for x in range(1 << j)) == [0] * ((1 << j) - 1) + [2], (h, S, j)
            cnt = Counter(s % (2 * v) for s in S); odd = sorted(x for x in range(2 * v) if cnt[x] % 2)
            assert len(odd) == 2 and odd[1] - odd[0] == v and odd[0] == r % (2 * v)
        if h <= 32: ab[(h, al if al < 90 else 'empty', be if be < 90 else 'empty')] += 1
    spec[h] = dict(sorted(vs.items()))
print("(M1) v(e1) spectra:", spec)
assert spec[32] == {2: 256, 4: 64, 8: 96, 16: 240}
print("(M4) (h, alpha, beta) on the census:", dict(sorted(ab.items(), key=str)))

# ---------------------------------------------------------------- (P1) the descent of the rotation law, on arbitrary sets
ok = tot = 0
for _ in range(4000):
    h = random.choice((16, 32, 64)); n = h // 2
    S = sorted(random.sample(range(h), random.choice(range(2, h, 2))))
    f = ek(S, 1, h); v = vw(f, h)
    if v == 99 or v % 2 or v >= h // 2: continue
    A, B = halves(S); a, b = ek(A, 1, n), ek(B, 1, n); al, be = vw(a, n), vw(b, n)
    lhs = is_rot_times_w(f, v, h) is not None
    X, Y = (a, b) if al <= be else (b, a)
    rhs = (vw(X, n) == v // 2) and (is_rot_times_w(X, v // 2, n) is not None) and vw(Y, n) >= v
    tot += 1; ok += (lhs == rhs)
assert ok == tot; print(f"(P1) R(S) <=> R(shallower half) and sibling >= twice as deep: {ok}/{tot}")

# ---------------------------------------------------------------- (P2) alpha >= n-3 <=> union of classes mod 4  (exhaustive at n = 16), and the dichotomy on the census
n = 16
for m in range(1 << n):
    A = [i for i in range(n) if m >> i & 1]
    cu = all(((m >> i) & 1) == ((m >> (i % 4)) & 1) for i in range(n)) and bin(m & 15).count('1') % 2 == 0
    assert (vw(ek(A, 1, n), n) >= n - 3) == cu
    if cu: assert vw(ek(A, 1, n), n) in (n - 3, n - 2, n - 1, 99)
print("(P2) v'(e1(A)) >= n-3  <=>  A is a union of an EVEN number of classes mod 4 (empty, two, or all four): exhaustive at n=16")
for h in (8, 16, 32):
    n = h // 2
    for S in mem[h]:
        if len(S) < 6: continue
        A, B = halves(S); al, be = vw(ek(A, 1, n), n), vw(ek(B, 1, n), n)
        assert min(al, be) == 1 or max(al, be) >= n - 3, (h, S, al, be)
print("(P2) dichotomy  min(alpha,beta) = 1  or  max(alpha,beta) >= n-3 : every census member, h = 8, 16, 32")

# ---------------------------------------------------------------- (P3) explicit records of class unions; near-phase B; padding
for n in (8, 16, 32):
    full = list(range(n))
    assert ek(full, 1, n) == wpow(n - 1, n) and ek(full, 2, n) == wpow(n - 2, n) and ek(full, 3, n) == wpow(n - 1, n)
    for r in range(4):
        if n < 16: break                                            # e2(Z/m) = w^{m-2}, e3(Z/m) = w^{m-1} need m = n/4 >= 4
        C = [i for i in range(n) if i % 4 == r]
        assert ek(C, 1, n) == mul(yrot(r, n), wpow(n - 4, n), n)
        assert ek(C, 2, n) == mul(yrot(2 * r, n), wpow(n - 8, n), n)
        assert ek(C, 3, n) == mul(yrot(3 * r, n), wpow(n - 4, n), n)
    for r in range(2):
        C = [i for i in range(n) if i % 2 == r]
        assert ek(C, 1, n) == mul(yrot(r, n), wpow(n - 2, n), n) and ek(C, 2, n) == mul(yrot(2 * r, n), wpow(n - 4, n), n)
    for r in range(4):
        if n < 16: break
        C = [i for i in range(n) if i % 4 in (r, (r + 1) % 4)]            # cross pair of classes mod 4: e2 = y^{2r} w^{n-6} unit
        assert vw(ek(C, 1, n), n) == n - 3 and vw(ek(C, 2, n), n) == n - 6
print("(P3) e1,e2,e3 of Z/n, classes mod 2, classes mod 4, cross pairs : closed forms verified at n = 16, 32")
near = Counter()
for h in (16, 32):
    n = h // 2
    for S in mem[h]:
        if len(S) < 6: continue
        A, B = halves(S); a, b = ek(A, 1, n), ek(B, 1, n); al, be = vw(a, n), vw(b, n)
        if max(al, be) < n - 3: continue
        X, Y = (A, B) if al >= be else (B, A)                     # X = the class union, Y = the other half
        x, y_ = ek(X, 1, n), ek(Y, 1, n)
        # (O)/(E) in the o016 form: e3(Y) = y^{-1} e1(Y) e2(X)   (identity on phase members, both orderings)
        lhs = ek(Y, 3, n); rhs = mul(y_, ek(X, 2, n), n); rhs = [rhs[(i + 1) % n] for i in range(n)]   # y^{-1}
        assert lhs == rhs
        d = vw(lhs, n); near[(h, len(X), d if d < 90 else 'zero', vw(y_, n))] += 1
        if len(X) == n and vw(y_, n) >= 2: assert not any(lhs)                        # padding: B phase
print("(P3) near-phase depth of the other half (h, |class union|, v'(e3(B)), beta):", dict(sorted(near.items(), key=str)))

# ---------------------------------------------------------------- negatives
def e3mod2(c, d):
    v = [0] * d; R = [r for r in range(d) if c[r]]
    for r in R:
        if (c[r] * (c[r] - 1) * (c[r] - 2) // 6) % 2: v[(3 * r) % d] ^= 1
        if (c[r] * (c[r] - 1) // 2) % 2:
            for s in R:
                if s != r and c[s] % 2: v[(2 * r + s) % d] ^= 1
    for r, s, t in itertools.combinations([r for r in R if c[r] % 2], 3): v[(r + s + t) % d] ^= 1
    return v
d = 8; n = 4; st = Counter()
for c in itertools.product(range(4), repeat=d):
    if any((c[r] + c[r + n]) % 2 for r in range(n)) or sum(c) % 4 != 2 or sum(c) < 6: continue
    if not any(e3mod2(c, d)): st[sum(1 for r in range(n) if c[r] % 2)] += 1
assert st[3] > 0
print("(neg) phase MULTISETS at conductor 8 with all-even fold, by number of odd antipodal pairs:", dict(sorted(st.items())), "-- not level-local")
print("all assertions passed")
