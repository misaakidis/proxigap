#!/usr/bin/env python3
"""o026vc -- the polyphase-apolar lemma for pull-back lines, and the singles-rich stratum at 16 -> 32 (round note section 204).

OBJECT.  Engine convention (ns1011, o026ul): syndromes s_j(f) = sum_x f(x) x^{j+1}, window E_j = sum_i v_i s_{i+j} of an error set T with
locator sigma_T(X) = sum_i v_i X^i.  A pull-back line u(x^2), w(x^2) on mu_{2N} has upstairs syndromes s_{2i+1} = 2 s^d_i, s_{2i} = 0 (s^d the
downstairs syndromes on mu_N, redundancy D).  Upstairs margin 2a, |T| = 2t', t' = D - a; sigma_T(X) = A(X^2) + X B(X^2).

CLAIMS (each an assert):
 P1 [P, symbolic]  E_{2l} = 2 [Cat(F) B]_l, E_{2l+1} = 2 [Cat(F) A]_l, Cat(F)_{l,c} = s^d_{l+c}, l < a; deg A <= t', deg B <= t' - 1.
 P2 [P, symbolic]  P_H(z) = prod (z - x_i) = A_H(z^2) + z B_H(z^2):  A_H^2 - Y B_H^2 = (-1)^h sigma_H(Y), sigma_H(Y) = prod (Y - x_i^2).
 P3 [P, symbolic]  Cat(F)(sigma_G Q) = Cat(sigma_G o F) Q, (sigma_G o F)_m = sum_c (sigma_G)_c s^d_{m+c}.
 P4 [P, symbolic]  general M: window row j sees the component A_r, r = (M - 1 - j) mod M; prod_{w in mu_M} P(wz) = (-1)^{h(M-1)} sigma_H(z^M).
 P5 [P, exact]  P1 on subsets of mu_32 for the pulled-back coordinate line (a = 2, 3).
 E1 [T, exhaustive]  all 12-subsets (margin 4) and 10-subsets (margin 6) of mu_32 for the pull-backs of the coordinate, two-term and level-2
    lines of mu_16, modulo a prime near 2^24 (characteristic-zero proxy; random accidents ~ 1e-13): bad sets by number h of half fibres
    (TABLE_E1); singles-rich (h > 2a) bad sets exist only on the level-2 line at margin 4 (109 824) and all have contracted catalecticant rank
    < a (degenerate); every singles-rich bad set satisfies the lemma (A_H, B_H in the kernel at its gamma; w-condition).
 E2 [T]  modulo 193 and 257 (margin 4): non-degenerate singles-rich accidents (TABLE_E2) against the random count sum_{(G,H)} 2^h / p^3:
    coordinate and level-2 at the random rate, two-term at ~ p/32 times it.
 C1 [P, checked]  charge bound: in the generic-G model (downstairs syndromes 0 / root of unity / generic; sigma_G with unit end coefficients and
    generic interior ones), over all support patterns with D = 4..6, every admissible (a, g) and W with at most two nonzero entries
    (118 827 patterns), at most one condition is p-independent (a charge), it lives on the unit P_0 = +-prod x, and it exists iff some row
    l < a has U and W zero on (l, l + t'), W zero at both ends and U a root of unity at both ends (the record-row pattern): 54 patterns.
 E3 [P + T]  the two-term excess is a charge: with monomial downstairs syndromes (u at positions 0 and 6, w at 7) the contracted conditions
    are sigma_G(0) A_H(0) = -1 (a root-of-unity identity, i.e. the class congruence sigma_T(0) = -1), e_1(x) = 0 and e_1(1/x) = 0 mod p;
    counting these reduced conditions reproduces the engine's singles-rich accident counts at p = 257 exactly per (g, h).
Runtime: 196 s CPU single core (4.6 min wall at load 13 on 8 cores), 150 MB.  The prize is not proved.
"""
import os, sys, math, itertools, collections, random, time
import numpy as np, sympy as sp
HERE = os.path.dirname(os.path.abspath(__file__))
for d in (HERE, "/home/marios/source/proxigap/experiments"):
    if os.path.exists(os.path.join(d, "ns1011_squeezed_window.py")): sys.path.insert(0, d); break
import ns1011_squeezed_window as W
import o026gb_mixed_stratum as G

