import numpy as np, sympy as sp, itertools, time
Gc = np.load('phi7_coeffs.npy'); supp = np.argwhere(Gc != 0); A = supp - 4; coef = Gc[tuple(supp.T)]
x = sp.symbols('s1:8')
def face(l):
    v = A @ np.asarray(l); mx = v.max(); idx = np.flatnonzero(v == mx); return A[idx], coef[idx]
def poly_of(Al, cl):
    base = Al.min(axis=0); return sp.expand(sum(sp.Integer(int(c_.imag)) * sp.prod([x[i] ** int(a_[i] - base[i]) for i in range(7)]) for a_, c_ in zip(Al, cl)))
rng = np.random.default_rng(3)
def probe(l, ntop, order, minterms=6):
    P = poly_of(*face(l)); t0 = time.time()
    for f, e in sp.factor_list(P)[1]:
        pf = sp.Poly(f, *x); terms = pf.terms()
        if len(terms) < minterms: continue
        E = np.array([t[0] for t in terms], dtype=float); C = np.array([complex(t[1]) for t in terms])
        used = [i for i in range(7) if E[:, i].any()]; free = used[1:]
        om = np.exp(2j * np.pi / order)
        combos = np.array(list(itertools.product(range(order), repeat=len(free))), dtype=float)   # exponents of the free points
        sig = np.exp(2j * np.pi * rng.random(2)) * np.exp(rng.normal(0, 0.2, 2)); hits = 0; first = []
        for tie in (None, 1, 3):          # bottom block scale: independent, or sigma_top * om^tie
            # value = sum_c C_c * prod_i s_i^{E_ci}, s_i = scale_i * om^{a_i}
            logs = np.zeros((len(combos), 7)); ang = np.zeros((len(combos), 7))
            for j, i in enumerate(used):
                a = np.zeros(len(combos)) if j == 0 else combos[:, j - 1]
                sc = sig[0] if (i < ntop or tie is not None) else sig[1]
                logs[:, i] = np.log(abs(sc)); ang[:, i] = np.angle(sc) + 2 * np.pi * a / order + (2 * np.pi * tie / order if (tie is not None and i >= ntop) else 0)
            vals = np.zeros(len(combos), dtype=complex)
            for s0 in range(0, len(combos), 20000):
                L = logs[s0:s0 + 20000] @ E.T; Th = ang[s0:s0 + 20000] @ E.T
                vals[s0:s0 + 20000] = (np.exp(L + 1j * Th) * C[None, :]).sum(axis=1)
            scale = np.exp((logs @ E.T).max(axis=1))
            z = np.flatnonzero(abs(vals) / scale < 1e-9)
            for k in z:
                ex = [0] + [int(v) for v in combos[k]]; grp = [0 if (i < ntop or tie is not None) else 1 for i in used]
                ok = True
                for p_ in range(len(used)):
                    for q_ in range(p_ + 1, len(used)):
                        if grp[p_] == grp[q_]:
                            d_ = (ex[p_] - ex[q_] + (tie if (tie is not None and (used[p_] >= ntop) != (used[q_] >= ntop)) else 0) * (1 if used[p_] >= ntop else -1)) % order
                            if d_ in (0, order // 2): ok = False
                if ok:
                    hits += 1
                    if len(first) < 6: first.append((tie, tuple(ex)))
        print(f"  direction {l}: factor with {len(terms)} terms, degree {pf.total_degree()}, vars {['s%d' % (i+1) for i in used]}: {hits} ADMISSIBLE vanishing patterns (order-{order} roots of unity, {len(combos)} per tie, 3 ties) {first}  [{time.time()-t0:.0f}s]", flush=True)
probe((1, 1, 1, -1, -1, -1, 0), 3, 16)
probe((2, 2, 2, -1, -1, -1, 1), 3, 16)
probe((1, 1, 1, 1, 0, 0, 0), 4, 16)
probe((2, 2, 2, 2, 1, 1, 1), 4, 16)
probe((1, 1, 1, 1, -1, -1, -1), 4, 8)
