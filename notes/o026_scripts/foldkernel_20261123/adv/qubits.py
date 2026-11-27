"""Qubit reading: Schmidt rank of supports across the Planck cut.

Index k = low + step*high (low: log2(N/M) low qubits = quotient point; high: log2 M high qubits = position in the fibre).
|E> = sum_{k in E} |k>; its Schmidt rank across low|high is the real rank of the 0/1 matrix A[low, high] = [low + step*high in E].
Full-fibre unions have rank 1; a pinhole family (full fibres + residual in one fibre) rank <= 2.  Compares bad supports on law
lines and on forced lines with all supports.
usage: python3 qubits.py N D a p lines seed M
"""
import sys, collections
import numpy as np
argv = sys.argv[:]
sys.argv = argv[:5] + ['1', argv[6]]
exec(open(__file__.replace('qubits.py', 'adv.py')).read().split("print(f\"N={N}")[0])
LINES = int(argv[5]); Mg = int(argv[7]); step = N // Mg


def srank(E):
    A = np.zeros((step, Mg))
    for k in E:
        A[k % step, k // step] = 1
    return int(np.linalg.matrix_rank(A))


def law_line():
    uniq = [j for j in range(a) if [x % Mg for x in range(a)].count(j % Mg) == 1]
    j0 = uniq[-1]; rho = e % Mg
    cos0 = rng.randrange(step)
    R = [cos0 + step * u for u in rng.sample(range(Mg), rho)]          # residual inside one fibre (the hole picture)
    Rc = locator(R); Ln = D - rho
    out = []
    for _ in range(2):
        t = [rng.randrange(p) if m % Mg == j0 % Mg else 0 for m in range(Ln)]
        s = [rng.randrange(p) for _ in range(rho)] + [0] * Ln
        for m in range(Ln):
            acc = sum(Rc[l] * s[m + l] for l in range(rho)) % p
            s[m + rho] = (t[m] - acc) % p
        out.append(s)
    return out


base = collections.Counter(srank(S) for S in subs)
print(f"N={N} D={D} a={a} e={e} M={Mg} (cut: {step.bit_length() - 1} low qubits | {Mg.bit_length() - 1} high qubits)", flush=True)
print(f"  all {len(subs)} supports: Schmidt rank distribution {dict(sorted(base.items()))}", flush=True)
for kind in ('law', 'forced'):
    cnt = collections.Counter(); nl = 0
    for _ in range(LINES):
        if kind == 'law':
            su, sv = law_line()
        else:
            tg = [tuple(sorted(rng.sample(range(N), e))) for _ in range(K)]
            f = force(tg, rand_lams(K))
            if f is None: continue
            su, sv = f[0], f[1]
        b = bad(su, sv)
        if not b: continue
        nl += 1
        for ks in b.values():
            for k in ks:
                cnt[srank(subs[k])] += 1
    print(f"  {kind:6s} lines {nl}: bad supports by Schmidt rank {dict(sorted(cnt.items()))}", flush=True)
