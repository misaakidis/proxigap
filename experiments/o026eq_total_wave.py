#!/usr/bin/env python3
r"""O026eq -- THE BANDS AND THE TOTAL WAVE: codewords are the band below the Nyquist frequency n/2, which is the sheet character
chi; the antipode of the code band is the syndrome band (chi C, with C + chi C everything) while the dual code is its mirror (y C);
the ends word is the two edge blocks of the syndrome band; the total wave f = (u + gamma w) V_T has harmonics -1..-M equal to
P_S mod (z^M - x) + gamma L_S, and on a certificate it is codeword times locator with two antipodal gaps of width a   [P] + [T].

Image note (notes/THE_IMAGE_AND_THE_INDUCTION_20260920.md) section 81.  Runtime ~30 s (one engine run: (32,16,3), M = 2, j = 7).
Frequencies are exponents of y on the polygon, mod n; the engine's word is word(y) = n^{-1} sum_l s_l y^{n-1-l}, so syndrome l sits
at frequency n - 1 - l and s_l = sum_y word(y) y^{l+1}.  N = n/2.

 (a) [P]+[T] Bands.  chi y^l = y^{l + n/2}: chi C is the band [n/2, n), C + chi C is everything, C and chi C meet in 0 (the 32 x 32
     matrix of the monomials y^l, l < 16, and chi y^l has full rank mod q).  sum_y y^a y^b = 0 unless a + b = 0 mod n, so the dual
     code is the band [1, n/2] = y C: the antipode of the code band is the Hermitian complement, its mirror is the bilinear dual.
 (b) [P]+[T] The two words in frequency, M = 2, 4, 8, all 32 twists: the ends word is supported exactly on the two edge blocks
     [n/2, n/2 + M) and [n - M, n) of the syndrome band, the evaluation word on the whole band [n/2, n).
 (c) [P]+[T] The total wave.  For 200 random (T, gamma) at each of M = 2, 4, 8 (|T| = n/2 - 1 - M): n F_{-(k+1)}[f] is coefficient
     M - 1 - k of P_S mod (z^M - x) + gamma L_S, k < M: section 80's divisibility is the vanishing of the harmonics -1..-M, and the
     extra row of rung M + 1 is the harmonic -(M+1).
 (d) [T] On ALL 55310 rung-3 certificates (M = 2, t = 13, a = 3), pure-syndrome representative of the word: the harmonics 29, 30, 31
     vanish (the certificate) and 13, 14, 15 vanish (degree count, also on 1000 random (T, gamma) where 29..31 do not): the spectrum
     is two antipodal bands of width t separated by two antipodal gaps of width a.  Dark set exactly {13,14,15,29,30,31} on 50259,
     all odd frequencies and 14, 30 dark on the 5005 free ones (the wave is even), and on 46 the further pair {6, 22}: a mirror
     pair about the gap centres 14 and 30 (m -> -4 - m), antipodal because it sits a quarter-turn from them.
     The word agrees with one codeword on the 19 points off T on 100 of 100 sampled certificates and 0 of 100 random (T, gamma).
 (e) [P] The prime.  q - 1 = 9 * 2^17: the polygon is the subgroup of order 32 of the (q-1)-gon F_q^*, the 2-power tower stops at
     mu_{2^17}, the deep holes need mu_64; chi extends to z^{(q-1)/2}, the Legendre symbol.

Nothing here bounds anything at the prize parameters.  The prize is not proved.
"""
import sys, os, random, time
from collections import Counter
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ns1011_squeezed_window as ns
from o026ee_rung_induction import line, certs_at
from o026ec_emergent_symmetry import poly_from_roots

q = 1179649

def rank_mod(rows, q):
    rows = [r[:] for r in rows]; rk = 0
    for c in range(len(rows[0])):
        p = next((i for i in range(rk, len(rows)) if rows[i][c]), None)
        if p is None: continue
        rows[rk], rows[p] = rows[p], rows[rk]; iv = pow(rows[rk][c], q - 2, q); rows[rk] = [v * iv % q for v in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c]: f = rows[i][c]; rows[i] = [(v - f * w) % q for v, w in zip(rows[i], rows[rk])]
        rk += 1
    return rk

