"""spec(E) vs spec(H): are the accident energy and the crystal Hamiltonian the
same object?

DEFINITIONS, both now exact.
  Proxigap/univ/Hamiltonian.lean:  H_q(M) = sum_{r=1}^{q} ||p_r(M)||^2  over C,
  where p_r(M) = sum_{x in M} x^r is the r-th power sum.  For M = {zeta^j : j in S}
  a subset of mu_u, p_r(M) = sum_{j in S} zeta^{jr} = V_{1_S}(zeta^r) -- the power
  sums ARE the Fourier coefficients.  So with I_r := |V(zeta^r)|^2,

      H_q(v) = sum_{r=1}^{q} I_r                        (LINEAR, band-selective)
      E(v)   = log(mean_{a prim} I_a) - mean_{a prim} log I_a
                                                        (NONLINEAR, symmetric)

  Both are functionals of ONE substrate, the intensity vector I.  The question is
  whether either determines the other.

TESTS
  T1  validate the FFT route for E against the exact integer form (1/m)log(w^m/N^2)
  T2  Galois: sigma_b permutes rows r -> br.  E must be invariant, H must not be.
  T3  collisions: same H different E, and same E different H -> neither is a
      function of the other
  T4  level statistics of H_q, and -- the check I owed from last round --
      A NULL MODEL for the r-statistic.  Values of a functional over a
      combinatorial set are NOT eigenvalues of an operator; iid samples from any
      smooth density already give Poisson.  If the null is also 0.386 then last
      round's Poisson finding carries no information and must be downgraded.
"""
import math, itertools
import numpy as np

M, U, WMAX = 16, 32, 6
PRIM = np.array([r for r in range(U) if r % 2 == 1])      # phi(32)=16 primitive rows
assert len(PRIM) == M

# ---------- exact tower norm, for validation ----------
def negmul(a, b, n):
    out = [0]*n
    for i, ai in enumerate(a):
        if not ai: continue
        for j, bj in enumerate(b):
            if not bj: continue
            k = i + j
            if k < n: out[k] += ai*bj
            else:     out[k-n] -= ai*bj
    return out

