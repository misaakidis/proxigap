r"""Structural (epsilon-) induction on the tree of a set, and the node inequality it needs.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 80.
A finite pair-free T in mu_{2^k} is a hereditarily finite object: T = X u zeta X' (even / odd exponents), X~ , X~' pair-free in mu_{2^(k-1)}, and so on down to points.
Potential (energy at the nodes of the tree):   Omega_k(T) = sum_{a<b} 2^{v_2(t_a - t_b)}   satisfies the epsilon-recursion   Omega_k(T) = 2 Omega_{k-1}(X~) + 2 Omega_{k-1}(X~') + |X||X'|,   Omega(point) = 0.
Depth:  D_k(T) = sum_{0<j<t} v_k(e_j(T)),  v_k(1 - zeta_{2^k}) = 1  (so v_k = 2 v_{k-1} on the smaller ring).
  E1  the recursion for Omega                                                       (exact)
  E2  (TD):  D_k(T) <= Omega_k(T)                                                     -- the invariant
  E3  NODE INEQUALITY:  D_k(T) <= 2 D_{k-1}(X~) + 2 D_{k-1}(X~') + |X||X'|           -- what an epsilon-induction with invariant (TD) needs at every node
      (E3 + induction => E2 => no record vanishes.)   Counted: violations of E3, and of the weaker  D_k(T) <= Omega_k(T)  given the children satisfy it."""
import sys, itertools, random, collections
sys.path.insert(0, 'experiments')
from ns1006g_two_metrics import val, INF
from ns1006ar_parity_grading import mul, mono, lifts
def depth(n, T):
    h = n // 2; t = len(T)
    if t <= 1: return 0
    E = [[1] + [0] * (h - 1)] + [[0] * h for _ in T]
    for i, e in enumerate(T):
        x = mono(h, e)
        for j in range(i + 1, 0, -1): E[j] = [a + b for a, b in zip(E[j], mul(h, E[j - 1], x))]
    d = 0
    for j in range(1, t):
        v = val(n, E[j])
        if v >= INF: return INF
        d += v
    return d
def omega(T): return sum(2 ** (((a - b) & -(a - b)).bit_length() - 1) for a, b in itertools.combinations(T, 2))
if __name__ == "__main__":
    rng = random.Random(10)
    for n, mode in ((16, "all"), (32, "random"), (64, "random")):
        h = n // 2; cnt = e3 = e2 = 0; slack = collections.Counter(); worst = None
        gen = (list(T) for k in range(2, h + 1) for A in itertools.combinations(range(h), k) for T in lifts(n, list(A))) if mode == "all" else \
              (sorted(a + h * rng.randrange(2) for a in rng.sample(range(h), rng.randrange(2, min(h, 14) + 1))) for _ in range(1500 if n == 32 else 400))
        for T in gen:
            X = [e // 2 for e in T if e % 2 == 0]; Xp = [e // 2 for e in T if e % 2]
            if not X or not Xp: continue
            assert omega(T) == 2 * omega(X) + 2 * omega(Xp) + len(X) * len(Xp), "E1"
            D = depth(n, T); rhs = 2 * depth(n // 2, X) + 2 * depth(n // 2, Xp) + len(X) * len(Xp)
            cnt += 1; e2 += D > omega(T)
            if D > rhs:
                e3 += 1
                if worst is None or D - rhs > worst[0]: worst = (D - rhs, T, D, rhs, omega(T))
            slack[min(rhs - D, 6)] += 1
        print(f"n={n} ({mode}): {cnt} two-coloured pair-free sets;  E1 PASS;  (TD) violations: {e2};  NODE-inequality violations: {e3}" + (f"  worst {worst}" if worst else "") + f";  slack rhs-D histogram (capped at 6): {dict(sorted(slack.items()))}")
