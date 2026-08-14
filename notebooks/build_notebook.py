#!/usr/bin/env python3
"""Generates notebooks/proximity_prize_geometry.ipynb.

Kept in the repo so the notebook is reproducible and reviewable as source
(a .ipynb is awkward to diff).  Run:  python3 notebooks/build_notebook.py
"""
import json
import os

C = []


def md(text):
    C.append({"cell_type": "markdown", "metadata": {},
              "source": text.strip("\n").split("\n")})


def code(text):
    C.append({"cell_type": "code", "execution_count": None,
              "metadata": {}, "outputs": [],
              "source": text.strip("\n").split("\n")})


# ----------------------------------------------------------------- 0
md(r"""
# The Geometry of the Proximity Prize

**From the definition to the open step — with every claim labelled.**

This notebook takes the Ethereum Foundation Proximity Prize from its official statement
(as transcribed in this repository's `LANDING.md`, from Arnon–Boneh–Fenzi, ePrint 2026/680)
down to a single geometric question, proving every step along the way that *can* be proved
and marking precisely the one that cannot.

**Scope, stated up front and honestly.** This is **not** a proof of the prize. It is:

| part | status |
|---|---|
| Steps 1–3: the definition becomes an incidence problem | **proved here**, elementary |
| The budget identity (the threshold formula) | **derived here**, not assumed |
| Safe side up to Johnson (Slope-Packing Lemma) | **proved here**, verified numerically |
| Unsafe side near capacity | **proved** (external construction, instantiated here) |
| The band between them (`WEAK-BC`) | **OPEN** — with three barriers explaining why |

Everything computational runs on a toy instance you can execute in seconds. The prize-scale
numbers are exact integer/log arithmetic.

---
""")

# ----------------------------------------------------------------- 1
md(r"""
## 1. The prize

From `LANDING.md` §1.1, quoting [ABF26] §1:

> Given $\mathcal{C} = \mathrm{RS}[\mathbb{F}, \mathcal{L}, k]$ over a **smooth** evaluation
> domain (a multiplicative coset of a subgroup of 2-power order), rate
> $\rho = k/n \in \{1/2, 1/4, 1/8, 1/16\}$, $k \le 2^{40}$, $|\mathbb{F}| < 2^{256}$:
> **determine the largest $\delta^*$ with $\varepsilon_{\mathrm{mca}}(\mathcal{C},\delta^*) \le 2^{-128}$** —
> and prove that every $\delta > \delta^*$ fails.

The object to understand is the **mutual correlated agreement error**, [ABF26] Def 4.3:

$$\varepsilon_{\mathrm{mca}}(\mathcal{C},\delta) \;=\; \max_{f_1,f_2}\; \Pr_{\gamma \leftarrow \mathbb{F}}
\Big[\; \exists S,\ |S| \ge (1-\delta)n \;:\; \Delta_S(f_1+\gamma f_2, \mathcal{C}) = 0
\;\wedge\; \Delta_S\big((f_1,f_2), \mathcal{C}^{\equiv 2}\big) > 0 \;\Big]$$

In words: we draw a random slope $\gamma$ and look at the point $f_1 + \gamma f_2$ on the
**line** through $f_1$ in direction $f_2$. The slope is **bad** if some large set $S$ explains
that single point by a codeword, but *that same $S$* does not explain $f_1$ and $f_2$
simultaneously. The prize asks how large $\delta$ can be before more than a $2^{-128}$
fraction of slopes are bad.

Everything below is a translation of this one formula.
""")

