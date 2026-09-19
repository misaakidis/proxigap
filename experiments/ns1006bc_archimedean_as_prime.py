"""The archimedean place as a prime with residue -1.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 63.
Artin reciprocity for Q(zeta_n): a prime q acts on the sheets through its residue q mod n (coprime to n); the real place acts as -1 (complex conjugation).
So the place at infinity is "a prime = -1 mod n": f = 2 (C over R), h/2 places, Frobenius = the mirror.  It has no size of its own: its size is the observer's resolution.
An archimedean 'accident at resolution eps' := |alpha^g|^2 < eps * E|alpha|^2 at a complex place; for a complex Gaussian this has probability eps, i.e. q^-2 with q = eps^(-1/2):
PREDICTION  number of (record, complex place) pairs below resolution = (h/2) * eps * #records  -- the same formula (h/f) q^-f as for a prime q = -1 mod n (section 58).
Test on the 99 150 records of mu_32 (E|e_k|^2 = C(t,k) for independent phases), eps = q^-2 for q = 31, 223 (the primes = -1 mod 32 of section 58) and q = 97, 1153;
split by whether the record is mirror-symmetric up to a root of unity (then |alpha|^2 is the square of ONE real number and the probability is ~ sqrt(eps), the mirror discount)."""
import sys, itertools, math
import numpy as np
sys.path.insert(0, 'experiments')
from ns1006au_spin_ladder import records, n, h
if __name__ == "__main__":
    sets = [tuple([0] + [a + h * s for a, s in zip(A, S)]) for t in range(2, 6) for A in itertools.combinations(range(1, h), t - 1) for S in itertools.product((0, 1), repeat=t - 1)]
    recs = []; var = []
    for T in sets:
        E = records(T)
        for k in range(1, len(T)): recs.append(E[k]); var.append(math.comb(len(T), k))
    M = np.array(recs, dtype=np.int64); var = np.array(var, dtype=float)
    M2 = np.concatenate([M, -M], axis=1); Sg = np.zeros_like(M2); Sg[:, [(-c) % n for c in range(n)]] = M2           # sigma_{-1}
    mirror = np.zeros(len(recs), dtype=bool)
    for j in range(n): mirror |= (np.roll(M2, j, axis=1) == Sg).all(axis=1)
    Z = np.exp(2j * np.pi * np.outer(np.arange(h), np.arange(1, n // 2, 2)) / n)                                  # h/2 = 8 complex places: g = 1, 3, ..., 15
    A2 = np.abs(M @ Z) ** 2 / var[:, None]
    print(f"{len(recs)} records, {int(mirror.sum())} mirror-symmetric up to a root of unity; mean of |alpha|^2 / C(t,k) = {A2.mean():.3f}")
    print("    q    eps = q^-2 | below resolution: all / generic / mirror | predicted (h/2) eps # for generic | prime q of section 58: found")
    found = {31: 1616, 223: 32}
    for q in (31, 97, 223, 1153):
        eps = q ** -2.0; B = A2 < eps
        print(f"{q:5d} {eps:12.2e} | {int(B.sum()):6d} / {int(B[~mirror].sum()):6d} / {int(B[mirror].sum()):6d} | {(h / 2) * eps * int((~mirror).sum()):10.1f} | {found.get(q, '-')}")
    # --- which records carry the accidents at the finite primes: share of the mirror-symmetric ones (baseline = their share of all records) ---
    from ns1006ax_frozen_spins import pgcd
    phi = [1] + [0] * (h - 1) + [1]; base = mirror.mean()
    print(f"\nshare of mirror-symmetric records: {base:.4f}.   accident primes on mirror records / on all records, and the enrichment factor:")
    for p in (97, 193, 257, 17, 113, 31, 223):
        f = next(j for j in range(1, h + 1) if pow(p, j, n) == 1); tot = 0; mir = 0
        for i, al in enumerate(recs):
            d = (len(pgcd(list(phi), list(al), p)) - 1) // f
            tot += d; mir += d * bool(mirror[i])
        print(f"   p={p:4d} (p mod 32 = {p % n:2d}, f={f}):  {mir:6d} / {tot:6d} = {mir / max(tot, 1):.3f}   enrichment x{mir / max(tot, 1) / base:.1f}")
