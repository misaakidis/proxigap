"""Lane L3 checks for the lift part u = fe - sk (mod + fold plane note, section M21; committed harness o026mn).  Runtime about 2 minutes.
Conventions of o026gi/o026kj: G = certificate (Cyc vector, zeta = zeta_2n, zeta^n = -1), F = 4N + n + E_min, fe = v(G) - F,
sk = v(S1) - 20 - E_min (class set, lift 0), u = fe - sk.  rho: zeta -> i zeta, tau: zeta -> -zeta, sigma: zeta -> 1/zeta.
  (P1) [P] structure: frequencies of G are 2 mod 4, c_(n-e) = -c_e (G real), v(G) = 4 mod 8, v(S1) = 0 mod 4, E(S) = 0 mod 8.
  (P2) [P] every exact committee term T_S (DISCUSSION 38.4) is real, tau-invariant and rho-odd; so T_S / prod_t c(x_t) lies in Q(zeta_{n/2})^+.
  (P3) [P] fold law v = min_k (k + n v2(s_k)) and the binomial lift expansion G^L = sum_{T in L} (-2)^|T| hatG_T (exact).
  (P4) [P given section 114 + 38.4] lift-change bound v(G^L - G^(L+a)) >= 4N + 2n + min(E_min, min_{S containing a}(E(S) - nu_max(a; S))).
  (T)  census numbers of census_lifts64.jsonl (715 Galois reps x 128 lifts) and census_lifts128.jsonl (8276 sets x 128 lifts).
"""
import sys, itertools, json, random, collections, time
import numpy as np
sys.path.insert(0, '/home/marios/source/proxigap/experiments')
from o026gi_coset_law import Cyc
from fastcyc import Fast, Batch, energy, v2
from committee_exact import cleared_terms
from cyc2n import fold_val

t0 = time.time()


def act(F, vec, a):
    """Galois zeta -> zeta^a on a Cyc vector."""
    n = F.n
    out = np.zeros(n, dtype=np.int64)
    for e, c in enumerate(vec):
        if c:
            f = (a * e) % (2 * n)
            if f < n: out[f] += c
            else: out[f - n] -= c
    return out


for n in (64, 128):
    F = Fast(n); C = Cyc(n); rng = random.Random(n + 1)
    I = F.mono(n // 2)
    for _ in range(6):
        cs = rng.sample(range(1, n, 4), 7)
        ks = [c + n * rng.randrange(2) for c in cs]
        g = F.G(ks)
        assert all(g[e] == 0 for e in range(n) if e % 4 != 2)
        assert all(g[n - e] == -g[e] for e in range(1, n))
        assert F.val(g) % 8 == 4 and F.skeleton_raw(cs) % 4 == 0
        assert all(energy(S, n) % 8 == 0 for S in itertools.combinations(ks, 5))
        assert fold_val([int(x) for x in g]) == F.val(g) == C.val([int(x) for x in g])
        terms, D = cleared_terms(F, ks)
        xm6 = F.mono(0)
        for k in ks: xm6 = F.mul(xm6, F.mono(-6 * k))
        for S, X in terms.items():
            assert list(act(F, X, 1 + n // 2)) == list(-F.mul(I, X))          # rho(D T_S) = i D * (-T_S)
            assert list(act(F, X, 1 + n)) == list(-X)                          # tau(D) = -D, tau(T_S) = T_S
            assert list(act(F, X, 2 * n - 1)) == list(-F.mul(xm6, X))          # sigma(D) = -D prod x^-6, sigma(T_S) = T_S
print(f'(P1, P2) structure and rho/tau/sigma parities of every committee term, levels 64, 128 [{time.time() - t0:.0f} s]')

# (P3) binomial lift expansion on the section 110 orbit set at 64
n = 64; B = Batch(n); F = Fast(n)
cs = [1, 5, 9, 17, 33, 37, 49]
G = B.G(cs, list(range(128))).astype(object)
pc = lambda x: bin(x).count('1')
comp = {}
for T in range(128):
    acc = np.zeros(n, dtype=object)
    for L in range(128):
        if L & T == L: acc = acc + (-1) ** (pc(T) - pc(L)) * G[L]
    assert all(a % (2 ** pc(T)) == 0 for a in acc)
    comp[T] = acc
for L in range(128):
    acc = np.zeros(n, dtype=object)
    for T in range(128):
        if T & L == T: acc = acc + comp[T]
    assert list(acc) == list(G[L])
assert not any(comp[127])     # the all-point lift is tau: no component of odd weight survives at full support
print(f'(P3) binomial lift expansion exact on the 128 lifts of the section-110 orbit set [{time.time() - t0:.0f} s]')

# (P4) lift-change bound, 40 random Galois reps at 64 (all 64 lifts mod tau, all 7 points) and 10 sets at 128
for n, reps in ((64, 40), (128, 10)):
    B = Batch(n); F = Fast(n); rng = random.Random(7 * n)
    viol = tight = tot = 0
    for _ in range(reps):
        cs = sorted(rng.sample(range(1, n, 4), 7))
        Em = min(energy(S, n) for S in itertools.combinations(cs, 5))
        G = B.G(cs, list(range(128)))
        for a in range(7):
            m = Em
            for S in itertools.combinations(range(7), 5):
                if a in S:
                    m = min(m, energy([cs[t] for t in S], n) - max(2 ** v2((cs[a] - cs[b]) % (2 * n)) for b in S if b != a))
            bound = 28 + 2 * n + m
            for L in range(64):
                d = G[L] - G[L ^ (1 << a)]
                if d.any():
                    vd = F.val(d); tot += 1
                    viol += vd < bound; tight += vd == bound
    assert viol == 0
    print(f'(P4) level {n}: lift-change bound holds on {tot} nonzero single-lift differences ({tight} with equality) [{time.time() - t0:.0f} s]')

# (T) census numbers
for fn, n, nsets in (('census_lifts64.jsonl', 64, 715), ('census_lifts128.jsonl', 128, None)):
    R = [json.loads(l) for l in open(__import__('os').path.dirname(__import__('os').path.abspath(__file__)) + '/' + fn)]
    R = [r for r in R if 'v' in r]
    if nsets: assert len(R) == nsets
    us = collections.Counter(); spread = 0; zero = True; minu = collections.Counter(); big = 0
    for r in R:
        Fl = 28 + n + r['E']
        u = [v - Fl - r['sk'] for v in r['v']]
        assert all((x % 8 == 4) == (r['sk'] % 8 == 4) for x in u) and all(v % 8 == 4 for v in r['v'])
        assert min(u) >= 0 and max(u) <= n + 4
        if r['sk'] % 8 == 0: zero &= not any(u)
        spread = max(spread, max(r['v']) - min(r['v']))
        minu[min(u)] += 1
        big += sum(v >= 4 * n for v in r['v'])
        for x in u: us[x] += 1
    assert zero and spread <= n
    print(f'(T) {fn}: {len(R)} sets x 128 lifts: 0 <= u <= n + 4 (max {max(us)}), u = 0 whenever sk = 0 mod 8, '
          f'max spread {spread}, min_L u values {sorted(minu)}, v(G) >= 4n on {big} certificates')
print(f'runtime {time.time() - t0:.0f} s.  The prize is not proved.')