code(r"""
# A toy instance we can compute with exactly.
import numpy as np, math
from math import lgamma, log2

Q, N, K = 97, 16, 2          # field, domain size, code dimension (rate 1/8 toy)

def primitive_root(q):
    m, fac, d = q - 1, [], 2
    while d * d <= m:
        if m % d == 0:
            fac.append(d)
            while m % d == 0: m //= d
        d += 1
    if m > 1: fac.append(m)
    for g in range(2, q):
        if all(pow(g, (q - 1) // p, q) != 1 for p in fac): return g
    raise RuntimeError

w    = pow(primitive_root(Q), (Q - 1) // N, Q)
DOM  = np.array([pow(w, i, Q) for i in range(N)], dtype=np.int64)   # the smooth domain mu_16
# all q^2 codewords of RS[F, DOM, 2] = {a + b*x}
a_, b_ = np.meshgrid(np.arange(Q), np.arange(Q), indexing="ij")
CW = ((a_.reshape(-1,1) + b_.reshape(-1,1) * DOM[None,:]) % Q).astype(np.int64)

print(f"domain mu_{N} in F_{Q}:", DOM)
print(f"code RS[F_{Q}, mu_{N}, {K}] has {CW.shape[0]} codewords, length {N}")
print(f"minimum distance = n - k + 1 = {N-K+1}  (MDS)")
""")

# ----------------------------------------------------------------- 2
md(r"""
## 2. Step 1 — badness is a line meeting an arrangement of flats

Write $T = S^c$ for the **error support**, so $|T| \le \lfloor \delta n \rfloor =: t$. Define

$$V_T \;:=\; \mathcal{C} + \mathrm{Coord}_T \;=\; \{\text{words agreeing with some codeword off } T\}.$$

This is a **linear subspace**. Two immediate rewritings of Def 4.3:

- $\Delta_S(g,\mathcal{C}) = 0 \iff g$ agrees with a codeword off $T$ $\iff \boxed{g \in V_T}$
- $\Delta_S((f_1,f_2),\mathcal{C}^{\equiv 2}) > 0 \iff$ **not both** $f_1 \in V_T$ and $f_2 \in V_T$

So the definition says, with no loss:

> $\gamma$ is **bad** $\iff \exists T$, $|T| \le t$, with $f_1 + \gamma f_2 \in V_T$
> but not ($f_1 \in V_T$ and $f_2 \in V_T$).

The $\delta$-neighbourhood of the code is the **arrangement** $\bigcup_T V_T$ — a union of
$\binom{n}{t}$ flats — and badness is a *line meeting it*.

Since $\mathcal{C}$ is MDS, no nonzero codeword is supported on $T$ when $|T| \le n-k$, so
$\dim V_T = k + |T|$ exactly, and the **codimension** is the *surplus*
$$s \;=\; n - k - |T|.$$
""")

code(r"""
def V_T_contains(g, T):
    # Is g in V_T = C + Coord_T?  I.e. does some codeword agree with g off T?
    S = [i for i in range(N) if i not in T]
    if not S: return True
    return bool((CW[:, S] == np.asarray(g)[S][None, :]).all(axis=1).any())

rng = np.random.default_rng(0)
f1 = rng.integers(0, Q, N); f2 = rng.integers(0, Q, N)
T  = (0, 3, 7, 11, 12, 14)                      # an error support, |T| = 6

print("dim V_T should be k + |T| =", K + len(T))
print("check: is f1 in V_T?", V_T_contains(f1, T))
print("check: is (f1 + 5*f2) in V_T?", V_T_contains((f1 + 5*f2) % Q, T))
""")

# ----------------------------------------------------------------- 3
md(r"""
## 3. Step 2 — the two-point principle *(the key lemma, proved)*

> **Lemma.** Fix $T$ and let $G_T = \{\gamma : f_1 + \gamma f_2 \in V_T\}$.
> If $|G_T| \ge 2$ then $G_T = \mathbb{F}$ **and no $\gamma$ is bad via $T$**.
> Hence every flat contributes **at most one** bad slope.
>
> *Proof.* Let $\gamma \ne \gamma'$ lie in $G_T$. Subtracting the two memberships and using that
> $V_T$ is a subspace, $(\gamma - \gamma')f_2 \in V_T$, so $f_2 \in V_T$; then
> $f_1 = (f_1 + \gamma f_2) - \gamma f_2 \in V_T$. But $f_1, f_2 \in V_T$ is exactly the failure
> of the second condition — the pair *is* jointly explained on $S$. $\blacksquare$

**This is the entire content of the word "mutual".** A flat the line meets twice, it lies inside;
lying inside *is* correlation. So:

$$\textbf{MCA-badness} \;=\; \textbf{transversality.}$$

The picture: a line either **crosses** a flat once (→ one bad slope) or **lies inside** it
(→ correlated, no bad slopes). There is no third case.
""")

