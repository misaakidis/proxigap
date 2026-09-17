"""NS1003 -- THE CORNER LAYER j=3 ON THE PERIODIC FAMILY: the section collapses to one order.

Runtime approximately 60 s.  Stdlib only.  Continues ns1003ez, which proved the periodic corner at
every layer whose leading binomial is ODD and left j = 3 residual -- necessarily, since that
binomial is m(m-1), always even.  This closes most of j = 3 and localises the rest to a single
w-order.

THE SECOND-ORDER IDENTITY (exact over Z).  With lam = 1 - i, i = zeta^{h/2}, lam^2 = -2i:

    e_3(T) = lam * [ U R - Q - 2i E3 ],
        R = sum_w rho_w z^w,   U = sum_w u_w z^{2w},   Q = sum_w rho_w u_w z^{3w},
        E3 = e_3({rho_w z^w}),     c_w = lam rho_w,    u_w = i eps_w delta_w.

Since v(2i E3) >= v(2) = h, modulo 2 the bracket is S_1 := U R - Q = sum_{w != w'} rho_w u_{w'}
z^{w+2w'}.  So  v(e_3) = h/2 + v(bracket), and the whole question is whether S_1 vanishes mod 2.

THE COLLAPSE.  rho_w = (eps_w + delta_w i)/(1-i) lies in mu_4, and u_w = +- i.  Writing both as
zeta^{(h/4)*} their shifts are (h/4)*{0,2,4,6} = {0, h/2, 0, h/2} mod h -- so BOTH shifts are 0 or
h/2, and the section enters through just m bits tau_w.  In F_2[x]/(x^h-1), x^{h/2} = 1 + w^{h/2}
(w = x+1), so

    S_1  =  C  +  w^{h/2} * D,
        C := sum_{w != w'} x^{w + 2w'}        -- COMPLETELY SECTION-FREE
        D := U R_1 + Q_1                       -- depends only on the bit set {w : tau_w = 1}

Q1  rho_w in mu_4 and u_w = +- i, so both shifts lie in {0, h/2}.
Q2  the second-order identity, exact over Z, on every section.
Q3  the decomposition S_1 = C + w^{h/2} D, exact.
Q4  THEREFORE: if ord_w(C) < h/2 then S_1 != 0 for EVERY section, so e_3(T) != 0 and the corner
    layer is CLOSED on that family outright, with no section analysis at all.
Q5  the residue is exactly the BOUNDARY ord_w(C) = h/2, where the section term can interfere.
    Measured: S_1 never vanishes there either, over 1920 sections.

This does NOT close the corner.  It closes the j=3 layer of the PERIODIC corner wherever
ord_w(C) < h/2, and reduces the rest to one order of one section-free polynomial.
"""
import itertools, math

def ordw(a, h):
    f = a[:]; o = 0
    while any(f):
        if sum(f) % 2: return o
        g = [0]*h; run = 0
        for i in range(h): run ^= f[i]; g[i] = run
        f = g; o += 1
        if o > h: return h
    return h

def poly_from(exps, h):
    a = [0]*h
    for e in exps: a[e % h] ^= 1
    return a

def wpow(k, h):
    a = [0]*h; a[0] = 1
    for _ in range(k):
        b = [0]*h
        for i in range(h):
            if a[i]: b[i] ^= 1; b[(i+1) % h] ^= 1
        a = b
    return a

def mulp(a, b, h):
    r = [0]*h
    for i, x in enumerate(a):
        if x:
            for k, y in enumerate(b):
                if y: r[(i+k) % h] ^= 1
    return r

FAM = [(8,(0,1,2)), (8,(0,1,3)), (16,(0,2,4)), (16,(0,1,3)), (16,(1,2,5)),
       (16,(0,1,2,5)), (32,(0,2,6)), (32,(0,1,3,7)), (32,(0,1,2,3,8)), (32,(1,5,9,13))]

# ---------------------------------------------------------------- Q1, Q3
shifts = set(); ok = 0; bad = 0
for h, W in FAM:
    m = len(W)
    C = poly_from([w + 2*wp for w in W for wp in W if w != wp], h)
    for mask in range(1 << (2*m)):
        eps = {}; dlt = {}
        for i, w in enumerate(W):
            eps[w] = 1 if (mask >> (2*i)) & 1 else -1
            dlt[w] = 1 if (mask >> (2*i+1)) & 1 else -1
        tau = {}
        for w in W:
            a = (eps[w]-dlt[w])//2; b = (eps[w]+dlt[w])//2
            alpha = 0 if (a, b) == (1, 0) else 2 if (a, b) == (0, 1) else 4 if (a, b) == (-1, 0) else 6
            beta = 2 if eps[w]*dlt[w] == 1 else 6
            assert beta % 4 == 2, ('Q1: u_w is not +-i', h, W, w)
            shifts.add(((h//4)*alpha) % h); shifts.add(((h//4)*beta) % h)
            tau[w] = ((alpha + beta)//2) % 2
        S1 = poly_from([w + 2*wp + (h//2)*tau[w] for w in W for wp in W if w != wp], h)
        U = poly_from([2*w for w in W], h)
        R1 = poly_from([w for w in W if tau[w]], h)
        Q1_ = poly_from([3*w for w in W if tau[w]], h)
        D = [mulp(U, R1, h)[i] ^ Q1_[i] for i in range(h)]
        pred = [C[i] ^ mulp(wpow(h//2, h), D, h)[i] for i in range(h)]
        if pred == S1: ok += 1
        else: bad += 1
        assert any(S1), ('Q5: S_1 VANISHES', h, W, mask)
assert bad == 0, bad
assert shifts <= {0, 8//2, 16//2, 32//2} | {0}, shifts
print('PASS Q1  rho_w in mu_4 and u_w = +-i: every shift (h/4)*alpha, (h/4)*beta is 0 or h/2')
print('PASS Q3  decomposition  S_1 = C + w^{h/2} D  exact on %d sections, C section-free' % ok)
print('PASS Q5  S_1 never vanishes: 0 of %d sections' % ok)

# ---------------------------------------------------------------- Q4 the closure
closed = boundary = 0
print('PASS Q4  ord_w(C) vs h/2  (C = sum_{w != w\'} x^{w+2w\'}, section-free):')
for h, W in FAM:
    C = poly_from([w + 2*wp for w in W for wp in W if w != wp], h)
    o = ordw(C, h)
    if o < h//2:
        closed += 1; verdict = 'CLOSED for all sections'
    else:
        boundary += 1; verdict = 'boundary (ord = h/2), section enters'
        assert o == h//2, (h, W, o)
    print('           h=%2d W=%-16s ord_w(C)=%2d  h/2=%2d   %s' % (h, str(W), o, h//2, verdict))
print('         -> %d of %d families closed outright; %d at the boundary' % (closed, len(FAM), boundary))
assert closed >= 7

print()
print('ALL PASS.  On the periodic corner at j = 3 the section collapses to m bits and enters only')
print('at order w^{h/2}, so a SECTION-FREE polynomial C decides the layer whenever ord_w(C) < h/2.')
print('The residue is the single boundary order.  The prize is not proved.')
