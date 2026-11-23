"""Cross-ratio rigidity on the challenge line (N = 16, k = 12, e = 2, p = 97).

For a bad set Z in P^1(F_97), m(Z) = max over Moebius g of |g(Z) ∩ S|, S = mu_16 ∪ {0, inf} (18 points). Fold-type lines
should have bad sets that are Moebius images of domain points (m(Z) = |Z|). Compared: rich lines (9-10 bad), sampled lines
(3-5), random sets of the same size, and a positive control (the fold line X0 = X2 = 0 in window coordinates).
"""
import re, sys, itertools, random
import numpy as np
from collections import Counter

p = 97; INF = p
L16 = [1, 8, 64, 27, 22, 79, 50, 12, 96, 89, 33, 70, 75, 18, 47, 85]
S = L16 + [0, INF]
Sset = set(S)


def inv(a): return pow(a % p, p - 2, p)


def col(x):
    return (1, 0) if x == INF else (x % p, 1)


def to01inf(z1, z2, z3):
    (x1, y1), (x2, y2), (x3, y3) = col(z1), col(z2), col(z3)
    k1 = (y1 * x2 - x1 * y2) % p; k3 = (y3 * x2 - x3 * y2) % p
    return np.array([[y1 * k3 % p, (-x1 * k3) % p], [y3 * k1 % p, (-x3 * k1) % p]], dtype=np.int64)


def mat_inv(A):
    a, b, c, d = int(A[0, 0]), int(A[0, 1]), int(A[1, 0]), int(A[1, 1])
    det = (a * d - b * c) % p; iv = inv(det)
    return np.array([[d * iv % p, (-b) * iv % p], [(-c) * iv % p, a * iv % p]], dtype=np.int64)


# precompute inverse normal forms for all ordered target triples in S
targets = list(itertools.permutations(S, 3))
Binv = np.stack([mat_inv(to01inf(*t)) for t in targets])  # (T, 2, 2)


def apply_all(G, Z):
    """G: (T,2,2) matrices; Z: list of points -> (T, |Z|) images in 0..p (p = INF)."""
    hom = np.array([col(z) for z in Z], dtype=np.int64)          # (n, 2)
    img = np.einsum('tij,nj->tni', G, hom) % p                    # (T, n, 2)
    num, den = img[..., 0], img[..., 1]
    out = np.full(num.shape, INF, dtype=np.int64)
    nz = den != 0
    # modular inverse of den via Fermat (vectorized)
    d = den.copy(); r = np.ones_like(d); e = p - 2
    while e:
        if e & 1: r = r * d % p
        d = d * d % p; e >>= 1
    out[nz] = (num[nz] * r[nz]) % p
    return out


S_mask = np.zeros(p + 1, dtype=bool)
for s in S: S_mask[s] = True


def m_of(Z):
    Z = list(Z); best = 0
    for tri in itertools.combinations(Z, 3):
        A = to01inf(*tri)
        G = np.einsum('tij,jk->tik', Binv, A) % p                 # g = B^{-1} A maps tri -> target triple
        hits = S_mask[apply_all(G, Z)].sum(1)
        best = max(best, int(hits.max()))
        if best == len(Z): break
    return best


def bad_sets(path):
    rows = []
    for line in open(path):
        if not line.startswith('LINE') or 'pts=' not in line or not line.rstrip().endswith(';'):
            continue
        bad = int(re.search(r'bad=(\d+)', line).group(1))
        pts = re.search(r'pts=(.*)$', line).group(1).strip().rstrip(';').split(';')
        Z = {INF if int(t.split(':')[0]) == -1 else int(t.split(':')[0]) for t in pts if t}
        rows.append((bad, Z))
    return rows


def control_fold_line():
    """Bad set of the window-coordinate line X0 = X2 = 0 (points (0, 1, 0, z) and (0,0,0,1)), e = 2, D = 4."""
    D, e = 4, 2
    def locator(a, b): return [a * b % p, (-(a + b)) % p, 1]
    su, sv = [0, 1, 0, 0], [0, 0, 0, 1]
    Z = set()
    for i, j in itertools.combinations(range(16), 2):
        lam = locator(L16[i], L16[j])
        A = [sum(lam[t] * su[r + t] for t in range(e + 1)) % p for r in range(D - e)]
        B = [sum(lam[t] * sv[r + t] for t in range(e + 1)) % p for r in range(D - e)]
        if (A[0] * B[1] - A[1] * B[0]) % p:
            continue
        if any(B):
            r = 0 if B[0] else 1
            Z.add((-A[r] * inv(B[r])) % p)
        elif any(A):
            Z.add(INF)
    return Z


if __name__ == '__main__':
    Zc = control_fold_line()
    print(f"control fold line X0=X2=0: |Z| = {len(Zc)}, m(Z) = {m_of(Zc)}, Z = {sorted(Zc)}")
    rows = bad_sets(sys.argv[1])
    rich = [Z for b, Z in rows if b >= 9]; base = [Z for b, Z in rows if 3 <= b <= 5][:150]
    rng = random.Random(9)
    for name, sets in (('rich', rich), ('sampled 3-5', base)):
        c = Counter((len(Z), m_of(Z)) for Z in sets)
        print(f"{name}: (|Z|, m) distribution {dict(sorted(c.items()))}")
        rnd = Counter((len(Z), m_of(set(rng.sample(range(p + 1), len(Z))))) for Z in sets[:100])
        print(f"   random sets of the same sizes: {dict(sorted(rnd.items()))}")