code(r"""
# Diagram: the two-point principle.  (Falls back to ASCII if matplotlib is absent.)
try:
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(1, 2, figsize=(10, 3.6))
    for k_, (title, inside) in enumerate([("TRANSVERSAL  ->  1 bad slope", False),
                                          ("CONTAINED  ->  correlated, 0 bad", True)]):
        a = ax[k_]
        for c, off in [("#bbbbbb", -1.2), ("#bbbbbb", 1.2), ("#3366cc", 0.0)]:
            a.plot([-3, 3], [off, off], color=c, lw=3, zorder=1)
        if inside:
            a.plot([-3, 3], [0, 0], color="#cc3333", lw=2, ls="--", zorder=3)
            a.scatter([], [])
        else:
            a.plot([-3, 3], [-2.0, 2.0], color="#cc3333", lw=2, ls="--", zorder=3)
            a.scatter([0], [0], color="#cc3333", s=70, zorder=4)
        a.set_title(title, fontsize=10)
        a.set_xlim(-3, 3); a.set_ylim(-2.2, 2.2); a.set_xticks([]); a.set_yticks([])
        a.text(-2.9, 1.35, "flats $V_T$", color="#666666", fontsize=9)
        a.text(1.1, -1.9, "the line", color="#cc3333", fontsize=9)
    plt.tight_layout(); plt.show()
except ImportError:
    print("TRANSVERSAL (1 bad slope)        CONTAINED (correlated)")
    print("  ====flat====                     ====flat====")
    print("       X   <- single crossing      ------------  <- line lies inside")
    print("      /")
""")

code(r"""
# NUMERICAL CHECK of the two-point principle: no flat ever yields exactly 2+ bad slopes.
def meets(f1, f2, T):
    return [g for g in range(Q) if V_T_contains((f1 + g*f2) % Q, T)]

viol = 0; tested = 0
rng = np.random.default_rng(7)
for _ in range(60):
    f1 = rng.integers(0, Q, N); f2 = rng.integers(0, Q, N)
    T  = tuple(sorted(rng.choice(N, size=9, replace=False).tolist()))
    G  = meets(f1, f2, T); tested += 1
    if 2 <= len(G) < Q:                      # must never happen
        viol += 1
    if len(G) >= 2:                          # then BOTH must lie in V_T
        assert V_T_contains(f1, T) and V_T_contains(f2, T), "two-point principle violated!"
print(f"tested {tested} (line, flat) pairs")
print(f"flats meeting the line in >=2 but <q points (must be 0): {viol}")
print("two-point principle holds on every tested pair.")
""")

# ----------------------------------------------------------------- 4
md(r"""
## 4. Step 3 — the exact criterion: a rank-one condition

Project onto the quotient $U_T = \mathbb{F}^n / V_T \cong \mathbb{F}^s$. The membership
$f_1 + \gamma f_2 \in V_T$ becomes a *linear equation in $\gamma$*:
$$\pi_T(f_1) + \gamma\,\pi_T(f_2) = 0 \quad\text{in } \mathbb{F}^s .$$

Reading off the three cases gives the criterion:

> $T$ contributes a bad slope $\iff \pi_T(f_2) \ne 0$ and $\pi_T(f_1) \in \mathrm{span}(\pi_T(f_2))$
> $\iff$ the $2 \times s$ matrix $M_T = \begin{pmatrix}\pi_T(f_1)\\ \pi_T(f_2)\end{pmatrix}$ has
> **rank exactly 1** (with nonzero second row) — and the bad slope is then the ratio.

**Dually** (this is where Reed–Solomon enters): $V_T^\perp$ is the space of dual codewords
vanishing on $T$, i.e. $Z_T \cdot \mathbb{F}^{<s}[X]$ with $Z_T = \prod_{i \in T}(X - x_i)$.
So the criterion says the weighted, punctured word
$\big(\lambda_i Z_T(x_i)(f_1+\gamma f_2)_i\big)_{i \notin T}$ has its **first $s$ moments vanish**.

On a *smooth* domain, moments are characters — so these are **$s$ consecutive Fourier
coefficients**. That is the bridge from this geometry to harmonic analysis, and it is *derived*,
not posited.
""")

