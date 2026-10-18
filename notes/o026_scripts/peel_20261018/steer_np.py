"""steering-proof bound for the twisted layer (numpy DP, float64 counts; see steer_bound.py for the statement).
Joint law of (p_iota, m_T) over k-subsets C of Z/L for an involution iota and a twist reflection T, by a DP that walks the
components (paths and cycles) of the graph whose edges are the iota-orbits and the T-orbits, carrying the array over
(|C|, free iota-edges, free T-edges)."""
import sys
import numpy as np
from math import comb
def walk_components(inv1, inv2, L):
    adj = {v: [] for v in range(L)}; eid = 0
    for lab, inv in ((1, inv1), (2, inv2)):
        for a in range(L):
            b = inv(a)
            if a < b: adj[a].append((b, lab, eid)); adj[b].append((a, lab, eid)); eid += 1
    seen = set(); comps = []
    for v0 in sorted(adj, key=lambda v: len(adj[v])):
        if v0 in seen: continue
        # start at a degree<=1 vertex if the component is a path
        comp = {v0}; st = [v0]
        while st:
            u = st.pop()
            for w, _, _ in adj[u]:
                if w not in comp: comp.add(w); st.append(w)
        seen |= comp
        start = next((u for u in comp if len(adj[u]) <= 1), v0)
        order = [start]; labs = []; used = set(); cur = start; closing = None
        while True:
            nxt = [(w, lab, e) for w, lab, e in adj[cur] if e not in used]
            if not nxt: break
            w, lab, e = nxt[0]; used.add(e)
            if w == start and len(order) > 1 or (w == start and len(order) == 1 and len([1 for x in adj[cur] if x[0] == w]) == 2 and e != adj[cur][0][2]):
                closing = lab; break
            if w == start:
                # 2-cycle: first edge goes to the other vertex; handled above
                closing = lab; break
            labs.append(lab); order.append(w); cur = w
        comps.append((order, labs, closing))
    return comps
def joint(inv1, inv2, L, K, M1, M2):
    A = np.zeros((K + 1, M1 + 1, M2 + 1)); A[0, 0, 0] = 1.0
    for order, labs, closing in walk_components(inv1, inv2, L):
        n = len(order)
        out = np.zeros_like(A)
        for first in (0, 1):
            st = {first: np.zeros_like(A)}
            if first: st[1][1:] = A[:-1]
            else: st[0][:] = A
            for i in range(1, n):
                lab = labs[i - 1]; new = {0: np.zeros_like(A), 1: np.zeros_like(A)}
                for last, X in st.items():
                    new[1][1:] += X[:-1]                       # choose vertex i
                    if last == 0:                              # neither endpoint chosen: the edge is free
                        if lab == 1: new[0][:, 1:, :] += X[:, :-1, :]
                        else: new[0][:, :, 1:] += X[:, :, :-1]
                    else:
                        new[0] += X
                st = new
            for last, X in st.items():
                if closing is not None and last == 0 and first == 0:
                    if closing == 1: out[:, 1:, :] += X[:, :-1, :]
                    else: out[:, :, 1:] += X[:, :, :-1]
                else:
                    out += X
        A = out
    return A[K]
def bound(L, K, Lp1, verbose=True):
    M = L // 2
    N = float(comb(L, K))
    combos = []
    for k in (0, 1):
        for j in range(1, L, 2):
            combos.append(((lambda k: lambda a: (k - a) % L)(k), (lambda j: lambda a: (j - a) % L)(j), L // 2))
    combos.append(((lambda a: (a + L // 2) % L), (lambda a: (1 - a) % L), L // 2))
    Js = [(joint(i1, i2, L, K, M, M) / N, mul) for i1, i2, mul in combos]
    for Jd, _ in Js: assert abs(Jd.sum() - 1) < 1e-9
    # tails T[x, m'] = Pr[f1 >= x, f2 >= m']
    tails = [(Jd[::-1, ::-1].cumsum(0).cumsum(1)[::-1, ::-1], mul) for Jd, mul in Js]
    joint_sum = sum(mul * T for T, mul in tails)
    Rev = tails[0][0]; Rodd = tails[L // 2][0]; Ant = tails[-1][0]
    margP = (L // 2) * Rev[:, 0] + (L // 2) * Rodd[:, 0] + Ant[:, 0]
    margM = (L // 2) * Rev[0, :]
    EB = 0.0
    for x in range(1, M + 1):
        for mp in range(2, M + 1):
            u = min(1.0, margM[mp]) if x <= 2 else min(1.0, joint_sum[x, mp], margP[x], margM[mp])
            EB += 2 * (mp - 1) * u
    return EB
if __name__ == "__main__":
    L, K = int(sys.argv[1]), int(sys.argv[2])
    EB = bound(L, K, None)
    if L == 128:
        C1 = comb(127, 62); TW = EB * comb(128, 58) / comb(60, 2) / C1
        print(f"L = 128: E[B] <= {EB:.1f}; twisted layer <= {TW:.4f} C1; census <= {TW + 2.0317:.3f} C1 against 13.276 C1 (BLS12-381)")
    else:
        print(f"L = {L}, K = {K}: E[B] <= {EB:.2f}")
