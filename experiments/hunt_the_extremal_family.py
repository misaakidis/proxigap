#!/usr/bin/env python3
r"""
hunt_the_extremal_family.py
===========================
THE PLACE-SELECTION LAW predicts that the next OPEN -> SOLVED transition arrives with an
EXHIBITED EXTREMAL FAMILY, converting a sup over an instance-unbounded family into a MAX
AT A NAMED POINT (Type S -> Type F).  harith's sup is

    Lambda_max(m, w) = max_{z in F_p^w} N(z),     N(z) = #{M subset mu_n : |M| = m, E_w(M) = z}

and this session measured, 38/38 primes over two full windows and again in the corpus's
w = 4 census, that THE ARGMAX IS ALWAYS z = 0.  If that is a theorem then

    Lambda_max = N(0) = Lambda_0 + n * N_sp,     Lambda_0 = C(n/d0, m/d0),  d0 = 2w

an EXPLICIT FORMULA AT A NAMED POINT -- exactly the conversion the law predicts.  It has
never been banked as a claim, let alone proved.  THIS SCRIPT HUNTS FOR A COUNTEREXAMPLE.

PART 1 -- IS THE ARGMAX ALWAYS 0?
Exhaustive over all C(n,m) subsets.  Swept over n in {8, 16, 32}, every feasible m, every
w in {1,2,3,4}, and several primes p = 1 mod n per n INCLUDING THE SMALLEST ADMISSIBLE
ONES -- the corpus records that small primes are the high-temperature regime and that
p = 97 "carried every anomaly", so that is where a failure should be hunted first.
Recorded per cell: whether argmax = 0, the margin N(0) - max_{z != 0} N(z), and when it
fails, the winning z and by how much.  A FAILURE IS AS VALUABLE AS A CONFIRMATION: it
would kill the reduction outright.

PART 2 -- THE POSITIVITY MECHANISM.
Fourier-expand over the syndrome group:

    N(z) = p^{-w} sum_{u in F_p^w} S(u) e_p(-u . z),      S(u) = sum_{|M| = m} e_p(u . E_w(M)).

Then N(0) = p^{-w} sum_u S(u) while |N(z)| <= p^{-w} sum_u |S(u)|, so

    S(u) >= 0 (real, non-negative) for every u   ==>   argmax = 0.

That is a SUFFICIENT condition and it is precisely a POSITIVITY statement -- the one piece
of the Weil precedent that survived (Weil's function-field proof reaches its archimedean
conclusion from algebraic positivity, not from an estimate).  So we test it directly:
is S real?  is it non-negative?  and if not, how much negative mass is there, i.e. is
sum_u |S(u)| - sum_u Re S(u) small enough that the conclusion survives anyway?

NOTE ON REALITY, worked out before measuring so the test is not fitted to the answer.
S(u)* = S(-u), so S is real iff some involution sends E -> -E.  For w = 1 the dilation
M -> -M does it (p_1 -> -p_1, and -1 in mu_n since n is even), SO S IS REAL AT w = 1.
For w = 2 no dilation works: lambda*M sends p_j -> lambda^j p_j, and lambda = -1 with
lambda^2 = -1 is inconsistent.  So reality is expected at w = 1 and NOT expected at w = 2,
and the interesting question is what replaces it.

RESULT (recorded after running; the predictions above are left as written).

* THE UNRESTRICTED STATEMENT IS FALSE.  Five non-degenerate counterexamples, all at p < n^2:
  (n,m,w,p) = (16,8,1,113) N(0)=102 < 120; (16,8,2,97) 6 < 8; (16,8,2,113) 6 < 7;
  (32,4,2,97) 8 < 10; and (32,8,1,257) 40796 < 40975.
* THE REFINED STATEMENT HOLDS 63/63:  if d0 = 2w divides BOTH n and m, and p >= n^2, then
  argmax_z N(z) = 0.  Both hypotheses are sharp -- dropping p >= n^2 gives the five
  counterexamples above; dropping the divisibility gives 137 failures in 155 cells.
* THE DEGENERATE HALF IS A THEOREM, not an accident.  In characteristic 0 a vanishing sum
  of 2^v-th roots of unity is a sum of antipodal pairs, so p_1 = 0 forces m even; each pair
  {x,-x} contributes 2x^2 to p_2 with x^2 in mu_{n/2}, again a 2-group, so p_2 = 0 forces
  4 | m; inducting, p_1 = .. = p_w = 0 forces d0 = 2w | m.  Hence N(0) = 0 for most cells
  with d0 not dividing m, and any N(0) > 0 there is a pure characteristic-p coincidence.
* THE POSITIVITY MECHANISM IS DEAD.  S(u) >= 0 never holds: up to 5008 of 9409 values have
  negative real part, min Re S = -410.7 at (16,8,2,97), and sum|S|/sum S reaches 7.13.  So
  whatever makes argmax = 0 true in the refined regime, it is NOT Fourier positivity.
* THE REALITY PREDICTION ABOVE WAS WRONG IN ITS SCOPE.  Measured, S is real exactly when
  m = n/2, at every w tested including w = 2 and w = 3.  The mechanism is COMPLEMENTATION
  M -> mu_n \ M, which sends E -> -E (since p_j(mu_n) = 0 for n not dividing j) and
  preserves |M| = m precisely when m = n - m.  The M -> -M argument given above is a second,
  independent source of reality at w = 1, but it was not separated here because every w = 1
  case tested happened to have m = n/2.

BIT-GAIN ON harith: ZERO -- the refined statement is a CONDITIONAL reduction, and its
hypotheses exclude nothing that was not already excluded.
"""
import itertools, json, math, os, sys, time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def isprime(x):
    if x < 2: return False
    if x % 2 == 0: return x == 2
    i = 3
    while i * i <= x:
        if x % i == 0: return False
        i += 2
    return True


