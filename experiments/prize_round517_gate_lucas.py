# R517 — the gate is Lucas: exact arithmetic checks
# (1) trailing-ones(m-1) == v2(m)
# (2) row law: maximal runs of {d : C(m-1,d) odd} have length exactly 2^{v2(m)}
# (3) top-window law: [C(m-1,j-1) odd for j=1..a]  <=>  v2(m) >= ceil(log2 a)   (a <= m)
# (4) sign law: m even and C(m-2,d-1) odd  =>  d odd
# (5) corner dichotomy: m == a fully alive  <=>  a is a power of two
# (6) Pascal column never silent: min{t>=0 : C(m-1-t,d-1) odd} <= m-d
# (7) forced carries along the minimal ladder a -> ceil(a/2): c(2^k)=0, c(2^{s-1}+1)=s-1
from math import comb

def v2(x): return (x & -x).bit_length() - 1
def clog2(a): return (a - 1).bit_length()  # ceil(log2 a), a>=1
def trailing_ones(x):
    z = 0
    while x & 1: x >>= 1; z += 1
    return z

fails = []

# (1)
for m in range(2, 4098):
    if trailing_ones(m - 1) != v2(m): fails.append(("T1", m))

# (2)
for m in range(2, 600):
    odd = [d for d in range(m) if comb(m - 1, d) % 2 == 1]
    runs, cur = [], [odd[0]]
    for d in odd[1:]:
        if d == cur[-1] + 1: cur.append(d)
        else: runs.append(cur); cur = [d]
    runs.append(cur)
    L = 1 << v2(m)
    if any(len(r) != L for r in runs): fails.append(("T2", m))

# (3)
for m in range(1, 600):
    for a in range(1, min(m, 64) + 1):
        lhs = all(comb(m - 1, j - 1) % 2 == 1 for j in range(1, a + 1))
        rhs = v2(m) >= clog2(a)
        if lhs != rhs: fails.append(("T3", m, a))

# (4)
for m in range(2, 600, 2):
    for d in range(1, m):
        if comb(m - 2, d - 1) % 2 == 1 and d % 2 == 0: fails.append(("T4", m, d))

# (5)
for a in range(1, 600):
    alive = all(comb(a - 1, j - 1) % 2 == 1 for j in range(1, a + 1))
    if alive != (a & (a - 1) == 0): fails.append(("T5", a))

# (6)
for m in range(2, 300):
    for d in range(1, m):
        t = next(t for t in range(0, m - d + 1) if comb(m - 1 - t, d - 1) % 2 == 1)
        if t > m - d: fails.append(("T6", m, d))

# (7)
def carries(a):
    c = 0
    while a > 1:
        u = a & 1; c += u; a = (a + u) >> 1
    return c
for k in range(0, 12):
    if carries(1 << k) != 0: fails.append(("T7-pow", k))
for s in range(2, 12):
    if carries((1 << (s - 1)) + 1) != s - 1: fails.append(("T7-entry", s))

print("FAILS:", fails if fails else "none — all seven laws hold exactly")
print("bracket (4,8] forced-carry profile a=5..8:", [carries(a) for a in range(5, 9)])
print("mass-6 alive readouts (row 5):", [d for d in range(6) if comb(5, d) % 2 == 1])
