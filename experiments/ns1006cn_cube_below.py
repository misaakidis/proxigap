r"""The cube one dimension below.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 125.
Z[zeta] = Z^h (power basis, zeta^h = -1), eta = zeta^2, Z[eta] = Z^(h/2).
  D1  the cube is the orthogonal sum of two copies of the cube below: alpha = A(eta) + zeta B(eta), ||alpha||^2 = ||A||^2 + ||B||^2 (Pythagoras between even and odd sites)
  D2  the three maps down: trace alpha -> 2A (projection on the even copy), norm alpha -> alpha * alpha(-zeta) = A^2 - eta B^2 (a twisted Pythagoras, no cross term),
      and the fold of a vertex, which is the norm up to the colour sign: (zeta^k)^2 = (-1)^k N(zeta^k); the orthoplex (2h vertices) covers the orthoplex below 2-to-1
  D3  the ternary cube {-1,0,1}^h of pair-free sets (centres of gravity e_1) maps to the ternary cube {-1,0,1}^(h/2) below by  e_1(T^2) = p_2(T):
      coordinate k = [k occupied] - [k + h/2 occupied]  (signs forgotten, quarter-turn partners cancel); fibres have size 2^w 5^(h/2-w), so 4 + 5 = 9 = 3^2 per coordinate  [h = 8, all 6561 sets]
  D4  the tower below: p_(2^e)(T) lies in the box [-2^(e-1), 2^(e-1)]^(h/2^e) -- each fold halves the dimension and doubles the side; every point of every box is attained;
      at the bottom the single coordinate is (number of even positions) - (number of odd positions), the parity grading of section 51
"""
import itertools, random, cmath, math, collections
def mul(h, a, b):
    out = [0] * h
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    k = i + j
                    if k >= h: out[k - h] -= x * y
                    else: out[k] += x * y
    return out
def D12():
    rng = random.Random(1); h = 16; n = 32; emb = [cmath.exp(2j * math.pi * g / n) for g in range(1, n, 2)]
    for _ in range(200):
        al = [rng.randrange(-5, 6) for _ in range(h)]; A = al[0::2]; B = al[1::2]
        mink = sum(abs(sum(c * z ** k for k, c in enumerate(al))) ** 2 for z in emb) / h
        assert abs(mink - (sum(c * c for c in A) + sum(c * c for c in B))) < 1e-6
        conj = [c if k % 2 == 0 else -c for k, c in enumerate(al)]                      # zeta -> -zeta
        N = mul(h, al, conj); assert all(N[k] == 0 for k in range(1, h, 2))             # the norm lies in Z[eta]
        hh = h // 2; A2 = mul(hh, A, A); B2 = mul(hh, B, B); etaB2 = [-B2[-1]] + B2[:-1]  # eta * B^2 in Z[eta], eta^(h/2) = -1
        assert N[0::2] == [x - y for x, y in zip(A2, etaB2)]
    for k in range(n):
        v = [0] * h; v[k % h] = 1 if k < h else -1
        conj = [c if i % 2 == 0 else -c for i, c in enumerate(v)]; N = mul(h, v, conj)
        sq = [0] * h; sq[(2 * k) % n % h] = 1 if (2 * k) % n < h else -1
        assert sq == [(-1) ** k * c for c in N]
    print("PASS D1/D2  ||A + zeta B||^2 = ||A||^2 + ||B||^2; N(alpha) = A^2 - eta B^2 in Z[eta] (200 random alpha, h = 16); x^2 = (-1)^k N(x) for every vertex x = zeta^k")
def D34():
    h = 8; n = 16; fib = collections.Counter(); boxes = {e: set() for e in (1, 2, 3)}
    for eps in itertools.product((-1, 0, 1), repeat=h):
        occ = [abs(e) for e in eps]
        p2 = tuple(occ[k] - occ[k + h // 2] for k in range(h // 2))
        # check against the ring: sum of x^2 over the set, x = eps_k zeta^k
        v = [0] * (h // 2)
        for k, e in enumerate(eps):
            if e:
                kk = (2 * k) % n; s = 1
                if kk >= h: kk -= h; s = -1
                v[kk // 2] += s
        assert tuple(v) == p2
        fib[p2] += 1
        for e in (1, 2, 3):
            m = h >> e
            boxes[e].add(tuple(sum((-1) ** j * occ[k + j * m] for j in range(1 << e)) for k in range(m)))
    assert len(fib) == 3 ** (h // 2) and all(c == 2 ** sum(1 for x in pt if x) * 5 ** sum(1 for x in pt if not x) for pt, c in fib.items())
    for e in (1, 2, 3):
        m = h >> e; side = 2 ** (e - 1)
        assert boxes[e] == set(itertools.product(range(-side, side + 1), repeat=m))
    print(f"PASS D3  all 3^8 pair-free sets: p_2 is [k] - [k + h/2], onto the ternary cube of dimension 4, fibres 2^w 5^(4-w) (centre: {fib[(0,0,0,0)]} sets)")
    print("PASS D4  the boxes below are [-1,1]^4, [-2,2]^2, [-4,4]^1, every point attained: 81, 25, 9 points against 6561 sets")
if __name__ == "__main__":
    D12(); D34()