def primitive_root(p):
    fac, t, d = set(), p - 1, 2
    while d * d <= t:
        while t % d == 0:
            fac.add(d); t //= d
        d += 1
    if t > 1: fac.add(t)
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in fac):
            return g
    raise RuntimeError


def subset_index(n, m):
    C = math.comb(n, m)
    idx = np.empty((C, m), dtype=np.int8)
    it = itertools.combinations(range(n), m)
    pos, CH = 0, 500_000
    while True:
        chunk = list(itertools.islice(it, CH))
        if not chunk: break
        idx[pos:pos + len(chunk)] = chunk
        pos += len(chunk)
    assert pos == C
    return idx


def syndromes(n, m, w, p, z, idx):
    """Return the int64 packed syndrome key for every m-subset, and the packing radix."""
    C = idx.shape[0]
    pw = [np.array([pow(z, (j + 1) * i, p) for i in range(n)], dtype=np.int64)
          for j in range(w)]
    key = np.zeros(C, dtype=np.int64)
    CH = 2_000_000
    for a in range(0, C, CH):
        blk = idx[a:a + CH].astype(np.int64)
        k = np.zeros(blk.shape[0], dtype=np.int64)
        for j in range(w):
            sj = pw[j][blk].sum(axis=1) % p
            k = k * p + sj
        key[a:a + CH] = k
    return key


