"""How the fold acts at v(2).  Graeffe, exactly:   e_j(T^2) = e_j(T)^2 + 2 C_j(T),   C_j = sum_{i<j} (-1)^{i+j} e_i(T) e_{2j-i}(T)   (e_k = 0 for k > t).
Hence  v(e_j(T^2)) = min( 2 v(e_j),  v(2) + v(C_j) )  whenever the two differ; when they tie, a further cancellation - a carry - can occur.
Checked in Z[zeta_64] (v(2) = 32) on random pair-free sets: the identity, the min rule, and how often the tie produces extra depth."""
import sys, random, collections
sys.path.insert(0, 'experiments')
from ns1006i_td_lib import es, mulx
from ns1006g_two_metrics import val, INF
n = 64; h = 32
def rmul(a, b):
    out = [0] * h
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    k = i + j
                    if k >= h: out[k - h] -= x * y
                    else: out[k] += x * y
    return out
if __name__ == "__main__":
    random.seed(7); st = collections.Counter()
    for _ in range(300):
        t = random.randint(4, 9); A = random.sample(range(h), t); T = [a + random.choice((0, h)) for a in A]
        e = es(n, T); e2 = es(n, [(2 * a) % n for a in T]); zero = [0] * h
        for j in range(1, t):
            C = zero[:]
            for i in range(0, j):
                k = 2 * j - i
                if k > t: continue
                term = rmul(e[i], e[k]); sg = (-1) ** (i + j); C = [x + sg * y for x, y in zip(C, term)]
            sq = rmul(e[j], e[j]); assert [x + 2 * y for x, y in zip(sq, C)] == list(e2[j]), "Graeffe"
            a, b, c = 2 * val(n, e[j]), h + val(n, C), val(n, e2[j])
            if a != b:
                assert c == min(a, b); st["no tie: depth = min(2v, v(2)+v(C))  [" + ("square wins" if a < b else "carry term wins") + "]"] += 1
            else:
                st["tie: extra depth (a carry)" if c > a else "tie: no extra depth"] += 1
    for k, v in sorted(st.items()): print(f"{v:6d}  {k}")
