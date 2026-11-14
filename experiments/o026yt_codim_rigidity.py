"""o026yt -- codimension three removes the sporadic zeros at conductor 32 (round note section 236).

Window: 14-subsets T of mu_32 (t = 14), zero set of e_7 from round note section 220 (723 280 sets, data in
notes/o026_scripts/middle32_20261021/). Classes as in section 220: antipodally closed; structured (a/b);
class (c) other; class (c) sporadic (section 198, 10 496 sets). All e_j are computed exactly in Z[zeta_32].

Claims (asserted below). Runtime: about 1 min, numpy.

1. [P]+[T] Reciprocity: |e_14(T)| = 1 and e_{14-j}(T) = e_14(T) conj(e_j(T)), so e_j(T) = 0 iff e_{14-j}(T) = 0.
   Every window (e_7, e_j), j != 7, is therefore the coordinate subspace {e_7 = e_j = e_{14-j} = 0}, codimension three.
   Checked on all 723 280 sets.
2. [T] Class composition. Codimension one (e_7 = 0): antipodal 11 440, structured a/b 661 536, class (c) other
   39 808, sporadic 10 496 (6.95 % non-structured). Codimension three:
   - (e_7, e_1): 11 440, all antipodal -- a theorem, since e_1 = p_1 = 0 forces pair-closure (Lam-Leung) [P];
   - (e_7, e_3): 28 048 = 11 440 antipodal + 16 608 structured a/b, no class (c), no sporadic;
   - (e_7, e_5): 11 440, all antipodal;
   - (e_7, e_2), (e_7, e_4), (e_7, e_6): no common zeros at all.
3. [T]+[X] Energy. kappa^2(T,T') = ||imb_14(T u T')||^2 / (Ebar_T Ebar_T') (dyadic note 24.2; random-vector
   baseline 1/15). In codimension one the sporadic class is as coherent as the structured classes (means
   1.2-1.6 x baseline for both, sampled), so "high energy => symmetric" fails there (dyadic note 31.4). In
   codimension three the surviving structured families sit below 1/(dim span) by median.

The prize is not proved.
"""
import random
import numpy as np

ROOT = "notes/o026_scripts/middle32_20261021/"
N, d, t = 32, 16, 14


def coeffs_upto(masks, J):
    n = len(masks)
    E = np.zeros((n, J + 1, d), dtype=np.int64)
    E[:, 0, 0] = 1
    bits = ((masks[:, None] >> np.arange(N, dtype=np.uint32)[None, :]) & 1).astype(bool)
    for a in range(N):
        sel = bits[:, a]
        if not sel.any():
            continue
        s, r = (-1 if a >= d else 1), a % d
        sub = E[sel]
        for j in range(J, 0, -1):
            sh = np.roll(sub[:, j - 1, :], r, axis=1)
            if r:
                sh[:, :r] = -sh[:, :r]
            sub[:, j, :] += s * sh
        E[sel] = sub
    return E


def evecs(T):
    E = [np.zeros(d, dtype=np.int64)]
    E[0][0] = 1
    for a in T:
        s, r = (-1 if a >= d else 1), a % d
        newE = [e.copy() for e in E] + [np.zeros(d, dtype=np.int64)]
        for j, e in enumerate(E):
            sh = np.roll(e, r)
            if r:
                sh[:r] = -sh[:r]
            newE[j + 1] += s * sh
        E = newE
    return np.array(E)


def nega_matrix(u):
    M = np.zeros((d, d), dtype=np.int64)
    for k in range(d):
        col = np.zeros(d, dtype=np.int64)
        for i, a in enumerate(u):
            if a:
                tt = i + k
                if tt >= d:
                    col[tt - d] -= a
                else:
                    col[tt] += a
        M[:, k] = col
    return M