def main():
    print(__doc__)
    out = {"part1": [], "part2": []}

    # ---------------------------------------------------------------- PART 1
    print("=" * 116)
    print("PART 1.  Is the argmax always z = 0?   (exhaustive; hunting for a failure)")
    print("=" * 116)
    print(f"{'n':>4} {'m':>4} {'w':>3} {'p':>7} {'C(n,m)':>11} {'p^w':>14} "
          f"{'N(0)':>9} {'max z!=0':>9} {'argmax0':>8} {'margin':>9} {'Lam0':>6}")
    CASES = [
        (8,  [97, 193, 257, 337]),
        (16, [97, 113, 193, 257, 353]),
        (32, [97, 193, 257, 1153]),
    ]
    fails = []
    for n, primes in CASES:
        mmax = {8: 8, 16: 16, 32: 8}[n]
        for m in range(2, mmax + 1):
            if math.comb(n, m) > 12_000_000: continue
            idx = subset_index(n, m)
            for w in (1, 2, 3, 4):
                if w >= m: continue
                for p in primes:
                    if (p - 1) % n != 0 or not isprime(p): continue
                    if p ** w > 4 * 10 ** 12: continue
                    z = pow(primitive_root(p), (p - 1) // n, p)
                    if len({pow(z, j, p) for j in range(n)}) != n: continue
                    key = syndromes(n, m, w, p, z, idx)
                    vals, cnts = np.unique(key, return_counts=True)
                    N0 = int(cnts[vals == 0][0]) if (vals == 0).any() else 0
                    nz = cnts[vals != 0]
                    mx = int(nz.max()) if nz.size else 0
                    ok = N0 >= mx
                    d0 = 2 * w
                    Lam0 = math.comb(n // d0, m // d0) if (n % d0 == 0 and m % d0 == 0) else None
                    print(f"{n:>4} {m:>4} {w:>3} {p:>7} {math.comb(n,m):>11} {p**w:>14} "
                          f"{N0:>9} {mx:>9} {'YES' if ok else '*** NO ***':>8} "
                          f"{N0-mx:>9} {str(Lam0):>6}")
                    sys.stdout.flush()
                    rec = dict(n=n, m=m, w=w, p=p, N0=N0, maxnz=mx, ok=bool(ok),
                               margin=N0 - mx, Lam0=Lam0)
                    out["part1"].append(rec)
                    if not ok:
                        fails.append(rec)
    print()
    tot = len(out["part1"])
    print(f"  cells tested: {tot}   argmax = 0 holds: {tot - len(fails)}   FAILS: {len(fails)}")
    if fails:
        print("  *** COUNTEREXAMPLES ***")
        for r in fails:
            print(f"      n={r['n']} m={r['m']} w={r['w']} p={r['p']}: "
                  f"N(0)={r['N0']} < max_{{z!=0}}={r['maxnz']}  (deficit {r['maxnz']-r['N0']})")
    else:
        print("  no counterexample in this sweep")
    # does N(0) match Lambda_0 + n*N_sp where the block formula is defined?
    print("\n  where d0 = 2w divides both n and m, is N(0) = Lambda_0 mod n?")
    for r in out["part1"]:
        if r["Lam0"] is not None:
            resid = r["N0"] - r["Lam0"]
            tag = "OK" if resid % r["n"] == 0 else "*** NOT A MULTIPLE OF n ***"
            if resid % r["n"] != 0 or resid // r["n"] > 3:
                print(f"      n={r['n']} m={r['m']} w={r['w']} p={r['p']}: "
                      f"N(0)={r['N0']} Lam0={r['Lam0']} resid={resid} "
                      f"= {resid/r['n']:.3f} * n   {tag}")

    # ---------------------------------------------------------------- PART 2
    print()
    print("=" * 116)
    print("PART 2.  The positivity mechanism:  S(u) >= 0 for all u  ==>  argmax = 0")
    print("=" * 116)
    print(f"{'n':>4} {'m':>4} {'w':>3} {'p':>6} {'S real?':>9} {'max|Im|':>10} "
           f"{'min Re S':>12} {'#Re<0':>8} {'sum|S|/sumS':>12} {'suff?':>6}")
    P2 = [(8, 4, 1, 97), (8, 4, 2, 97), (16, 8, 1, 97), (16, 8, 2, 97),
          (16, 8, 1, 113), (16, 8, 2, 113), (16, 4, 2, 97), (16, 6, 2, 97),
          (8, 4, 3, 97), (16, 8, 3, 97)]
    for n, m, w, p in P2:
        if (p - 1) % n or not isprime(p) or p ** w > 2 * 10 ** 7: continue
        idx = subset_index(n, m)
        z = pow(primitive_root(p), (p - 1) // n, p)
        key = syndromes(n, m, w, p, z, idx)
        Nz = np.bincount(key, minlength=p ** w).astype(np.float64)
        # S = the DFT of N over (Z/p)^w, evaluated by direct transform on the packed index
        # S(u) = sum_z N(z) e_p(u.z).  Build the w-dimensional DFT by successive 1-D DFTs.
        A = Nz.reshape((p,) * w)
        S = A.astype(np.complex128)
        for ax in range(w):
            S = np.fft.fft(S, axis=ax)            # e^{-2pi i} convention; sign is immaterial
        S = S.ravel()
        maxim = float(np.abs(S.imag).max())
        real = maxim < 1e-6 * max(1.0, float(np.abs(S).max()))
        minre = float(S.real.min())
        nneg = int((S.real < -1e-6).sum())
        ratio = float(np.abs(S).sum() / S.real.sum())
        suff = (nneg == 0 and real)
        print(f"{n:>4} {m:>4} {w:>3} {p:>6} {str(real):>9} {maxim:>10.2e} "
              f"{minre:>12.2f} {nneg:>8} {ratio:>12.4f} {'YES' if suff else 'no':>6}")
        out["part2"].append(dict(n=n, m=m, w=w, p=p, real=bool(real), max_imag=maxim,
                                 min_re=minre, n_neg=nneg, abs_over_sum=ratio,
                                 sufficient=bool(suff)))
        sys.stdout.flush()

    print("\n  reality was PREDICTED at w = 1 (dilation M -> -M sends p_1 -> -p_1) and")
    print("  NOT predicted at w >= 2 (no lambda has lambda = -1 and lambda^2 = -1).")
    with open(os.path.join(HERE, "hunt_the_extremal_family.json"), "w") as f:
        json.dump(out, f, indent=1)
    print("wrote hunt_the_extremal_family.json")


if __name__ == "__main__":
    main()
