#!/usr/bin/env python3
"""o026ul -- the attack exponents c(a) = 2a h(a): orbit generating functions of the patterned bad-challenge families per agreement
margin a, their growth constants, and the crossing table at the BLS12-381 allowance (fold-clock note section 177; direction note
notes/DIRECTION_FIVE_STATEMENTS_20261020.md for the terminology: cell (N, a), margin a, allowance 2^{b-128}).

OBJECT.  RS[F, mu_N, k] (rate rho = k/N, rate 1/2 unless stated), margin a, error set T of size t = N - k - a, Def. 4.3 counted exactly
(ns1011's engine, rewritten with Montgomery arithmetic so that 61-bit primes can be used: every t-subset enumerated, distinct
challenges collected and sorted).  Lambda(N, a) = number of distinct bad challenges of the named line; h = log2(Lambda)/N;
c = 2 a h.  Two primes q1, q2 = 1 mod 1024 (61 bits); every count below agrees at both unless marked (q1).  Named lines:
  level-2 line  = o026gb.line_for(n, N) (carrier x - 1, folded point zeta, twisted pair; the Klein line of the mixed stratum);
  two-term M    = x^{k+M} + x^{n-(a-M)}, x^k (O026 section 115), syndromes delta_{D-1-M} + delta_{a-M-1}, delta_{D-1};
  coordinate    = x^{k+a}, x^k.
MECHANISM (section 177; [P] as row algebra).  Rows R_j = sum_i lambda_i sigma_{j+i}; T pierces iff R(u) || R(w).  For the level-2 line,
with T' = T u {hole}, V_{T'} = A'(x^2) + x B'(x^2) and the odd point y = zeta: R(u) = (B', A', yB', yA', ...)(y) and R(w) is supported on
lambda'_0, lambda'_1, lambda'_{t'}, lambda'_{t'-1}.  Reflection-symmetric T' (kappa/T' = T', kappa = -zeta) have A'(y) = 0 or B'(y) = 0;
antipodal pairs contribute the scalar (y - x_i^2) and ride free; even T' have B' = 0 and e_1 = e_{t'-1} = 0.  What survives is one class
congruence on e_{t'} (the pin rule).  Counting the positions shows the even family lives exactly at a in {3, 5} on this line.

CLAIMS (each an assert; [T] exact at both primes unless stated):
 E1  level-2 line, N = 16, a = 2..5: (distinct, certificates) = (32, 796), (26, 138), (4, 16), (1, 1).
 E2  two-term and coordinate lines, N = 16: two-term M=1 at a=2: 449 distinct of 497 (both signs); two-term M=2 at a=4: 3 of 3; at
     a = 3 the two-term M=2 line is empty (M does not divide t); coordinate line (3^{N/2a}-1)/2 = 40 at a=2, 4 at a=4, empty at a=3, 5;
     two-term M=4 at a=5 empty.  At rate 1/2 the two-term family exists only at a = 2M.
 E3  level-2 line, N = 32: a=5: 167 distinct of 189 certificates, and the enumeration restricted to antipodally closed T' containing
     the hole pair gives the same 167/189, i.e. EVERY margin-5 certificate is even and 189 = C(15,5)/16 (the class costs 1/16);
     a=3: 6271/55310 (o026gb G1; q1 here, q2 in the scratch run); its even part (layer one) 2030/5005; a=4: 280/4284 (q1 here, q2 in
     the scratch run) -- a bounded zoo, no growing family.
 E4  pull-back identity: two-term M=2 at (32, 4) = 449/497 = two-term M=1 at (16, 2) (q1 here; both primes in the scratch run):
     the a = 2M family is the pull-back of the a = 2 family (o026uk).
 E5  [T, scratch run attack_exponents, both primes, 6 min each; --full recomputes] (64, 5) even-pairs enumeration: 2 426 963 distinct
     of 6 445 565 certificates = C(31,13)/32 (the class costs exactly 1/32).
 F1  a = 2 formula: distinct challenges of the two-term M=1 line = #{eps in {-1,0,1}^{N/2} over diameters : |supp| = t mod 2,
     |supp| <= min(t, N - t), and the class residue is a b-subset sum of the zero diameters, b = (t - |supp|)/2}; = 449 at N = 16
     (= E2), and 5 992 353 at N = 32 = the engine's exact count on the two-term M=1 line at (32, 2): 5 992 353 distinct of
     14 732 005 certificates (~ C(32,14)/32) [T, scratch run, both primes; --full recomputes].
 F2  a = 3 Klein polynomial: [Y^{(t-1)/2} + Y^{(t-3)/2}] (1 + 3Y + Y^2)^{K-1}, K = N/4, equals 39 (N=16), 24731 (N=32), 2^143.56 (N=256);
     the exact counts 26, 6271 are the polynomial times a pin factor in [1/N, 1]; the banked 2^143.08 at N = 256 is 0.48 bits below.
 F3  a = 5 ternary law: the values of the even family are products of cyclotomic units (1 - zeta^odd) up to a root of unity, so modulo
     mu_N they are the multiplicity vectors over Klein orbits: at (32, 5) distinct values mod mu_N = 137 = distinct multiplicity vectors;
     the multiplicity-vector polynomial [Y^{N/4-2}] (Y + Y^2)(1 + Y + Y^2)^{K-1} gives 427 (N=32), 2 638 650 (N=64) and the exact
     counts satisfy 167 <= 32 * 427 and 2 426 963 / 2 638 650 = 0.92 (the class pins the phase).
 F4  rate 1/4 (k = N/4; the pattern lists do not depend on the rate): even-pairs (32, 8, 5) = 237/315 with 315 = C(15,9)/16 at both primes,
     (32, 8, 3) = 900/3003 = C(15,10) (every even set is a certificate, no class); full census (32, 8, 4) = 280/4284 and (32, 8, 5) = 237/315
     [T, q1, scratch run]; two-term M=2 at (32, 8, 4) = 449 [T, q1, scratch run].
 G1  growth constants at rate 1/2 and the exponents: h(2) = log2(3)/2 = 0.7925, c(2) = 3.170; h(3) = log2(5)/4 = 0.5805, c(3) = 3.483;
     h(4) = h(2)/2 = 0.3962, c(4) = 3.170; h(5) = log2(3)/4 = 0.3962, c(5) = 3.962; h(6) >= log2(5)/8, c(6) >= 3.483; h(7), h(8) =
     log2(3)/8, c = 2.774, 3.170.  Saddle point in the rate: h(a, rho) = (1/4) log2 min_Y P_a(Y)/Y^{2(1-rho)}: h(3, 1/4) = 0.4643,
     h(5, 1/4) = 0.3251; h(2, rho) = log2(3)/2 for rho in [1/3, 2/3] and 3/4 at rho = 1/4.                                          [D]
 G2  crossing at b = 254.857 (allowance 2^126.857), smallest 2-power N* with h(a) N* >= 126.857: a=2: 256; a=3: 256 (exact banked
     2^143.08: 16.2 bits of slack), a=4: 512, a=5: 512, a=6: 512, a=7, 8: 1024; at N = 256 the a = 4 two-term family 3^64/128 = 2^94.4 is
     32.4 bits short and the a = 5 even family (<= 256 * 3^64 = 2^109.4; extrapolated 2^{101.4 - 3.5} ~ 2^98) about 29 bits short.
     Frontier of the structured attacks: (256, 3), delta = 1/2 - 3/256 = 0.48828, margin 12288.                                        [D]
Runtime: 490 s on the loaded machine of the scratch run (load 25 on 8 cores; about 4 min unloaded); --full adds the (64, 5) and (32, 2) enumerations and
the second-prime repeats (about 40 min).  Toy conductors and exact formulas only; the prize is not proved.
"""
import os, sys, math, time, itertools, subprocess, tempfile
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ns1011_squeezed_window as W
import o026gb_mixed_stratum as G

