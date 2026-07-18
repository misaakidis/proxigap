"""Pencil-annealed gas-death experiment (rung 16->8, m=3).

Question: does averaging the per-rung S-census over the FRI fold pencil
{f0 + lam*f1} reproduce the full-word-space average (annealed gas-death),
outside identified invariant structures?

Setup: p prime, mu_16 in F_p^*, folded words g live on mu_16; the next
rung's census (16->8) enumerates ALL members (q0,q1) in P_{<2} x P_{<1}
(m=3 => m0=2, m1=1) and counts, per member,
  S      = #{y in mu_8 : A^2 = y B^2, (A,B) != (0,0)},  A=q0(y)-g_e(y), B=q1-g_o(y)
  agr    = 2*#{A=B=0} + S    (rung identity, exact)
Statistics per word: Smax, T_s = #members with S >= s (s=3..8), AGRmax.

Experiments:
  BASE  300 uniform random words on mu_16          -> baseline distribution
  E1    8 random pencils (f0,f1 uniform), all lam  -> pencil avg vs baseline
  E2    plant bad word b at lam*=17: f0 = b - 17*f1, f1 uniform (8 reps)
        -> count lam with T_s(lam) above baseline p99
  E3a   scalar pencil: f0 = b, f1 = 3*b            -> expect ALL lam bad
  E3b   even x even pencil (both fiber words h(x^2))-> whole pencil even class
Bad word b = argmax T_4 over search pool (300 random + 100 even + 100 odd).
"""
import numpy as np

rng = np.random.default_rng(20260718)

def primitive_root(p):
    fac = []
    x, q = p - 1, 2
    while q * q <= x:
        if x % q == 0:
            fac.append(q)
            while x % q == 0:
                x //= q
        q += 1
    if x > 1:
        fac.append(x)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g

