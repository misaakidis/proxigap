#!/usr/bin/env python3
"""o026vc -- the charge bound for pull-back lines (round note section 205): on the singles-rich stratum at most one apolarity condition is
independent of p, it is the class congruence sigma_T(0) = kappa, and (for generic G) it is present exactly for the record-row pattern.

OBJECT.  Pull-back line u(x^M), w(x^M) from a downstairs line (U, W) with redundancy D, margin a, t' = D - a; error set T = full fibres G
(g of them) + partial points H (d_H = M(t' - g)); bad iff every polyphase component of P_H = prod_{x in H}(z - x) is apolar to the contracted
pencil sigma_G o (F_U + gamma F_W) for one gamma (polyphase-apolar lemma).  Component 0 carries the two unit coefficients P_{d_H} = 1 and
P_0 = +-prod x; every interior coefficient is a non-constant polynomial in the choice of points.  A condition is a CHARGE if it is independent
of p (an identity between roots of unity).

CLAIMS (each an assert):
 C1 [P, checked by brute force]  generic-G model (downstairs syndromes 0 / root of unity / generic; sigma_G with unit end coefficients and
    generic interior ones): over all support patterns with D = 4..7, every admissible (a, g) (2 <= a <= D/2, t' - g > a) and W with at most
    two nonzero entries -- 984 879 patterns -- at most one unit-type row exists (so at most one charge), and a charge exists iff some row
    l < a has U and W zero on (l, l + t'), W zero at both ends and U a root of unity at both ends (the record-row pattern): 351 patterns,
    0 mismatches.
 C2 [T, exhaustive at 16 -> 32, margin 4, modulo 257]  the two-term line with one extra downstairs U-syndrome zeta^3: outside the charge window
    (position 7) the non-degenerate singles-rich accidents stay at the charged count 128 (10.3 x the random 12.4; the charge predicts ~ p/32);
    inside it (position 3) they drop to 16 (1.29 x random).  (Characteristic zero, from the scratch run k16 at a prime near 2^24: no
    singles-rich bad sets for either line, so every singles-rich bad set modulo 257 is an accident.)
Runtime: 61 s CPU single core (75 s wall at load 13 on 8 cores), 33 MB.  The prize is not proved.
"""
import os, sys, math, itertools, collections, time
HERE = os.path.dirname(os.path.abspath(__file__))
for d in (HERE, "/home/marios/source/proxigap/experiments"):
    if os.path.exists(os.path.join(d, "ns1011_squeezed_window.py")): sys.path.insert(0, d); break
import ns1011_squeezed_window as W

# ---------------------------------------------------------------- C1: the generic-G support-pattern model
def contracted_class(pattern, D, g):
    out = []
    for m in range(D - g):
        terms = [(c, pattern[m + c]) for c in range(g + 1) if pattern[m + c] != 0]
        if not terms: out.append(0)
        elif len(terms) == 1 and terms[0][1] == 'u' and terms[0][0] in (0, g): out.append('u')
        else: out.append('n')
    return out

def charge_count(pU, pW, D, a, g):
    """unit-type rows of component 0 (support in the end columns {0, K}, unit entries); charges = those that constrain the sign cube."""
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
    return min(raw, 1), raw, len(rows)

def record_row_pattern(pU, pW, D, a):
    t1 = D - a
    return any(all(pU[j] == 0 and pW[j] == 0 for j in range(l + 1, l + t1)) and pW[l] == 0 and pW[l + t1] == 0 and pU[l] == 'u' and pU[l + t1] == 'u'
               for l in range(a))