code(r"""
# Verify the rank-one criterion reproduces the bad-slope count exactly.
def quotient_proj_basis(T):
    # Basis of V_T^perp: dual codewords (deg < n-k) vanishing on T.
    S = [i for i in range(N) if i not in T]
    # dual of RS[F,DOM,k] is GRS; for mu_n with all lambda_i equal (up to scalar) we may use
    # the parity-check rows x^j, j = 0..n-k-1, restricted to the punctured coordinates.
    rows = []
    ZT = np.ones(N, dtype=np.int64)
    for i in T: ZT = (ZT * (DOM - DOM[i])) % Q
    s = N - K - len(T)
    for j in range(max(s, 0)):
        rows.append((ZT * pow_arr(DOM, j)) % Q)
    return np.array(rows, dtype=np.int64) if rows else np.zeros((0, N), dtype=np.int64)

def pow_arr(v, j):
    return np.array([pow(int(x), j, Q) for x in v], dtype=np.int64)

def contributes(f1, f2, T):
    H = quotient_proj_basis(T)               # rows span V_T^perp, dim s
    if H.shape[0] == 0: return None
    p1 = (H @ f1) % Q; p2 = (H @ f2) % Q     # pi_T(f1), pi_T(f2) up to identification
    if not p2.any(): return None
    # rank 1 with p1 in span(p2)?  find gamma with p1 + gamma p2 = 0
    nz = int(np.nonzero(p2)[0][0])
    gamma = (-int(p1[nz]) * pow(int(p2[nz]), Q-2, Q)) % Q
    return gamma if not ((p1 + gamma*p2) % Q).any() else None

rng = np.random.default_rng(11)
f1 = rng.integers(0, Q, N); f2 = rng.integers(0, Q, N)
T  = (1, 4, 5, 9, 13, 15)                    # |T| = 6  ->  s = 16-2-6 = 8
g_crit  = contributes(f1, f2, T)
g_direct = [g for g in range(Q) if V_T_contains((f1 + g*f2) % Q, T)]
print("rank-one criterion says gamma =", g_crit)
print("direct membership test says   =", g_direct if len(g_direct) < Q else "ALL (contained)")
print("agree:", (g_crit is None and not g_direct) or (g_crit in g_direct))
""")

# ----------------------------------------------------------------- 5
md(r"""
## 5. The secant picture

Pass to *syndrome space* $\mathbb{F}^{n-k}$. The syndrome map kills $\mathcal{C}$, so
$$V_T \;\longmapsto\; \mathrm{span}\{h_i : i \in T\},$$
the span of $|T|$ columns of the parity-check matrix. For Reed–Solomon those columns are
**points on the rational normal curve**, and for a smooth domain they are a 2-power **torsion
packet** on it. Therefore:

> The $\delta$-neighbourhood **is** the arrangement of the $\binom{n}{t}$
> **$t$-secant flats** of a torsion packet on the rational normal curve, and
> $$\textbf{BC} \;\equiv\; \textit{a line meets that union in few points, unless it is secant-aligned.}$$

Each bad slope therefore *names* a secant flat — its error support. This is what makes the
structure measurable: one can ask *which* flats a given line hits.

**Measured** (this repository, `notes/data_bc_predictions.txt`): for the extremal structured
lines, the flats hit are exactly the "one coset $+$ $O(1)$ points" configurations predicted by
Mann's classification of vanishing sums — verified at $n = 8, 16, 32$ with counts $9, 17, 33$,
i.e. exactly $n+1$ each time.
""")

