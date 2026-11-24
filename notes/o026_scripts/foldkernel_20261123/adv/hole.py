"""The hole in the t-law: an aliased residue channel carrying a pencil of functionals.

Locator of a configuration at scale M: R(X) Q_V(X^M) (residual R, deg rho; V = coefficient vector of Q, monic degree q).
With t_m = sum_l R_l s_{m+l}, rows j < a of the Hankel system read t_{j+Mk} against V.  Choose an active residue r0; set
t_m = 0 for m != r0 (mod M) and t_{r0+Mk} = phi_1(Y^k) + lam phi_2(Y^k), k = 0..q + mult - 1, where mult = number of rows
with residue r0 (1 or 2; 2 means the aliased pair r0, r0+M).
Predicted bad configurations (quotient level): mult = 1: every V, at lam = -phi_1(V)/phi_2(V).  mult = 2: V with
det[phi_1(V) phi_2(V); phi_1(YV) phi_2(YV)] = 0, at the common lam.
Functionals: 'pi': phi_1 = [Y^0] + alpha [Y^{q+1}], phi_2 = ev_{y3} + b ev_{y4}; 'pi-tied' additionally sets
alpha = y4 * (-1)^q * pi0 for a random pi0 in mu_{N/M} (so configurations through y3 with product pi0 pass);
'random': random coefficient vectors.
Reports: predicted distinct challenges, actual distinct bad challenges of the full line, and the overlap; plus the split
of predicted configurations into captures (contain y3 and y4), y3-only, y4-only, neither.
usage: python3 hole.py N M a q rho r0 kind p seed
"""
import sys, itertools
from math import comb
N, Mg, a, q, rho, r0 = map(int, sys.argv[1:7]); KIND = sys.argv[7]; p = int(sys.argv[8]); SEED = int(sys.argv[9])
e = Mg * q + rho; D = e + a
sys.argv = [sys.argv[0], str(N), str(D), str(a), str(p), '1', str(SEED)]
exec(open(__file__.replace('hole.py', 'adv.py')).read().split("print(f\"N={N}")[0])
step = N // Mg
mult = sum(1 for j in range(a) if j % Mg == r0 % Mg)
Kmax = q + mult - 1
R = tuple(sorted(rng.sample(range(N), rho)))
rcos = {i % step for i in R}
avail = [c for c in range(step) if c not in rcos]
yq = {c: pow(dom[c], Mg, p) for c in range(step)}
c3, c4 = rng.sample(avail, 2); y3, y4 = yq[c3], yq[c4]
if KIND == 'random':
    f1 = [rng.randrange(p) for _ in range(Kmax + 1)]; f2 = [rng.randrange(p) for _ in range(Kmax + 1)]
else:
    alpha = rng.randrange(1, p); b = rng.randrange(1, p)
    if KIND == 'pi-tied':
        pi0 = yq[rng.choice(range(step))]
        alpha = y4 * (p - 1 if q % 2 else 1) * pi0 % p
    f1 = [1 if k == 0 else 0 for k in range(Kmax + 1)]; f1[Kmax] = (f1[Kmax] + alpha) % p
    f2 = [(pow(y3, k, p) + b * pow(y4, k, p)) % p for k in range(Kmax + 1)]


def build_line():
    Rc = locator(R); L = D - rho
    out = []
    for f in (f1, f2):
        t = [0] * L
        for k in range(Kmax + 1):
            m = r0 + Mg * k
            if m < L:
                t[m] = f[k]
        s = [0] * D
        for m in range(L):
            acc = sum(Rc[l] * s[m + l] for l in range(rho)) % p
            s[m + rho] = (t[m] - acc) % p
        out.append(s)
    return out


def apply(f, V):
    return sum(f[k] * V[k] for k in range(len(V))) % p


pred = {}; split = {'capture': 0, 'y3 only': 0, 'y4 only': 0, 'neither': 0}
for P in itertools.combinations(avail, q):
    V = [1]
    for c in P:
        V = [((V[i - 1] if i > 0 else 0) - yq[c] * (V[i] if i < len(V) else 0)) % p for i in range(len(V) + 1)]
    YV = [0] + V
    a1, a2 = apply(f1, V), apply(f2, V)
    if mult == 1:
        ok = True; lam = 'inf' if a2 == 0 else (-a1) * pow(a2, p - 2, p) % p
    else:
        b1, b2 = apply(f1, YV), apply(f2, YV)
        ok = (a1 * b2 - a2 * b1) % p == 0
        if a2:
            lam = (-a1) * pow(a2, p - 2, p) % p
        elif b2:
            lam = (-b1) * pow(b2, p - 2, p) % p
        else:
            lam = 'inf'
    if ok:
        pred.setdefault(lam, []).append(P)
        key = 'capture' if (c3 in P and c4 in P) else 'y3 only' if c3 in P else 'y4 only' if c4 in P else 'neither'
        split[key] += 1
su, sv = build_line()
bb = bad(su, sv)
act = set(bb) if bb else set()
n = len(avail)
print(f"N={N} M={Mg} a={a} q={q} rho={rho} e={e} D={D} r0={r0} (rows with this residue: {mult}) kind={KIND}: "
      f"n = {n} quotient points; predicted configurations {sum(len(v) for v in pred.values())} at {len(pred)} challenges "
      f"{split}; actual bad challenges {'CA' if bb is None else len(act)}; predicted∩actual {len(act & set(pred))}; "
      f"reference C(n,q)={comb(n, q)}, C(n+1,q)={comb(n + 1, q)}, captures C(n-2,q-2)={comb(n - 2, q - 2) if q >= 2 else 0}",
      flush=True)
