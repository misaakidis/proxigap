"""O026u -- THE DARK CONDITION OVER Z[eta] AND THE SIGN-WORD OPERATOR IN CLOSED FORM  [P, verified]

T subset Z/2h pair-free, zeta = zeta_{2h}, eta = zeta^2, Z[eta] = Z[x]/(x^n + 1) with n = h/2.  Halves A~ = T_even/2, B~ = (T_odd-1)/2
subset Z/h, pair-free, i.e. shadows Abar, Bbar subset Z/n with sign words eps, del:  a = sum_{s in Abar} (-1)^{eps_s} eta^s, etc.
Witt component x3(a) = (sigma3(a) - a^3)/3;  E2 = e2(A~) + eta e2(B~).
  (1)  e3(T) = EE + zeta OO  exactly, with  EE = x3(a) + a E2,  OO = eta x3(b) + b E2  in Z[eta];
       v_zeta(e3(T)) = min(v(EE+OO), v(OO)+1);   phase <=> EE, OO = 0 mod 2;   DARK <=> EE, OO = 0 mod 4.
  (2)  The sign word enters mod 4 only through 2*(linear):  with eh = sum of eta^s over flipped s in Abar, dh likewise,
       EE = EE+ + 2 L_E,  OO = OO+ + 2 L_O  (mod 4),
       L_E = sigma3(eh) + E2 eh + a F(eh) + eta a F(dh) + eta a b dh,
       L_O = eta sigma3(dh) + E2 dh + b F(eh) + eta b F(dh) + a b eh        (all read mod 2, a,b,E2 of the all-plus lift).
       Gauge: L(a,0) = L(0,b) = 0 for a phase shadow (flipping a whole half).
  (3)  With targets e = EE+/2, o = OO+/2 (mod 2), the escape depth is d*(S) = max over sign words of
       min(2 v'(e+o + L_E+L_O), 2 v'(o + L_O) + 1)  -- the corpus's affine system F(b) = A b + t, now in closed form.
       BORN BOUND (d* <= 5)  <=>  (e, o) mod w'^3 is never in the image of L mod w'^3:  a THREE-digit statement in the shadow ring.
  (4)  Mod w'^3 the operator depends only on the level-4 data (a, b, E2 mod w'^3).  For even halves (E2_0 = 1):
       digit 0 of L vanishes identically (the sign word never moves the first carry digit);
       digit 1 has rank 1, moved only by the parity of the flips in the deep half;  the total rank mod w'^3 is 2 or 3 (of 6).
This harness: (1),(2) on random signed sets; the rank table; and d* from the closed form == d* from o026's numerical system
on the whole h = 16, 32 census.
Run: python3 experiments/o026u_sign_operator.py   (~2 min)"""
import sys, os, random, itertools; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026_radial_escape import phase_shadows, dstar, superset_zeta, lead_basis, reduce_t
from collections import Counter
random.seed(11)
# ---------------- integer arithmetic in Z[x]/(x^n+1)
def mul(u, v, n):
    r = [0] * n
    for i, p in enumerate(u):
        if p:
            for j, q in enumerate(v):
                if q:
                    k = i + j
                    if k >= n: r[k - n] -= p * q
                    else: r[k] += p * q
    return r
def add(u, v): return [p + q for p, q in zip(u, v)]
def sub(u, v): return [p - q for p, q in zip(u, v)]
def mono(k, n, c=1):
    v = [0] * n; k %= 2 * n
    if k >= n: v[k - n] -= c
    else: v[k] += c
    return v
def sig(u, k, n):
    r = [0] * n
    for i, p in enumerate(u):
        if p: r = add(r, mono(k * i, n, p))
    return r
def esum(S, n):
    r = [0] * n
    for s, e in S: r = add(r, mono(s, n, -1 if e else 1))
    return r
def ek_signed(S, k, n):
    r = [0] * n
    for c in itertools.combinations(S, k):
        r = add(r, mono(sum(s for s, _ in c), n, (-1) ** sum(e for _, e in c)))
    return r