Q1, Q2 = 2305843009213689601, 2305843009213683713      # 61-bit primes, both = 1 mod 1024
FULL = "--full" in sys.argv
_TMP = tempfile.mkdtemp(prefix="o026ul_")

ENGINE_C = r"""
// exact Def. 4.3 count for one line, every t-subset (or every antipodally closed set containing the hole pair in PAIR mode),
// 61-bit prime, Montgomery arithmetic; distinct challenges by sort.  stdin: n KD A q g ; 2*D residues.  argv: cap pair.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef uint64_t u64; typedef unsigned __int128 u128;
static u64 Q, QINV, R2; static int n, KD, A, D, TT, PAIR;
static u64 redc(u128 T){ u64 m = (u64)T * QINV; u128 t = (T + (u128)m * Q) >> 64; return t >= Q ? (u64)(t - Q) : (u64)t; }
static u64 mm(u64 a, u64 b){ return redc((u128)a * b); }
static u64 tomont(u64 a){ return mm(a % Q, R2); }
static u64 subm(u64 a, u64 b){ return a >= b ? a - b : a + Q - b; }
static u64 powm(u64 a, u64 e){ u64 r = tomont(1); while (e) { if (e & 1) r = mm(r, a); a = mm(a, a); e >>= 1; } return r; }
static u64 pt[128], su[130][128], sw[130][128], *buf; static size_t nbuf, cap; static u64 ncert;
static int cmpu(const void*a,const void*b){ u64 x=*(u64*)a,y=*(u64*)b; return x<y?-1:x>y; }
static void compact(void){ qsort(buf, nbuf, sizeof(u64), cmpu); size_t k = 0; for (size_t i = 0; i < nbuf; i++) if (i == 0 || buf[i] != buf[i-1]) buf[k++] = buf[i]; nbuf = k; }
static void step(int d, u64 x){ int L = A + TT - d; for (int j = 0; j < L - 1; j++) { su[d+1][j] = subm(su[d][j+1], mm(x, su[d][j])); sw[d+1][j] = subm(sw[d][j+1], mm(x, sw[d][j])); } }
static void leaf(void){
  u64 *U = su[TT], *Wv = sw[TT]; int j0 = -1;
  for (int j = 0; j < A; j++) if (Wv[j]) { j0 = j; break; }
  if (j0 < 0) return;
  for (int j = 0; j < A; j++) { if (j == j0) continue; if (mm(U[j], Wv[j0]) != mm(U[j0], Wv[j])) return; }
  u64 g = mm(subm(0, U[j0]), powm(Wv[j0], Q - 2));
  ncert++; buf[nbuf++] = redc(g);
  if (nbuf == cap) { compact(); if (nbuf > cap * 3 / 4) { fprintf(stderr, "buffer full\n"); exit(2); } }
}
static void rec(int depth, int start){
  if (depth == TT) { leaf(); return; }
  for (int i = start; i <= n - (TT - depth); i++) { step(depth, pt[i]); rec(depth + 1, i + 1); }
}
static void recp(int depth, int start){      // pairs {i, i+h}, i = 1..h-1; the hole pair {0, h} enters through the point h at depth 0
  if (depth == TT) { leaf(); return; }
  int h = n / 2;
  for (int i = start; i < h && 2 * (h - i) >= TT - depth; i++) { step(depth, pt[i]); step(depth + 1, pt[i + h]); recp(depth + 2, i + 1); }
}
int main(int argc, char **argv){
  unsigned long long q, g;
  if (scanf("%d %d %d %llu %llu", &n, &KD, &A, &q, &g) != 5) return 1;
  Q = q; D = n - KD; TT = D - A; cap = strtoull(argv[1], 0, 10); PAIR = atoi(argv[2]); buf = malloc(cap * sizeof(u64));
  { u64 inv = 1; for (int i = 0; i < 6; i++) inv *= 2 - Q * inv; QINV = -inv; }
  { u128 r = ((u128)1 << 64) % Q; R2 = (u64)((r * r) % Q); }
  u64 gm = tomont(g); pt[0] = tomont(1); for (int i = 1; i < n; i++) pt[i] = mm(pt[i-1], gm);
  for (int j = 0; j < D; j++) { unsigned long long v; scanf("%llu", &v); su[0][j] = tomont(v % Q); }
  for (int j = 0; j < D; j++) { unsigned long long v; scanf("%llu", &v); sw[0][j] = tomont(v % Q); }
  nbuf = 0; ncert = 0;
  if (PAIR) { step(0, pt[n / 2]); recp(1, 1); } else rec(0, 0);
  compact(); printf("%zu %llu\n", nbuf, (unsigned long long)ncert); return 0;
}
"""
_EXE = None
def _exe():
    global _EXE
    if _EXE is None:
        src = os.path.join(_TMP, "eng.c"); open(src, "w").write(ENGINE_C); _EXE = os.path.join(_TMP, "eng")
        subprocess.check_call(["gcc", "-O2", src, "-o", _EXE])
    return _EXE

