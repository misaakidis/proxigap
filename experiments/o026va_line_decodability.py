#!/usr/bin/env python3
"""o026va_line_decodability.py -- line decodability for Reed-Solomon codes on mu_N: the two-challenge lemma, the collinear-cluster bound,
the non-collinearity criterion, and the split of the characteristic-zero families into owned (list-type) and separated ones
(round note section 192; lane L draft DRAFT_s_ld.md).

OBJECT.  RS[F_P, mu_N, k], P = 2305843009213689601 (= 1 mod 128; the field stands in for characteristic zero, as in o026gb),
parity-check columns nu(x) = (1, x, ..., x^{D-1}), D = N - k, margin a, t = D - a.  Window R_j(s; T) = sum_m (-1)^m e_m(T) s_{j+t-m},
j < a.  T is bad iff rank[R(u); R(w)] = 1 and R(w) != 0, with challenge gamma = -R(u)_j/R(w)_j.  A pair (c_0, c_1) at joint distance
t + s is a set E, |E| = t + s, on which both syndromes decompose (both windows of size |E| vanish); E is minimal if no (t+s-1)-subset is.
A bad challenge is owned if its error set lies in such an E with s <= a - 1, otherwise separated.

CLAIMS (each an assert):
 L1 [P, checked]  two-challenge lemma: bad T, T' with distinct challenges and |T u T'| <= t + a - 1  =>  T u T' is jointly decodable.
     Checked on every such pair: 1044 (Klein line, (16, 2)), 414 (Klein, (16, 3)), 21 + 15 + 3 (constructed lines); 0 elsewhere.
 L2 [P, checked]  cluster bound: a minimal E at s owns at most floor((t+s)/s) challenges, namely the values of the ratio map
     rho = -eps_0/eps_1 on E with fibre >= s; checked on every minimal E, and owned = number of s-heavy ratio values on three
     constructed lines (7, 6, 3).
 L3 [P, checked]  three challenges: Delta = sum_cyc (g2 - g3) e_{g1} lies in C, with support inside the union of the supports of the
     e_{g_i} and containing their private points (points in exactly one support); Delta != 0 => wt(Delta) >= t + a + 1; Delta = 0 (collinear) among separated challenges only with |T1 u T2 u T3| >= t + a.
     Two-term line (16, 2): 200 sampled separated triples (seeded), all Delta != 0, min wt 10 >= t + a + 1 = 9; coordinate line:
     60 triples, 2 collinear (union >= t + a), the rest min wt 10.
 L4 [T]  the split at N = 16 (exhaustive over error sets):
     coordinate line (c1, c2) = (2, 6) (minor D_{1,4}): 296 bad sets, 20 challenges, no joint decoding, 20 separated;
     two-term line M = 1 (pairing family): 497 bad sets, 449 challenges, no joint decoding, 449 separated;
     level-2 (Klein) line, a = 2: 796 bad sets, 32 challenges, 67 minimal joint decodings at s = 1 (at most 4 owned each), 32 owned, 0 separated;
     level-2 (Klein) line, a = 3: 138 bad sets, 26 challenges, 67 minimal joint decodings at s = 2 (at most 3 owned each), 26 owned, 0 separated.
 L5 [T]  the split at N = 32 (seeded samples): Klein line (32, 3): 150 certificates, 139 challenges, every one owned at s = 2 and none at
     s = 1; two-term line (32, 2), eps = +1 and -1: 150 certificates each, 150 challenges each, every one separated.
 L6 [T]  Klein fibres at (32, 3), first 60 certificates: 523 (certificate, owner) pairs, all with E \\ T inside the fibre of rho at
     gamma_T; fibre sizes 2 (359), 3 (32), 4 (132).
Runtime: about 40 s on one core, about 16 MB.  The prize is not proved.
"""
import itertools, random, sys, os, time
from collections import defaultdict, Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import o026gb_mixed_stratum as GB

P = 2305843009213689601
inv = lambda x: pow(x, P - 2, P)

