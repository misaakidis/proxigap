"""The octave type of a set: the ternary / binary alternation made into a normal form.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 59.
T = W_m + pi^{-1}(S), W_m the pair-free part (ternary letters), S = (saturated part)^2 a set one level down (binary), and recursively:
      L_T(Y) = L_{W_m}(Y) * L_{W_{m-1}}(Y^2) * L_{W_{m-2}}(Y^4) * ...         t = sum_j |W_j| 2^(m-j)
  Y1  the size identity on all 6-subsets of Z/16
  Y2  the types of the piercing sets in the radius sweep of section 56 (n = 16, k = 8, p = 97): structured lines are pierced by low-octave types, random lines by the types of generic sets."""
import sys, itertools, collections, random
sys.path.insert(0, 'experiments')
from ns1006a_section_free_frame import Dom
n, k, p = 16, 8, 97; N = n - k
def typ(T, size):
    out = []; T = set(T)
    while size >= 1:
        h = size // 2
        if size == 1: out.append(len(T)); break
        P = {x for x in T if (x + h) % size in T}; W = T - P
        out.append(len(W)); T = {x % h for x in P}; size = h
    return tuple(out)
if __name__ == "__main__":
    for T in itertools.combinations(range(16), 6):
        assert sum(w * 2 ** j for j, w in enumerate(typ(T, 16))) == 6, "Y1"
    print("PASS Y1  t = sum_j |W_j| 2^(m-j) on all 8008 six-subsets of Z/16")
    rng = random.Random(5)
    for a in (4, 3, 2):
        D = Dom(n, p, k, a); t = D.t; allc = collections.Counter(typ(T, 16) for T in D.Ts); best = (-1, None)
        for i, j in itertools.combinations(range(N), 2):
            u = [0] * N; w = [0] * N; u[i] = 1; w[j] = 1
            g, idx, ca = D.cert(u, w, detail=True)
            if len(set(g.tolist())) > best[0]: best = (len(set(g.tolist())), (i, j, idx))
        i, j, idx = best[1]; c = collections.Counter(typ(D.Ts[r], 16) for r in idx); rc = collections.Counter()
        for _ in range(150):
            u = [rng.randrange(p) for _ in range(N)]; w = [rng.randrange(p) for _ in range(N)]
            g, idx2, ca = D.cert(u, w, detail=True)
            for r in idx2: rc[typ(D.Ts[r], 16)] += 1
        print(f"Y2  t={t} a={a}: best monomial line (e{i},e{j}) piercers by type: {dict(c.most_common(4))}")
        print(f"            random-line piercers: {dict(rc.most_common(3))}   all sets: {dict(allc.most_common(3))}")
