"""
Follow-up to seed_accumulation_counterexample_hunt.py.

The note (translate_cluster_hierarchy.md) states the per-seed activity as the FULL-DOMAIN coset
count  C(n/4, (m-|S|)/4).  But sec 1's actual law is  condensate(m-|S|) ON mu_n \ S  -- the
condensate lives on the domain with S removed.  A coset-union R of mu_n\S can only use mu_4-cosets
disjoint from S.  So the TRUE per-seed activity is

    cond_red(S) = C( freecos(S), (m-|S|)/4 ),   freecos(S) = #{ mu_4-cosets disjoint from S },

and  cond_red(S) <= C(n/4,(m-|S|)/4) = note's literal weight, with EQUALITY only when S touches no
coset (impossible for |S|>0) -- so the literal weight strictly overshoots.

This script computes, exactly and exhaustively, for every nonzero syndrome z:
    G_m(z)      = true fibre count (the Lambda_max=Lambda_0 object)
    T_full(z)   = Sum_s G_s(z) * C(n/4,(m-s)/4)          (literal note inequality (i))
    T_red(z)    = Sum_{S:p(S)=z} C(freecos(S),(m-s)/4)   (true reduced-domain seed activity)
and compares each to Lambda_0.  Distinguishes:
   - literal (i) FALSE but phenomenon real  <=>  T_red <= Lam0 while T_full > Lam0
   - phenomenon itself fails                <=>  T_red > Lam0
"""
import numpy as np, itertools, math
from crystallization_probe import roots_of_unity

def coset_id(n):
    """mu_4-coset index of each root: element k (=g^k) is in coset k mod (n/4)?
    mu_4 = {g^{0}, g^{n/4}, g^{2n/4}, g^{3n/4}} (the 4th roots). Coset of g^k = k mod (n/4)."""
    B = n // 4
    return np.array([k % B for k in range(n)], dtype=np.int64)

def analyze(n, m, p, chunk=2_000_000, sizes_cap=None):
    assert m % 4 == 0
    B = n // 4
    Lam0 = math.comb(B, m // 4)
    x = roots_of_unity(n, p); x2 = (x * x) % p
    cid = coset_id(n)

    # For each seed size s, bucket by z, accumulating three things:
    #   count G_s(z);   sum over seeds of C(freecos, (m-s)/4)  [reduced]
    # full weight is just C(B,(m-s)/4)*G_s(z).
    Tfull = {}; Tred = {}; Gm = {}
    j_of = lambda s: (m - s) // 4
    for s in range(0, m + 1):
        if (m - s) % 4 != 0:
            continue
        j = j_of(s)
        wfull = math.comb(B, j)
        if s == 0:
            # empty seed at z=0 only; skip (z!=0)
            continue
        it = itertools.combinations(range(n), s)
        while True:
            blk = list(itertools.islice(it, chunk))
            if not blk:
                break
            a = np.array(blk, dtype=np.int64)
            s1 = x[a].sum(1) % p; s2 = x2[a].sum(1) % p
            # freecos per seed = B - (#distinct cosets touched)
            cc = cid[a]                       # (rows, s)
            # count distinct coset ids per row
            cc_sorted = np.sort(cc, axis=1)
            distinct = 1 + (np.diff(cc_sorted, axis=1) != 0).sum(axis=1)
            freecos = B - distinct
            # reduced weight = C(freecos, j) (0 if freecos<j)
            wred = np.array([math.comb(int(f), j) if f >= j else 0 for f in freecos], dtype=np.int64)
            key = s1 * p + s2
            # accumulate
            for kk in np.unique(key):
                mask = key == kk
                z = (int(kk // p), int(kk % p))
                Tfull[z] = Tfull.get(z, 0) + int(mask.sum()) * wfull
                Tred[z] = Tred.get(z, 0) + int(wred[mask].sum())
                if s == m:
                    Gm[z] = Gm.get(z, 0) + int(mask.sum())

    def maxnz(d):
        dd = {z: v for z, v in d.items() if z != (0, 0)}
        if not dd:
            return 0, None
        z = max(dd, key=dd.get)
        return dd[z], z

    mf, zf = maxnz(Tfull); mr, zr = maxnz(Tred); mg, zg = maxnz(Gm)
    print(f"n={n} m={m} p={p}  Lam0=C({B},{m//4})={Lam0}")
    print(f"   G_m       max_z!=0 = {mg:6d}  at {zg}   margin={Lam0-mg:+d}  {'VIOL' if mg>Lam0 else 'ok'}")
    print(f"   T_red     max_z!=0 = {mr:6d}  at {zr}   margin={Lam0-mr:+d}  {'VIOL' if mr>Lam0 else 'ok'}")
    print(f"   T_full    max_z!=0 = {mf:6d}  at {zf}   margin={Lam0-mf:+d}  {'VIOL' if mf>Lam0 else 'ok'}")
    return dict(n=n, m=m, p=p, Lam0=Lam0, Gm=mg, Tred=mr, Tfull=mf)

if __name__ == "__main__":
    print("In-phase (gas-dead) cells. Distinguish literal-formula-overshoot from real failure.\n")
    cells = [
        (16, 4, 1153), (16, 4, 1201),
        (16, 8, 1153), (16, 8, 1201),
        (16, 12, 1153), (16, 12, 1201),
        (32, 4, 4129), (32, 8, 4129),
    ]
    res = []
    for (n, m, p) in cells:
        res.append(analyze(n, m, p))
        print()
    print("=" * 70)
    print("Summary (in-phase):")
    for r in res:
        print(f"  n={r['n']:3d} m={r['m']:2d}: Lam0={r['Lam0']:4d}  G_m={r['Gm']:4d}  "
              f"T_red={r['Tred']:6d}  T_full={r['Tfull']:6d}   "
              f"{'G_m ok' if r['Gm']<=r['Lam0'] else 'G_m VIOL'} | "
              f"{'T_red ok' if r['Tred']<=r['Lam0'] else 'T_red VIOL'} | "
              f"{'T_full ok' if r['Tfull']<=r['Lam0'] else 'T_full VIOL'}")
