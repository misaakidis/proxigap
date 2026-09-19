"""Is the adversarial line of 'Proth shape'  s(Y) = 1 + gamma Y^M  with M a power of two (compare p = 1 + k 2^v)?   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 66.
Exact regime: n = 16, k = 8 (N = 8), p = 1179649 = 9 * 2^17 + 1 (aliases ~ C(16,t)/p^(a-1): negligible for a >= 2... checked by the counts being p-independent in form).
Lines: all two-term lines (e_i, e_j) and all three-term lines (e_i, e_j + s e_l), s = +-1.  For each rung: the number of bad gamma and of piercing sets, best lines first, with the gaps j - i.
Also: where the bad gammas sit in F_p^x = mu_{2^17} x mu_9 (their order: a power of two means 'in the tree', the 2-part of the Proth decomposition)."""
import sys, itertools, collections
sys.path.insert(0, 'experiments')
from ns1006a_section_free_frame import Dom
n, k, p = 16, 8, 1179649; N = n - k
def two_part_order(g):
    """(order of g^9 , is g in the 2-part) : g lies in mu_{2^17} iff g^(2^17) = 1"""
    return pow(g, 2 ** 17, p) == 1
if __name__ == "__main__":
    for a in (4, 3, 2):
        D = Dom(n, p, k, a); t = D.t; res = []
        for i, j in itertools.combinations(range(N), 2):
            u = [0] * N; w = [0] * N; u[i] = 1; w[j] = 1
            g, idx, ca = D.cert(u, w, detail=True); G = sorted(set(int(x) for x in g))
            res.append((len(G), len(idx), f"e{i} | e{j}", (j - i,), G))
            for l in range(N):
                if l in (i, j): continue
                for s in (1, p - 1):
                    w2 = list(w); w2[l] = s
                    g, idx, ca = D.cert(u, w2, detail=True); G = sorted(set(int(x) for x in g))
                    res.append((len(G), len(idx), f"e{i} | e{j} {'+' if s == 1 else '-'} e{l}", (j - i, l - i), G))
        res.sort(key=lambda r: (-r[0], -r[1]))
        best2 = max((r for r in res if len(r[3]) == 1), key=lambda r: (r[0], r[1]))
        print(f"\nt={t} a={a}:  best two-term line {best2[2]} (gap {best2[3][0]}): {best2[0]} bad gamma, {best2[1]} sets;   top lines overall:")
        for r in res[:6]:
            inside = sum(1 for g in r[4] if two_part_order(g))
            print(f"     {r[2]:16s} gaps {r[3]}:  {r[0]:4d} bad gamma, {r[1]:5d} sets;  bad gamma in the 2-part mu_(2^17): {inside}/{r[0]}")
        by_gap = collections.defaultdict(int)
        for r in res:
            if len(r[3]) == 1: by_gap[r[3][0]] = max(by_gap[r[3][0]], r[0])
        print(f"     two-term lines, max bad gamma by gap j-i: {dict(sorted(by_gap.items()))}")