def x3(a, n):
    t = sub(sig(a, 3, n), mul(mul(a, a, n), a, n)); assert all(p % 3 == 0 for p in t); return [p // 3 for p in t]
def pincer(A, B, n):
    a, b, eta = esum(A, n), esum(B, n), mono(1, n)
    E2 = add(ek_signed(A, 2, n), mul(eta, ek_signed(B, 2, n), n))
    return add(x3(a, n), mul(a, E2, n)), add(mul(eta, x3(b, n), n), mul(b, E2, n)), a, b, E2
def e3T(A, B, n):
    a, b, eta = esum(A, n), esum(B, n), mono(1, n)
    return (add(ek_signed(A, 3, n), mul(mul(eta, a, n), ek_signed(B, 2, n), n)),
            add(mul(b, ek_signed(A, 2, n), n), mul(eta, ek_signed(B, 3, n), n)))
def Lops(ap, bp, E2p, eh, dh, n):
    eta = mono(1, n); F = lambda u: sig(u, 2, n)
    LE = add(add(add(sig(eh, 3, n), mul(E2p, eh, n)), add(mul(ap, F(eh), n), mul(mul(eta, ap, n), F(dh), n))), mul(mul(mul(eta, ap, n), bp, n), dh, n))
    LO = add(add(add(mul(eta, sig(dh, 3, n), n), mul(E2p, dh, n)), add(mul(bp, F(eh), n), mul(mul(eta, bp, n), F(dh), n))), mul(mul(ap, bp, n), eh, n))
    return LE, LO
if __name__ == "__main__":
    # ---------------- (1), (2)
    ok = 0
    for _ in range(300):
        n = random.choice([8, 16]); Ab = sorted(random.sample(range(n), random.randrange(1, 6))); Bb = sorted(random.sample(range(n), random.randrange(1, 6)))
        A = [(s, random.randrange(2)) for s in Ab]; B = [(s, random.randrange(2)) for s in Bb]
        EE, OO, a, b, E2 = pincer(A, B, n); EE0, OO0 = e3T(A, B, n)
        assert EE == EE0 and OO == OO0
        A0 = [(s, 0) for s in Ab]; B0 = [(s, 0) for s in Bb]; EEp, OOp, ap, bp, E2p = pincer(A0, B0, n)
        eh = [0] * n; dh = [0] * n
        for s, e in A:
            if e: eh = add(eh, mono(s, n))
        for s, e in B:
            if e: dh = add(dh, mono(s, n))
        LE, LO = Lops(ap, bp, E2p, eh, dh, n)
        assert all((p - q) % 4 == 0 for p, q in zip(EE, add(EEp, [2 * x for x in LE])))
        assert all((p - q) % 4 == 0 for p, q in zip(OO, add(OOp, [2 * x for x in LO])))
        ok += 1
    print(f"(1) exact pincer over Z[eta] and (2) the sign linearization: {ok}/300")
    # ---------------- (4) rank table mod w'^3
    def mul3(u, v): return (u[0] & v[0], (u[0] & v[1]) ^ (u[1] & v[0]), (u[0] & v[2]) ^ (u[1] & v[1]) ^ (u[2] & v[0]))
    def add3(*us): return tuple(sum(x) & 1 for x in zip(*us))
    def s3(u): return (u[0], u[1], u[1] ^ u[2])
    def F3(u): return (u[0], 0, u[1])
    eta3 = (1, 1, 0)
    def L3(a, b, E2, e, d):
        LE = add3(s3(e), mul3(E2, e), mul3(a, F3(e)), mul3(mul3(eta3, a), F3(d)), mul3(mul3(mul3(eta3, a), b), d))
        LO = add3(mul3(eta3, s3(d)), mul3(E2, d), mul3(b, F3(e)), mul3(mul3(eta3, b), F3(d)), mul3(mul3(a, b), e))
        return LE + LO
    def rank(vecs):
        basis = []
        for v in vecs:
            x = sum(bit << i for i, bit in enumerate(v))
            for bb in basis: x = min(x, x ^ bb)
            if x: basis.append(x)
        return len(basis)
    V = list(itertools.product((0, 1), repeat=3)); rk = Counter()
    for a in V:
        for b in V:
            for E2 in V:
                if a[0] or b[0] or E2[0] != 1: continue            # even halves, E2 a unit
                img = [L3(a, b, E2, e, d) for e in V for d in V]
                assert rank([(v[0], v[3]) for v in img]) == 0     # digit 0 never moves
                rk[rank(img)] += 1
    assert set(rk) == {2, 3}
    print("(4) even-half profiles: digit 0 of L is identically 0; rank of L mod w'^3:", dict(rk))
    # ---------------- (3) d* from the closed form == o026's d* on the census
    def w_depth_vec(u, n): return superset_zeta([p & 1 for p in u], n)      # F2 element (y-basis, mod 2) -> w-digit bits
    def fold_tower(e_, o_, n):
        """the h-bit target/column vector: F(e+o) + w F(o) at conductor h = 2n, as an int of w-digits"""
        ze = w_depth_vec(add(e_, o_), n); zo = w_depth_vec(o_, n)
        return sum((ze[j] << (2 * j)) | (zo[j] << (2 * j + 1)) for j in range(n))
    tot = same = 0
    for h in (16, 32):
        n = h // 2
        for S in phase_shadows(h):
            if len(S) < 6: continue
            Ab = [s // 2 for s in S if s % 2 == 0]; Bb = [s // 2 for s in S if s % 2]
            A0 = [(s, 0) for s in Ab]; B0 = [(s, 0) for s in Bb]
            EEp, OOp, ap, bp, E2p = pincer(A0, B0, n)
            assert all(p % 2 == 0 for p in EEp + OOp)
            e_ = [p // 2 for p in EEp]; o_ = [p // 2 for p in OOp]
            t = fold_tower(e_, o_, n)
            cols = []
            for s in Ab:
                LE, LO = Lops(ap, bp, E2p, mono(s, n), [0] * n, n); cols.append(fold_tower(LE, LO, n))
            for s in Bb:
                LE, LO = Lops(ap, bp, E2p, [0] * n, mono(s, n), n); cols.append(fold_tower(LE, LO, n))
            d = reduce_t(t, lead_basis(cols)); d = h if d is None else d
            tot += 1; same += (d == dstar(list(S), h)[0])
    assert same == tot
    print(f"(3) escape depth from the closed-form operator == o026's numerical d*: {same}/{tot} (census h = 16, 32)")
    print("all assertions passed")
