"""
ADVERSARIAL COUNTEREXAMPLE HUNT for translate_cluster_hierarchy.md sec 4-5, OPEN INEQUALITY (i).

Setup (w=2, d0=4, B=n/4):
  mu_n = n-th roots of unity in F_p^x, n = 2^v, p = 1 mod n.
  syndrome map  p(S) = (sum_{x in S} x,  sum_{x in S} x^2) mod p   in F_p^2.
  fibre count at size s:  G_s(z) = #{ S subset mu_n : |S|=s, p(S)=z }.
  condensate(k) = C(n/4, k/4)  if 4|k (coset-union count), else 0 (strict);
                  Lambda_0 = condensate(m) = C(n/4, m/4).

OPEN INEQUALITY (i) -- the SELF-SIMILAR seed-accumulation bound.
The note (sec 4 item 1) says: "the count of seeds of size s hitting z is itself a fibre-count
at size s". So the total seed activity accumulated on a nonzero syndrome z is

  T(z) = Sum_{seeds S : p(S)=z} condensate(m-|S|)
       = Sum_{ s : 4 | (m-s), 0<=s<=m }  G_s(z) * C(n/4, (m-s)/4).

Claim (i):   for every z != 0,   T(z) <= Lambda_0 = C(n/4, m/4).

Note T(z) >= G_m(z) (the s=m, j=0 term), so (i) is STRICTLY STRONGER than the bare
Lambda_max = Lambda_0 claim (max_z G_m(z) <= Lambda_0). We test BOTH.

We ALSO test an "antipodal-augmented" variant that includes seed sizes s with 4 NOT dividing
(m-s), using the char-0 condensate C(B, floor(B/2)) as an upper proxy -- to be maximally
adversarial about the "antipodal count otherwise" clause.

This is EXACT and EXHAUSTIVE for the enumerated (n,m,p). Small p = gas alive (adversarial),
large p = in-phase (challenge regime, where the claim is measured to hold).
"""
import numpy as np, itertools, math, sys
from crystallization_probe import roots_of_unity

