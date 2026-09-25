#!/usr/bin/env python3
r"""O026eb -- THE SUPERPOSITION TEST: what survives when the evaluation word is a superposition of several atoms (folded
syndromes s_i = sum_k w_k x_k^i) with the standard ends word kept.  The certificate equation is linear in the atoms,
    sum_k w_k (P mod (z^M - x_k)) = -gamma (P_low + zeta^j P_top),
so the ROTATION mechanism survives every superposition (free stratum unconditionally, gamma = -sum_k w_k G(x_k)/(G_0 + zeta^j G_m');
pinned stratum iff the G-weighted centroid of the atoms sum_k w_k x_k G(x_k) / sum_k w_k G(x_k) equals the root of unity
zeta^j/G_0 -- the SUPERPOSITION PIN), the REFLECTION mechanism dies (its axis is tied to one atom), a polygon-point atom
(folded point a horizon vertex, deep holes on the polygon) is killed by the locator and gives the degenerate gamma = 0 class
with an exact binomial count, no third mechanism appears, and (K) FAILS: the superposition pin has F_q-only solutions at the
generic rate ~ 1/q per (atom set, block), each an accidental pinned stratum present at one prime and absent at another   [P] + [T] + [M].

Image note (notes/THE_IMAGE_AND_THE_INDUCTION_20260920.md) section 68; core note THE_PHASE_MATRIX section 11.  Runtime ~5 min.
Setting: (32,16,3), M = 2, hole 0, ends word e_0 + zeta^7 e_7 (standard), q = 1179649, hist by (antipodal pairs, |residual|).

 (a) [P]/[T] LINEARITY + ROTATION.  Remainder form with summed atoms holds on every dumped certificate of every line; on every
     clique certificate gamma = -sum_k w_k G(x_k) / (G_0 + zeta^j) exactly (G_7 = 1).  Free stratum = 5005 on every line.
 (b) [T] TWO OR MORE HALF-POINT ATOMS (x_k = zeta^{odd}), unit weights: only the free stratum survives -- zeta,zeta^3: 5005 certs;
     zeta,zeta^17: 5005; zeta,zeta^3 with weights 1,2: 5005; zeta,zeta^3,zeta^5: 5005 + 19.  The 19 are ONE pinned block,
     G(y) = (y^4 - i)(y^2 - i) (a mu_8-coset and a mu_4-coset of the horizon, i = zeta^8), with K = (z-1)(z-zeta^s), s outside
     the block and its antipodes (18) or K = (z-1)^2 (1); it satisfies the superposition pin over C, not only over F_q.
 (c) [T] SUPERPOSITION-PIN CENSUS over all 5005 blocks and all unit-weight atom sets of size 1..4 among the 16 half-points.
     Over C (identities of roots of unity): sizes 1, 2, 3, 4 give 8008, 0, 8, 8 pinned (atom set, block) pairs; every pinned
     block for 3 or 4 atoms is a mu_8-coset plus a mu_4-coset (doubly periodic; 24 of the 8008 one-atom pins are such blocks).
     Over F_q the solutions are the C identities PLUS ACCIDENTS: q = 1179649 has 0, 1, 4, 14 F_q-only solutions by size and
     q = 786433 has 0, 0, 8, 17, against 0.1, 0.5, 2.4, 7.7 / 0.1, 0.8, 3.6, 11.6 expected at the generic rate trials/q.  Every C
     identity holds at both primes.  [M] 60 random integer weight pairs x 5005 blocks x 2 primes: 0 identities, 0 accidents.
 (f) [T] THE ACCIDENT IS A CERTIFICATE.  The two-atom line zeta^15 + zeta^29 has 5024 certificates at q = 1179649 (the 19 of the
     pinned block (1,4,6,10,11,14), which is not doubly periodic and is no identity over C) and 5005 at q = 786433.  On the
     single-atom line the census was identical at two primes (section 57.5); on a superposition it is not.  This is the
     failure mode (K) names, realised on the simplest non-atomic line.
 (d) [T] POLYGON-POINT ATOMS.  Vertex atom zeta^2 alone (deep holes +-zeta): certs = C(30,11) + 3003 = 54630303: every 13-set
     T containing {1,17} is a gamma = 0 certificate (U = 0, W != 0 always), and the 3003 cliques not containing the diameter {1,17}
     have gamma = -G(zeta^2)/(G_0 + zeta^7) != 0; #Bad = 2180 = 1 + #distinct clique gammas.  Two vertices zeta^2, zeta^6:
     C(28,9) + 4290 = 6911190 certs, #Bad 3954.  No certificate has exactly one of the two lifts in T (the pin parity 2 sum b = j - 2
     is unsatisfiable for odd j).  Atom zeta + vertex zeta^2: 22153 = 3003 cliques + the standard line's census restricted to
     T containing {1,17} (672 + 1120 + 1424 + 13932 + 2002): the polygon-point atom is invisible on the sets that contain its lifts.
 (e) [T] Standard line for reference: 55310 certs = {(0,14):448, (2,10):2352, (4,5):528, (4,6):3192, (6,1):4095, (6,2):39690, (7,0):5005}.

Nothing here bounds anything at the prize parameters.  The prize is not proved.
"""
import sys, os, re, subprocess, itertools, cmath, math, random, time
from math import comb
from collections import Counter, defaultdict
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ns1011_squeezed_window as ns
from o026di_dark_phases import Q, poly_from_roots
from o026dj_octave_induction import polymul, polydiv, ev
from o026dl_mirror_identity import canon