if __name__ == "__main__":
    t0 = time.time(); n = 32; h = 16; g = ns.order_n_elt(n, q); z = lambda k: pow(g, k % n, q); inv = lambda v: pow(v, q - 2, q); ninv = inv(n)
    spec = lambda f: [ninv * sum(f[s] * z(-m * s) for s in range(n)) % q for m in range(n)]
    wordv = lambda syn: [sum(syn[l] * ninv * pow(z(s), n - 1 - l, q) for l in range(h)) % q for s in range(n)]
    # (a)
    chi = [pow(z(s), h, q) for s in range(n)]; assert all(c in (1, q - 1) for c in chi)
    mono = [[z(l * s) for s in range(n)] for l in range(h)]; tw = [[chi[s] * z(l * s) % q for s in range(n)] for l in range(h)]
    assert all(tw[l] == [z((l + h) * s) for s in range(n)] for l in range(h)) and rank_mod(mono + tw, q) == n
    assert all((sum(z((a + b) * s) for s in range(n)) % q == 0) == ((a + b) % n != 0) for a in range(n) for b in range(n))
    print(f"(a) chi C = band [16, 32), C + chi C of rank 32; dual code = band [1, 16] = y C  [{time.time()-t0:.0f}s]")
    # (b)
    for M in (2, 4, 8):
        roots = list(range(M - 1))
        for j in range(n):
            _, (su, sw) = line(n, h, M, roots, 1, j, q); Fu = spec(wordv(su)); Fw = spec(wordv(sw))
            assert {m for m in range(n) if Fw[m]} == set(range(h, h + M)) | set(range(n - M, n)), (M, j)
            assert {m for m in range(n) if Fu[m]} == set(range(h, n)), (M, j)
    print(f"(b) ends word = the two edge blocks of the syndrome band, evaluation word = the whole band, M = 2, 4, 8, all j  [{time.time()-t0:.0f}s]")
    # (c)
    rng = random.Random(1)
    for M, j in ((2, 7), (4, 6), (8, 1)):
        roots = list(range(M - 1)); _, (su, sw) = line(n, h, M, roots, 1, j, q); x = z(M // 2); zj = z(j); wu = wordv(su); ww = wordv(sw); ok = 0
        for _ in range(200):
            T = rng.sample(range(n), h - 1 - M); gm = rng.randrange(1, q); V = poly_from_roots(sorted(T), g, q)
            f = [(wu[s] + gm * ww[s]) * sum(c * pow(z(s), i, q) for i, c in enumerate(V)) % q for s in range(n)]; F = spec(f)
            P = poly_from_roots(sorted(T) + roots, g, q); P = P + [0] * (h - len(P)); R = [0] * M
            for k, c in enumerate(P): R[k % M] = (R[k % M] + c * pow(x, k // M, q)) % q
            L = [(P[k] + zj * P[h - M + k]) % q for k in range(M)]
            ok += all(F[n - 1 - k] * n % q == (R[M - 1 - k] + gm * L[M - 1 - k]) % q for k in range(M))
        assert ok == 200, (M, ok)
    print(f"(c) harmonics -1..-M of the total wave = n^-1 (P_S mod (z^M - x) + gamma L_S) on 3 x 200 random (T, gamma)  [{time.time()-t0:.0f}s]")
    # (d)
    gl, (su, sw) = line(n, h, 2, [0], 1, 7, q); (nb, nc), C = certs_at(n, h, 3, q, (su, sw), gl); assert nc == 55310
    wu = np.array(wordv(su), dtype=np.int64); ww = np.array(wordv(sw), dtype=np.int64); pts = np.array([z(s) for s in range(n)], dtype=np.int64)
    Z = np.array([[ninv * z(-m * s) % q for s in range(n)] for m in range(n)], dtype=np.int64)
    def spectra(items):
        Ts = np.array([sorted(T) for T, _ in items], dtype=np.int64); gms = np.array([gm for _, gm in items], dtype=np.int64)[:, None]
        V = np.ones((len(items), n), dtype=np.int64)
        for c in range(Ts.shape[1]): V = V * ((pts[None, :] - pts[Ts[:, c]][:, None]) % q) % q
        f = (wu[None, :] + gms * ww[None, :] % q) % q * V % q
        return np.stack([(f * Z[m][None, :] % q).sum(axis=1) % q for m in range(n)], axis=1)
    items = sorted(C.items(), key=lambda kv: sorted(kv[0])); F = spectra(items); dark = Counter(tuple(np.nonzero(r == 0)[0].tolist()) for r in F)
    base = (13, 14, 15, 29, 30, 31); even = tuple(sorted(set(range(1, n, 2)) | {14, 30}))
    extra = (6, 13, 14, 15, 22, 29, 30, 31)
    assert dict(dark) == {base: 50259, even: 5005, extra: 46}, dark.most_common(4)
    rnd = [(frozenset(rng.sample(range(n), 13)), rng.randrange(1, q)) for _ in range(1000)]; Fr = spectra(rnd)
    assert all((r[[13, 14, 15]] == 0).all() and (r[[29, 30, 31]] != 0).any() for r in Fr)
    def one_codeword(T, gm):
        off = [s for s in range(n) if s not in T]; wd = {s: (int(wu[s]) + gm * int(ww[s])) % q for s in off}; base_ = off[:h]
        for s in off[h:]:
            v = 0
            for a in base_:
                num = den = 1
                for b in base_:
                    if b != a: num = num * (z(s) - z(b)) % q; den = den * (z(a) - z(b)) % q
                v = (v + wd[a] * num * inv(den)) % q
            if v != wd[s]: return False
        return True
    assert sum(one_codeword(T, gm) for T, gm in rng.sample(items, 100)) == 100 and sum(one_codeword(T, gm) for T, gm in rnd[:100]) == 0
    print(f"(d) all {nc} certificates: gaps [13,16) and [29,32); dark set exactly that on {dark[base]}, even wave on {dark[even]}, the pair (6, 22) also dark on {dark[extra]}; one codeword off T on 100/100, random 0/100  [{time.time()-t0:.0f}s]")
    # (e)
    assert q - 1 == 9 * 2 ** 17 and all(pow(pts_, (q - 1) // 2, q) == 1 for pts_ in [z(2 * s) for s in range(n)])
    assert all(pow(z(s), (q - 1) // 2, q) == 1 for s in range(n)) and any(pow(w, (q - 1) // 2, q) == q - 1 for w in range(2, 50))
    print("(e) q - 1 = 9 * 2^17; the polygon consists of squares of F_q (the tower continues above it)")
    print("OK -- the prize is not proved")