def fibre_counts_all_sizes(n, m, p, chunk=2_000_000):
    """Return dict:  sizes[s] = { (z1,z2): count }  for s = 0..m.
    Exhaustive over all subsets of mu_n of each size s<=m."""
    x = roots_of_unity(n, p)
    x2 = (x * x) % p
    sizes = {s: {} for s in range(m + 1)}
    sizes[0][(0, 0)] = 1
    for s in range(1, m + 1):
        d = sizes[s]
        it = itertools.combinations(range(n), s)
        while True:
            blk = list(itertools.islice(it, chunk))
            if not blk:
                break
            a = np.array(blk, dtype=np.int64)
            s1 = x[a].sum(1) % p
            s2 = x2[a].sum(1) % p
            # bucket
            key = s1.astype(np.int64) * p + s2.astype(np.int64)
            u, c = np.unique(key, return_counts=True)
            for kk, cc in zip(u.tolist(), c.tolist()):
                z = (kk // p, kk % p)
                d[z] = d.get(z, 0) + cc
    return sizes

def run(n, m, p, verbose=True, antipodal=False):
    assert m % 4 == 0, "use 4|m for the clean condensate C(n/4,m/4)"
    B = n // 4
    Lam0 = math.comb(B, m // 4)
    sizes = fibre_counts_all_sizes(n, m, p)

    # strict condensate weights: only s with 4 | (m-s)
    j_max = m // 4
    strict_terms = [(m - 4 * j, math.comb(B, j)) for j in range(0, j_max + 1)]  # (s, weight)

    # accumulate T(z) over all nonzero z
    T = {}
    for s, w in strict_terms:
        for z, cnt in sizes[s].items():
            T[z] = T.get(z, 0) + cnt * w

    # also bare fibre Gm(z)
    Gm = sizes[m]

    # exclude z=0
    T_nz = {z: v for z, v in T.items() if z != (0, 0)}
    Gm_nz = {z: v for z, v in Gm.items() if z != (0, 0)}

    maxT = max(T_nz.values()) if T_nz else 0
    argT = max(T_nz, key=T_nz.get) if T_nz else None
    maxG = max(Gm_nz.values()) if Gm_nz else 0
    argG = max(Gm_nz, key=Gm_nz.get) if Gm_nz else None

    marginT = Lam0 - maxT
    marginG = Lam0 - maxG

    # antipodal-augmented (upper proxy): include ALL s<=m, weight char-0 condensate
    # condensate proxy for size k = C(B, floor(B/2)) if we allow any structured core; but
    # that hugely overcounts. Instead use exact structured proxy: number of z=0 fibre solutions
    # of size (m-s) as the 'true condensate' -> but that reintroduces sporadics. We instead use
    # C(B, round((m-s)/4)) clamped, only as a stress variant.
    resT_anti = None
    if antipodal:
        Ta = {}
        for s in range(0, m + 1):
            k = m - s
            # char-0 condensate proxy: if 4|k use exact, else use nearest coset count as OVER-proxy
            if k % 4 == 0:
                w = math.comb(B, k // 4)
            else:
                # antipodal 'otherwise' clause -- use the char-0 max C(B, floor(B/2)) capped by
                # feasibility floor(k/4)+1 ... take a generous upper proxy:
                w = math.comb(B, min(B, (k // 4) + 1))
            if w == 0:
                continue
            for z, cnt in sizes[s].items():
                Ta[z] = Ta.get(z, 0) + cnt * w
        Ta_nz = {z: v for z, v in Ta.items() if z != (0, 0)}
        maxTa = max(Ta_nz.values()) if Ta_nz else 0
        resT_anti = (maxTa, Lam0 - maxTa)

    if verbose:
        phase = "in-phase(large p)" if p > 4 * n * n else "gas(small p)"
        print(f"n={n:3d} m={m:2d} p={p:6d} [{phase:16s}] B={B} Lam0=C({B},{m//4})={Lam0}")
        print(f"    strict-seed  max_z!=0 T(z) = {maxT:8d}  at z={argT}   margin(Lam0-T)={marginT:+d}"
              f"   {'*** VIOLATION ***' if maxT > Lam0 else 'ok'}")
        print(f"    bare-fibre   max_z!=0 Gm(z)= {maxG:8d}  at z={argG}   margin(Lam0-G)={marginG:+d}"
              f"   {'*** VIOLATION ***' if maxG > Lam0 else 'ok'}")
        if resT_anti:
            print(f"    antipodal+   max_z!=0 Ta(z)= {resT_anti[0]:8d}  margin={resT_anti[1]:+d}"
                  f"   {'*** VIOLATION ***' if resT_anti[0] > Lam0 else 'ok'}")
        # show the top few accumulating syndromes and their seed-size composition
        top = sorted(T_nz.items(), key=lambda kv: -kv[1])[:3]
        for z, v in top:
            comp = []
            for s, w in strict_terms:
                c = sizes[s].get(z, 0)
                if c:
                    comp.append(f"s={s}:G={c}x C={w}")
            print(f"       z={z}: T={v}  <- " + " + ".join(comp))
    return dict(n=n, m=m, p=p, Lam0=Lam0, maxT=maxT, maxG=maxG,
                marginT=marginT, marginG=marginG, argT=argT, argG=argG)

def find_primes(n, count, start=None):
    """primes p = 1 mod n."""
    from sympy import isprime
    if start is None:
        start = n + 1
    out = []
    k = (start - 1) // n
    if k < 1:
        k = 1
    while len(out) < count:
        p = k * n + 1
        if isprime(p):
            out.append(p)
        k += 1
    return out

if __name__ == "__main__":
    results = []
    print("=" * 90)
    print("EXHAUSTIVE hunt: is  T(z)=Sum_s G_s(z)*C(n/4,(m-s)/4) <= Lam0=C(n/4,m/4)  for all z!=0 ?")
    print("=" * 90)

    # ---- n=16, sweep m in {4,8,12}, sweep p from tiny (gas) to large (in-phase) ----
    for m in (4, 8, 12):
        print(f"\n--- n=16, m={m} ---")
        ps = find_primes(16, 6)          # smallest six: 17,97,113,193,241,257...
        ps += find_primes(16, 3, start=4*16*16)  # in-phase
        for p in ps:
            results.append(run(16, m, p, antipodal=(m == 8)))

    # ---- n=32, m in {4,8} ----
    for m in (4, 8):
        print(f"\n--- n=32, m={m} ---")
        ps = find_primes(32, 5)
        ps += find_primes(32, 2, start=4*32*32)
        for p in ps:
            results.append(run(32, m, p, antipodal=(m == 8)))

    # ---- n=64, m in {4,8} (m=8 heavy: C(64,8)=4.4e9 -> only do m=4 exhaustively; m=8 skipped) ----
    for m in (4,):
        print(f"\n--- n=64, m={m} ---")
        ps = find_primes(64, 4)
        ps += find_primes(64, 2, start=4*64*64)
        for p in ps:
            results.append(run(64, m, p))

    print("\n" + "=" * 90)
    viol = [r for r in results if r["maxT"] > r["Lam0"] or r["maxG"] > r["Lam0"]]
    print(f"TOTAL cells: {len(results)}   VIOLATIONS (T or G > Lam0): {len(viol)}")
    if viol:
        for r in viol:
            print("  VIOLATION:", r)
    # tightest strict-seed margin across in-phase cells
    inph = [r for r in results if r["p"] > 4 * r["n"] * r["n"]]
    if inph:
        tight = min(inph, key=lambda r: r["marginT"])
        print(f"tightest in-phase strict-seed margin: {tight['marginT']} at n={tight['n']} m={tight['m']} p={tight['p']}")
    # min margin overall (including gas)
    tightall = min(results, key=lambda r: r["marginT"])
    print(f"tightest strict-seed margin overall (incl gas): {tightall['marginT']} at "
          f"n={tightall['n']} m={tightall['m']} p={tightall['p']}")