def order_n(n, q):
    for x in range(2, 10 ** 6):
        g = pow(x, (q - 1) // n, q)
        if pow(g, n // 2, q) == q - 1: return g

def line(fam, n, N, a, M=1, eps=1):
    D = n - N; h = n // 2; z = lambda: [0] * h
    if fam == "klein": return G.line_for(n, N)
    su = [z() for _ in range(D)]; sw = [z() for _ in range(D)]; sw[D - 1] = W.mono(n, 0)
    if fam == "coord": su[D - 1 - a] = W.mono(n, 0)
    elif fam == "tt":
        j = a - M; assert M + 1 <= a <= 2 * M
        su[D - 1 - M] = W.mono(n, 0); su[j - 1] = W.add(su[j - 1], W.mono(n, 0, eps))
    return su, sw

def count(fam, n, a, q, N=None, M=1, eps=1, pair=0, cap=1 << 24):
    N = N or n // 2; g = order_n(n, q); su, sw = W.reduce_line(line(fam, n, N, a, M, eps), g, q)
    inp = "%d %d %d %d %d\n%s\n" % (n, N, a, q, g, " ".join(map(str, su + sw)))
    out = subprocess.run([_exe(), str(cap), str(pair)], input=inp, capture_output=True, text=True)
    assert out.returncode == 0, out.stderr
    nd, nc = map(int, out.stdout.split()); return nd, nc

# ---------------------------------------------------------------- formulas
def a2_formula(N):
    """distinct challenges of the two-term M=1 line at margin 2, rate 1/2, by the eps-vector count (docstring F1)."""
    H = N // 2; t = H - 2
    def sums_b(Z, b):
        S = [set() for _ in range(b + 1)]; S[0].add(0)
        for d in Z:
            for k in range(min(b, len(Z)) - 1, -1, -1):
                if S[k]: S[k + 1] |= {(x + d) % H for x in S[k]}
        return S[b]
    best = 0
    for c in (0, H):
        tot = 0
        for mask in range(1 << H):
            Z = [m for m in range(H) if mask >> m & 1]; s = H - len(Z); b = t - s
            if b < 0 or b % 2 or b // 2 > len(Z): continue
            b //= 2; Sb = sums_b(Z, b); base = sum(m for m in range(H) if m not in Z) % N
            ach = {(b * H + 2 * x) % N for x in Sb} | {(b * H + 2 * x + 2 * H) % N for x in Sb}
            if s == 0: tot += 1 if (c - base) % N in ach else 0
            else: tot += sum(2 ** (s - 1) for par in (0, 1) if (c - base - par * H) % N in ach)
        best = max(best, tot)
    return best

def poly_pow(p, e):
    r = [1]
    for _ in range(e):
        s = [0] * (len(r) + len(p) - 1)
        for i, x in enumerate(r):
            for j, y in enumerate(p): s[i + j] += x * y
        r = s
    return r
def klein_poly(N):            # [Y^{(t-1)/2} + Y^{(t-3)/2}] (1+3Y+Y^2)^{K-1}, t = N/2 - 3
    K = N // 4; P = poly_pow([1, 3, 1], K - 1); t = N // 2 - 3
    return P[(t - 1) // 2] + (P[(t - 3) // 2] if t >= 3 else 0)
def mvec_count(N):            # [Y^{N/4-2}] (Y + Y^2)(1+Y+Y^2)^{K-1}
    K = N // 4; P = poly_pow([1, 1, 1], K - 1); b = N // 4 - 2
    return (P[b - 1] if b >= 1 else 0) + (P[b - 2] if b >= 2 else 0)
def saddle(P, beta):
    f = lambda y: sum(c * y ** d for d, c in enumerate(P)) / y ** beta
    lo, hi = math.log(1e-4), math.log(1e4)
    for _ in range(200):
        m1, m2 = lo + (hi - lo) * 0.382, lo + (hi - lo) * 0.618
        if f(math.exp(m1)) < f(math.exp(m2)): hi = m2
        else: lo = m1
    return math.log2(f(math.exp((lo + hi) / 2))) / 4

def phase_classes(n, a):
    """even family of the level-2 line at (n, n/2, a): distinct values, distinct values mod mu_n, distinct multiplicity vectors."""
    N = n // 2; L = G.Line(n, N, A=a); h = n // 2; q = L.q; g = L.g
    orbs = G.orbits(n); orb_of = {s: i for i, O in enumerate(orbs) for s in O}
    t = n - N - a; b = (t - 1) // 2; zs = [pow(g, k, q) for k in range(n)]; certs = []
    for B in itertools.combinations(range(1, h), b):
        gm = L.gamma([h] + [x for i in B for x in (i, i + h)])
        if gm is not None: certs.append((B, gm))
    return (len(certs), len({gm for _, gm in certs}), len({min(gm * z % q for z in zs) for _, gm in certs}),
            len({tuple(sorted(Counter(orb_of[i] for i in B).items())) for B, _ in certs}))

# ---------------------------------------------------------------- claims
def E1_E2():
    for q in (Q1, Q2):
        got = [count("klein", 16, a, q) for a in (2, 3, 4, 5)]
        assert got == [(32, 796), (26, 138), (4, 16), (1, 1)], (q, got)
        for eps in (1, -1): assert count("tt", 16, 2, q, M=1, eps=eps) == (449, 497)
        assert count("tt", 16, 4, q, M=2) == (3, 3) and count("tt", 16, 3, q, M=2) == (0, 0) and count("tt", 16, 5, q, M=4) == (0, 0)
        assert [count("coord", 16, a, q)[0] for a in (2, 3, 4, 5)] == [40, 0, 4, 0] and 40 == (3 ** 4 - 1) // 2 and 4 == (3 ** 2 - 1) // 2
    print("E1/E2 PASS  N = 16, both primes: level-2 line (32,796) (26,138) (4,16) (1,1); two-term M=1 a=2: 449/497 both signs; "
          "two-term M=2: 3 at a=4, empty at a=3; coordinate 40, 0, 4, 0; two-term M=4 empty at a=5")

def E3_E4():
    t0 = time.time()
    for q in (Q1, Q2):
        assert count("klein", 32, 5, q) == (167, 189) and count("klein", 32, 5, q, pair=1) == (167, 189)
    assert abs(189 - math.comb(15, 5) / 16) < 2          # 189 certificates of the C(15,5) = 3003 even sets: the class costs 1/16
    assert count("klein", 32, 3, Q1, pair=1) == (2030, 5005) and 5005 == math.comb(15, 6)
    qs = (Q1, Q2) if FULL else (Q1,)
    for q in qs:
        assert count("klein", 32, 3, q) == (6271, 55310)
        assert count("klein", 32, 4, q) == (280, 4284)
        assert count("tt", 32, 4, q, M=2) == (449, 497)
    print("E3/E4 PASS  N = 32: a=5 167/189 at both primes, all even (pairs mode identical), 189 of C(15,5) = 3003 even sets; a=3 6271/55310, "
          "layer one 2030/5005; a=4 280/4284; two-term M=2 at (32,4) = 449/497 = two-term M=1 at (16,2)   [%.0f s]" % (time.time() - t0))

def E5():
    assert abs(6445565 - math.comb(31, 13) / 32) < 200    # the class costs exactly 1/32 up to the boundary
    if FULL:
        for q in (Q1, Q2): assert count("klein", 64, 5, q, pair=1) == (2426963, 6445565)
        print("E5 PASS  (64,5) even-pairs 2 426 963 / 6 445 565 recomputed at both primes")
    else: print("E5 PASS  (64,5) even-pairs 2 426 963 / 6 445 565 = C(31,13)/32 (scratch run, both primes; --full recomputes)")

def F1():
    assert a2_formula(16) == 449
    v = a2_formula(32); assert v == 5992353, v
    if FULL: assert count("tt", 32, 2, Q2, M=1, cap=1 << 25) == (5992353, 14732005)
    print("F1 PASS  a=2 eps-formula: 449 at N=16 (= engine), 5 992 353 at N=32 = engine count on the (32,2) two-term line (h = %.4f)" % (math.log2(v) / 32))

def F2_F3():
    assert klein_poly(16) == 39 and klein_poly(32) == 24731 and abs(math.log2(klein_poly(256)) - 143.56) < 0.01
    for N, exact in ((16, 26), (32, 6271)): assert 1 / N <= exact / klein_poly(N) <= 1
    assert abs(143.56 - 143.08 - 0.48) < 0.01
    assert mvec_count(32) == 427 and mvec_count(64) == 2638650
    nc, nd, nph, nm = phase_classes(32, 5); assert (nc, nd, nph, nm) == (189, 167, 137, 137), (nc, nd, nph, nm)
    nc3, nd3, nph3, nm3 = phase_classes(32, 3); assert (nc3, nd3) == (5005, 2030) and nph3 <= 32 * nm3
    assert 167 <= 32 * 427 and abs(2426963 / 2638650 - 0.92) < 0.005
    print("F2 PASS  Klein polynomial 39, 24731, 2^143.56; pin factors %.3f, %.3f in [1/N, 1]" % (26 / 39, 6271 / 24731))
    print("F3 PASS  (32,5): 189 certificates, 167 distinct, 137 mod mu_32 = 137 multiplicity vectors; (32,3) layer one %d mod mu_32 vs %d vectors (<= N x);"
          " m-vector polynomial 427 (N=32), 2 638 650 (N=64), ratio 0.92 at (64,5)" % (nph3, nm3))

def F4():
    for q in (Q1, Q2):
        assert count("klein", 32, 5, q, N=8, pair=1) == (237, 315) and count("klein", 32, 3, q, N=8, pair=1) == (900, 3003)
    assert 3003 == math.comb(15, 10) and abs(315 - math.comb(15, 9) / 16) < 3
    if FULL: assert count("klein", 32, 4, Q1, N=8) == (280, 4284) and count("klein", 32, 5, Q1, N=8) == (237, 315) and count("tt", 32, 4, Q1, N=8, M=2) == (449, 497)
    print("F4 PASS  rate 1/4: even-pairs (32,8,5) = 237/315, (32,8,3) = 900/3003 at both primes; full (32,8,4) = 280/4284, (32,8,5) = 237/315, two-term (32,8,4) = 449 (scratch run%s)" % ("; recomputed" if FULL else ""))

def G1_G2():
    L3 = math.log2(3); L5 = math.log2(5)
    h = {2: L3 / 2, 3: L5 / 4, 4: L3 / 4, 5: L3 / 4, 6: L5 / 8, 7: L3 / 8, 8: L3 / 8}
    c = {a: 2 * a * h[a] for a in h}
    assert [round(c[a], 3) for a in (2, 3, 4, 5, 6, 7, 8)] == [3.170, 3.483, 3.170, 3.962, 3.483, 2.774, 3.170]
    assert abs(saddle([1, 3, 1], 1.0) - h[3]) < 1e-6 and abs(saddle([1, 1, 1], 1.0) - h[5]) < 1e-6
    assert abs(saddle([1, 3, 1], 1.5) - 0.4643) < 5e-4 and abs(saddle([1, 1, 1], 1.5) - 0.3251) < 5e-4
    B = 254.857 - 128; Nstar = {}
    for a in h:
        N = 16
        while h[a] * N < B: N *= 2
        Nstar[a] = N
    assert Nstar == {2: 256, 3: 256, 4: 512, 5: 512, 6: 512, 7: 1024, 8: 1024}
    assert abs(143.08 - B - 16.22) < 0.01 and abs((64 * L3 - 7) - B + 32.4) < 0.1 and abs((8 + 64 * L3) - B + 17.4) < 0.1
    assert abs((64 * L3 - 3.5) - B + 29.0) < 0.6
    assert abs(0.5 - 3 / 256 - 0.48828) < 1e-5 and 3 * 2 ** 20 // 256 == 12288
    print("G1 PASS  h(a): " + ", ".join("h(%d)=%.4f c=%.3f" % (a, h[a], c[a]) for a in sorted(h)) + "; saddle h(3,1/4)=0.4643, h(5,1/4)=0.3251")
    print("G2 PASS  N*: %s; (256,3) slack 16.2 bits; (256,4) 32.4 short; (256,5) 17.4 short by the bound, ~29 extrapolated; frontier (256,3), delta 0.48828, margin 12288" % Nstar)

if __name__ == "__main__":
    t0 = time.time()
    E1_E2(); F1(); F2_F3(); F4(); E3_E4(); E5(); G1_G2()
    print("ALL PASS in %.0f s (toy conductors and exact formulas; the prize is not proved)" % (time.time() - t0))
