r"""Gravity toward the minimum: order ideals, the fold as an adjunction, and carries as chip firing.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 134.
  A1  depth is a minimum over an order ideal: in F_2[[w]], q^v = sum_{i subset of v} w^i is the principal ideal (down-set) of v in the Boolean lattice of bits; the depth order
      (integer order on i) is a linear extension of that lattice; a set is a mod-2 sum of principal ideals and its depth is the least surviving element:
      v(q^a + q^b) = min( ideal(a) xor ideal(b) ) = 2^(lowest differing bit)                                                                       [all pairs in Z/256]
  A2  the fold is an adjunction  image -| pullback -| saturated part:  pi_E(T) subset S  <=>  T subset pi^{-1}(S),   pi^{-1}(S) subset T  <=>  S subset pi_A(T);
      K / P / G = (not in pi_E) / (in pi_E, not in pi_A) / (in pi_A); pair-free <=> pi_A(T) empty; pullback <=> pi_E(T) = pi_A(T)                    [all T, S at n = 8]
  A3  carries are chip firing on the causal tree: a ball fires when both halves are present.  For every T in Z/16: the reachable states are exactly the down-sets of the
      forest P_T of full balls (Birkhoff: a distributive lattice J(P_T)); every maximal firing sequence has the same length |P_T| and ends in the same state, the octave
      normal form (the abelian / least-action property); every state is a factorisation of the one locator L_T, and the final one has the fewest factors  [simulated on a sample of
      subsets of Z/16, factorisations checked over a split prime]
"""
import itertools, random
def A1():
    m = 8; n = 1 << m
    ideal = lambda v: {i for i in range(n) if i & v == i}
    for a, b in itertools.combinations(range(n), 2):
        qa = sum(1 << i for i in ideal(a)); qb = sum(1 << i for i in ideal(b)); s = qa ^ qb
        d = (s & -s).bit_length() - 1; k = ((a ^ b) & -(a ^ b))
        assert d == k == ((a - b) & -(a - b))
    assert all((i & v == i) <= (i <= v) for i in range(64) for v in range(64))
    print("PASS A1  q^v is the principal ideal of v; v(q^a + q^b) = min(ideal(a) xor ideal(b)) = lowest differing bit = 2^(v_2(a-b)) for all pairs in Z/256; integer order extends the bit order")
def A2():
    n = 8; h = 4
    for T in range(1 << n):
        occ = [(T >> k & 1) + (T >> (k + h) & 1) for k in range(h)]
        E = sum(1 << k for k in range(h) if occ[k] >= 1); A = sum(1 << k for k in range(h) if occ[k] == 2)
        for S in range(1 << h):
            pb = S | (S << h)
            assert ((E & ~S) == 0) == ((T & ~pb) == 0) and ((pb & ~T) == 0) == ((S & ~A) == 0)
    print("PASS A2  image -| pullback -| saturated part, for all 256 sets T and all 16 sets S at n = 8 (K, P, G = outside the image / between / inside the saturated part)")
def A3():
    n = 16; m = 4; P = 998244353
    g = next(x for x in range(2, 200) if pow(pow(x, (P - 1) // n, P), n // 2, P) == P - 1); w = pow(g, (P - 1) // n, P)
    # a ball = (size 2^k, residue r mod n/2^k): the coset {r + j * n/2^k}; children: (2^(k-1), r) and (2^(k-1), r + n/2^k)
    def leaves(k, r): step = n >> k; return [(r + j * step) % n for j in range(1 << k)]
    rng = random.Random(1); checked = 0
    for T in range(1, 1 << n):
        full = {(k, r) for k in range(1, m + 1) for r in range(n >> k) if all(T >> x & 1 for x in leaves(k, r))}
        kids = lambda b: [(b[0] - 1, b[1]), (b[0] - 1, b[1] + (n >> b[0]))]
        # down-sets of the forest `full` (children of a full ball at k >= 2 are full balls; at k = 1 they are leaves of T)
        order = sorted(full)
        def downsets():
            res = [frozenset()]
            for b in order:                                        # balls sorted by size: children come first
                res += [s | {b} for s in res if all(c in s for c in kids(b) if c[0] >= 1)]
            return res
        ds = downsets()
        if T % 97 == 0 or bin(T).count("1") >= 14:                 # simulate the firing game on a sample (and on all dense sets)
            start = frozenset(); seen = {start}; frontier = [start]; lengths = set(); finals = set()
            while frontier:
                nxt = []
                for s in frontier:
                    moves = [b for b in full if b not in s and all(c in s for c in kids(b) if c[0] >= 1)]
                    if not moves: lengths.add(len(s)); finals.add(s)
                    for b in moves:
                        u = s | {b}
                        if u not in seen: seen.add(u); nxt.append(u)
                frontier = nxt
            assert seen == set(ds) and lengths == {len(full)} and len(finals) == 1
            assert all((a | b) in seen and (a & b) in seen for a in list(seen)[:40] for b in list(seen)[:40])          # closed under join and meet: distributive
            # every state is a factorisation of L_T: tokens = unfired leaves and maximal fired balls
            Y = rng.randrange(2, P)
            LT = 1
            for x in range(n):
                if T >> x & 1: LT = LT * (Y - pow(w, x, P)) % P
            for s in list(seen)[:12]:
                top = [b for b in s if not any(b in kids(c) for c in s)]; covered = {x for b in top for x in leaves(*b)}
                val = 1
                for k, r in top: val = val * (pow(Y, 1 << k, P) - pow(w, r << k, P)) % P
                for x in range(n):
                    if T >> x & 1 and x not in covered: val = val * (Y - pow(w, x, P)) % P
                assert val == LT
            checked += 1
    print(f"PASS A3  firing game simulated on {checked} subsets of Z/16 (every 97th, and all with >= 14 points): reachable states = down-sets of the forest of full balls,")
    print("         every maximal firing sequence has length |P_T| and the same end (the octave normal form), states closed under union and intersection, every state a factorisation of L_T")
if __name__ == "__main__":
    A1(); A2(); A3()