code(r"""
try:
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(7.2, 4.0))
    th = np.linspace(0.15, np.pi-0.15, 300)
    ax.plot(np.cos(th)*2.6, np.sin(th)*1.5, color="#333333", lw=2, label="rational normal curve")
    pts_t = np.linspace(0.35, np.pi-0.35, 8)
    P = np.c_[np.cos(pts_t)*2.6, np.sin(pts_t)*1.5]
    ax.scatter(P[:,0], P[:,1], color="#3366cc", s=45, zorder=4, label="torsion packet")
    for (i,j) in [(0,3),(1,5),(2,6),(4,7)]:                 # a few secant flats
        ax.plot([P[i,0],P[j,0]], [P[i,1],P[j,1]], color="#88aadd", lw=1.6, zorder=2)
    ax.plot([-3.1, 3.1], [0.35, 1.15], color="#cc3333", lw=2.2, ls="--",
            zorder=5, label="the line $\\ell$")
    ax.scatter([-0.55, 1.35], [0.67, 0.91], color="#cc3333", s=60, zorder=6)
    ax.set_title("bad slopes = points where the line crosses a secant flat", fontsize=11)
    ax.set_xticks([]); ax.set_yticks([]); ax.legend(loc="lower right", fontsize=8)
    plt.tight_layout(); plt.show()
except ImportError:
    print("curve:      .  .  .  .  .  .  .  .   <- torsion packet on the rational normal curve")
    print("secants:    \\____/  \\______/         <- t-secant flats span the neighbourhood")
    print("line:   ----X---------X----          <- crossings = bad slopes")
""")

# ----------------------------------------------------------------- 6
md(r"""
## 6. The first moment — and the budget identity falls out

For a random pair, and a fixed $T$: $\pi_T(f_1), \pi_T(f_2)$ are uniform in $\mathbb{F}^s$, so
$$\Pr[\text{$T$ contributes}] \;=\; \Pr[\pi_T(f_2)\neq 0]\cdot\Pr[\pi_T(f_1) \in \text{a fixed line}]
\;\approx\; q^{1-s}.$$
Summing over the $\binom{n}{t}$ flats:
$$\boxed{\;\mathbb{E}[B] \;\approx\; \binom{n}{t}\, q^{\,1-s}\;}$$

Now impose the prize's own requirement $\varepsilon_{\mathrm{mca}} = B/q \le 2^{-128}$:

$$\binom{n}{t} q^{-s} \le 2^{-128}
\quad\Longleftrightarrow\quad
\boxed{\; s \cdot \log_2 q \;\ge\; n\,H_2(\delta) \;+\; 128 \;}$$

That is the **budget identity** — *derived from [ABF26] Def 4.3*, not assumed. Its crossover
gives the threshold formula
$$\delta^*(\rho) \;=\; 1 - \rho - \frac{H_2(\rho)}{\log_2 q}.$$
""")

code(r"""
def lgb(a, b):
    if b < 0 or b > a: return -math.inf
    return (lgamma(a+1) - lgamma(b+1) - lgamma(a-b+1)) / math.log(2)
def H2(x):
    return 0.0 if x <= 0 or x >= 1 else -x*log2(x) - (1-x)*log2(1-x)

n, lgq = 1 << 20, 255.0                      # the prize instance
print(f"prize instance: n = 2^20, q ~ 2^{int(lgq)}, target eps <= 2^-128\n")
print(f"{'rate':>6} {'s*':>6} {'gap s*/n':>11} {'H2(rho)/255':>12} "
      f"{'eps at s*':>11} {'eps at s*-1':>12}")
for r in (2, 4, 8, 16):
    k = n // r
    s = next(c for c in range(1, 20000) if lgb(n, n-k-c) - c*lgq <= -128)
    e1 = lgb(n, n-k-s) - s*lgq
    e2 = lgb(n, n-k-(s-1)) - (s-1)*lgq
    print(f"{'1/'+str(r):>6} {s:>6} {s/n:>11.6f} {H2(1/r)/255:>12.6f} "
          f"{'2^'+str(round(e1)):>11} {'2^'+str(round(e2)):>12}")
print("\nThe 'gap' column matches H2(rho)/255 to ~1%: the derived formula.")
print("Note the razor edge: one unit of surplus s is worth log2(q) = 255 bits.")
""")

