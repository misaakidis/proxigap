#!/usr/bin/env python3
r"""THE DOBROWOLSKI-SHAPED LEVEL PROBLEM -- closure, the three-place squeeze,
and the dyadic-rigidity mechanism.  Verification round.

(D) DEEP-SCALE CLOSURE.  In the telescoped recursion
        N(n,h) = sum_l N_asym(n/2^l, floor(h/2^l)) + crystal bottom,
    Theorem S applied to the scale-(m,h') instance's OWN level 0 (where the
    difference vector is a clean +-1 object -- symmetric descent has NO entry
    growth) forces N_asym(m,h') = 0 whenever
        p^{4 ceil(h'/2) / m}  >  m        (m-form; s-form uses 2*min(j,m-j)).
    Verified against the exhaustive censuses; prize-scale profile printed.

(SV) THREE-PLACE SQUEEZE.  For an asymmetric solution with difference d at its
    first asymmetric level, alpha = E(zeta_m), N = N(alpha) = negacyclic
    determinant of d:  p^c | N  AND  2^{v_2(N)} | N, so
        c*log2(p) + v_2(N)  <=  (m/4) * log2(||d||_2^2).
    v_2(N) is Theorem V's computable quantity.  Verified on every asymmetric
    solution at (n=32, p=786433, h=1) and (n=32, p=12289, h=2); slack reported.

(F) DYADIC RIGIDITY / the Fermat anomaly EXPLAINED.  At p = 65537 = 2^16 + 1,
    2^16 = -1 mod p, so ord_p(2) = 32 and mu_32 = {+-2^k : k < 16} EXACTLY.
    A subset-sum = 0 mod p lifts to |sum eps_k 2^k| <= 2^16 - 1 < p, hence = 0
    in Z, hence eps = 0 by uniqueness of signed dyadic digits: EVERY h=1
    solution is symmetric -- and recursively (mu_16 = <4>, base-4 digits), the
    whole tower is rigid: solutions at every h are EXACTLY the crystals.
    Predictions: N(32, 65537, h) = 2^16-1, 2^8-1, 2^8-1 for h = 1, 2, 3.
    General criterion: scale (m, h') is dyadically rigid at fields with
    ord_p(2) = m and 2^{m/2} <= p (lift smaller than p).
    Also measured: the 786433 excess (asym found / annealed) and its |S| profile.
"""
import math
from collections import Counter, defaultdict