n, N, a, M = 32, 16, 3, 2; D = n - N; Dp = D // M; mp = Dp - 1; h = 16; j = mp
g = ns.order_n_elt(n, Q); zj = pow(g, j, Q)

LEAF = r"""
static u64 hist[8][16][2][2][2]; static u64 nonzero_cnt;
static void leaf(uint32_t mask){
  u64 *U=su[TT],*W=sw[TT]; int j,j0=-1;
  for(j=0;j<A;j++){ if(W[j]) {j0=j;break;} }
  if(j0<0){ return; }
  for(j=0;j<A;j++){ if(j==j0) continue; if((U[j]*W[j0])%Q != (U[j0]*W[j])%Q) return; }
  u64 g=(Q-U[j0])%Q*inv(W[j0])%Q;
  ncert++; if(!seen[g]){seen[g]=1;nbad++;}
  uint32_t S=mask|1u; uint32_t rot=((S<<16)|(S>>16))&0xffffffffu; uint32_t A_=S&rot; int pairs=__builtin_popcount(A_)/2; int R=__builtin_popcount(S)-2*pairs;
  int h1=(mask>>1)&1, h17=(mask>>17)&1, gz=(g==0);
  hist[pairs][R][h1][h17][gz]++;
  if(dump){ if(g!=0){ nonzero_cnt++; if(nonzero_cnt%STRIDE==0) printf("C %u %llu\n",mask,(unsigned long long)g);} }
}
"""
_H = 'for(int p=0;p<8;p++)for(int r=0;r<16;r++)for(int a1=0;a1<2;a1++)for(int a2=0;a2<2;a2++)for(int z=0;z<2;z++) if(hist[p][r][a1][a2][z]) printf("H %d %d %d %d %d %llu\\n",p,r,a1,a2,z,(unsigned long long)hist[p][r][a1][a2][z]); memset(hist,0,sizeof hist); nonzero_cnt=0;'
SRC = re.sub(r"static void leaf\(uint32_t mask\)\{.*?\n\}\n", lambda m: LEAF, ns.ENGINE_C, count=1, flags=re.S)   # function replacement: no template escapes
SRC = SRC.replace('printf("L %d %llu %llu\\n",l,(unsigned long long)nbad,(unsigned long long)ncert); fflush(stdout);',
                  _H + ' printf("L %d %llu %llu\\n",l,(unsigned long long)nbad,(unsigned long long)ncert); fflush(stdout);')
assert "hist[pairs]" in SRC and 'printf("H' in SRC