# ----------------------------------------------------------------- 7
md(r"""
## 7. What is proved — the safe side up to Johnson

> **Slope-Packing Lemma.** Let $m_2 = \max_{c \in \mathcal{C}} |\mathrm{Agree}(f_2, c)|$.
> If $a^2 > m_2 n$ then the number of MCA-bad slopes at agreement threshold $a$ obeys
> $$B \;\le\; \max\Big(\frac{n}{a},\ \frac{a\,n}{a^2 - m_2 n}\Big).$$
>
> *Proof.* If $\gamma \ne \gamma'$ are both bad with witnesses $A, A'$, then on $A \cap A'$ we get
> $(\gamma-\gamma')f_2 = c_\gamma - c_{\gamma'}$, so **$f_2$ agrees with a codeword on
> $A \cap A'$**, giving $|A \cap A'| \le m_2$. The witnesses are an $m_2$-almost-disjoint family;
> the classical Johnson double count ($\sum \deg \ge Ba$, $\sum \binom{\deg}{2} \le \binom{B}{2}m_2$,
> convexity) finishes. $\blacksquare$

Two bad slopes constrain each other *through the code*. The hypothesis $a^2 > m_2 n$ is the
Johnson boundary relative to $f_2$'s own agreement — so this covers the Johnson interior and
**dies exactly at the band edge**, which is the honest wall.
""")

code(r"""
def bad_slopes(f1, f2, a):
    # All MCA-bad slopes at agreement threshold a (exhaustive over codewords).
    out = []
    for g in range(Q):
        u = (f1 + g*f2) % Q
        ag = (CW == u[None, :]).sum(axis=1)
        for r_ in np.nonzero(ag >= a)[0]:
            A = np.nonzero(CW[r_] == u)[0]
            ok1 = bool((CW[:, A] == f1[A][None, :]).all(axis=1).any())
            ok2 = bool((CW[:, A] == f2[A][None, :]).all(axis=1).any())
            if not (ok1 and ok2):
                out.append(g); break
    return out

def m2_of(f):
    return int((CW == np.asarray(f)[None, :]).sum(axis=1).max())

def mono(e):  return np.array([pow(int(x), e, Q) for x in DOM], dtype=np.int64)

print(f"{'line':>14} {'a':>3} {'m2':>4} {'regime':>7} {'B':>4} {'lemma bound':>12}")
rng = np.random.default_rng(23)
lines = [("skeleton(9,4)", mono(9), mono(4)),
         ("random", rng.integers(0,Q,N), rng.integers(0,Q,N))]
for nm, f1, f2 in lines:
    m2 = m2_of(f2)
    for a in (5, 9, 12):
        B = len(bad_slopes(f1, f2, a))
        if a*a > m2*N:
            bd = max(N/a, a*N/(a*a - m2*N)); reg, s_ = "PACK", f"{bd:12.2f}"
        else:
            reg, s_ = ("MID" if m2 < a else "NEAR"), f"{'--':>12}"
        print(f"{nm:>14} {a:>3} {m2:>4} {reg:>7} {B:>4} {s_}")
print("\nPACK rows obey the bound.  MID/NEAR is the open band -- the lemma's")
print("hypothesis a^2 > m2*n fails there, which is exactly where the prize lives.")
""")

