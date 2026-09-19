r"""The ternary cube, its centre, its diagonals, and which of its points are accidents.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 83.
A pair-free set T in mu_32 is the point x(T) in {-1,0,1}^16 of the lattice Z[zeta] = Z^16, and x(T) IS its centre of gravity e_1(T) = sum x_a zeta^a.  An accident of e_1 at the sheet g is a cube point
in the ideal lattice  Lambda_g = { a : sum a_c omega^(g c) = 0 mod p }  (index p): a SHORT VECTOR of that lattice.   Energy: |N(alpha)| <= ||alpha||_2^h = weight^(h/2).
  C1  all 3^16 cube points, p = 97, sheet g = 1: accidents by weight against the thermal count  C(16,w) 2^w / p.   Weights 1 and 2 have norm a power of 2 (units and chords): never accidents.
  C2  the 2^16 diagonals (full sections, weight 16): 2-adic depth of the norm, room left for odd primes, accident sheets at several p against h/p.
      The main diagonal sum zeta^a = 2/(1 - zeta) has norm 2^(h-1): all of its energy is at the prime 2, it is never an accident."""
import sys, math, itertools, collections
import numpy as np
h = 16; n = 32
def root(p):
    for a in range(2, p):
        w = pow(a, (p - 1) // n, p)
        if pow(w, h, p) == p - 1: return w
if __name__ == "__main__":
    p = 97; w = root(p); pw = np.array([pow(w, c, p) for c in range(h)], dtype=np.int64)
    lo = np.array(list(itertools.product((-1, 0, 1), repeat=8)), dtype=np.int64)            # 6561 x 8
    slo = (lo @ pw[:8]) % p; wlo = np.abs(lo).sum(axis=1); shi = (lo @ pw[8:]) % p; whi = wlo
    acc = collections.Counter()
    for i in range(len(lo)):                                                               # high half fixed, low half vectorised
        hit = (slo + shi[i]) % p == 0
        for ww, c in zip(*np.unique(wlo[hit] + whi[i], return_counts=True)): acc[int(ww)] += int(c)
    print(f"C1  p = {p}, sheet 1: cube points in the ideal lattice, by weight (found / thermal C(16,w) 2^w / p):")
    print("     " + "  ".join(f"w={ww}: {acc.get(ww, 0)}/{math.comb(16, ww) * 2 ** ww / p:.1f}" for ww in range(1, 17)))
    print(f"     total {sum(acc.values()) - acc.get(0, 0)} against (3^16 - 1)/p = {(3 ** 16 - 1) / p:.0f};   shortest accident: weight {min(k for k in acc if k > 0)}")
    # C2 diagonals
    Z = np.exp(2j * np.pi * np.outer(np.arange(h), np.arange(1, n, 2)) / n)                 # all 16 embeddings
    D = np.array(list(itertools.product((-1, 1), repeat=h)), dtype=np.int64)
    Nrm = np.rint(np.prod(np.abs(D @ Z), axis=1)).astype(np.int64)
    v2 = np.array([((int(x) & -int(x)).bit_length() - 1) if x else 99 for x in Nrm]); odd = np.array([int(x) >> int(v) if x else 0 for x, v in zip(Nrm, v2)])
    print(f"C2  {len(D)} diagonals: v_2(N) histogram {dict(sorted(collections.Counter(v2.tolist()).items()))}")
    print(f"     main diagonal: N = {Nrm[-1]} = 2^{int(math.log2(Nrm[-1]))};  mean log2 N = {np.log2(Nrm[Nrm > 0]).mean():.2f} of which 2-adic {v2[Nrm > 0].mean():.2f}, odd part {np.log2(odd[Nrm > 0]).mean():.2f};  energy cap (h/2) log2 h = {h / 2 * math.log2(h):.0f}")
    for q in (97, 193, 257, 449, 641):
        wq = root(q); sheets = 0
        for g in range(1, n, 2):
            pq = np.array([pow(wq, g * c % n, q) for c in range(h)], dtype=np.int64); sheets += int(((D @ pq) % q == 0).sum())
        print(f"     p = {q}: accident sheets on diagonals {sheets}  (thermal 2^16 * h / p = {2 ** 16 * h / q:.0f});  diagonals with odd part < p (no room): {int((odd < q).sum())}")
