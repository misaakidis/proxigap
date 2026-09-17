"""NS1003 -- THE PERIODIC CORNER IS PROVED: the section enters only through units.

Runtime approximately 90 s.  Stdlib only.  A proof of (K1) on the h/2-periodic corner family, plus
the exact residual.  The general corner (ns1003ey) is NOT closed by this -- only its periodic part.

THE FACTORISATION.  Let V = W + {0, h/2} be half-periodic, |W| = m, and let T be ANY section of V.
For w in W the two lifts of w and of w+h/2 carry independent signs, so with i := zeta^{h/2}
(a primitive 4th root, since i^2 = zeta^h = -1):

    (1 + eps_w zeta^w Y)(1 + delta_w i zeta^w Y) = 1 + c_w zeta^w Y + u_w zeta^{2w} Y^2,
        c_w = eps_w + delta_w i,      u_w = i eps_w delta_w  (a UNIT).

    E_T(Y) = prod_{w in W} [ 1 + c_w zeta^w Y + u_w zeta^{2w} Y^2 ].

P1  v(c_w) = h/2 EXACTLY, for every section.  Because c_w = eps_w(1 + eps_w delta_w i) and
    v(1 +- i) = v(1 - zeta^{h/2 (+h)}) = 2^{v_2(h/2)} = h/2.  Moreover c_w = (1 - i) rho_w with
    rho_w an 8th root of unity, since (1+i) = i(1-i).

P2  THE SECTION ENTERS ONLY THROUGH UNITS.  Expanding with a linear picks and b quadratic picks,
    a + 2b = j, the a-group carries the factor (1-i)^a, so

        v(a-group) >= a . h/2,     and     a == j  (mod 2),

    so the minimal a is 0 for j even and 1 for j odd.  The section appears ONLY in rho_w and u_w,
    both roots of unity, and EVERY root of unity is == 1 (mod pi).  Hence the leading term of the
    a-minimal group modulo pi is a pure COUNT -- a binomial coefficient -- with no section in it.

P3  THE RULE.  Therefore, whenever that binomial is ODD,

        j even :  v(e_j(T)) = 0                      [ binomial C(m, j/2) ]
        j odd  :  v(e_j(T)) = h/2                    [ binomial m . C(m-1, (j-1)/2) ]

    for EVERY section -- so e_j(T) != 0, and (K1) holds on the whole family at that layer.

P4  SECTION-INDEPENDENCE, measured: the valuation spectrum over all 2^{|V|} sections is a
    SINGLETON at every layer of every family tested, including the layers where the binomial is
    even and the leading argument does not reach.

P5  THE RESIDUAL, stated honestly: when the binomial is EVEN the leading term vanishes and P3 says
    nothing.  That is exactly the corner layer (j = 3 here).  Measured it is still finite -- v = h
    or 12 -- but the proof above does not cover it.

This does NOT prove (K1).  It proves it on the half-periodic family at every layer whose leading
binomial is odd, and exhibits the residual.
"""
import itertools, math
from math import comb

def mk(h):
    H = 2*h
    def build(T, upto):
        poly = [[0]*h for _ in range(upto+2)]; poly[0][0] = 1; cur = 0
        for c in T:
            e = c % H
            for d in range(min(cur, upto), -1, -1):
                src = poly[d]
                if not any(src): continue
                dst = poly[d+1]
                for i in range(h):
                    v = src[i]
                    if v:
                        k = i + e
                        if k < h:   dst[k] += v
                        elif k < H: dst[k-h] -= v
                        else:       dst[k-H] += v
            cur += 1
        return poly
    def val(a):
        a = list(a); v = 0
        while True:
            if all(t == 0 for t in a): return math.inf
            S = sum(a)
            if S % 2: return v
            q0 = a[0] - S//2; q = [0]*h; q[0] = q0; run = q0
            for i in range(1, h): run += a[i]; q[i] = run
            a = q; v += 1
    return H, build, val

# ---------------------------------------------------------------- P1
for h in (8, 16, 32):
    H, build, val = mk(h)
    for sgn in (+1, -1):
        e = [0]*h; e[0] = 1; e[h//2] += sgn
        assert val(e) == h//2, (h, sgn, val(e))
print('PASS P1  v(1 +- i) = h/2 exactly, h = 8, 16, 32   (i = zeta^{h/2})')

# ---------------------------------------------------------------- P3, P4, P5
FAM = [(8, (0, 1, 2)), (16, (0, 2, 4)), (16, (0, 1, 3)), (32, (0, 2, 6))]
resid = 0; covered = 0
for h, W in FAM:
    H, build, val = mk(h)
    V = sorted(set(W) | {(w + h//2) % h for w in W}); n = len(V); m = len(W)
    for j in range(1, n):
        spec = set()
        for mask in range(1 << n):
            T = tuple(sorted(v + h*((mask >> i) & 1) for i, v in enumerate(V)))
            spec.add(val(build(T, j)[j]))
        assert math.inf not in spec, ('(K1) FAILS on the periodic family', h, W, j)
        assert len(spec) == 1, ('P4: valuation is NOT section-independent', h, W, j, sorted(spec))
        v0 = spec.pop()
        lead = (m*comb(m-1, (j-1)//2)) % 2 if j % 2 else comb(m, j//2) % 2
        if lead:
            assert v0 == (h//2)*(j % 2), ('P3 rule fails', h, W, j, v0)
            covered += 1
        else:
            assert v0 > (h//2)*(j % 2), ('leading binomial even but v did not deepen', h, W, j, v0)
            resid += 1
print('PASS P3  when the leading binomial is ODD: v(e_j) = (h/2)*(j mod 2) for EVERY section')
print('         -> e_j != 0, (K1) proved on the family at that layer.  %d layers covered.' % covered)
print('PASS P4  the valuation spectrum over all sections is a SINGLETON at every layer tested')
print('         -> the section moves only units, never the valuation.')
print('PASS P5  residual: %d layers have an EVEN leading binomial, where P3 is silent; measured' % resid)
print('         still finite (v = h or deeper) but NOT covered by the proof.')

# ---------------------------------------------------------------- the corner layer, explicitly
h, W = 8, (0, 1, 2); H, build, val = mk(h)
V = sorted(set(W) | {(w+h//2) % h for w in W})
assert (len(W)*comb(len(W)-1, 1)) % 2 == 0
spec = {val(build(tuple(sorted(v + h*((mask >> i) & 1) for i, v in enumerate(V))), 3)[3])
        for mask in range(1 << len(V))}
assert spec == {h}, spec
print('PASS      the corner layer itself (h=8, W={0,1,2}, j=3): leading binomial 3*C(2,1) = 6 EVEN,')
print('          v = %d for all 64 sections -- finite, so (K1) holds there, but by measurement' % h)
print('          rather than by P3.  That gap is the residual.')
print()
print('ALL PASS.  The periodic corner is proved wherever the leading binomial is odd, by one')
print('mechanism: the section enters only through roots of unity, and every root of unity is')
print('1 mod pi, so the leading term is a section-free count.  The prize is not proved.')