# ---------------------------------------------------------------- exact Z[zeta_N]
class Cyc:
    def __init__(self, N): self.N = N; self.h = N // 2
    def mono(self, e, c=1):
        v = [0] * self.h; e %= self.N
        if e >= self.h: v[e - self.h] = -c
        else: v[e] = c
        return v
    def add(self, a, b): return [x + y for x, y in zip(a, b)]
    def sub(self, a, b): return [x - y for x, y in zip(a, b)]
    def mul(self, a, b):
        h = self.h; r = [0] * h
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b):
                    if y:
                        k = i + j
                        if k >= h: r[k - h] -= x * y
                        else: r[k] += x * y
        return r
    def shift(self, a, e):
        h = self.h; e %= self.N; r = [0] * h
        for i, x in enumerate(a):
            if x:
                k = i + e; s = 1
                while k >= h: k -= h; s = -s
                r[k] += s * x
        return r
C32, C16 = Cyc(32), Cyc(16)

# ---------------------------------------------------------------- P1 - P5
def P1(D, a):
    s = sp.symbols('s0:%d' % D); t_up = 2 * D - 2 * a; v = sp.symbols('v0:%d' % (t_up + 1))
    su = [2 * s[(j - 1) // 2] if j % 2 == 1 else 0 for j in range(2 * D)]
    E = [sp.expand(sum(v[i] * su[i + j] for i in range(t_up + 1) if i + j < 2 * D)) for j in range(2 * a)]
    A = [v[2 * c] for c in range(t_up // 2 + 1)]; B = [v[2 * c + 1] for c in range((t_up + 1) // 2)]
    for l in range(a):
        assert sp.expand(E[2 * l] - 2 * sum(B[c] * s[l + c] for c in range(len(B)) if l + c < D)) == 0
        assert sp.expand(E[2 * l + 1] - 2 * sum(A[c] * s[l + c] for c in range(len(A)) if l + c < D)) == 0
    assert len(A) - 1 == D - a and len(B) - 1 == D - a - 1

def P2(hmax=7):
    z, Y = sp.symbols('z Y')
    for h in range(1, hmax + 1):
        r = sp.symbols('r0:%d' % h); co = sp.Poly(sp.expand(sp.prod([z - x for x in r])), z).all_coeffs()[::-1]
        AH = sum(co[2 * c] * Y ** c for c in range(h // 2 + 1)); BH = sum(co[2 * c + 1] * Y ** c for c in range((h + 1) // 2) if 2 * c + 1 <= h)
        assert sp.expand(AH ** 2 - Y * BH ** 2 - (-1) ** h * sp.prod([Y - x ** 2 for x in r])) == 0

def P3(D, g, q):
    s = sp.symbols('s0:%d' % D); Gc = sp.symbols('g0:%d' % (g + 1)); Q = sp.symbols('q0:%d' % (q + 1))
    prod = [sum(Gc[i] * Q[k - i] for i in range(g + 1) if 0 <= k - i <= q) for k in range(g + q + 1)]
    sc = [sum(Gc[i] * s[m + i] for i in range(g + 1)) for m in range(D - g)]
    for l in range(D - g - q):
        assert sp.expand(sum(prod[c] * s[l + c] for c in range(g + q + 1)) - sum(Q[c] * sc[l + c] for c in range(q + 1))) == 0

def P4(M, D, a):
    s = sp.symbols('s0:%d' % D); t_up = M * D - M * a; v = sp.symbols('v0:%d' % (t_up + 1))
    su = [M * s[(j + 1) // M - 1] if (j + 1) % M == 0 else 0 for j in range(M * D)]
    comps = {r: [v[M * c + r] for c in range(t_up // M + 1) if M * c + r <= t_up] for r in range(M)}
    for j in range(M * a):
        E = sp.expand(sum(v[i] * su[i + j] for i in range(t_up + 1) if i + j < M * D))
        r = (M - 1 - j) % M; l = (j + r + 1) // M - 1
        assert sp.expand(E - M * sum(comps[r][c] * s[l + c] for c in range(len(comps[r])) if 0 <= l + c < D)) == 0
    z = sp.symbols('z'); rr = sp.symbols('r0:3'); w = sp.exp(2 * sp.pi * sp.I / M)
    assert sp.simplify(sp.expand(sp.prod([sp.prod([w ** k * z - x for x in rr]) for k in range(M)])) - (-1) ** (3 * (M - 1)) * sp.prod([z ** M - x ** M for x in rr])) == 0

def to32(v):
    out = [0] * 16
    for i, c in enumerate(v):
        if c: out = C32.add(out, C32.mono(2 * i, c))
    return out

def P5(trials=25, seed=1):
    rnd = random.Random(seed); D = 8; n = 0
    for a in (2, 3):
        sd = [[0] * 8 for _ in range(D)]; sd[D - 1 - a][0] = 1
        su = [[2 * c for c in to32(sd[(j - 1) // 2])] if j % 2 == 1 else [0] * 16 for j in range(2 * D)]
        for _ in range(trials):
            T = rnd.sample(range(32), 2 * D - 2 * a); V = [[1] + [0] * 15]
            for x in T:
                new = [[0] * 16 for _ in range(len(V) + 1)]
                for k, ck in enumerate(V): new[k + 1] = C32.add(new[k + 1], ck); new[k] = C32.sub(new[k], C32.shift(ck, x))
                V = new
            A, B = V[0::2], V[1::2]
            for l in range(a):
                E0 = [0] * 16; E1 = [0] * 16; cA = [0] * 16; cB = [0] * 16
                for i, vi in enumerate(V):
                    if i + 2 * l < 2 * D: E0 = C32.add(E0, C32.mul(vi, su[i + 2 * l]))
                    if i + 2 * l + 1 < 2 * D: E1 = C32.add(E1, C32.mul(vi, su[i + 2 * l + 1]))
                for c, x in enumerate(A):
                    if l + c < D: cA = C32.add(cA, C32.mul(x, to32(sd[l + c])))
                for c, x in enumerate(B):
                    if l + c < D: cB = C32.add(cB, C32.mul(x, to32(sd[l + c])))
                assert E0 == [2 * y for y in cB] and E1 == [2 * y for y in cA]; n += 1
    return n

# ---------------------------------------------------------------- E1 - E3
def down_line(fam, a):
    D = 8; z = lambda: [0] * 8
    if fam == "klein":
        su, sw = G.line_for(16, 8); return [list(x) for x in su], [list(x) for x in sw]
    su = [z() for _ in range(D)]; sw = [z() for _ in range(D)]; sw[D - 1] = C16.mono(0)
    if fam == "coord": su[D - 1 - a] = C16.mono(0)
    else:
        M = 1 if a == 2 else 2; su[D - 1 - M] = C16.mono(0); su[a - M - 1] = C16.add(su[a - M - 1], C16.mono(0))
    return su, sw

def up_line(su, sw):
    f = lambda s: [[2 * c for c in to32(s[(j - 1) // 2])] if j % 2 == 1 else [0] * 16 for j in range(16)]
    return f(su), f(sw)

POP16 = [bin(i).count("1") for i in range(1 << 16)]
def fibres(mask):
    lo, hi = mask & 0xFFFF, mask >> 16; return lo & hi, lo ^ hi           # full fibres, half fibres (bit f = fibre {f, f+16})

def evalp(v, w, p): return sum(c * pow(w, i, p) for i, c in enumerate(v)) % p

def analyse_sr(mask, gam, a, sd_u, sd_w, p, g32):
    full, half = fibres(mask); Gf = [f for f in range(16) if full >> f & 1]
    Hx = [x for x in range(32) if mask >> x & 1 and half >> (x % 16) & 1]; h = len(Hx); gsz = len(Gf); w16 = g32 * g32 % p
    sig = [1]
    for f in Gf:
        y = pow(w16, f, p); new = [0] * (len(sig) + 1)
        for k, c in enumerate(sig): new[k + 1] = (new[k + 1] + c) % p; new[k] = (new[k] - y * c) % p
        sig = new
    D = 8; sdu = [evalp(x, w16, p) for x in sd_u]; sdw = [evalp(x, w16, p) for x in sd_w]
    cu = [sum(sig[c] * sdu[m + c] for c in range(len(sig))) % p for m in range(D - gsz)]
    cw = [sum(sig[c] * sdw[m + c] for c in range(len(sig))) % p for m in range(D - gsz)]
    hh = h // 2; Cat = [[(cu[l + c] + gam * cw[l + c]) % p for c in range(hh + 1)] for l in range(a)]
    Mx = [r[:] for r in Cat]; rank = 0
    for c in range(hh + 1):
        piv = next((r for r in range(rank, a) if Mx[r][c]), None)
        if piv is None: continue
        Mx[rank], Mx[piv] = Mx[piv], Mx[rank]; inv = pow(Mx[rank][c], p - 2, p); Mx[rank] = [v * inv % p for v in Mx[rank]]
        for r in range(a):
            if r != rank and Mx[r][c]: fct = Mx[r][c]; Mx[r] = [(x - fct * y) % p for x, y in zip(Mx[r], Mx[rank])]
        rank += 1
    P = [1]
    for x in Hx:
        r_ = pow(g32, x, p); new = [0] * (len(P) + 1)
        for k, c in enumerate(P): new[k + 1] = (new[k + 1] + c) % p; new[k] = (new[k] - r_ * c) % p
        P = new
    AH, BH = P[0::2], P[1::2]
    ker = all(sum(Cat[l][c] * AH[c] for c in range(len(AH))) % p == 0 and sum(Cat[l][c] * BH[c] for c in range(len(BH))) % p == 0 for l in range(a))
    wnz = any(sum(cw[l + c] * AH[c] for c in range(len(AH))) % p or sum(cw[l + c] * BH[c] for c in range(len(BH))) % p for l in range(a))
    return rank, ker, wnz

def enumerate_line(fam, a, p):
    sd_u, sd_w = down_line(fam, a); up = up_line(sd_u, sd_w); g32 = W.order_n_elt(32, p)
    su, sw = W.reduce_line(up, g32, p)
    res, certs = W.run(32, 16, 2 * a, p, [(su, sw)], dump=True, g=g32)
    return certs[0], sd_u, sd_w, g32

def random_count(a, p, t):
    return sum(math.comb(16, (t - h) // 2) * math.comb(16 - (t - h) // 2, h) * 2 ** h for h in range(2 * a + 2, t + 1, 2)) / p ** (2 * a - 1)

def reduced_two_term(p, t=12, a=2):
    w = W.order_n_elt(32, p); pw = np.array([pow(w, e, p) for e in range(32)], dtype=np.int64)
    pinv = np.array([pow(w, (32 - e) % 32, p) for e in range(32)], dtype=np.int64); out = {}
    for h in range(2 * a + 2, t + 1, 2):
        g = (t - h) // 2; signs = np.array(list(itertools.product((0, 1), repeat=h)), dtype=np.int64); n = 0
        for H in itertools.combinations(range(16), h):
            E = np.array(H, dtype=np.int64)[None, :] + 16 * signs
            ok = ((pw[E].sum(axis=1) % p) == 0) & ((pinv[E].sum(axis=1) % p) == 0)
            if not ok.any(): continue
            rest = [f for f in range(16) if f not in H]
            Gs = collections.Counter((2 * sum(Gc)) % 32 for Gc in itertools.combinations(rest, g))
            Es = E.sum(axis=1) % 32
            for i in np.nonzero(ok)[0]: n += Gs.get((16 - 16 * (g + h) - int(Es[i])) % 32, 0)
        out[(g, h)] = n
    return out

def contracted_class(pattern, D, g):
    out = []
    for m in range(D - g):
        terms = [(c, pattern[m + c]) for c in range(g + 1) if pattern[m + c] != 0]
        if not terms: out.append(0)
        elif len(terms) == 1 and terms[0][1] == 'u' and terms[0][0] in (0, g): out.append('u')
        else: out.append('n')
    return out

def charge_count(pU, pW, D, a, g):
    """p-independent conditions on the sign cube: unit-type rows of component 0 (support in the end columns {0, K}, unit entries)."""
    K = D - a - g; sU, sW = contracted_class(pU, D, g), contracted_class(pW, D, g); rows = []
    for l in range(a):
        u = [sU[l + c] for c in range(K + 1)]; w = [sW[l + c] for c in range(K + 1)]
        supp = [c for c in range(K + 1) if u[c] != 0 or w[c] != 0]
        if supp and not any(0 < c < K for c in supp) and all(u[c] in (0, 'u') and w[c] in (0, 'u') for c in supp):
            rows.append((u[0], u[K], w[0], w[K]))
    pure = [r for r in rows if r[0] == 'u' and r[1] == 'u' and r[2] == 0 and r[3] == 0]
    fixers = [r for r in rows if (r[0] == 0 and r[2] == 0) or (r[1] == 0 and r[3] == 0)]
    mixed = [r for r in rows if r not in pure and r not in fixers and (r[0] != 0 or r[2] != 0) and (r[1] != 0 or r[3] != 0)]
    raw = len(pure) + (len(mixed) if fixers else 0)
    return min(raw, 1), raw

def record_row_pattern(pU, pW, D, a):
    t1 = D - a
    return any(all(pU[j] == 0 and pW[j] == 0 for j in range(l + 1, l + t1)) and pW[l] == 0 and pW[l + t1] == 0 and pU[l] == 'u' and pU[l + t1] == 'u'
               for l in range(a))

def C1_charge_bound():
    tot = mx = raw_max = att = mis = 0
    for D in range(4, 7):
        for a in range(2, D // 2 + 1):
            for g in range(0, D - 2 * a):
                for pU in itertools.product((0, 'u', 'n'), repeat=D):
                    for nW in range(3):
                        for posW in itertools.combinations(range(D), nW):
                            for vals in itertools.product(('u', 'n'), repeat=nW):
                                pW = [0] * D
                                for j, v in zip(posW, vals): pW[j] = v
                                ch, raw = charge_count(pU, pW, D, a, g); tot += 1; mx = max(mx, ch); raw_max = max(raw_max, raw); att += ch
                                mis += (ch == 1) != record_row_pattern(pU, pW, D, a)
    return tot, mx, raw_max, att, mis

TABLE_E1 = {("coord", 2): {0: 56}, ("tt", 2): {0: 497}, ("klein", 2): {0: 796, 2: 30360, 4: 126720, 6: 109824},
            ("coord", 3): {}, ("tt", 3): {}, ("klein", 3): {0: 138, 2: 4224, 4: 11440}}
TABLE_E2 = {("coord", 193): 32, ("coord", 257): 0, ("tt", 193): 196, ("tt", 257): 128, ("klein", 193): 28, ("klein", 257): 12}

if __name__ == "__main__":
    t0 = time.time(); stamp = lambda: "%.0fs" % (time.time() - t0)
    for D, a in ((4, 2), (6, 2), (6, 3), (8, 2), (8, 3)): P1(D, a)
    P2()
    for D, g, q in ((7, 2, 3), (9, 3, 3), (8, 1, 4)): P3(D, g, q)
    P4(2, 8, 2); P4(4, 8, 2); P4(4, 6, 1)
    n5 = P5(); assert n5 == 125
    print("P1-P5 passed (%d exact row checks)" % n5, stamp()); sys.stdout.flush()
    c1 = C1_charge_bound(); assert c1 == (118827, 1, 1, 54, 0), c1
    print("C1 charge bound: %d patterns, at most %d charge (raw unit rows <= %d), %d with a charge, %d mismatches with the record-row pattern" % c1, stamp()); sys.stdout.flush()
    BIG = 16777441; char0 = {}
    for a in (2, 3):
        for fam in ("coord", "tt", "klein"):
            certs, sd_u, sd_w, g32 = enumerate_line(fam, a, BIG)
            byh = collections.Counter(POP16[fibres(m)[1]] for m, gm in certs)
            assert dict(byh) == TABLE_E1[(fam, a)], (fam, a, dict(byh))
            sr = [(m, gm) for m, gm in certs if POP16[fibres(m)[1]] > 2 * a]
            for m, gm in sr:
                rank, ker, wnz = analyse_sr(m, gm, a, sd_u, sd_w, BIG, g32)
                assert ker and wnz and rank < a, (fam, a, m, rank)
            char0[(fam, a)] = {m for m, gm in certs}
            print("E1 %s margin %d: bad sets by h %s; singles-rich %d, all degenerate" % (fam, 2 * a, dict(sorted(byh.items())), len(sr)), stamp()); sys.stdout.flush()
    for fam in ("coord", "tt", "klein"):
        for p in (193, 257):
            certs, sd_u, sd_w, g32 = enumerate_line(fam, 2, p)
            acc = [(m, gm) for m, gm in certs if m not in char0[(fam, 2)] and POP16[fibres(m)[1]] > 4]
            nondeg = 0
            for m, gm in acc:
                rank, ker, wnz = analyse_sr(m, gm, 2, sd_u, sd_w, p, g32); assert ker and wnz
                nondeg += rank == 2
            assert nondeg == len(acc) == TABLE_E2[(fam, p)], (fam, p, nondeg, len(acc))
            rc = random_count(2, p, 12)
            print("E2 %s p=%d: non-degenerate singles-rich accidents %d, random %.1f (ratio %.2f)" % (fam, p, nondeg, rc, nondeg / rc), stamp()); sys.stdout.flush()
    red = reduced_two_term(257)
    assert red == {(3, 6): 0, (2, 8): 112, (1, 10): 16, (0, 12): 0}, red
    assert sum(red.values()) == TABLE_E2[("tt", 257)]
    print("E3 reduced conditions (charge, e_1(x) = e_1(1/x) = 0) at p = 257:", red, "= engine", stamp())
    print("ALL CHECKS PASSED")
