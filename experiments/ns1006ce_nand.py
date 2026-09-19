r"""The Boolean ring, ANF and the universality of NAND.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 116.
Three rings on the monomials w_I = prod_{i in I} w_i, w_i = q^(2^i) + 1:  Boolean (w_i^2 = w_i),  Reed-Muller / carry-free (w_i^2 = 0, the group ring of (Z/2)^s),
horizon F_2[Z/2^s] (w_i^2 = w_{i+1}: the carry = Frobenius = the fold).  In all three q^v = prod_{i in v} (1 + w_i), and 1 + x Y is NAND(x, Y).
  B1  the w-expansion of a set F in Z/2^s is its ANF: coefficient of w^i = #{v in F : v contains i} mod 2 (superset Moebius transform); depth = first non-zero coefficient
  B2  control without the carry: records e_j(T) = sum_{|S|=j} q^{XOR S} in F_2[(Z/2)^4] VANISH -- on every affine subspace of dimension >= 2 and on other sets (counts asserted);
      with the carry (integer exponents) no record vanishes, and the plane {0,1,2,3} has e_2 of depth 2
  B3  Post: the full adder {XOR3, MAJ} generates exactly the 8 self-dual idempotent functions of 3 variables (NAND is not among them; the invariant is the bit complement,
      i.e. a reflection of the polygon); together with the constants 0, 1 it generates all 256 functions -- adding constants is universal
"""
import itertools, random, collections
s = 4; n = 1 << s
def qpow(v):
    x = 1
    for b in range(v.bit_length()):
        if v >> b & 1: x ^= x << (1 << b)
    return x
def clmul(a, b):
    r = 0
    while a:
        l = a & -a; r ^= b * l; a ^= l
    return r
def B1():
    rng = random.Random(1)
    for _ in range(2000):
        F = [v for v in range(n) if rng.random() < .5]; c = 0
        for v in F: c ^= qpow(v)
        assert c == sum(1 << i for i in range(n) if sum(1 for v in F if v & i == i) % 2)
    print("PASS B1  the w-expansion of a subset of Z/16 is its ANF (superset Moebius transform): 2000 random subsets")
def B2():
    shift = lambda f, v: sum(1 << (u ^ v) for u in range(n) if f >> u & 1)
    def affine(T):
        S = {t ^ T[0] for t in T}; return all((a ^ b) in S for a in S for b in S)
    van = collections.Counter(); aff = affv = 0
    for k in range(2, 9):
        for T in itertools.combinations(range(n), k):
            if T[0]: continue
            e = [1] + [0] * k
            for v in T:
                for j in range(k, 0, -1): e[j] ^= shift(e[j - 1], v)
            z = any(e[j] == 0 for j in range(1, k)); van[k] += z
            if k >= 4 and affine(T): aff += 1; affv += z
            ec = [1] + [0] * k                                       # the same set with the carry (integer exponents): never zero
            for v in T:
                x = qpow(v)
                for j in range(k, 0, -1): ec[j] ^= clmul(x, ec[j - 1])
            assert all(ec[1:k])
    assert dict(van) == {2: 0, 3: 0, 4: 35, 5: 0, 6: 483, 7: 0, 8: 435} and (aff, affv) == (50, 50), (dict(van), aff, affv)
    ec = [1, 0, 0, 0, 0]
    for v in (0, 1, 2, 3):
        x = qpow(v)
        for j in range(4, 0, -1): ec[j] ^= clmul(x, ec[j - 1])
    assert (ec[2] & -ec[2]).bit_length() - 1 == 2
    print(f"PASS B2  without the carry a record vanishes on 35/455, 483/3003, 435/6435 sets of size 4, 6, 8 through 0 (all 50 affine subspaces among them); with the carry, on none")
def B3():
    def closure(gens, consts):
        S = {0b11110000, 0b11001100, 0b10101010} | set(consts)
        ap = lambda g, a, b, c: sum((g >> ((a >> m & 1) * 4 + (b >> m & 1) * 2 + (c >> m & 1)) & 1) << m for m in range(8))
        while True:
            new = {ap(g, a, b, c) for g in gens for a in S for b in S for c in S} - S
            if not new: return S
            S |= new
    XOR3 = sum(1 << m for m in range(8) if bin(m).count("1") % 2); MAJ = sum(1 << m for m in range(8) if bin(m).count("1") >= 2)
    NAND = sum(1 << m for m in range(8) if not (m & 4 and m & 2))
    C0 = closure([XOR3, MAJ], []); C1 = closure([XOR3, MAJ], [0, 255])
    assert len(C0) == 8 and NAND not in C0 and all(all((f >> m & 1) != (f >> (7 - m) & 1) for m in range(8)) and not f & 1 for f in C0)
    assert len(C1) == 256
    print("PASS B3  the full adder generates the 8 self-dual idempotent functions of three variables (no NAND); with the constants 0, 1 it generates all 256")
if __name__ == "__main__":
    B1(); B2(); B3()