def C1(Dmax=7):
    tot = mx = raw_max = rows_max = att = mis = 0
    for D in range(4, Dmax + 1):
        for a in range(2, D // 2 + 1):
            for g in range(0, D - 2 * a):
                for pU in itertools.product((0, 'u', 'n'), repeat=D):
                    for nW in range(3):
                        for posW in itertools.combinations(range(D), nW):
                            for vals in itertools.product(('u', 'n'), repeat=nW):
                                pW = [0] * D
                                for j, v in zip(posW, vals): pW[j] = v
                                ch, raw, nrows = charge_count(pU, pW, D, a, g); tot += 1
                                mx = max(mx, ch); raw_max = max(raw_max, raw); rows_max = max(rows_max, nrows); att += ch
                                mis += (ch == 1) != record_row_pattern(pU, pW, D, a)
    return tot, mx, raw_max, att, mis, rows_max

# ---------------------------------------------------------------- C2: engine test at 16 -> 32
class Cyc:
    def __init__(self, N): self.N = N; self.h = N // 2
    def mono(self, e, c=1):
        v = [0] * self.h; e %= self.N
        if e >= self.h: v[e - self.h] = -c
        else: v[e] = c
        return v
    def add(self, a, b): return [x + y for x, y in zip(a, b)]
C32, C16 = Cyc(32), Cyc(16)
def to32(v):
    out = [0] * 16
    for i, c in enumerate(v):
        if c: out = C32.add(out, C32.mono(2 * i, c))
    return out
def two_term_plus(pos):
    D = 8; su = [[0] * 8 for _ in range(D)]; sw = [[0] * 8 for _ in range(D)]; sw[D - 1] = C16.mono(0)
    su[D - 2] = C16.mono(0); su[0] = C16.add(su[0], C16.mono(0)); su[pos] = C16.add(su[pos], C16.mono(3))
    return su, sw
def up_line(su, sw):
    f = lambda s: [[2 * c for c in to32(s[(j - 1) // 2])] if j % 2 == 1 else [0] * 16 for j in range(16)]
    return f(su), f(sw)
POP16 = [bin(i).count("1") for i in range(1 << 16)]
def fibres(mask): lo, hi = mask & 0xFFFF, mask >> 16; return lo & hi, lo ^ hi
def evalp(v, w, p): return sum(c * pow(w, i, p) for i, c in enumerate(v)) % p
def contracted_rank(mask, gam, a, sd_u, sd_w, p, g32):
    full, half = fibres(mask); Gf = [f for f in range(16) if full >> f & 1]; h = POP16[half]; gsz = len(Gf); w16 = g32 * g32 % p
    sig = [1]
    for f in Gf:
        y = pow(w16, f, p); new = [0] * (len(sig) + 1)
        for k, c in enumerate(sig): new[k + 1] = (new[k + 1] + c) % p; new[k] = (new[k] - y * c) % p
        sig = new
    D = 8; sdu = [evalp(x, w16, p) for x in sd_u]; sdw = [evalp(x, w16, p) for x in sd_w]
    cu = [sum(sig[c] * sdu[m + c] for c in range(len(sig))) % p for m in range(D - gsz)]
    cw = [sum(sig[c] * sdw[m + c] for c in range(len(sig))) % p for m in range(D - gsz)]
    hh = h // 2; Mx = [[(cu[l + c] + gam * cw[l + c]) % p for c in range(hh + 1)] for l in range(a)]; rank = 0
    for c in range(hh + 1):
        piv = next((r for r in range(rank, a) if Mx[r][c]), None)
        if piv is None: continue
        Mx[rank], Mx[piv] = Mx[piv], Mx[rank]; inv = pow(Mx[rank][c], p - 2, p); Mx[rank] = [v * inv % p for v in Mx[rank]]
        for r in range(a):
            if r != rank and Mx[r][c]: fct = Mx[r][c]; Mx[r] = [(x - fct * y) % p for x, y in zip(Mx[r], Mx[rank])]
        rank += 1
    return rank
def random_count(a, p, t):
    return sum(math.comb(16, (t - h) // 2) * math.comb(16 - (t - h) // 2, h) * 2 ** h for h in range(2 * a + 2, t + 1, 2)) / p ** (2 * a - 1)
def C2(pos, p=257, a=2):
    sd_u, sd_w = two_term_plus(pos); up = up_line(sd_u, sd_w); g32 = W.order_n_elt(32, p); su, sw = W.reduce_line(up, g32, p)
    res, certs = W.run(32, 16, 2 * a, p, [(su, sw)], dump=True, g=g32)
    sr = [(m, gm) for m, gm in certs[0] if POP16[fibres(m)[1]] > 2 * a]
    nd = sum(1 for m, gm in sr if contracted_rank(m, gm, a, sd_u, sd_w, p, g32) == a)
    return len(sr), nd, random_count(a, p, 16 - 2 * a)

if __name__ == "__main__":
    t0 = time.time(); stamp = lambda: "%.0fs" % (time.time() - t0)
    c1 = C1(); assert c1[:5] == (984879, 1, 1, 351, 0) and c1[5] <= 2, c1
    print("C1: %d support patterns; at most %d charge (unit-type charge rows <= %d; unit-type rows of any kind <= %d); %d patterns with a charge; "
          "%d mismatches with the record-row pattern" % (c1[0], c1[1], c1[2], c1[5], c1[3], c1[4]), stamp()); sys.stdout.flush()
    out_sr, out_nd, rc = C2(7); assert out_nd == 128, (out_sr, out_nd)
    print("C2: extra U-syndrome outside the window (position 7): singles-rich accidents %d, non-degenerate %d, random %.1f (ratio %.2f; p/32 = %.1f)"
          % (out_sr, out_nd, rc, out_nd / rc, 257 / 32), stamp()); sys.stdout.flush()
    in_sr, in_nd, rc = C2(3); assert in_nd == 16, (in_sr, in_nd)
    print("C2: extra U-syndrome inside the window (position 3): singles-rich accidents %d, non-degenerate %d, random %.1f (ratio %.2f)"
          % (in_sr, in_nd, rc, in_nd / rc), stamp())
    print("ALL CHECKS PASSED")
