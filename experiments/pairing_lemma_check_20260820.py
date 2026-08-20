"""ROUND 418: the Pairing Lemma, exhaustively checked. Claim: for T a union of complete
antipodal pairs in mu_n (a "cell-closed" configuration), e_j(T) = 0 EXACTLY (over Z[zeta_n],
no reduction) for every odd j. Proof is two lines: (1+x_i z)(1-x_i z) = 1 - x_i^2 z^2 for each
pair, so the generating polynomial prod(1+xz) over T is a polynomial in z^2 alone. This script
verifies it holds for every cell-closed T (not just a sample) at n = 16, 32, at every odd j in
range, by exact integer arithmetic in the power basis of Z[zeta_n] (no mod-2 reduction used
anywhere -- unlike the corpus's usual route to the same fact via Frobenius mod 2)."""
import itertools

def run(n):
    d = n // 2          # deg of Z[zeta_n], power basis 1..zeta^(d-1), zeta^d = -1
    m = n // 2 - 2       # rate-1/2 rung-2 family: |T| = n - kappa - 2, kappa = n/2
    def red(c):
        out = [0]*d
        for i,v in enumerate(c):
            k = i % d
            sign = -1 if (i // d) % 2 else 1
            out[k] += sign*v
        return out
    def zeta_pow(a):
        c = [0]*d; a %= n
        s = 1
        if a >= d: a -= d; s = -1
        c[a] = s
        return c
    def add(a,b): return [x+y for x,y in zip(a,b)]
    def e_all(points):
        # points: list of exponents a (each representing zeta^a); returns es[j] = e_j(T)
        # as an exact coefficient vector in the power basis, for j = 0..len(points)
        es = [[0]*d for _ in range(len(points)+1)]
        es[0] = [1]+[0]*(d-1)
        for a in points:
            z = zeta_pow(a)
            for r in range(len(es)-1, 0, -1):
                prod = [0]*(2*d-1)
                for i,u in enumerate(es[r-1]):
                    if u:
                        for k2,v in enumerate(z):
                            if v:
                                prod[i+k2] += u*v
                prod = red(prod)
                es[r] = add(es[r], prod)
        return es

    assert m % 2 == 0
    half = m // 2
    cellclosed = []
    for cells in itertools.combinations(range(d), half):
        T = tuple(sorted(list(cells) + [c+d for c in cells]))
        cellclosed.append(T)
    print(f"n={n}: {len(cellclosed)} cell-closed configs (=C(d,{half}))")

    zero_j = {}
    for T in cellclosed:
        es = e_all(list(T))
        zero_j[T] = [j for j in range(m+1) if all(x==0 for x in es[j])]

    common = set(range(m+1))
    for zj in zero_j.values():
        common &= set(zj)
    print("j common to ALL cell-closed configs:", sorted(common))

    odds = set(range(1, m, 2))
    all_odd_ok = all(odds <= set(zj) for zj in zero_j.values())
    print("every cell-closed config vanishes at EVERY odd j (1..m-1)?", all_odd_ok)
    for T, zj in zero_j.items():
        if not odds <= set(zj):
            print("counterexample:", T, "zeros at", zj)
            break

if __name__ == "__main__":
    run(16)
    run(32)
