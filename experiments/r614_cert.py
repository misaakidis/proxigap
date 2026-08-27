# Find [LIN]-insolubility certificates for mod-8 survivors: row subsets R with
#   sum_{r in R} deg_r = 0 (mod 2, as vector)  and  sum_{r in R} (N_r/2 + K_r) = 1 (mod 2).
from itertools import combinations
from math import comb

def build(h, parity, u, v):
    P = [c for c in range(h) if c % 2 == parity]
    S = P + [u, v]; m = len(S)
    Kr = [0]*h; deg = [[0]*m for _ in range(h)]; Nr = [0]*h
    for T in combinations(range(m), 3):
        cs = S[T[0]] + S[T[1]] + S[T[2]]
        r = cs % h
        Nr[r] += 1; Kr[r] += (cs // h) & 1
        for i in T: deg[r][i] += 1
    rows = [[d & 1 for d in deg[r]] for r in range(h)]
    rhs  = [((Nr[r]//2) + Kr[r]) & 1 for r in range(h)]
    return rows, rhs, S, m

def test_subset(rows, rhs, R, m):
    vec = [0]*m; b = 0
    for r in R:
        vec = [x ^ y for x, y in zip(vec, rows[r])]
        b ^= rhs[r]
    return all(x == 0 for x in vec) and b == 1

def candidates(h, u, v):
    odd = [r for r in range(h) if r % 2]; even = [r for r in range(h) if r % 2 == 0]
    cands = {
        'all': list(range(h)), 'even': even, 'odd': odd,
        'odd=u(4)': [r for r in odd if (r-u) % 4 == 0],
        'odd=u+2(4)': [r for r in odd if (r-u) % 4 == 2],
        'even=0(4)': [r for r in even if r % 4 == 0],
        'even=2(4)': [r for r in even if r % 4 == 2],
    }
    for c in range(8):
        cands[f'r={c}(8)'] = [r for r in range(h) if r % 8 == c]
        cands[f'r=u+{c}(8)'] = [r for r in range(h) if (r-u) % 8 == c]
    # unions of mod-8 classes relative to u
    for c1 in range(8):
        for c2 in range(c1+1, 8):
            cands[f'r=u+{{{c1},{c2}}}(8)'] = [r for r in range(h) if (r-u) % 8 in (c1, c2)]
    return cands

for h in (16, 32):
    print(f"== h={h} ==")
    found_uniform = {}
    members = []
    for parity in (0,1):
        others = [c for c in range(h) if c % 2 != parity]
        for u, v in combinations(others, 2):
            if (u-v) % 8: continue
            members.append((parity, u, v))
    for name in candidates(h, 1, 9):  # candidate names are u-relative; regenerate per member below
        ok_all = True
        for (parity, u, v) in members:
            rows, rhs, S, m = build(h, parity, u, v)
            R = candidates(h, u, v)[name]
            if not test_subset(rows, rhs, R, m):
                ok_all = False; break
        if ok_all:
            found_uniform[name] = True
    print("uniform certificates found:", list(found_uniform) if found_uniform else "NONE among candidates")
    if not found_uniform:
        # fall back: per-member kernel certificate, print support pattern relative to u for first few
        import itertools
        for (parity, u, v) in members[:4]:
            rows, rhs, S, m = build(h, parity, u, v)
            # Gaussian elimination on transpose to find left kernel vectors y with y.rhs = 1
            n = h
            aug = [rows[r] + [rhs[r], *(1 if i == r else 0 for i in range(n))] for r in range(n)]
            width = m + 1 + n
            piv = 0
            for c in range(m):
                p = next((i for i in range(piv, n) if aug[i][c]), None)
                if p is None: continue
                aug[piv], aug[p] = aug[p], aug[piv]
                for i in range(n):
                    if i != piv and aug[i][c]:
                        aug[i] = [x ^ y for x, y in zip(aug[i], aug[piv])]
                piv += 1
            cert = None
            for i in range(piv, n):
                if aug[i][m] == 1:  # zero row with rhs 1
                    ys = [r for r in range(n) if aug[i][m+1+r]]
                    if cert is None or len(ys) < len(cert): cert = ys
            print(f"  member p={parity} u={u} v={v}: certificate rows (rel. u mod 8): {sorted(set((r-u)%8 for r in cert))} | rows={cert}")