def primitive_root(q):
    m, fac, d = q - 1, [], 2
    while d * d <= m:
        if m % d == 0:
            fac.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fac.append(m)
    for g in range(2, q):
        if all(pow(g, (q - 1) // pp, q) != 1 for pp in fac):
            return g
    raise RuntimeError


def bareiss_det(M):
    M = [row[:] for row in M]
    n, sign, prev = len(M), 1, 1
    for k in range(n - 1):
        if M[k][k] == 0:
            for i in range(k + 1, n):
                if M[i][k]:
                    M[k], M[i] = M[i], M[k]
                    sign = -sign
                    break
            else:
                return 0
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
            M[i][k] = 0
        prev = M[k][k]
    return sign * M[-1][-1]


def negacyclic_norm(eps):
    """|N_{Q(zeta_{2*len})/Q}(sum eps_b zeta^b)| via the negacyclic matrix."""
    half = len(eps)
    M = [[0] * half for _ in range(half)]
    for mm in range(half):
        for b, e in enumerate(eps):
            if e:
                r, wrap = (b + mm) % half, (b + mm) // half
                M[r][mm] += e * (-1) ** wrap
    return abs(bareiss_det(M))


def vq(N, q):
    v = 0
    while N and N % q == 0:
        N //= q
        v += 1
    return v


def mitm_solutions(p, n, h):
    w = pow(primitive_root(p), (p - 1) // n, p)
    assert pow(w, n // 2, p) == p - 1, "w must have exact order n"
    dom = [pow(w, e, p) for e in range(n)]
    pw = [[pow(dom[e], k, p) for e in range(n)] for k in range(h + 1)]
    lowsum = defaultdict(list)
    for mask in range(1 << (n // 2)):
        key = tuple(sum(pw[k][e] for e in range(n // 2) if (mask >> e) & 1) % p
                    for k in range(1, h + 1))
        lowsum[key].append(mask)
    sols = []
    for mask in range(1 << (n // 2)):
        key = tuple((-sum(pw[k][e + n // 2] for e in range(n // 2) if (mask >> e) & 1)) % p
                    for k in range(1, h + 1))
        for lo in lowsum.get(key, ()):
            full = lo | (mask << (n // 2))
            if full:
                sols.append(full)
    return w, dom, sols


def d0_of(mask, n):
    return [((mask >> e) & 1) - ((mask >> (e + n // 2)) & 1) for e in range(n // 2)]


def part_F_and_SV():
    n = 32
    print("=" * 100)
    print("(F) + (SV):  n = 32 census with dyadic-rigidity predictions and the three-place squeeze")
    print("=" * 100)
    print(f"  {'p':>7} {'h':>2} {'N':>7} {'sym':>6} {'asym':>6} {'annealed asym':>14}"
          f" {'ratio':>7} {'crystal pred':>13}")
    results = {}
    for p in (12289, 65537, 786433):
        for h in (1, 2, 3):
            w, dom, sols = mitm_solutions(p, n, h)
            nsym = nasym = 0
            asym_masks = []
            for mask in sols:
                if any(d0_of(mask, n)):
                    nasym += 1
                    asym_masks.append(mask)
                else:
                    nsym += 1
            ann = (2 ** n - 2 ** (n // 2)) / p ** h
            M = 2 ** math.ceil(math.log2(h + 1))
            cry = 2 ** (n // M) - 1
            ratio = nasym / ann if ann > 0.5 else float("nan")
            results[(p, h)] = (w, asym_masks)
            print(f"  {p:>7} {h:>2} {len(sols):>7} {nsym:>6} {nasym:>6} {ann:>14.1f}"
                  f" {ratio:>7.3f} {cry:>13}")
    # dyadic structure at 65537
    p = 65537
    dom = {pow(2, k, p) for k in range(16)} | {p - pow(2, k, p) for k in range(16)}
    w = pow(primitive_root(p), (p - 1) // 32, p)
    dom2 = {pow(w, e, p) for e in range(32)}
    print(f"\n  p = 65537: mu_32 == {{+-2^k}}: {dom == dom2}   (2^16 = -1 mod p, ord(2) = 32)")
    print("  => subset-sum 0 mod p lifts to a signed dyadic integer of |.| < p, hence 0 in Z,")
    print("     hence symmetric; recursively (mu_16 = <4>) the whole tower is rigid.")
    print("  => N(32, 65537, h) must be EXACTLY the crystal count for every h: see table. ")

    # |S| histogram of the 786433 excess + SV verification
    print("\n  (SV) three-place squeeze  c*log2(p) + v2(N) <= (m/4)*log2(2|S|):")
    shist = "|S| histogram (S = A minus -A)"
    print(f"  {'cell':>22} {'#asym':>6} {shist:>34} {'max v2':>7}"
          f" {'min slack':>10} {'viol':>5}")
    for (p, h) in ((786433, 1), (12289, 2)):
        w, asym_masks = results[(p, h)]
        c = (h + 1) // 2 if h == 1 else ( (min(h,1)+1)//2 )  # odd k <= h at level 0: ceil(#odd)/..
        c = len([k for k in range(1, h + 1, 2)])
        hist = Counter()
        maxv2, minslack, viol = 0, float("inf"), 0
        for mask in asym_masks:
            d = d0_of(mask, 32)
            sigma = sum(1 for x in d if x)
            hist[sigma] += 1
            N = negacyclic_norm(d)
            assert N % p ** c == 0, "Theorem S divisibility failed!"
            v2 = vq(N // p ** c, 2) + vq(p ** c, 2)  # v2 of N (p odd so = v2 of N)
            slack = (32 / 4) * math.log2(2 * sigma) - c * math.log2(p) - v2
            maxv2 = max(maxv2, v2)
            minslack = min(minslack, slack)
            if slack < -1e-9:
                viol += 1
        htxt = " ".join(f"{s}:{hist[s]}" for s in sorted(hist))
        print(f"  {'(32,'+str(p)+',h='+str(h)+')':>22} {len(asym_masks):>6} {htxt:>34}"
              f" {maxv2:>7} {minslack:>10.2f} {viol:>5}")
    print("  (slack >= 0 everywhere is the theorem; max v2 measures how much the 2-adic place")
    print("   already bites on realized solutions.)")


def part_D():
    print("\n" + "=" * 100)
    print("(D) DEEP-SCALE CLOSURE -- small-scale check, then the prize profile")
    print("=" * 100)
    print("  closure predicate (m-form): 4*ceil(h'/2)*log2(p) > m*log2(m)  =>  N_asym(m,h') = 0")
    print(f"  {'m':>4} {'h':>3} {'p':>7} {'closed?':>8} {'asym observed':>14}")
    obs16 = {(17, 1): 3600, (17, 2): 208, (97, 1): 480, (193, 1): 192, (257, 1): 0,
             (12289, 1): 0, (65537, 1): 0, (786433, 1): 0, (65537, 2): 0}
    for (p, h), asym in sorted(obs16.items()):
        c = len(range(1, h + 1, 2))
        closed = 4 * c * math.log2(p) > 16 * 4
        print(f"  {16:>4} {h:>3} {p:>7} {str(closed):>8} {asym:>14}"
              + ("   <-- prediction violated!" if closed and asym else ""))
    print("  (closure never contradicted; where not closed, asym may still vanish -- truth stronger)")

    n, b = 2 ** 20, 255
    print(f"\n  PRIZE PROFILE (n = 2^20, b = {b}): scales l = 0..L, L = floor(log2 h);")
    print("  closed scales: l > l* = 1 + log2(min(j, n-j)) - 2hb/n   (s-form)")
    print(f"  {'rho':>7} {'delta':>8} {'h':>7} {'L':>3} {'l*':>6} {'closed scales':>14} {'open':>5}")
    for rho in (0.5, 0.25, 0.125, 0.0625):
        dB = {0.5: 0.46296, 0.25: 0.71433, 0.125: 0.84099, 0.0625: 0.90494}[rho]
        rE = {0.5: 0.49608, 0.25: 0.74680, 0.125: 0.87284, 0.0625: 0.93616}[rho]
        for delta in (dB, (dB + rE) / 2, rE):
            h = round(n * (1 - rho - delta))
            j = round(n * (1 - delta))
            L = int(math.log2(h))
            lstar = 1 + math.log2(min(j, n - j)) - 2 * h * b / n
            closed = [l for l in range(L + 1) if l > lstar]
            print(f"  {rho:>7.4f} {delta:>8.5f} {h:>7} {L:>3} {lstar:>6.1f}"
                  f" {len(closed):>14} {L + 1 - len(closed):>5}")
    print("\n  Reading: symmetric descent has NO entry growth (v stays {0, 2^l} = a rescaled")
    print("  subset), so the recursion applies Theorem S at each scale's own level 0 with a")
    print("  clean +-1 object.  The no-go's 4^l ledger afflicts only asymmetric-then-descend")
    print("  paths.  Closure truncates the census from below; at delta_B it closes everything")
    print("  (recovering the height flank within one bit); at r_E it closes nothing.")

    print("\n  DYADIC closure (special fields): scale (m,h') rigid when ord_p(2) = m and")
    print("  2^{m/2} <= p: reaches m <= 2*log2(p) ~ 510, four scales deeper than the S-closure")
    print("  m*log2(m) <= 4*ceil(h'/2)*b, but only on the ord_p(2) = m fiber of fields.")


def main():
    part_F_and_SV()
    part_D()


if __name__ == "__main__":
    main()
