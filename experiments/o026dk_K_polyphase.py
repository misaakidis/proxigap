#!/usr/bin/env python3
r"""O026dk -- (K) IN POLYPHASE FORM: THE PERIODIC STRATA ARE FIELD-FREE, THE NON-PERIODIC CERTIFICATES OF THE STRUCTURED
LINE ARE STRUCTURAL IN Z[zeta] (NO ACCIDENT AT THE WORKING PRIME), THE CENSUS IS IDENTICAL AT A SECOND PRIME, AND THE
SMALL PRIMES WHERE ACCIDENTS DO OCCUR   [P] + [T].

Image note (notes/THE_IMAGE_AND_THE_INDUCTION_20260920.md) section 51.  Runtime ~2 min (exact Z[zeta_32] arithmetic on
6520 certificates; two engine runs at q = 268435649; ten small primes at n = 16).

Setting as in o026di/dj.  deg P = D - 2 for the full carrier, so deg K == M - 2 (mod M): deg K in {M-2, 2M-2, 3M-2, ...}.

 (a) [P] FIELD-FREE STRATA.  deg K <= 2M - 2: the certificate condition is empty (deg K = M - 2) or the single
     root-of-unity pin G_0 = zeta^{m'-e'} (deg K = 2M - 2, where deg G = m' - 1 so G_{m'} = 0, G_{m'-1} = 1 and the
     top row reads zeta^{e'} G_0 = zeta^{m'}).  Distinct roots of unity of order n | r - 1 stay distinct mod r, so these
     strata have the same census over Qbar and over every admissible F_r, and admit no accident.  Checked: every
     periodic certificate at (32,16,3) and (32,16,5) satisfies its pin as a root-of-unity identity (o026dj), and the
     denominators G_0 + zeta^{m'} G_{m'} are never zero.
 (b) [P] WHERE (K) LIVES.  deg K >= 3M - 2.  The certificate is the vanishing of the M - 1 minors
         mu_p(T) = Q_p(x) W_{M-1} - Q_{M-1}(x) W_p        (W_p = Q_{p,0} + zeta^{m'} Q_{p,m'},  x = zeta^{e'})
     and the top-row minor x Q_{M-1}(x) W_{M-1} - zeta^{m'} Q_{M-1}(x) Q_{M-1,m'-1}, all elements of Z[zeta_n].
     Structural certificate: all minors vanish in Z[zeta].  Accident at r: all minors in the prime above r, not all zero.
 (c) [T] NO ACCIDENT AT q = 1179649.  Exact Z[zeta] evaluation of the minors on every non-periodic certificate: 12/12 at
     (16,8,3) and 6520/6520 at (32,16,3) are structural (deg K = 6, 10, 14; not one nonzero minor).  Hence the entire
     census of the structured line is characteristic-zero.
 (d) [T] SECOND PRIME.  q = 268435649: (32,16,3) gives #Bad 6271, 55310 certificates with the identical stratum
     inventory; (32,16,5) gives 46 / 613 identical.  (K) holds on these lines at both working primes.
 (e) [T] SMALL PRIMES.  (16,8,3) structured line at every q = 1 (mod 16), q < 1000: the certificate SET is the
     characteristic-zero set (138 certificates, same strata) at every q >= 97; the only field effect is a gamma
     collision at q = 97 (26 distinct values become 25).  At q = 17 (F_17^x = mu_16) there is one genuine accident:
     a certificate whose exact minors are nonzero in Z[zeta_16] yet vanish mod 17 (masses printed).  So on this line
     the accident phenomenon needs the field to be the polygon itself; from q = 97 on, (K) holds outright.

Nothing here bounds anything at the prize parameters.  The prize is not proved.
"""
import sys, os, time
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ns1011_squeezed_window as ns
from o026di_dark_phases import poly_from_roots

def build_q(n, N, a, M, roots, e, q):
    D = n - N; Dp = D // M; mp = Dp - 1; g = ns.order_n_elt(n, q)
    fW = [ns.add(x, ns.mulmono(n, y, mp)) for x, y in zip(ns.E(n, Dp, 0), ns.E(n, Dp, mp))]
    line = ns.exact_line(n, N, M, roots, ns.EV(n, M, Dp, e), fW)
    red = ns.reduce_line(line, g, q)
    res, certs = ns.run(n, N, a, q, [red], dump=True, g=g)
    return g, mp, red, res[0], [(frozenset(i for i in range(n) if m >> i & 1), gm) for m, gm in certs[0]]

def zpoly_from_roots(n, idx):
    h = n // 2; P = [ns.mono(n, 0)]
    for i in idx:
        P2 = [ns.zero(h) for _ in range(len(P) + 1)]
        for k, c in enumerate(P):
            P2[k + 1] = ns.add(P2[k + 1], c); P2[k] = ns.sub(P2[k], ns.mulmono(n, c, i))
        P = P2
    return P

