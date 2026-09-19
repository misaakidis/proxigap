"""How far does the graded-product mechanism of section 51 reach?   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 52.
Colour mu_n by the exponent mod J = 2^j:  T = union of zeta^r X_r, X_r in mu_{n/J}.  The component of e_k(T) of degree c mod J is
      sum over compositions (k_r), sum k_r = k, sum r k_r = c mod J, 0 <= k_r <= |X_r|,  of   prod_r zeta^{r k_r} e_{k_r}(X_r).
If some component consists of ONE composition, e_k(T) != 0 follows from e_{k_r}(X_r) != 0 one level down.  RESOLVED(T, k) is defined recursively:
k in {0, 1, 2, t-2, t-1, t} (section 51 and the mirror law), or some J and some c with a unique composition all of whose factors are RESOLVED.
The script measures the coverage and lists the smallest unresolved cases; it also checks e_k(T) != 0 exactly on everything it resolves (R1)."""
import sys, itertools, random, collections, functools
sys.path.insert(0, 'experiments')
from ns1006ar_parity_grading import mul, mono, lifts
@functools.lru_cache(maxsize=None)
def resolved(n, T, k):
    t = len(T)
    if k < 0 or k > t: return False
    if k in (0, 1, 2, t - 2, t - 1, t): return True
    J = 2
    while J <= n // 2:
        cls = collections.defaultdict(list)
        for e in T: cls[e % J].append(e // J)
        if len(cls) > 1:
            rs = sorted(cls); ways = {(0, 0): [()]}                               # (k', c) -> compositions (at most 2 kept)
            for r in rs:
                new = collections.defaultdict(list)
                for (kk, c), comps in ways.items():
                    for i in range(0, min(len(cls[r]), k - kk) + 1):
                        lst = new[(kk + i, (c + r * i) % J)]
                        for cp in comps:
                            if len(lst) < 2: lst.append(cp + (i,))
                ways = new
            for (kk, c), comps in ways.items():
                if kk == k and len(comps) == 1:
                    if all(resolved(n // J, tuple(sorted(cls[r])), i) for r, i in zip(rs, comps[0])): return True
        J *= 2
    return False
def ek_nonzero(n, T, k):
    h = n // 2; E = [[1] + [0] * (h - 1)] + [[0] * h for _ in range(k)]
    for e in T:
        x = mono(h, e)
        for j in range(k, 0, -1): E[j] = [a + b for a, b in zip(E[j], mul(h, E[j - 1], x))]
    return any(E[k])
if __name__ == "__main__":
    random.seed(3)
    for n, mode in ((16, "all"), (32, "random"), (64, "random")):
        h = n // 2; tot = collections.Counter(); ok = collections.Counter(); small = {}
        if mode == "all": gen = (tuple(T) for k in range(1, h + 1) for A in itertools.combinations(range(h), k) for T in lifts(n, list(A)))
        else: gen = (tuple(sorted(a + h * random.randrange(2) for a in random.sample(range(h), random.randrange(3, h + 1)))) for _ in range(3000))
        for T in gen:
            for k in range(3, len(T) - 2):
                tot[k] += 1
                if resolved(n, T, k):
                    ok[k] += 1
                    if n <= 32: assert ek_nonzero(n, T, k), "R1"
                elif (len(T), k) not in small: small[(len(T), k)] = T
        print(f"n={n} ({mode}): resolved / total by k:", {k: f"{ok[k]}/{tot[k]}" for k in sorted(tot)})
        for key in sorted(small)[:4]: print("     smallest unresolved (t,k) =", key, " T =", small[key])
