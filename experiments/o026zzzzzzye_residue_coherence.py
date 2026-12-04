"""Round note §364: the cost of a condition is its residue-symbol coherence; the prime enters through its torus
(about a minute).

At the Fermat prime p = 65537 (F_p^* = Z/2^16, all tower), labels mu_256, alpha in mu_512 odd, c a label, N = 131,
reflection ratio rho(U) = prod(c - alpha y) / prod(y (y - alpha)).
Claims.
 (a) [T] On a 32 x 32 grid of (alpha, c), dlog(rho) over 400 random subsets is constant modulo 2^d with d = 8 = log2 L
     for exactly 32 pairs and d = 0 for the other 992; the coherent pairs are exactly c = alpha^2.
 (b) [P] For c = alpha^2 the two reflection poles coincide, each factor is -alpha/y, and rho = (-alpha)^N / prod U:
     a product-of-labels condition.  (-alpha)^N has odd exponent in mu_512 while prod U is in mu_256, so rho != 1:
     no accidents (measured 0 against chance 9.2 on 6e5 subsets).
 (c) [D] Principle: a condition costs log2 of the smallest subgroup coset of the torus containing its values.  The
     group law (product of labels, values in mu_L) is the maximally coherent condition; generic conditions are
     incoherent and cost log2 r.  The prime enters through the subgroup lattice of its torus (factors of r - 1, or
     r + 1 for circle domains): Fermat primes are all tower, Mersenne primes carry the tower on the circle group,
     BLS12-381 has 2-adicity 32 and an odd part of about 2^223.
"""
import numpy as np

p = 65537; L = 256; g = 3
w = pow(g, (p - 1) // (2 * L), p)
dl = np.zeros(p, dtype=np.int64); x = 1
for e in range(p - 1): dl[x] = e; x = x * g % p
lab = np.array([pow(w, 2 * e, p) for e in range(L)], dtype=np.int64)
nr = np.random.default_rng(3); N = L // 2 + 3
sel = np.argsort(nr.random((400, L - 1)), axis=1)[:, :N] + 1


def lr_of(ai, ci, s):
    alpha = pow(w, 2 * ai + 1, p); c = int(lab[ci]); y = lab[s]
    return (dl[(c - alpha * y) % p].sum(1) - dl[y * ((y - alpha) % p) % p].sum(1)) % (p - 1)


if __name__ == "__main__":
    coh = []; depth0 = 0
    for ai in range(0, L, 8):
        for ci in range(1, L, 8):
            lr = lr_of(ai, ci, sel)
            d = 0
            while d < 16 and len(set((lr % (1 << (d + 1))).tolist())) == 1: d += 1
            if d == 0: depth0 += 1
            else: coh.append((2 * ai + 1, 2 * ci, d, int(lr[0] % 256)))
    print(f"(a) coherent pairs {len(coh)}, depth-0 pairs {depth0}; depths {sorted(set(t[2] for t in coh))}")
    assert len(coh) == 32 and depth0 == 992 and all(t[2] == 8 for t in coh)
    assert all((ec - 2 * ea) % (2 * L) == 0 for ea, ec, _, _ in coh)            # c = alpha^2
    assert all(t[3] == 128 for t in coh)
    ea, ec, _, _ = coh[0]; hits = 0; S = 0
    while S < 600000:
        s = np.argsort(nr.random((20000, L - 1)), axis=1)[:, :N] + 1
        hits += int((lr_of((ea - 1) // 2, ec // 2, s) == 0).sum()); S += 20000
    print(f"(b) c = alpha^2: accidents {hits} on {S} subsets (chance {S / p:.1f})")
    assert hits == 0
    print("ok")