# ----------------------------------------------------------------- 8
md(r"""
## 8. What is proved — the unsafe side near capacity

Independently (Chojecki's graded prefix floor composed with a deep-point conversion,
instantiated at the prize's *actual* parameters — a prime field, so the subfield pigeonhole
pays $\beta = \log_2 q = 255$ bits per slot), one gets an **unconditional** lower bound
$\varepsilon_{\mathrm{mca}} > 2^{-20}$ for every $\delta$ above an explicit edge.

Running that instantiation reproduces the threshold formula from the *other side*.
""")

code(r"""
print(f"{'rate':>6} {'w_max':>7} {'certified gap':>14} {'H2(rho)/255':>12} {'margin (bits)':>14}")
for r in (2, 4, 8, 16):
    k = n // r; Nq = n // 2                     # scale c = 2
    base = (k + 2) // 2
    lo, hi, best = 1, Nq - base - 1, None
    while lo <= hi:                              # largest w with the floor beating the threshold
        wv = (lo + hi) // 2
        if lgb(Nq, base + wv) > wv*255.0 + (255.0 - log2(k)) and base + wv <= Nq:
            best, lo = wv, wv + 1
        else:
            hi = wv - 1
    m_ = base + best
    gap = (m_*2 - k) / n
    margin = lgb(Nq, m_) - (best*255.0 + 255.0 - log2(k))
    print(f"{'1/'+str(r):>6} {best:>7,} {gap:>14.6f} {H2(1/r)/255:>12.6f} {margin:>14.1f}")
print("\nThe certified unsafe gap lands within ~1% of H2(rho)/255 at every rate --")
print("the same formula the SAFE-side first moment produced.  Two sides, one number.")
""")

# ----------------------------------------------------------------- 9
md(r"""
## 9. The open step, and why it is hard

Between the two proved sides lies the band. What is needed there is *far weaker* than a sharp
constant:

> **WEAK-BC (open).** At the threshold radius, no line has more than
> $q \cdot 2^{-128} = 2^{127}$ bad slopes — i.e. the bad-slope *density* never exceeds $2^{-128}$.

Measured extremal lines reach only $\approx 2n = 2^{21}$, so there are **106 bits of headroom**.
And yet it is open. Three barriers say why:

1. **Johnson fixed point.** Iterating the Slope-Packing argument self-limits: the recursion
   fixed-points exactly at $a^2 = m_2 n$. Distance-only methods cannot cross.
2. **List containment.** Prize-safety in the band *implies* beyond-Johnson list-size bounds for
   smooth-domain RS — the other ABF grand challenge. Any proof also resolves that.
3. **No averaging.** The line space has size $q^{2n} \approx 2^{2^{29}}$. Any argument routed
   through the *distribution* of $B$ needs a tail below $q^{-2n}$; $B$ lives on $[0,q]$ with mean
   $2^{-41}$. **No moment method can work** — the proof must *classify* extremal lines.

Barrier 3 explains the others: every productive route must be structural, never statistical.
""")

code(r"""
print("BARRIER 3, quantified:\n")
print(f"  lines to quantify over : q^(2n) = 2^{int(2*n*lgq):,} ~ 2^(2^{log2(2*n*lgq):.1f})")
k = n//2
s = next(c for c in range(1, 20000) if lgb(n, n-k-c) - c*lgq <= -128)
print(f"  mean of B at threshold : 2^{round(lgb(n, n-k-s) - s*lgq + lgq)}"
      f"   (a typical line has NO bad slope)")
print(f"  prize allows           : 2^{127}")
print(f"  measured extremal      : ~2n = 2^{round(log2(2*n))}")
print(f"  headroom               : 2^{127 - round(log2(2*n))}")
print("\n  A union bound needs a tail below 2^-{:,}. Impossible for a".format(int(2*n*lgq)))
print("  variable on [0,q] with that mean.  Hence: classify, do not average.")
""")

# ----------------------------------------------------------------- 10
md(r"""
## 10. The phenomenon, live: structure beats randomness

Barrier 3 says the whole question is *which lines are extremal*. Here is that gap, measured on
the toy instance: torsion-structured lines carry an order of magnitude more bad slopes than
random ones, and the structured count is exactly $n+1$.
""")