class Rung:
    def __init__(self, p):
        self.p = p
        g = primitive_root(p)
        xi = pow(g, (p - 1) // 16, p)            # order 16
        self.D16 = np.array([pow(xi, i, p) for i in range(16)], dtype=np.int64)
        # pairs: index i and i+8 are (x, -x) since xi^8 = -1
        assert (self.D16[8] + self.D16[0]) % p == 0
        self.x = self.D16[:8]
        self.y = (self.x * self.x) % p           # mu_8
        self.inv2 = pow(2, p - 2, p)
        self.invx = np.array([pow(int(v), p - 2, p) for v in self.x], dtype=np.int64)
        a = np.arange(p, dtype=np.int64)
        # q0(y) = a0 + a1*y for all (a0,a1): shape (p,p,8)
        self.q0val = (a[:, None, None] + (a[None, :, None] * self.y[None, None, :]) % p) % p

    def split(self, gword):
        p = self.p
        ge = ((gword[:8] + gword[8:]) % p * self.inv2) % p
        go = ((gword[:8] - gword[8:]) % p * self.inv2 % p * self.invx) % p
        return ge, go

    def census(self, gword):
        """Return Smax, T[s] for s=0..8, AGRmax over all p^3 members."""
        p = self.p
        ge, go = self.split(gword)
        A = (self.q0val - ge[None, None, :]) % p          # (p,p,8)
        A2 = (A * A) % p
        Az = (A == 0)
        T = np.zeros(9, dtype=np.int64)
        Smax = 0
        AGRmax = 0
        b = np.arange(p, dtype=np.int64)
        Ball = (b[:, None] - go[None, :]) % p             # (p,8)
        B2y = (Ball * Ball) % p * self.y[None, :] % p
        Bz = (Ball == 0)
        for b0 in range(p):
            cond = (A2 == B2y[b0][None, None, :])          # A^2 = y B^2
            both0 = Az & Bz[b0][None, None, :]
            Spts = cond & ~both0
            Scnt = Spts.sum(axis=2)                        # (p,p)
            agr = 2 * both0.sum(axis=2) + Scnt
            sm = int(Scnt.max())
            Smax = max(Smax, sm)
            AGRmax = max(AGRmax, int(agr.max()))
            hist = np.bincount(Scnt.ravel(), minlength=9)
            csum = hist[::-1].cumsum()[::-1]               # T_s = #members S>=s
            T += csum
        return Smax, T, AGRmax

def rand_word(p):
    return rng.integers(0, p, 16, dtype=np.int64)

def even_word(p):
    h = rng.integers(0, p, 8, dtype=np.int64)
    return np.concatenate([h, h])                          # g(-x)=g(x)

def odd_word(p, R):
    h = rng.integers(0, p, 8, dtype=np.int64)
    return np.concatenate([(R.x * h) % p, (-R.x * h) % p]) # g(-x)=-g(x)

def pencil_stats(R, f0, f1, lams, s_ref, thresh):
    """Return per-lambda T_{s_ref}, count above thresh."""
    p = R.p
    Ts = []
    for lam in lams:
        g = (f0 + lam * f1) % p
        _, T, _ = R.census(g)
        Ts.append(int(T[s_ref]))
    Ts = np.array(Ts)
    return Ts, int((Ts > thresh).sum())

def main():
    p = 97
    R = Rung(p)
    print(f"p={p}, rung 16->8, m=3, members=p^3={p**3}")

    # ---- baseline ----
    base_T = []
    base_Smax = []
    for _ in range(300):
        Smax, T, _ = R.census(rand_word(p))
        base_T.append(T)
        base_Smax.append(Smax)
    base_T = np.array(base_T)
    base_Smax = np.array(base_Smax)
    s_ref = 4
    mean4, sd4 = base_T[:, s_ref].mean(), base_T[:, s_ref].std()
    p99 = np.percentile(base_T[:, s_ref], 99)
    print(f"BASE  T_{s_ref}: mean={mean4:.1f} sd={sd4:.1f} p99={p99:.0f}  "
          f"Smax hist={np.bincount(base_Smax)}")

    # ---- bad-word search ----
    pool = [rand_word(p) for _ in range(300)] + \
           [even_word(p) for _ in range(100)] + [odd_word(p, R) for _ in range(100)]
    scores = []
    for w in pool:
        Smax, T, _ = R.census(w)
        scores.append((int(T[s_ref]), Smax))
    scores = np.array([s[0] for s in scores])
    ib = int(scores.argmax())
    b = pool[ib]
    kind = "random" if ib < 300 else ("even" if ib < 400 else "odd")
    print(f"BAD   b: pool-argmax T_{s_ref}={scores[ib]} (kind={kind}; "
          f"baseline mean {mean4:.1f})")

    lams = np.arange(p)

    # ---- E1 random pencils ----
    for i in range(8):
        f0, f1 = rand_word(p), rand_word(p)
        Ts, nbad = pencil_stats(R, f0, f1, lams, s_ref, p99)
        print(f"E1.{i} pencil avg T_{s_ref}={Ts.mean():.1f} max={Ts.max()} "
              f"#lam>p99: {nbad}")

    # ---- E2 planted ----
    lam_star = 17
    for i in range(8):
        f1 = rand_word(p)
        f0 = (b - lam_star * f1) % p
        Ts, nbad = pencil_stats(R, f0, f1, lams, s_ref, p99)
        others = np.delete(Ts, lam_star)
        print(f"E2.{i} plant@{lam_star}: T(lam*)={Ts[lam_star]} "
              f"others avg={others.mean():.1f} max={others.max()} "
              f"#lam>p99: {nbad}")

    # ---- E3a scalar pencil ----
    f0, f1 = b, (3 * b) % p
    Ts, nbad = pencil_stats(R, f0, f1, lams, s_ref, p99)
    print(f"E3a scalar: avg={Ts.mean():.1f} min={Ts.min()} #lam>p99: {nbad} "
          f"(lam=-1/3 -> zero word excluded from claim)")

    # ---- E3b even x even pencil ----
    f0, f1 = even_word(p), even_word(p)
    Ts, nbad = pencil_stats(R, f0, f1, lams, s_ref, p99)
    print(f"E3b even^2: avg={Ts.mean():.1f} max={Ts.max()} #lam>p99: {nbad}")
    # even-class baseline for comparison
    ev_T = []
    for _ in range(100):
        _, T, _ = R.census(even_word(p))
        ev_T.append(int(T[s_ref]))
    print(f"      even-class baseline T_{s_ref}: mean={np.mean(ev_T):.1f} "
          f"(vs random-word {mean4:.1f})")

if __name__ == "__main__":
    main()