def kappa_stats(sets, rng, npairs=3000):
    data = []
    for T in sets:
        E = evecs(T)
        data.append((E, float((E.astype(float) ** 2).sum()), np.array([nega_matrix(E[a]) for a in range(t + 1)])))
    pairs = [(i, k) for i in range(len(data)) for k in range(i + 1, len(data))]
    if len(pairs) > npairs:
        pairs = rng.sample(pairs, npairs)
    vals = []
    for i, k in pairs:
        u = np.einsum("aij,aj->i", data[i][2], data[k][0][t::-1][: t + 1])
        vals.append(float((u.astype(float) ** 2).sum()) / (data[i][1] * data[k][1]))
    pw = np.exp(2j * np.pi / N) ** np.arange(d)
    V = np.array([[complex(np.dot(E[j], pw)) for j in range(t + 1)] for E, _, _ in data])
    sv = np.linalg.svd(V, compute_uv=False)
    return float(np.mean(vals)), float(np.median(vals)), int((sv > 1e-8 * sv[0]).sum())


def to_set(m):
    return [a for a in range(N) if (int(m) >> a) & 1]


def main():
    masks = np.load(ROOT + "zeros_e7_n32_t14.npz")["masks"]
    cc = np.load(ROOT + "class_c_mechanisms.npz")
    spor = set(int(m) for m, c in zip(cc["masks"], cc["codes"]) if c == 0)
    classc = set(int(m) for m in cc["masks"])
    assert len(masks) == 723280 and len(spor) == 10496 and len(classc) == 50304
    rot = lambda m: ((m << 16) | (m >> 16)) & 0xFFFFFFFF

    def cls(m):
        m = int(m)
        if rot(m) == m:
            return "antipodal"
        if m in spor:
            return "sporadic"
        if m in classc:
            return "class(c) other"
        return "structured"
    joint = {j: [] for j in range(1, 14) if j != 7}
    for i in range(0, len(masks), 50000):
        chunk = masks[i:i + 50000]
        E = coeffs_upto(chunk, 14)
        assert not E[:, 7, :].any()
        zero = ~E.any(axis=2)                                   # (n, 15) zero pattern of e_0..e_14
        assert (zero == zero[:, ::-1]).all()                    # claim 1: reciprocity
        for j in joint:
            joint[j].extend(int(m) for m in chunk[zero[:, j]])
    comp1 = {}
    for m in masks:
        c = cls(m)
        comp1[c] = comp1.get(c, 0) + 1
    assert comp1 == {"antipodal": 11440, "structured": 661536, "class(c) other": 39808, "sporadic": 10496}, comp1
    comp3 = {}
    for j, ms in joint.items():
        comp3[j] = {}
        for m in ms:
            c = cls(m)
            comp3[j][c] = comp3[j].get(c, 0) + 1
    assert comp3[1] == comp3[13] == {"antipodal": 11440}
    assert comp3[3] == comp3[11] == {"antipodal": 11440, "structured": 16608}
    assert comp3[5] == comp3[9] == {"antipodal": 11440}
    assert all(not joint[j] for j in (2, 4, 6, 8, 10, 12))
    print("claims 1-2: reciprocity on all 723 280 sets; codim 1", comp1, "; codim 3", {j: comp3[j] for j in (1, 3, 5)},
          "; (e_7, e_2/e_4/e_6) empty")
    # claim 3: energy
    rng = random.Random(236)
    by_class = {}
    for m in masks:
        by_class.setdefault(cls(m), []).append(int(m))
    r1 = {}
    for c in ("structured", "sporadic"):
        sets = [to_set(m) for m in rng.sample(by_class[c], 120)]
        mean, med, _ = kappa_stats(sets, rng)
        r1[c] = mean * 15
    assert 1.2 <= r1["structured"] <= 1.6 and 1.2 <= r1["sporadic"] <= 1.6, r1
    st3 = [to_set(m) for m in rng.sample([m for m in joint[3] if cls(m) == "structured"], 120)]
    mean3, med3, span3 = kappa_stats(st3, rng)
    assert med3 * span3 < 1.0, (med3, span3)
    print(f"claim 3: codim 1 mean kappa^2 / baseline: structured {r1['structured']:.2f}, sporadic {r1['sporadic']:.2f}; "
          f"codim 3 (e_7, e_3) structured: median x dim span = {med3 * span3:.2f} (span {span3})")
    print("o026yt: all claims hold. The prize is not proved.")


if __name__ == "__main__":
    main()