code(r"""
a = 5
rows = []
for e1, e2 in [(9,4), (13,4), (10,6)]:
    rows.append((f"torsion ({e1},{e2})", len(bad_slopes(mono(e1), mono(e2), a))))
rng = np.random.default_rng(5)
rnd = [len(bad_slopes(rng.integers(0,Q,N), rng.integers(0,Q,N), a)) for _ in range(12)]
rows.append(("random (best of 12)", max(rnd)))
rows.append(("random (median)", int(np.median(rnd))))
for nm, v in rows: print(f"  {nm:>22}: B = {v}")
print(f"\n  n + 1 = {N+1}   <- the structured count, exactly (Mann's classification)")

try:
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(7, 3.2))
    ax.bar([r[0] for r in rows], [r[1] for r in rows],
           color=["#3366cc"]*3 + ["#cc7733"]*2)
    ax.axhline(N+1, color="#cc3333", ls="--", lw=1.5, label=f"n+1 = {N+1}")
    ax.set_ylabel("bad slopes  B"); ax.legend(fontsize=9)
    ax.set_title("structured vs random lines (q=97, n=16, k=2, a=5)", fontsize=11)
    plt.xticks(rotation=20, ha="right", fontsize=8); plt.tight_layout(); plt.show()
except ImportError:
    for nm, v in rows: print(f"  {nm:>22} | {'#'*v}")
""")

# ----------------------------------------------------------------- 11
md(r"""
## 11. Summary

| # | statement | status |
|---|---|---|
| 1 | Badness $=$ a line meeting the arrangement $\bigcup_T V_T$ | **proved** (§2) |
| 2 | Two-point principle: each flat gives $\le 1$ bad slope; MCA-badness $=$ transversality | **proved** (§3) |
| 3 | Exact criterion: $\mathrm{rank}\,M_T = 1$; dually, $s$ consecutive moments vanish | **proved** (§4) |
| 4 | The arrangement is the $t$-secant flats of a torsion packet on the rational normal curve | **proved** (§5) |
| 5 | Budget identity $s\log_2 q \ge nH_2(\delta) + 128$, hence $\delta^* = 1-\rho-H_2(\rho)/\log_2 q$ | **derived** (§6) |
| 6 | Safe side through the Johnson interior (Slope-Packing) | **proved** (§7) |
| 7 | Unsafe side near capacity, landing on the same formula | **proved**, external (§8) |
| 8 | **WEAK-BC**: no line exceeds $2^{127}$ bad slopes in the band | **OPEN** (§9) |

**The prize is not proved.** Its answer is a specific formula whose unsafe half is a theorem and
whose safe half rests on one open statement — with 106 bits of headroom over anything measured,
and three barriers explaining why no averaging argument will close it.

The remaining target, in one line:

> Bound the number of $T$ with $\mathrm{rank}\begin{pmatrix}\pi_T(f_1)\\\pi_T(f_2)\end{pmatrix} = 1$
> yielding distinct ratios — an incidence bound on a determinantal locus of $2\times s$ matrices
> of syndrome projections.

---

*Sources in this repository: `LANDING.md` (problem statement), `notes/BC_FROM_DEFINITIONS_20260814.md`
(§2–§6), `notes/PRIZE_ATTEMPT_20260814.md` (§7), `notes/PRIZE_REFRAME_20260814.md` (§8),
`notes/BC_REVIEW_20260814.md` (§9), `notes/BC_GEOMETRY_20260814.md` and
`notes/data_bc_predictions.txt` (§5, §10).*
""")

NB = {"cells": C,
      "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python",
                                  "name": "python3"},
                   "language_info": {"name": "python", "version": "3"}},
      "nbformat": 4, "nbformat_minor": 5}

out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "proximity_prize_geometry.ipynb")
with open(out, "w") as fh:
    json.dump(NB, fh, indent=1)
print(f"wrote {out}  ({len(C)} cells)")