def run_hist(lines, stride):
    """Patched engine: exact (#Bad, #certs), histogram by (pairs, |R|, 1 in T, 17 in T, gamma == 0), strided dump of gamma != 0 certificates."""
    exe = os.path.join(ns._TMP, "supereng_%d" % stride)
    if not os.path.exists(exe):
        s = os.path.join(ns._TMP, "supereng.c"); open(s, "w").write(SRC)
        subprocess.check_call(["gcc", "-O2", "-DNN=%d" % n, "-DKD=%d" % N, "-DA=%d" % a, "-DQ=%dULL" % Q, "-DG=%dULL" % g, "-DSTRIDE=%d" % stride, s, "-o", exe])
    inp = "%d 1\n" % len(lines) + "\n".join(" ".join(str(v % Q) for v in (su + sw)) for su, sw in lines) + "\n"
    out = subprocess.run([exe], input=inp, capture_output=True, text=True).stdout.split("\n")
    res, certs, hists, cur, curh = [], [], [], [], {}
    for ln in out:
        if ln.startswith("C"): _, m, gm = ln.split(); cur.append((int(m), int(gm)))
        elif ln.startswith("H"): p, r, a1, a2, z, c = map(int, ln.split()[1:]); curh[(p, r, a1, a2, z)] = c
        elif ln.startswith("L"): _, l, nb, nc = ln.split(); res.append((int(nb), int(nc))); certs.append(cur); hists.append(curh); cur = []; curh = {}
    return res, certs, hists

