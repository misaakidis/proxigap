"""Global converse at the quotient level.

A line, in channel coordinates relative to (R, M), gives a x (q+1) matrices M_u, M_v: row j = shift_{floor(j/M)} of
channel (j mod M).  Configuration P (q of the n quotient points, coefficient vector v of prod (Y - y)) is bad iff
rank [M_u v, M_v v] <= 1.  Converse: more than B = 2 q n^{q-1} / q! bad configurations forces all 2x2 minors to vanish
identically, i.e. every row proportional to one pencil (s_u, s_v in some W_alpha) or M_u ~ M_v.
Lines are built from channel types per endpoint: zero, prop (alpha * the j0 channel), geomQ (c g^k, g a quotient point),
geomX (g not a quotient point), random.  For every line: count of bad configurations, and whether it is 'in W' (all nonzero
rows proportional with constant ratios to one pencil, for both endpoints jointly).
usage: python3 converse.py n q M a p lines seed
"""
import sys, itertools, random
from math import comb, factorial
n, q, Mg, a, p, LINES, SEED = map(int, sys.argv[1:8])
rng = random.Random(SEED)
# quotient points: n distinct elements of mu_{n'} (n' = smallest power of 2 >= n) in F_p
nn = 1
while nn < n:
    nn *= 2
assert (p - 1) % nn == 0
g0 = next(g for g in range(2, p) if pow(pow(g, (p - 1) // nn, p), nn // 2, p) != 1)
w = pow(g0, (p - 1) // nn, p)
Y = [pow(w, i, p) for i in range(nn)][:n]
chan_rows = {}
for j in range(a):
    chan_rows.setdefault(j % Mg, []).append(j // Mg)
mult = {r: len(v) for r, v in chan_rows.items()}
single = [r for r in chan_rows if mult[r] == 1]
J0 = single[-1] if single else None
Lk = q + 1 + max(len(v) for v in chan_rows.values())     # channel length needed
B = 2 * q * n ** (q - 1) / factorial(q)

confs = []
for P in itertools.combinations(range(n), q):
    v = [1]
    for i in P:
        v = [((v[k - 1] if k > 0 else 0) - Y[i] * (v[k] if k < len(v) else 0)) % p for k in range(len(v) + 1)]
    confs.append((P, v))


def mat(ch):
    rows = []
    for j in range(a):
        r, sh = j % Mg, j // Mg
        rows.append([ch[r][sh + k] for k in range(q + 1)])
    return rows


def count_bad(Mu, Mv):
    c = 0
    for P, v in confs:
        au = [sum(x * y for x, y in zip(row, v)) % p for row in Mu]
        av = [sum(x * y for x, y in zip(row, v)) % p for row in Mv]
        if all((au[i] * av[j] - au[j] * av[i]) % p == 0 for i in range(a) for j in range(i + 1, a)):
            c += 1
    return c


def chan(kind, base):
    if kind == 'zero':
        return [0] * Lk
    if kind == 'prop':
        al = rng.randrange(1, p); return [al * x % p for x in base]
    if kind == 'geomQ':
        g = rng.choice(Y); c = rng.randrange(1, p); return [c * pow(g, k, p) % p for k in range(Lk)]
    if kind == 'geomX':
        g = rng.randrange(2, p); c = rng.randrange(1, p); return [c * pow(g, k, p) % p for k in range(Lk)]
    return [rng.randrange(p) for _ in range(Lk)]


def in_W(Mu, Mv):
    """all 2x2 minors of [Mu v, Mv v] vanish identically <=> test on random v"""
    for _ in range(6):
        v = [rng.randrange(p) for _ in range(q + 1)]
        au = [sum(x * y for x, y in zip(row, v)) % p for row in Mu]
        av = [sum(x * y for x, y in zip(row, v)) % p for row in Mv]
        if any((au[i] * av[j] - au[j] * av[i]) % p for i in range(a) for j in range(i + 1, a)):
            return False
    return True


kinds = ['zero', 'prop', 'geomQ', 'geomX', 'random']
others = [r for r in chan_rows if r != J0]
print(f"n={n} q={q} M={Mg} a={a} channels (residue: rows) {mult}, j0={J0}; family size C(n,q)={comb(n, q)}; "
      f"converse threshold B = 2q n^(q-1)/q! = {B:.1f}", flush=True)
best_nonW = (0, None); viol = 0; total = 0; hist = {}
for t in range(LINES):
    base_u = [rng.randrange(p) for _ in range(Lk)]; base_v = [rng.randrange(p) for _ in range(Lk)]
    chu = {J0: base_u} if J0 is not None else {}; chv = {J0: base_v} if J0 is not None else {}
    combo = []
    for r in others:
        ku = rng.choice(kinds); kv = rng.choice(kinds)
        if ku == 'prop' or kv == 'prop':          # a proportional channel needs the same ratio on both endpoints
            al = rng.randrange(1, p)
            chu[r] = [al * x % p for x in base_u]; chv[r] = [al * x % p for x in base_v]; ku = kv = 'prop'
        else:
            chu[r] = chan(ku, base_u); chv[r] = chan(kv, base_v)
        combo.append((r, ku, kv))
    if J0 is None:
        chu = {r: chan(rng.choice(kinds), None) for r in chan_rows}; chv = {r: chan(rng.choice(kinds), None) for r in chan_rows}
    Mu, Mv = mat(chu), mat(chv)
    cnt = count_bad(Mu, Mv); W = in_W(Mu, Mv); total += 1
    hist[(W, cnt)] = hist.get((W, cnt), 0) + 1
    if not W and cnt > best_nonW[0]:
        best_nonW = (cnt, combo)
    if not W and cnt > B:
        viol += 1
print(f"  lines {total}; (in W, bad configurations) histogram {dict(sorted(hist.items(), key=lambda x: (x[0][0], x[0][1])))}",
      flush=True)
print(f"  richest line not in W: {best_nonW[0]} configurations, channel types {best_nonW[1]}; "
      f"capture sizes C(n-1,q-1)={comb(n - 1, q - 1)}, C(n-2,q-2)={comb(n - 2, q - 2) if q >= 2 else 0}; "
      f"lines not in W above B: {viol}", flush=True)