class Field:
    def __init__(self, N):
        self.N = N
        g = 2
        while True:
            w = pow(g, (P - 1) // N, P)
            if pow(w, N // 2, P) == P - 1: break
            g += 1
        self.om = w; self.pts = [pow(w, s, P) for s in range(N)]
    def red(self, v): return sum(c * pow(self.om, i, P) for i, c in enumerate(v)) % P
    def esym(self, T):
        e = [1]
        for s in T:
            x = self.pts[s]; new = e + [0]
            for m in range(len(e), 0, -1): new[m] = (new[m] + x * e[m - 1]) % P
            e = new
        return e
    def window(self, s, T, a, e=None):
        t = len(T); e = e or self.esym(T); D = len(s)
        return [sum((-1) ** m * e[m] * s[j + t - m] for m in range(t + 1) if 0 <= j + t - m < D) % P for j in range(a)]
    def challenge(self, su, sw, T, a):
        e = self.esym(T); Ru = self.window(su, T, a, e); Rw = self.window(sw, T, a, e)
        if not any(Rw): return None
        j0 = next(j for j in range(a) if Rw[j]); g = (-Ru[j0] * inv(Rw[j0])) % P
        return g if all((Ru[j] + g * Rw[j]) % P == 0 for j in range(a)) else None
    def jointly_close(self, su, sw, E):
        ae = len(su) - len(E)
        return ae <= 0 or (not any(self.window(su, E, ae)) and not any(self.window(sw, E, ae)))
    def solve_on(self, T, s):
        t = len(T); A = [[pow(self.pts[x], i, P) for x in T] + [s[i] % P] for i in range(t)]
        for c in range(t):
            piv = next(r for r in range(c, t) if A[r][c]); A[c], A[piv] = A[piv], A[c]
            ivp = inv(A[c][c]); A[c] = [v * ivp % P for v in A[c]]
            for r in range(t):
                if r != c and A[r][c]:
                    f = A[r][c]; A[r] = [(v - f * w) % P for v, w in zip(A[r], A[c])]
        lam = [A[i][t] for i in range(t)]
        for i in range(t, len(s)):
            assert sum(l * pow(self.pts[x], i, P) for l, x in zip(lam, T)) % P == s[i] % P
        return dict(zip(T, lam))

def analyse(F, su, sw, a, ntriples=200, seed=0):
    N = F.N; D = len(su); t = D - a
    B = {}
    for T in itertools.combinations(range(N), t):
        g = F.challenge(su, sw, T, a)
        if g is not None: B[T] = g
    G = defaultdict(list)
    for T, g in B.items(): G[g].append(T)
    edges = viol = 0
    for (T, g), (T2, g2) in itertools.combinations(list(B.items()), 2):
        if g != g2 and len(set(T) | set(T2)) <= t + a - 1:
            edges += 1
            if not F.jointly_close(su, sw, tuple(sorted(set(T) | set(T2)))): viol += 1
    owned = set(); Lmin = Counter(); maxown = Counter(); prev = set()
    for s in range(1, a):
        cur = set()
        for E in itertools.combinations(range(N), t + s):
            if not F.jointly_close(su, sw, E): continue
            cur.add(E)
            gs = {B[T] for T in itertools.combinations(E, t) if T in B}
            owned |= gs
            if not any(tuple(y for y in E if y != x) in prev for x in E):
                Lmin[s] += 1; maxown[s] = max(maxown[s], len(gs))
                assert len(gs) <= (t + s) // s, "L2: cluster bound"
        prev = cur
    sep = sorted(set(G) - owned)
    reps = [(G[g][0], g) for g in sep]
    rng = random.Random(seed); ntest = ncol = 0; minwt = None
    for _ in range(min(ntriples, 3 * len(reps)) if len(reps) >= 3 else 0):
        trip = rng.sample(reps, 3); ntest += 1
        lam = [F.solve_on(T, [(x + g * y) % P for x, y in zip(su, sw)]) for T, g in trip]
        (T1, g1), (T2, g2), (T3, g3) = trip
        dv = defaultdict(int)
        for c, l in zip(((g2 - g3) % P, (g3 - g1) % P, (g1 - g2) % P), lam):
            for x, v in l.items(): dv[x] = (dv[x] + c * v) % P
        sup = {x for x, v in dv.items() if v}; U = set(T1) | set(T2) | set(T3)
        S = [{x for x, v in l.items() if v} for l in lam]          # supports of the error vectors (minimal error sets)
        US = S[0] | S[1] | S[2]
        private = {x for x in US if sum(x in Si for Si in S) == 1}
        if not sup:
            ncol += 1; assert len(U) >= t + a, "L3: collinear separated triple with small union"
        else:
            assert sup <= US and private <= sup and len(sup) >= t + a + 1, "L3: Delta support"
            minwt = len(sup) if minwt is None else min(minwt, len(sup))
    return dict(bad=len(B), gam=len(G), edges=edges, viol=viol, Lmin=dict(Lmin), maxown=dict(maxown), owned=len(owned),
                sep=len(sep), ntest=ntest, ncol=ncol, minwt=minwt)

def unit(D, c): v = [0] * D; v[c] = 1; return v

def main():
    t0 = time.time()
    # ------------------------------------------------------------------ N = 16
    F = Field(16); N = 16; k = 8; D = N - k
    r = analyse(F, unit(D, 2), unit(D, 6), 2)
    assert (r['bad'], r['gam'], r['edges'], r['Lmin'], r['owned'], r['sep']) == (296, 20, 0, {}, 0, 20), r
    print("L4 coordinate (2,6):", r)
    su = unit(D, 1); su[D - 1] = P - 1
    r = analyse(F, su, unit(D, 0), 2)
    assert (r['bad'], r['gam'], r['edges'], r['Lmin'], r['owned'], r['sep']) == (497, 449, 0, {}, 0, 449), r
    assert r['ntest'] == 200 and r['ncol'] == 0 and r['minwt'] >= 9, r
    print("L4/L3 two-term (pairing):", r)
    fU, fW = GB.line_for(N, k, M=2, e=1); sU = [F.red(x) for x in fU]; sW = [F.red(x) for x in fW]
    r = analyse(F, sU, sW, 2)
    assert (r['bad'], r['gam'], r['edges'], r['viol'], r['Lmin'], r['maxown'], r['owned'], r['sep']) == (796, 32, 1044, 0, {1: 67}, {1: 4}, 32, 0), r
    print("L1/L4 Klein a=2:", r)
    r = analyse(F, sU, sW, 3)
    assert (r['bad'], r['gam'], r['edges'], r['viol'], r['Lmin'], r['maxown'], r['owned'], r['sep']) == (138, 26, 414, 0, {2: 67}, {2: 3}, 26, 0), r
    print("L1/L4 Klein a=3:", r)
    rng = random.Random(5)
    for a, s, expect in ((2, 1, 7), (3, 1, 6), (3, 2, 3)):
        t = D - a; E = sorted(rng.sample(range(N), t + s))
        e0 = {x: rng.randrange(1, P) for x in E}; e1 = {x: rng.randrange(1, P) for x in E}
        if s == 2:
            rho = [rng.randrange(1, P) for _ in range(len(E) // 2 + 1)]
            for i, x in enumerate(E): e0[x] = (-rho[i // 2] * e1[x]) % P
        su = [sum(e0[x] * pow(F.pts[x], i, P) for x in E) % P for i in range(D)]
        sw = [sum(e1[x] * pow(F.pts[x], i, P) for x in E) % P for i in range(D)]
        heavy = sum(1 for v in Counter((-e0[x] * inv(e1[x])) % P for x in E).values() if v >= s)
        r = analyse(F, su, sw, a)
        assert heavy == expect and r['owned'] == heavy and r['gam'] == heavy and r['sep'] == 0 and r['viol'] == 0, (a, s, heavy, r)
        print(f"L2 constructed |E| = t+{s}, a={a}: s-heavy ratio values {heavy} = owned {r['owned']}; edges {r['edges']}")
    print(f"   N = 16 done in {time.time() - t0:.0f}s", flush=True)
    # ------------------------------------------------------------------ N = 32
    F = Field(32); N = 32; k = 16; D = N - k
    fU, fW = GB.line_for(N, k, M=2, e=1); su = [F.red(x) for x in fU]; sw = [F.red(x) for x in fW]
    def owner(su, sw, T, a):
        rest = [x for x in range(N) if x not in T]
        for s in range(1, a):
            for add in itertools.combinations(rest, s):
                if F.jointly_close(su, sw, tuple(sorted(list(T) + list(add)))): return s
        return 0
    rng = random.Random(11); a = 3; t = D - a; h = N // 2; c = h + 1
    orbs = GB.orbits(N); o0 = GB.o0_types(N); certs = {}; tried = 0
    while len(certs) < 150 and tried < 200000:
        tried += 1
        kinds = [rng.choice('MMAAF00') for _ in orbs[1:]]
        T = list(o0[rng.choice(list(o0))][0])
        for O, kd in zip(orbs[1:], kinds):
            s0 = O[0]; cs = (c - s0) % N; sa = (s0 + h) % N; csa = (cs + h) % N
            if kd == 'M': T += list(rng.choice([(s0, cs), (sa, csa)]))
            elif kd == 'A': T += list(rng.choice([(s0, sa), (cs, csa)]))
            elif kd == 'F': T += [s0, cs, sa, csa]
        if len(T) != t or len(set(T)) != t: continue
        g = F.challenge(su, sw, sorted(T), a)
        if g is not None: certs[tuple(sorted(T))] = g
    own = Counter(owner(su, sw, T, a) for T in certs)
    assert len(certs) == 150 and len(set(certs.values())) == 139 and own == Counter({2: 150}), (len(certs), own)
    print(f"L5 Klein (32, 3): 150 certificates, 139 challenges, owned at s: {dict(own)}", flush=True)
    # L6 fibres on the first 60 certificates
    first = list(certs.items())[:60]; pairs = 0; incl = 0; fib_sizes = Counter()
    for T, g in first:
        rest = [x for x in range(N) if x not in T]
        for p_ in itertools.combinations(rest, 2):
            E = tuple(sorted(list(T) + list(p_)))
            if not F.jointly_close(su, sw, E): continue
            pairs += 1
            al = F.solve_on(E, su); be = F.solve_on(E, sw)
            rho = {x: (-al[x] * inv(be[x])) % P for x in E if be[x]}
            fib = {x for x in E if rho.get(x) == g}; Z = {x for x in E if al[x] == 0 and be[x] == 0}
            incl += (set(E) - set(T)) <= (fib | Z); fib_sizes[len(fib)] += 1
    assert pairs == 523 and incl == 523 and fib_sizes == Counter({2: 359, 3: 32, 4: 132}), (pairs, incl, fib_sizes)
    print(f"L6 Klein fibres: {pairs} (certificate, owner) pairs, inclusion holds on all; fibre sizes {dict(fib_sizes)}", flush=True)
    a = 2; t = D - a; sw2 = unit(D, 0)
    for eps in (1, -1):
        su2 = unit(D, 1); su2[D - 1] = eps % P
        certs = {}; tried = 0
        while len(certs) < 150 and tried < 20000:
            tried += 1; T = sorted(rng.sample(range(N), t)); g = F.challenge(su2, sw2, T, a)
            if g is not None: certs[tuple(T)] = g
        own = Counter(owner(su2, sw2, T, a) for T in certs)
        assert len(certs) == 150 and len(set(certs.values())) == 150 and own == Counter({0: 150}), (eps, own)
        print(f"L5 two-term (32, 2), eps = {eps}: 150 certificates, 150 challenges, all separated", flush=True)
    print(f"ALL PASS ({time.time() - t0:.0f}s). The prize is not proved.")

if __name__ == "__main__":
    main()