fW = [ns.add(x_, ns.mulmono(n, y_, mp)) for x_, y_ in zip(ns.E(n, Dp, 0), ns.E(n, Dp, mp))]
def folded_atoms(exps, weights):
    s = [ns.zero(n // 2) for _ in range(Dp)]
    for e_, wt in zip(exps, weights):
        for i in range(Dp): s[i] = ns.add(s[i], [wt * c for c in ns.mono(n, e_ * i)])
    return s
def line(exps, weights): return ns.reduce_line(ns.exact_line(n, N, M, [0], folded_atoms(exps, weights), fW), g, Q)

def polymod(P, mod):
    P = list(P); d = len(mod) - 1
    for i in range(len(P) - 1, d - 1, -1):
        c = P[i]
        if c:
            for k in range(d + 1): P[i - d + k] = (P[i - d + k] - c * mod[k]) % Q
    return P[:d]
def Gpoly_q(block, gg, q):
    G = [1]
    for b in block: G = [((G[i - 1] if i else 0) - pow(gg, 2 * b, q) * (G[i] if i < len(G) else 0)) % q for i in range(len(G) + 1)]
    return G
def Gpoly(block):                      # G(y) = prod_{b in block} (y - zeta^{2b}), block = antipodal-pair representatives
    G = [1]
    for b in block: G = polymul(G, [(-pow(g, 2 * b, Q)) % Q, 1])
    return G
def classify(T, gm, exps, weights):
    """remainder form with summed atoms; kind in rot-free / rot-pinned / reflection / other; gamma check for rotation."""
    S = set(T) | {0}; P = polymul([Q - 1, 1], poly_from_roots(sorted(T), g)); P = P + [0] * (D - len(P))
    R = [0] * M
    for e_, wt in zip(exps, weights):
        r = polymod(P, [(-pow(g, e_, Q)) % Q, 0, 1]); R = [(R[q] + wt * r[q]) % Q for q in range(M)]
    ends = [(P[q] + zj * P[M * mp + q]) % Q for q in range(M)]
    okR = all((R[q] + gm * ends[q]) % Q == 0 for q in range(M))
    block = [b for b in range(h) if b in S and b + h in S]; G = Gpoly(block); K = polydiv(P, [G[i // 2] if i % 2 == 0 else 0 for i in range(2 * len(G) - 1)])
    while len(K) > 1 and K[-1] == 0: K.pop()
    A_, Rs = canon(S, n); degK = len(K) - 1
    sG = sum(wt * ev(G, pow(g, e_, Q)) for e_, wt in zip(exps, weights)) % Q
    if degK == 0:
        kind = "rot-free"; okg = (gm + sG * pow((G[0] + zj * (G[mp] if len(G) > mp else 0)) % Q, Q - 2, Q)) % Q == 0
    elif degK == 2:
        kind = "rot-pinned"; sxG = sum(wt * pow(g, e_, Q) * ev(G, pow(g, e_, Q)) for e_, wt in zip(exps, weights)) % Q
        okg = (zj * sG - G[0] * sxG) % Q == 0 and (gm * G[0] + sG) % Q == 0
    else:
        okg = None; kind = "reflection" if any(all((cc - s) % n in Rs for s in Rs) for cc in range(n)) else "other"
    return kind, okR, okg, (len(A_) // 2, len(Rs)), tuple(block)

if __name__ == "__main__":
    t0 = time.time()
    cases = [("standard zeta", [1], [1]), ("zeta, zeta^3", [1, 3], [1, 1]), ("zeta, zeta^17", [1, 17], [1, 1]), ("zeta, zeta^3 weights 1,2", [1, 3], [1, 2]),
             ("zeta, zeta^3, zeta^5", [1, 3, 5], [1, 1, 1]), ("zeta + vertex zeta^2", [1, 2], [1, 1]), ("vertex zeta^2", [2], [1]), ("vertices zeta^2, zeta^6", [2, 6], [1, 1])]
    res, certs, hists = run_hist([line(e_, w_) for _, e_, w_ in cases], 20)
    want = {"standard zeta": (6271, 55310, {(0, 14): 448, (2, 10): 2352, (4, 5): 528, (4, 6): 3192, (6, 1): 4095, (6, 2): 39690, (7, 0): 5005}),
            "zeta, zeta^3": (4984, 5005, {(7, 0): 5005}), "zeta, zeta^17": (4568, 5005, {(7, 0): 5005}), "zeta, zeta^3 weights 1,2": (None, 5005, {(7, 0): 5005}),
            "zeta, zeta^3, zeta^5": (4994, 5024, {(6, 1): 1, (6, 2): 18, (7, 0): 5005}),
            "zeta + vertex zeta^2": (4466, 22153, {(2, 10): 672, (4, 6): 1120, (6, 1): 1424, (6, 2): 13932, (7, 0): 5005}),
            "vertex zeta^2": (2180, comb(30, 11) + 3003, None), "vertices zeta^2, zeta^6": (3954, comb(28, 9) + 4290, None)}
    for (name, exps, wts), (nb, nc), C, H in zip(cases, res, certs, hists):
        wb, wc, ws = want[name]; strata = Counter()
        for (p, r, a1, a2, z), cnt in H.items(): strata[(p, r)] += cnt
        assert nc == wc and (wb is None or nb == wb), (name, nb, nc)
        if ws is not None: assert dict(strata) == ws, (name, dict(strata))
        if nc <= 200000: C = ns.run(n, N, a, Q, [line(exps, wts)], dump=True, g=g)[1][0]     # full dump for the small lines
        kinds = Counter(); fails = 0; pinned_blocks = set()
        for m, gm in C:
            T = frozenset(i for i in range(n) if m >> i & 1); kind, okR, okg, st, block = classify(T, gm, exps, wts)
            kinds[kind] += 1; fails += (not okR) or (okg is False)
            if kind == "rot-pinned": pinned_blocks.add(block)
        assert fails == 0, (name, fails)
        gz = sum(cnt for (p, r, a1, a2, z), cnt in H.items() if z); one = sum(cnt for (p, r, a1, a2, z), cnt in H.items() if a1 != a2)
        print(f"{name}: #Bad {nb}, certs {nc}, strata {dict(sorted(strata.items()))}; gamma=0 certs {gz}, exactly-one-lift certs {one}; classified {len(C)}: {dict(kinds)}, remainder/gamma failures {fails}  [{time.time()-t0:.0f}s]")
        if name in ("zeta, zeta^3", "zeta, zeta^17", "zeta, zeta^3 weights 1,2"): assert kinds == {"rot-free": 5005}
        if name == "zeta, zeta^3, zeta^5":
            assert kinds == {"rot-free": 5005, "rot-pinned": 19} and pinned_blocks == {(1, 2, 5, 9, 10, 13)}, (dict(kinds), pinned_blocks)
            i_ = pow(g, 8, Q); assert Gpoly((1, 2, 5, 9, 10, 13)) == polymul([(-i_) % Q, 0, 0, 0, 1], [(-i_) % Q, 0, 1]), "G = (y^4 - i)(y^2 - i)"
            assert H[(6, 2, 1, 1, 0)] == 18 and H[(6, 1, 1, 1, 0)] == 1
        if name == "vertex zeta^2":
            assert gz == comb(30, 11) and one == 0 and H[(7, 0, 0, 0, 0)] == 3003 and H[(7, 0, 1, 1, 1)] == 2002
            x = pow(g, 2, Q); gam = set()
            for blk in itertools.combinations(range(1, h), 6):
                if 1 in blk: continue
                G = Gpoly((0,) + blk); gam.add((-ev(G, x) * pow((G[0] + zj) % Q, Q - 2, Q)) % Q)
            assert 1 + len(gam) == nb, (len(gam), nb)
        if name == "vertices zeta^2, zeta^6": assert gz == comb(28, 9) and one == 0 and sum(cnt for (p, r, a1, a2, z), cnt in H.items() if not z) == 4290
        if name == "zeta + vertex zeta^2":
            assert all(a1 == a2 == 1 for (p, r, a1, a2, z) in H if not (p, r) == (7, 0)) and H[(7, 0, 0, 0, 0)] == 3003
    # (c) superposition-pin census: C identities vs F_q solutions at two primes, all 5005 blocks, unit-weight atom sets of size 1..4
    zc = lambda k: cmath.exp(2j * math.pi * k / n)
    blocks = list(itertools.combinations(range(h), 6)); half = list(range(1, n, 2))
    Gc = np.array([[np.prod([zc(e) - zc(2 * b) for b in B]) for e in half] for B in blocks]); Xc = np.array([zc(e) for e in half])
    tc = np.array([zc(j - 2 * sum(B)) for B in blocks])
    Q2 = 786433; g2 = ns.order_n_elt(n, Q2); primes = ((Q, g), (Q2, g2))
    Gq = {q: np.array([[sum(c * pow(gg, e * k, q) for k, c in enumerate(Gpoly_q(B, gg, q))) % q for e in half] for B in blocks], dtype=object) for q, gg in primes}
    Xq = {q: np.array([pow(gg, e, q) for e in half], dtype=object) for q, gg in primes}
    tq = {q: np.array([pow(gg, (j - 2 * sum(B)) % n, q) for B in blocks], dtype=object) for q, gg in primes}
    def doubly_periodic(B):
        S = set(B) | {b + 16 for b in B}
        q8 = [r for r in range(4) if all((r + 4 * t) in S for t in range(8))]
        rest = [s for s in S if s % 4 not in q8]; q4 = [r for r in range(8) if all((r + 8 * t) in rest for t in range(4))]
        return len(q8) == 1 and len(q4) == 1
    ident = {}; acc = {Q: {}, Q2: {}}; first_acc = None
    for size in (1, 2, 3, 4):
        ni = dp = 0; na = {Q: 0, Q2: 0}
        for sub in itertools.combinations(range(16), size):
            idx = list(sub); den = Gc[:, idx].sum(1); num = (Xc[idx] * Gc[:, idx]).sum(1)
            okc = (np.abs(den) > 1e-9) & (np.abs(num - tc * den) < 1e-7)
            ni += int(okc.sum()); dp += sum(doubly_periodic(blocks[i]) for i in np.nonzero(okc)[0])
            for q, gg in primes:
                nq = (Xq[q][idx] * Gq[q][:, idx]).sum(1); dq = Gq[q][:, idx].sum(1)
                okq = np.array([bool(d % q) and (nu - t * d) % q == 0 for nu, d, t in zip(nq, dq, tq[q])])
                assert not (okc & ~okq).any(), "a C identity failing mod a prime"
                na[q] += int((okq & ~okc).sum())
                if first_acc is None and q == Q and (okq & ~okc).any(): first_acc = (tuple(half[s] for s in sub), blocks[int(np.nonzero(okq & ~okc)[0][0])])
        ident[size] = (ni, dp); acc[Q][size] = na[Q]; acc[Q2][size] = na[Q2]
    assert ident == {1: (8008, 24), 2: (0, 0), 3: (8, 8), 4: (8, 8)}, ident
    assert acc[Q] == {1: 0, 2: 1, 3: 4, 4: 14} and acc[Q2] == {1: 0, 2: 0, 3: 8, 4: 17}, acc
    trials = {size: 5005 * comb(16, size) for size in (1, 2, 3, 4)}
    print(f"(c) superposition pins over C (unit weights, all 5005 blocks): 1 atom 8008, 2 atoms 0, 3 atoms 8, 4 atoms 8 (all doubly periodic for 3, 4 atoms)")
    print(f"    F_q-only accidents by size: q={Q}: {acc[Q]}, q={Q2}: {acc[Q2]}; expected at 1/q: " + ", ".join(f"{trials[s]/Q:.1f}/{trials[s]/Q2:.1f}" for s in (1, 2, 3, 4)) + f"  [{time.time()-t0:.0f}s]")
    # (f) the accident is a certificate stratum at one prime and not at the other
    exps, B = first_acc; assert exps == (15, 29) and B == (1, 4, 6, 10, 11, 14), first_acc
    got = {}
    for q, gg in primes:
        red = ns.reduce_line(ns.exact_line(n, N, M, [0], folded_atoms(list(exps), [1] * len(exps)), fW), gg, q)
        res, cs = ns.run(n, N, a, q, [red], dump=True, g=gg); st = Counter()
        for m, gm in cs[0]:
            S = {i for i in range(n) if m >> i & 1} | {0}; A_, R = canon(S, n); st[(len(A_) // 2, len(R))] += 1
        got[q] = (res[0][1], dict(st))
    assert got[Q] == (5024, {(7, 0): 5005, (6, 2): 18, (6, 1): 1}) and got[Q2] == (5005, {(7, 0): 5005}), got
    print(f"(f) accident line zeta^15 + zeta^29, block {B}: {got[Q][0]} certificates at q={Q} (19 pinned), {got[Q2][0]} at q={Q2} -- the census depends on the prime  [{time.time()-t0:.0f}s]")
    # (c') random integer weights, two atoms, two primes: identities and accidents
    rnd = random.Random(7); nid = nacc = 0
    for _ in range(60):
        e1, e2 = rnd.sample(half, 2); w1, w2 = rnd.randrange(1, 100), rnd.randrange(1, 100)
        for B in blocks:
            for q, gg in primes:
                G_ = Gpoly_q(B, gg, q); ge = lambda e_: sum(c * pow(gg, e_ * i, q) for i, c in enumerate(G_)) % q
                num = (w1 * pow(gg, e1, q) * ge(e1) + w2 * pow(gg, e2, q) * ge(e2)) % q; den = (w1 * ge(e1) + w2 * ge(e2)) % q
                if den and (num - pow(gg, (j - 2 * sum(B)) % n, q) * den) % q == 0:
                    gc1 = np.prod([zc(e1) - zc(2 * b) for b in B]); gc2 = np.prod([zc(e2) - zc(2 * b) for b in B])
                    if abs(w1 * zc(e1) * gc1 + w2 * zc(e2) * gc2 - zc(j - 2 * sum(B)) * (w1 * gc1 + w2 * gc2)) < 1e-7: nid += 1
                    else: nacc += 1
    print(f"(c') 60 random integer weight pairs x 5005 blocks x 2 primes: identities {nid}, F_q-only accidents {nacc}  [{time.time()-t0:.0f}s]")
    assert nid == 0 and nacc == 0
    print("OK -- the prize is not proved")
