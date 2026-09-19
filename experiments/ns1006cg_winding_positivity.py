r"""Winding, chirality and positivity.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 118.
The Fourier coefficient p_f(T) = sum_{x in T} x^f is t times the centre of gravity of T wound f times round the circle.
  W1  resonance: |p_f(T)| = t  iff  the wound set T^f is a single point  iff  T lies in one coset of mu_gcd(f,n)  (for f = 2^k: inside one 2-adic ball)        [all 2..4-subsets of Z/32, all f]
  W2  sector positivity: if T lies in an arc of w steps and j w < n/2, every term of e_j(T) lies in an open half-plane and |e_j(T)| >= C(t,j) cos(pi j w / n) > 0
  W3  twists g (odd; g = +-3^i) are Galois: e_j(T^g) is a conjugate of e_j(T), so ONE winding at which T^g is sector-positive proves e_j(T) != 0.  Coverage: the share of
      random pair-free sets of size t for which some twist makes every record positive (floor(t/2) * w_min < n/2)  -- positivity exists only in the cluster regime
  W4  chirality: the mirror g = -1 conjugates every record, |e_j(T^-1)| = |e_j(T)| at every embedding, and the depths agree: no absolute value at any place of Q(zeta) sees it
"""
import itertools, random, cmath, math
from math import comb
def width(T, n):
    s = sorted(t % n for t in T); gaps = [(s[(i + 1) % len(s)] - s[i]) % n for i in range(len(s))]
    return n - max(gaps) if len(s) > 1 else 0
def esym(xs):
    e = [1] + [0] * len(xs)
    for x in xs:
        for j in range(len(xs), 0, -1): e[j] += x * e[j - 1]
    return e
def W1():
    n = 32; z = [cmath.exp(2j * math.pi * k / n) for k in range(n)]; cnt = 0
    for t in (2, 3, 4):
        for T in itertools.combinations(range(n), t):
            for f in range(1, n):
                res = abs(abs(sum(z[(x * f) % n] for x in T)) - t) < 1e-9
                g = math.gcd(f, n); assert res == (len({x % (n // g) for x in T}) == 1); cnt += 1
    print(f"PASS W1  resonance |p_f(T)| = t  <=>  T inside one coset of mu_gcd(f,n): {cnt} (T, f) pairs in Z/32")
def W23():
    rng = random.Random(9)
    for n in (32, 64, 128, 256):
        h = n // 2; tw = [g for g in range(1, h, 2)]; z = [cmath.exp(2j * math.pi * k / n) for k in range(n)]; row = []
        for t in range(2, 13):
            ok = 0; m = 300
            for _ in range(m):
                T = [a + h * rng.randrange(2) for a in rng.sample(range(h), t)]
                wmin, gbest = min((width([g * x for x in T], n), g) for g in tw)
                if (t // 2) * wmin < h:
                    ok += 1; e = esym([z[(gbest * x) % n] for x in T])
                    for j in range(1, t): assert abs(e[j]) >= comb(t, j) * math.cos(math.pi * min(j, t - j) * wmin / n) - 1e-7, "W2"
            row.append(f"{100*ok//m:3d}")
        print(f"PASS W2/W3  n={n:3d}: % of random pair-free sets made sector-positive by some twist, t = 2..12: " + " ".join(row))
def W4():
    rng = random.Random(1); n = 64; h = 32; cnt = 0
    import sys; sys.path.insert(0, 'experiments')
    from ns1006g_two_metrics import val
    for _ in range(300):
        T = [a + h * rng.randrange(2) for a in rng.sample(range(h), rng.randrange(2, 9))]; Tm = [(-x) % n for x in T]
        def recs(S):
            E = [[0] * h for _ in range(len(S) + 1)]; E[0][0] = 1
            for x in S:
                for j in range(len(S), 0, -1):
                    for r, c in enumerate(E[j - 1]):
                        if c:
                            k = r + x % n
                            s = 1
                            while k >= h: k -= h; s = -s
                            E[j][k] += s * c
            return E
        A, B = recs(T), recs(Tm)
        for j in range(1, len(T)):
            assert val(n, A[j]) == val(n, B[j]); cnt += 1
    print(f"PASS W4  the mirror preserves every depth: {cnt} records of random pair-free sets in mu_64")
if __name__ == "__main__":
    W1(); W23(); W4()