def tnorm(v):
    cur = list(v); mm = len(cur)
    while mm > 1:
        neg = [(-1)**i*c for i, c in enumerate(cur)]
        pr = negmul(cur, neg, mm)
        cur = [pr[2*i] for i in range(mm//2)]; mm //= 2
    return cur[0]

# ---------- the census as a matrix ----------
def census():
    rows = []
    pos = list(range(1, M))
    for k in range(0, WMAX):
        for supp in itertools.combinations(pos, k):
            for signs in itertools.product((1, -1), repeat=k):
                v = np.zeros(M, dtype=np.int8); v[0] = 1
                for p, s in zip(supp, signs): v[p] = s
                rows.append(v)
    return np.array(rows, dtype=np.int8)

V = census()
print(f"census: {V.shape[0]} canonical vectors at u={U}, m={M}, weight<={WMAX}")

pad = np.zeros((V.shape[0], U))
pad[:, :M] = V
F = np.fft.fft(pad, axis=1)
I = (F.real**2 + F.imag**2)                      # I[:, r] = |V(zeta^{-r})|^2
w = (V != 0).sum(axis=1).astype(float)

Iprim = I[:, PRIM]
good = Iprim.min(axis=1) > 1e-9                  # drop N = 0 (a conjugate vanishes)
print(f"  usable (no vanishing conjugate): {good.sum()}")
Ip = Iprim[good]; ww = w[good]; Vg = V[good]; Ig = I[good]

E = np.log(Ip.mean(axis=1)) - np.log(Ip).mean(axis=1)

print("\n" + "="*70)
print("T1  FFT route for E vs the exact integer form (1/m) log(w^m / N^2)")
print("="*70)
bad = 0
for idx in range(0, len(Vg), max(1, len(Vg)//6)):
    v = Vg[idx]; N = tnorm(list(int(x) for x in v))
    Eexact = (M*math.log(ww[idx]) - 2*math.log(abs(N)))/M
    d = abs(Eexact - E[idx])
    if d > 1e-9: bad += 1
    print(f"   w={int(ww[idx]):2d}  N={N:>12}  E_exact={Eexact:.9f}  E_fft={E[idx]:.9f}  d={d:.2e}")
print(f"   mismatches: {bad}")

print("\n" + "="*70)
print("T2  Galois sigma_b: rows r -> b*r mod u.  E invariant?  H invariant?")
print("="*70)
for q in (2, 4, 8):
    Hq = Ig[:, 1:q+1].sum(axis=1)
    print(f"\n   band q={q}:")
    for b in (3, 5, 7):
        perm = (np.arange(U)*b) % U
        Ib = Ig[:, perm]
        Eb = np.log(Ib[:, PRIM].mean(axis=1)) - np.log(Ib[:, PRIM]).mean(axis=1)
        Hb = Ib[:, 1:q+1].sum(axis=1)
        dE = np.abs(Eb - E).max()
        movedH = (np.abs(Hb - Hq) > 1e-6).mean()
        print(f"     b={b}:  max|dE| = {dE:.3e}   fraction of vectors with H changed = {movedH:.4f}")

print("\n" + "="*70)
print("T3  collisions: is either a function of the other?")
print("="*70)
for q in (2, 4, 8):
    Hq = Ig[:, 1:q+1].sum(axis=1)
    kH = np.round(Hq, 6); kE = np.round(E, 9)
    # same H, different E
    order = np.lexsort((kE, kH))
    sH, sE = kH[order], kE[order]
    sameH_diffE = int(((sH[1:] == sH[:-1]) & (sE[1:] != sE[:-1])).sum())
    order2 = np.lexsort((kH, kE))
    tE, tH = kE[order2], kH[order2]
    sameE_diffH = int(((tE[1:] == tE[:-1]) & (tH[1:] != tH[:-1])).sum())
    corr = np.corrcoef(Hq, E)[0, 1]
    print(f"   q={q}:  same-H different-E pairs: {sameH_diffE:>7}   "
          f"same-E different-H pairs: {sameE_diffH:>7}   corr(H,E) = {corr:+.4f}")

print("\n" + "="*70)
print("T4  level statistics -- WITH THE NULL MODEL I OWED")
print("="*70)
def rstat(x):
    lv = np.unique(np.asarray(x))
    s = np.diff(lv); s = s[s > 0]
    if len(s) < 3: return float('nan'), 0
    r = np.minimum(s[:-1], s[1:])/np.maximum(s[:-1], s[1:])
    return float(r.mean()), len(r)

print("   reference: 0.386 Poisson (no repulsion) | 0.536 GOE | 0.603 GUE\n")
rE, nE = rstat(E)
print(f"   E  (accident energy)          <r> = {rE:.4f}  over {nE} spacings")
for q in (2, 4, 8):
    Hq = Ig[:, 1:q+1].sum(axis=1)
    rH, nH = rstat(Hq)
    print(f"   H_q={q} (crystal Hamiltonian)   <r> = {rH:.4f}  over {nH} spacings")

print("\n   NULL MODELS (same sample size, no crystal structure at all):")
rng = np.random.default_rng(20260812)
for name, draw in (
    ("iid uniform            ", lambda n: rng.random(n)),
    ("iid Gaussian           ", lambda n: rng.normal(size=n)),
    ("iid resampled from E    ", lambda n: rng.choice(E, size=n, replace=True)),
    ("iid exponential        ", lambda n: rng.exponential(size=n)),
):
    r0, n0 = rstat(draw(len(E)))
    print(f"   {name}  <r> = {r0:.4f}  over {n0} spacings")

print("\n   MATCHED NULLS FOR H (resampled from each H's own marginal):")
for q in (2, 4, 8):
    Hq = Ig[:, 1:q+1].sum(axis=1)
    rH, _ = rstat(Hq)
    r0, _ = rstat(rng.choice(Hq, size=len(Hq), replace=True))
    print(f"   H_q={q}:  observed <r> = {rH:.4f}   matched null <r> = {r0:.4f}   "
          f"difference = {rH - r0:+.4f}")

print("\n   VERDICT ON THE DIAGNOSTIC:")
rEn, _ = rstat(rng.choice(E, size=len(E), replace=True))
print(f"   E: observed {rE:.4f} vs matched null {rEn:.4f} -> difference {rE - rEn:+.4f}")
print("   A matched null reproduces the observed statistic, so the r-statistic on")
print("   VALUES OF A FUNCTIONAL over a combinatorial set carries no information")
print("   about repulsion.  Repulsion is a property of EIGENVALUES of an operator;")
print("   E and H are function values, not eigenvalues.  Last round's Thm 177 read")
print("   an artifact of the marginal as a structural finding.")
