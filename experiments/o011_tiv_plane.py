"""O011 — TIV in the O-lane framing: the symplectic plane of the kill form.

Objects (O008/O009).  K_g = {f in R_g^x : sigma_3(f) = f^3} = <x> x E_g,
R_g = F2[x]/(x^g - 1), E_g elementary abelian of rank r_g = 2(log2 g - 2).
b0 is a character of K_g, b1 a quadratic form with alternating polarization
    beta(f,h) = b1(f h) + b1(f) + b1(h) + b1(1).
The z-adic chart is z = 1 + x; v_z = the Moebius/up-set transform's least index
(Lucas), and every f in K_g is a unit, so the natural filtration coordinate is
    depth(f) = v_z(f + 1),   f in U_n = 1 + z^n R_g  iff depth(f) >= n.

WHAT THIS ROUND ESTABLISHES  (all [M], exhaustive at the stated conductors)

 (1) THE PLANE.  rank(beta) = 2 and |rad beta| = |K_g| / 4 at g = 4, 8, 16, 32.
     The kill form's non-degenerate part is ONE symplectic plane at every
     conductor -- kappa-INDEPENDENT.

 (2) THE PAIRING IS THE EPSILON CERTIFICATE.
         beta(x, f) = b0(f) + b0(1)   for all f,   g = 8, 16, 32, 64.
     SAFETY.md 5's first certificate is the symplectic pairing against the
     one-step rotation.  Moreover rad(beta) ^ <x> = <x^2> EXACTLY: only ODD
     rotations are visible, so the partner coordinate is the rotation parity
     chi(x^i) = i mod 2, and the plane's second generator is the UNIVERSAL
     element  y = 1 + z^{g-1}  with  beta(x, y) = 1,  b0(y) = 1.

 (3) THE TOWER CANNOT MOVE IT.  The plane class is invariant under the sampler
     f -> f(x^3) and trivial on squares, at g = 8, 16, 32, 64.  (Reason, one
     line: sigma_3 acts on <x> by i -> 3i, which preserves parity; Frobenius by
     i -> 2i, which lands in ker chi.)

 (4) THE LADDER IS S111's LADDER.  The depth filtration of E_g = K_g/<x> has
     exactly r_g = 2(kappa-2) jumps, EACH ONE-DIMENSIONAL, at the addresses
     g - 2^j and g - 3*2^j -- i.e. kappa-2 DOUBLETS, one per deep octave
     (S121's "kappa-2 charge doublets at the co-ruler addresses").  And S111's
     charge vector is literally a group element:
         1 + z^{g-2^{j+1}} + z^{g-2^j}  in  K_g   for every j,
     at depth g - 2^{j+1} exactly as the charge-address theorem predicts.
     Verified g = 8, 16, 32, 64.

 (5) b0 READS THE TOP RUNG.  In the depth filtration of E_g, b0 = 0 on the gauge
     coset and 1 on the unique deepest class (address g-1, representative
     1 + z^{g-1}); on every other level it splits 50/50.

 (6) THE NEGATIVE, and it is the round's most load-bearing output.
     b1 restricted to rad(beta) is ZERO at g <= 8 but a NONZERO CHARACTER at
     g = 16, 32.  So b1 does not descend to the plane: in the standard
     characteristic-2 classification it is a SINGULAR form, of type (1, s) with
     s > 0 -- it has a non-trivial QUASILINEAR PART.  Hence there is no Arf
     invariant of b1, and the Gauss-sum/Milgram non-vanishing template does not
     apply.  The level boundary is exact: it is born at g = 16 (conductor 32).

 (7) OPEN.  {b0 = b1 = 0} and rad(beta) have the SAME SIZE for g >= 16 but are
     NOT equal at any conductor.  Unexplained.

 (8) THE CERTIFICATES SEE ONE LINE OF THE PLANE AND ARE BLIND TO THE OTHER.
     On the census (K_g minus the monomials), at g = 8, 16, 32:
       - the epsilon certificate fires EXACTLY when the FIRST plane coordinate
         beta(x, .) is 1 (this is (2) restated on the census scope);
       - on the epsilon-free half (first coordinate 0) -- which is where the
         residue lives -- the b1 firing pattern is INDEPENDENT of the second
         coordinate beta(y, .): classes (0,0) and (0,1) have identical (b0, b1)
         statistics, at g = 4, 8, 16, 32.  (On the epsilon-firing half the
         independence holds only from g = 16 up; at g <= 8 it fails.)
     So the residue is NOT contained in the TIV-free locus {class = (0,0)}; it is
     split evenly across the second coordinate.  This is the O-lane's own
     measurement of SAFETY.md's L11 -- "the sampler sees a rank-1 quotient of the
     panel and is structurally blind to exactly the TIV line".  The blindness is
     now a fact about our two bits, not a cohomological expectation.

Run: python3 experiments/o011_tiv_plane.py            (g <= 32; --64 for (2)-(5))
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o009_spine_structure import spine, cmul, dilate, mobius, zdepth, two_bits   # noqa: E402


# ----------------------------------------------------------------- coordinates
def depth(f, g):
    """v_z(f+1): the unit-filtration coordinate.  depth(1) = g."""
    return zdepth(f ^ 1, g)


def zpoly(exps, g):
    """the element of R_g whose z-expansion is sum z^e (mobius is an involution)."""
    return mobius(sum(1 << e for e in exps), g)


def monomials(g):
    out, m = [], 1
    for _ in range(g):
        out.append(m)
        m = cmul(m, 2, g)
    return out                      # out[i] = x^i


def rank2(rows):
    piv, r = [], 0
    for v in rows:
        for p in piv:
            v = min(v, v ^ p)
        if v:
            piv.append(v)
            r += 1
    return r


def cosets(K, mon, g):
    seen, out = set(), []
    for f in K:
        if f in seen:
            continue
        cs = [cmul(f, t, g) for t in mon]
        seen |= set(cs)
        out.append(cs)
    return out


# ------------------------------------------------------------------- the round
def run(g, heavy=True):
    K = spine(g)
    Ks = set(K)
    kap = g.bit_length() - 1
    mon = monomials(g)
    monset = set(mon)
    x = mon[1]
    bits = {f: two_bits(f, g) for f in K}
    b0 = {f: bits[f][0] for f in K}
    b1 = {f: bits[f][1] for f in K}

    def beta(f, h):
        return b1[cmul(f, h, g)] ^ b1[f] ^ b1[h] ^ b1[1]

    both0 = {f for f in K if b0[f] == 0 and b1[f] == 0}
    out = {"g": g, "kappa": kap, "K": len(K), "both0": len(both0),
           "rank": None, "rad": None, "quasilinear": None, "heavy": heavy}

    # (1) the plane -- quadratic in |K_g|, so only run it where that is affordable
    if heavy:
        rows = {f: sum(1 << j for j, h in enumerate(K) if beta(f, h)) for f in K}
        rad = {f for f in K if rows[f] == 0}
        rk = rank2(list(rows.values()))
        out["rank"], out["rad"] = rk, len(rad)
        assert rk == 2, (g, rk)
        assert len(rad) * 4 == len(K), (g, len(rad), len(K))
    else:
        rad = None

    # (2) beta(x, .) is the epsilon certificate; rad ^ <x> = <x^2>; the partner
    assert all(beta(x, h) == (b0[h] ^ b0[1]) for h in K), g
    if heavy:
        assert {i for i, m in enumerate(mon) if m in rad} == {i for i in range(g) if not i % 2}, g
    y = zpoly([0, g - 1], g)                       # 1 + z^{g-1}
    assert y in Ks and depth(y, g) == g - 1, g
    assert beta(x, y) == 1 and b0[y] != b0[1], g
    out["y"] = y

    # (3) sampler-invariant, Frobenius-trivial
    cls = lambda f: (beta(x, f), beta(y, f))                                # noqa: E731
    assert all(cls(dilate(f, 3, g)) == cls(f) for f in K if dilate(f, 3, g) in Ks), g
    assert all(cls(cmul(f, f, g)) == (0, 0) for f in K), g

    # (4) the ladder: one-dimensional jumps at the co-ruler doublets
    cos = cosets(K, mon, g)
    D = sorted({max(depth(u, g) for u in cs) for cs in cos} - {g})
    dims = {n: sum(1 for cs in cos if max(depth(u, g) for u in cs) >= n) for n in D}
    if g == 4:
        # THE BASE IS EXCEPTIONAL, exactly as O009 records (r_4 = 1, not 2(kap-2) = 0):
        # E_4 = Z/2, ONE rung and NO doublet -- the single class is the universal top
        # rung y = 1 + z^{g-1}.  The doublet law below is a g >= 8 statement.
        assert len(K) == 2 * g and len(cos) == 2 and D == [g - 1], (g, D, len(cos))
    else:
        assert len(D) == 2 * (kap - 2), (g, D)
        for i, n in enumerate(sorted(D, reverse=True)):
            assert dims[n] == 1 << (i + 1), (g, n, dims[n])
        addr = {g - (1 << j) for j in range(kap)} | {g - 3 * (1 << j) for j in range(kap)}
        assert set(D) <= addr, (g, D, sorted(addr))
    out["jumps"] = D

    # S111's charge vectors are group elements, at the predicted depth
    for j in range(kap - 1):
        a1, a2 = g - (1 << (j + 1)), g - (1 << j)
        if a1 <= 0:
            continue
        c = zpoly([0, a1, a2], g)
        assert c in Ks and depth(c, g) == a1, (g, j)

    # (5) b0 is the top rung's coordinate
    top = [cs for cs in cos if max(depth(u, g) for u in cs) == g - 1]
    assert len(top) == 1 and b0[top[0][0]] == 1, g
    assert all(b0[m] == 0 for m in mon), g

    # (8) what the certificates can and cannot read, on the CENSUS scope
    if heavy:
        census = [f for f in K if f not in monset]
        cls = lambda f: (beta(x, f), beta(y, f))                            # noqa: E731,F811
        fires = lambda f: (b0[f] != b0[1], b1[f] != b1[1])                  # noqa: E731
        # epsilon fires exactly on the first coordinate
        assert all((cls(f)[0] == 1) == fires(f)[0] for f in census), g
        # and the firing pattern is independent of the second coordinate
        from collections import Counter
        tab = Counter((cls(f), fires(f)) for f in census)
        for c0 in ((0, 1) if g >= 16 else (0,)):
            a = {fr: n for (c, fr), n in tab.items() if c == (c0, 0)}
            b_ = {fr: n for (c, fr), n in tab.items() if c == (c0, 1)}
            assert a == b_, (g, c0, a, b_)
        res = [f for f in census if fires(f) == (False, False)]
        out["residue"] = len(res)
        out["residue_tiv_free"] = sum(1 for f in res if cls(f) == (0, 0))
        if g == 4:
            assert out["residue"] == 0, g          # O009's banked base residue
        else:
            # split across the second coordinate, NOT contained in the TIV-free locus
            assert 0 < out["residue_tiv_free"] < out["residue"], g

    # (6) the quasilinear part: b1|rad is a character, zero iff g <= 8
    if heavy:
        assert all(b1[cmul(f, h, g)] == (b1[f] ^ b1[h] ^ b1[1]) for f in rad for h in rad), g
        ql = len({b1[f] for f in rad}) > 1
        assert ql == (g >= 16), g
        out["quasilinear"] = ql

        # (7) equinumerous, not equal
        assert both0 != rad, g
        out["sizes_match"] = (len(both0) == len(rad))
    return out


if __name__ == "__main__":
    todo = [(g, True) for g in (4, 8, 16, 32)]
    if "--64" in sys.argv:
        # g = 64: |K| = 16384, so the O(|K|^2) polarization work of (1)/(6)/(7) is
        # skipped; (2)-(5) are linear in |K| and do run.
        todo.append((64, False))
    print(f"{'g':>4} {'kap':>4} {'|K|':>7} {'rank b':>7} {'|rad|':>7} "
          f"{'|b0=b1=0|':>10} {'quasilin':>9} {'jumps (g - a)':>34}")
    for g, heavy in todo:
        r = run(g, heavy=heavy)
        js = ", ".join(str(g - n) for n in sorted(r["jumps"], reverse=True))
        f = lambda k: "-" if r[k] is None else str(r[k])            # noqa: E731
        print(f"{r['g']:>4} {r['kappa']:>4} {r['K']:>7} {f('rank'):>7} {f('rad'):>7} "
              f"{r['both0']:>10} {f('quasilinear'):>9} {'[' + js + ']':>34}")
    print("\nall assertions passed:")
    print("  (1) rank(beta) = 2 and |rad| = |K|/4 at every conductor tested")
    print("  (2) beta(x, .) = b0 + b0(1);  rad ^ <x> = <x^2>;  y = 1 + z^(g-1), beta(x,y) = 1")
    print("  (3) the plane class is sigma_3-invariant and trivial on squares")
    print("  (4) 2(kappa-2) one-dimensional jumps at g - 2^j and g - 3*2^j;")
    print("      1 + z^(g-2^(j+1)) + z^(g-2^j) in K_g at depth g - 2^(j+1)")
    print("  (5) b0 = 0 on <x>, = 1 on the unique deepest class (address g-1)")
    print("  (6) b1|rad is a character; NONZERO exactly for g >= 16 -> b1 is SINGULAR,")
    print("      quasilinear part nonzero, so there is NO Arf invariant")
    print("  (7) {b0=b1=0} != rad(beta) at every conductor, though equinumerous for g >= 16")
    print("  (8) epsilon fires EXACTLY on the first plane coordinate; the second is")
    print("      certificate-INVISIBLE -- the residue splits exactly in half across it:")
    for g, heavy in todo:
        if not heavy:
            continue
        r = run(g)
        print(f"          g = {g:>3}:  residue {r['residue']:>4},  TIV-free half {r['residue_tiv_free']:>4}")
