#!/usr/bin/env python3
"""o026yp -- the full associate census of signed sine sums at n = 64, and the correction to §229 (round note §230).

Runtime: about 75 s (gcc for notes/o026_scripts/associate_classes_20261026/enum.c, about 40 s and 0.7 GB RAM; then numpy
verification and sampling). Scratch output goes to a temporary directory.

Object. As in o026yo: h = 16 classes, S_c = sin((2c+1) pi/64), signed sums x = sum b_c S_c with b in {0,+-1}^16, up to sign
(21 523 360 sums). x ~ y (associate) iff y/x in <S_c, 2> (up to sign). enum.c hashes the lattice key of o026yo at 1e-3 resolution.
Every claimed class below is re-verified exactly on samples (equal residuals, integral exponent vector, reconstruction to 1e-6).

Claims.
(1) [T] All 180 464 sums of 2-power norm form ONE associate class (verified on 40 members).
(2) [T] The 21 342 896 non-unit sums form 5 747 200 classes: 3 952 768 singletons, the rest of size 2 ... 12 906 (maximum,
    reached by several classes); 81.48 % of non-unit sums lie in non-singleton classes; the class size seen by a random non-unit sum
    has mean 651.8. (Hash merges verified exactly on 300 random groups, up to 20 members each: all associate.)
(3) [X] of §229: windowed censuses (support <= 4, 5, 6) badly undercount, because associates of small-support sums have large
    support. The bounded-constant form (U_C) with C <= 2^13 is FALSE already at n = 64 (2^13.66).
(4) [M] What matters for a collision is a COMPATIBLE associate. The ratio exponent f = e' - e must come from numerator exponent
    vectors e, e' in {0,1,2}^h with e = 1 on supp x and e' = 1 on supp y, equal degree, and no extra power of 2. Size-weighted sample
    of non-singleton classes (seeded, 60 classes, up to 1500 members each), mean associates per sum:
    with no power-of-2 factor: 204.4; and class-wise compatible with equal degree: 5.91 (this seed; 300 classes gave 168.3 and 5.72).
    The pin, hole and size constraints of a skeleton cut further, consistent with the measured sigma = 1.11 at (64, 32, 3)
    (§181, §227).
(5) [D] Corrected reduction: (D0) needs the mean number of FULLY compatible associates per skeleton transversal sum at n = 256 to be
    at most about 2^14.9, not a bound on class sizes. At n = 64 this mean is a few units.

The prize is not proved.
"""
import os, subprocess, tempfile, random
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', 'notes', 'o026_scripts', 'associate_classes_20261026', 'enum.c')
npr = 32; N = 2 * npr; h = npr // 2; deg = N // 2
ks = np.arange(1, 2 * N, 2)[:deg]; cc = np.arange(h); sg = np.where(ks % 4 == 1, 1.0, -1.0)
M = sg[:, None] * np.sin(np.outer(ks, 2 * cc + 1) * np.pi / N)
G = np.column_stack([np.log(np.abs(M)), np.full(deg, np.log(2.0))]); Gp = np.linalg.pinv(G)
rr = np.r_[np.ones(h), h - 0.5]

def dec(code):
    v = np.zeros(h)
    for j in range(h): v[j] = code % 3 - 1; code //= 3
    return v

def assoc(a, b):
    La = np.log(np.abs(M @ a)); Lb = np.log(np.abs(M @ b)); ca = Gp @ La; cb = Gp @ Lb
    if np.max(np.abs((La - G @ ca) - (Lb - G @ cb))) > 1e-6: return False
    d = cb - ca
    for m in range(-3 * h, 3 * h + 1):
        z = d - (d[0] - m) * rr
        if np.max(np.abs(z - np.round(z))) < 1e-6:
            u = np.exp(np.log(np.abs(M)) @ np.round(z[:h]) + np.round(z[h]) * np.log(2.0))
            return np.allclose(np.abs(M @ a) * u, np.abs(M @ b), rtol=1e-6)
    return False

def census(tmp):
    with open(os.path.join(tmp, 'mat.txt'), 'w') as f:
        f.write(f"{deg} {h}\n")
        for A in (M, G, Gp):
            for row in A: f.write(" ".join(repr(float(x)) for x in row) + "\n")
    exe = os.path.join(tmp, 'enum'); subprocess.check_call(['gcc', '-O2', '-o', exe, SRC, '-lm'])
    out = subprocess.run([exe], cwd=tmp, capture_output=True, text=True, check=True).stdout
    groups = {0: [], 1: []}
    for l in open(os.path.join(tmp, 'groups.txt')):
        p = l.split()
        if p: groups[int(p[0])].append(list(map(int, p[2:])))
    return out, groups

def compatible_mean(groups, ncls=60, seed=7):
    sizes = np.array([len(g) for g in groups]); rng = random.Random(seed)
    idx = np.random.default_rng(seed).choice(len(groups), ncls, p=sizes / sizes.sum())
    tot2 = totc = 0.0
    for gi in idx:
        g = groups[gi]; mem = g if len(g) <= 1500 else rng.sample(g, 1500)
        V = np.array([dec(c) for c in mem]); C = np.log(np.abs(V @ M.T)) @ Gp.T
        me = rng.randrange(len(mem)); d = C - C[me]; A = set(np.nonzero(V[me])[0]); sc = len(g) / len(mem)
        for i, row in enumerate(d):
            if i == me: continue
            for m in range(-4 * h, 4 * h + 1):
                z = row - (row[0] - m) * rr
                if np.max(np.abs(z - np.round(z))) < 1e-5 and round(z[h]) == 0:
                    f = np.round(z[:h]).astype(int); B = set(np.nonzero(V[i])[0]); tot2 += sc
                    good = f.sum() == 0
                    for c in range(h):
                        if c in A and c in B: good &= f[c] == 0
                        elif c in A or c in B: good &= abs(f[c]) <= 1
                        else: good &= abs(f[c]) <= 2
                    totc += sc * good
                    break
    return tot2 / ncls, totc / ncls

def main():
    with tempfile.TemporaryDirectory() as tmp:
        out, groups = census(tmp)
    assert len(groups[1]) == 1 and len(groups[1][0]) == 180464
    a = dec(groups[1][0][0]); assert all(assoc(a, dec(c)) for c in groups[1][0][1:41])
    print("(1) PASS  all 180464 sums of 2-power norm form one associate class")
    nu = groups[0]; sizes = np.array([len(g) for g in nu]); single = 3952768
    assert single + len(nu) == 5747200 and single + sizes.sum() == 21342896 and sizes.max() == 12906
    assert abs(sizes.sum() / 21342896 - 0.8148) < 1e-4 and abs((single + (sizes ** 2).sum()) / 21342896 - 651.807) < 1e-2
    rng = random.Random(1); ok = tot = 0
    for g in rng.sample(nu, 300):
        a = dec(g[0]); m = g[1:20]; tot += len(m); ok += sum(assoc(a, dec(c)) for c in m)
    assert ok == tot, (ok, tot)
    print("(2) PASS  non-unit: 5747200 classes, max 12906 (2^13.66), 81.48%% non-singleton, mean seen class 651.8; %d/%d sampled merges exact" % (ok, tot))
    print("(3) [X] §229's (U_C) with C <= 2^13 fails at n = 64")
    m2, mc = compatible_mean(nu)
    assert 100 < m2 < 300 and 0.5 < mc < 15, (m2, mc)
    print("(4) PASS  per sum in non-singleton classes: associates with no 2-power %.1f; class-wise compatible, equal degree %.2f" % (m2, mc))
    print("ALL PASS. The prize is not proved.")

if __name__ == "__main__":
    main()