def zev(n, Qp, e):
    s = ns.zero(n // 2)
    for i, c in enumerate(Qp): s = ns.add(s, ns.mulmono(n, c, e * i))
    return s

def exact_minors(n, M, mp, ep, T, roots):
    """the M-1 minors against the top phase and the top-row minor, exactly in Z[zeta_n]"""
    h = n // 2
    P = zpoly_from_roots(n, sorted(T) + list(roots))
    Qs = [[P[p + M * i] for i in range((len(P) - p + M - 1) // M)] for p in range(M)]
    vals = [zev(n, Qp, ep) for Qp in Qs]
    W = [ns.add(Qp[0], ns.mulmono(n, Qp[mp], mp)) if len(Qp) > mp else Qp[0] for Qp in Qs]
    top = M - 1; out = []
    for p in range(M - 1): out.append(ns.sub(ns.mul(vals[p], W[top]), ns.mul(vals[top], W[p])))
    qt = Qs[top][mp - 1] if len(Qs[top]) > mp - 1 else ns.zero(h)
    out.append(ns.sub(ns.mul(ns.mulmono(n, vals[top], ep), W[top]), ns.mul(vals[top], ns.mulmono(n, qt, mp))))
    return out

def strata(n, M, roots, C):
    step = n // M; out = Counter()
    for T, gm in C:
        S = T | set(roots); full = sum(1 for b in range(step) if all((b + step * i) in S for i in range(M)))
        out[(full, len(S) + len(set(roots) & T) - M * full, len(set(roots) & T))] += 1
    return out

if __name__ == "__main__":
    t0 = time.time()
    # (c) exact minors on the non-periodic certificates at the working prime
    for (n, N, a, M, roots, e, want) in ((16, 8, 3, 2, [0], 1, 12), (32, 16, 3, 2, [0], 1, 6520)):
        g, mp, red, (nbad, ncert), C = build_q(n, N, a, M, roots, e, 1179649); ep = (M // 2) * e
        st = strata(n, M, roots, C); nonper = [(T, gm) for T, gm in C if (len(T | set(roots)) + len(set(roots) & T) - M * sum(1 for b in range(n // M) if all((b + (n // M) * i) in (T | set(roots)) for i in range(M)))) > 2 * M - 2]
        assert len(nonper) == want, len(nonper)
        assert all(d % M == M - 2 for (_, d, _) in st), "(a) deg K == M-2 mod M"
        acc = sum(1 for T, gm in nonper if any(any(m) for m in exact_minors(n, M, mp, ep, T, roots)))
        assert acc == 0, f"(c) accidents at q=1179649: {acc}"
        print(f"(c) ({n},{N},{a}): {len(nonper)} non-periodic certificates, all minors vanish exactly in Z[zeta_{n}] -- structural; deg K == M-2 mod M on all strata  [{time.time()-t0:.0f}s]")
    # (d) second prime: identical census and strata
    for (n, N, a, M, roots, e) in ((32, 16, 3, 2, [0], 1), (32, 16, 5, 4, [0, 1, 2], 1)):
        r1 = build_q(n, N, a, M, roots, e, 1179649); r2 = build_q(n, N, a, M, roots, e, 268435649)
        assert r1[3] == r2[3], (r1[3], r2[3])
        assert strata(n, M, roots, r1[4]) == strata(n, M, roots, r2[4]), "(d) strata differ between primes"
        print(f"(d) ({n},{N},{a}): q = 1179649 and 268435649 give #Bad {r1[3][0]}, certs {r1[3][1]}, identical strata  [{time.time()-t0:.0f}s]")
    # (e) small primes at (16,8,3): the certificate SET is characteristic-zero at every q >= 97; q = 97 only collides gammas
    n, N, a, M, roots, e = 16, 8, 3, 2, [0], 1
    base = strata(n, M, roots, build_q(n, N, a, M, roots, e, 1179649)[4])
    primes = [q for q in range(17, 1000, 16) if all(q % p for p in range(2, int(q ** .5) + 1))]
    rows = []; masses17 = Counter()
    for q in primes:
        g, mp, red, (nbad, ncert), C = build_q(n, N, a, M, roots, e, q); st = strata(n, M, roots, C)
        extra = [(T, gm) for T, gm in C if any(any(m) for m in exact_minors(n, M, mp, (M // 2) * e, T, roots))]
        rows.append((q, nbad, ncert, len(extra)))
        if q == 17:
            for T, gm in extra:
                ms = exact_minors(n, M, mp, (M // 2) * e, T, roots)
                assert all(ns.red(m, g, q) == 0 for m in ms)            # the accident: nonzero minors, all zero mod 17
                for m in ms:
                    if any(m): masses17[ns.mass(m)] += 1
        else:
            assert ncert == 138 and st == base and not extra, (q, nbad, ncert, len(extra))
            assert nbad == (25 if q == 97 else 26), (q, nbad)
    print("(e) (16,8,3) at q = 1 mod 16, q < 1000: (q, #Bad, certs, accident certificates):", rows)
    print(f"(e) the certificate set is the characteristic-zero set (138, same strata) at every q >= 97; q = 97 merges two of the 26 gammas (25);"
          f" q = 17 (F_17^x = mu_16) has one accident certificate, nonzero minors of masses {dict(masses17)} vanishing mod 17")
    print(f"OK -- the prize is not proved  [{time.time()-t0:.0f}s]")
