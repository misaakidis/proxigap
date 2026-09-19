r"""Is the carry the ternary tree?   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 117.
A fibre {x, -x} of the fold has two occupancy bits (a, b); its carry status is K (00), P (01 or 10), G (11) -- the generate / propagate / kill alphabet of an adder.
  K1  counting by status is (1 + 2x + x^2)^h = (K + P + G)^h; the sets that generate no carry are the pair-free sets, 3^h of them (the ternary tree)       [all subsets of Z/16]
  K2  the fold is a half adder: modulo 2 (in Z[zeta]/2 = F_2[Z/h], where -1 = 1),  E_T(Y) = prod_{P fibres} (1 + x Y) * prod_{G fibres} (1 + x^2 Y^2)  -- sum bit a XOR b stays in this octave, carry bit a AND b
      moves to the variable Y^2 of the next one                                                                                                         [random subsets of Z/16, Z/32]
  K3  the carry of a record is a sign: for T = (A, eps), e_j(T) = sum_S (prod eps) (-1)^{wrap(S)} zeta^{sigma_A(S) mod h}, wrap(S) = floor(sigma_A(S)/h); for the positive
      lift, where the first digit vanishes, the second digit is  kappa_j(r) = N_r/2 + N_r^-  (mod 2):  the carry of the COUNT plus the parity of the odd WRAPS   [random A, h = 16]
"""
import itertools, random, collections
from math import comb
def K1():
    n = 16; h = 8; c = collections.Counter()
    for m in range(1 << n):
        P = G = 0
        for a in range(h):
            b = (m >> a & 1) + (m >> (a + h) & 1); P += b == 1; G += b == 2
        c[(P, G)] += 1
    for (P, G), v in c.items(): assert v == comb(h, P) * comb(h - P, G) * 2 ** P
    assert sum(v for (P, G), v in c.items() if G == 0) == 3 ** h
    print(f"PASS K1  all 65536 subsets of Z/16: #(P singles, G pairs) = C(8;P,G) 2^P, i.e. (1+2x+x^2)^8; no carry generated <=> pair-free: 3^8 = {3**h} sets")
def K2():
    rng = random.Random(3); cnt = 0
    for n in (16, 32):
        h = n // 2
        def mulpt(E, v, step):                                   # E(Y) * (1 + q^v Y^step) in Z[zeta]/2 = F_2[q]/(q^h + 1) = F_2[Z/h][Y]; coefficients = bitmasks over Z/h
            v %= h; rot = lambda f: ((f << v) | (f >> (h - v))) & ((1 << h) - 1) if v else f
            out = E + [0] * step
            for j in range(len(E)): out[j + step] ^= rot(E[j])
            return out
        for _ in range(1500):
            T = [v for v in range(n) if rng.random() < .5]; S = set(T)
            lhs = [1]
            for v in T: lhs = mulpt(lhs, v, 1)
            rhs = [1]
            for a in range(h):
                occ = (a in S) + (a + h in S)
                if occ == 1: rhs = mulpt(rhs, a if a in S else a + h, 1)
                if occ == 2: rhs = mulpt(rhs, 2 * a, 2)
            L = max(len(lhs), len(rhs)); lhs += [0] * (L - len(lhs)); rhs += [0] * (L - len(rhs))
            assert lhs == rhs; cnt += 1
    print(f"PASS K2  the fold is a half adder mod 2: E_T = prod_P (1 + xY) prod_G (1 + x^2 Y^2) on {cnt} random subsets of Z/16 and Z/32")
def K3():
    rng = random.Random(5); h = 16; cnt = 0; both = 0
    for _ in range(6000):
        A = rng.sample(range(h), rng.randrange(4, h + 1)); k = len(A)
        ring = [[0] * h for _ in range(k + 1)]; ring[0][0] = 1          # e_j(T_0) in Z[zeta], zeta^h = -1
        wide = [[0] * (2 * h) for _ in range(k + 1)]; wide[0][0] = 1    # subset sums mod 2h: residue r and wrap parity
        for a in A:
            for j in range(k, 0, -1):
                for r in range(h):
                    x = ring[j - 1][r]
                    if x:
                        if r + a >= h: ring[j][r + a - h] -= x
                        else: ring[j][r + a] += x
                for r in range(2 * h):
                    if wide[j - 1][r]: wide[j][(r + a) % (2 * h)] += wide[j - 1][r]
        for j in range(1, k):
            Np = wide[j][:h]; Nm = wide[j][h:]
            assert all(ring[j][r] == Np[r] - Nm[r] for r in range(h))
            if all((Np[r] + Nm[r]) % 2 == 0 for r in range(h)):
                assert all((ring[j][r] // 2) % 2 == ((Np[r] + Nm[r]) // 2 + Nm[r]) % 2 for r in range(h)); cnt += 1
                both += any(((Np[r] + Nm[r]) // 2) % 2 for r in range(h)) and any(Nm[r] % 2 for r in range(h))
    print(f"PASS K3  second digit = carry of the count + parity of the odd wraps: {cnt} records with vanishing first digit (h = 16); both carries present in {both}")
if __name__ == "__main__":
    K1(); K2(); K3()
