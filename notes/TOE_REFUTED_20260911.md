# `(TOE)` IS FALSE — the parity-imbalance rectangle

*2026-09-11 · branch `claude/prize-autonomous-20260911` · harness `experiments/ns1003cr_toe_refuted.py`
(3 s, PASS). Nothing merged. This note refutes a named campaign hypothesis; it does **not** touch
`(K1)`.*

---

## 1. The statement refuted

`notes/PRIZE_PROOF_NS1003_20260907.md` §77, verbatim:

> `(TOE)` at conductor `n` says: for every `H` with `\deg H = q < m`, `H(0) ≠ 0`, the product
> `E_S·H` has no `q+1` consecutive vanishing coefficients — equivalently every Toeplitz minor
> `T_{q,j}(S) := \det\big(e_{j+r−l}(S)\big)_{0≤r,l≤q}` is nonzero; `(K1)` is the case `q = 0`.

and, in the same section:

> The width bound `q+1 ≤ m` is necessary: at `n = 4`, `S = \{0,1\}`, `s_{(3)}(1,i) = h_3(1,i) = 0`.

So §77 knows the minor size must not exceed `m = |S|`, and takes that bound to be **sufficient**.
It is not. Write the minor size as `Q = q+1` and the window as `w`:
$$τ(Q,w)\;:=\;\det\big(e_{w+j-i}(S)\big)_{1\le i,j\le Q}\;=\;s_{(Q^w)}(S)\quad\text{(Jacobi–Trudi)}.$$

`(TOE)` asserts `τ(Q,w) ≠ 0` for every `Q ≤ m` and every `w`. Counterexamples exist for every
conductor `2h = 2^{k+1}`, `k ≥ 3`.

---

## 2. The theorem

Let `S ⊂ ℤ/2h` be pair-free with fold `V = \mathrm{fold}(S) ⊂ ℤ/h`, `|V| = |S| = m`, and set
$$μ \;:=\; \min\big(\#\{c∈V: c \text{ even}\},\ \#\{c∈V: c \text{ odd}\}\big).$$

> **Theorem (parity imbalance).** For **every** pair-free lift `S` of `V` — that is, for every
> section, every choice of signs —
> $$τ(Q,w)\;=\;0 \qquad\text{whenever}\qquad μ \;<\; w \;\le\; m/2 \quad\text{and}\quad h-m+w \;\le\; Q \;\le\; h-w .$$

The rectangle is non-empty exactly when `μ < m/2`, i.e. exactly when `V` is **parity-unbalanced**.
It meets `(TOE)`'s range `Q ≤ m` as soon as `2m ≥ h + μ + 1`.

**Proof.** By the bialternant, `τ(Q,w) = \det(s_i^{E_j})\big/\prod_{i<i'}(s_i-s_{i'})` with exponent
multiset
$$E \;=\; \underbrace{\{Q+m-1,\dots,Q+m-w\}}_{\text{top, } w \text{ of them}}\ \cup\
      \underbrace{\{m-w-1,\dots,0\}}_{\text{bottom, } m-w \text{ of them}} .$$
The two-sided constraint `h-m+w ≤ Q ≤ h-w` says precisely `\mathrm{top} ⊆ \mathrm{bottom}+h`
(and it forces `w ≤ m/2`). Now for a section `s_c = ε_cζ^c`, `ε_c = ±1`, and `h` even,
$$s_c^{\,e+h}\;=\;ε_c^{\,e+h}\,ζ^{c(e+h)}\;=\;ε_c^{\,e}\,ζ^{ce}\,(ζ^{h})^{c}\;=\;(-1)^{c}\,s_c^{\,e},$$
because `ε_c^h = 1` and `ζ^h = -1`. So every top column is the corresponding bottom column acted on
by the involution `D = \mathrm{diag}((-1)^{c_i})`. Splitting into `D`-eigencomponents, the `m`
columns lie in
$$\mathrm{span}\{\mathrm{col}_e^{+},\mathrm{col}_e^{-}: e∈\mathrm{top}-h\}\;+\;
  \mathrm{span}\{\mathrm{col}_e: e∈\mathrm{bottom}\setminus(\mathrm{top}-h)\},$$
of dimension at most `\min(w,\dim^+)+\min(w,\dim^-)+(m-2w)`, where `\dim^± ` are the eigenspace
dimensions, i.e. the counts of even and odd `c ∈ V`. That is `< m` exactly when `w > μ`. The columns
are dependent, the alternant vanishes, and the Vandermonde does not. ∎

**The phases never enter.** `ε_c^h = 1` because `h` is even: the relation, and hence the vanishing,
holds for *every* section. This is the rare case where the `2^{m}` sections are genuinely irrelevant.

---

## 3. It refutes the conclusion, not only the criterion

A singular Toeplitz minor gives a kernel vector `(h_0,\dots,h_q)` of
`A[r][l] = e_{w+r-l}`, i.e. a polynomial `H` with `E_S·H` vanishing on `q+1` consecutive
coefficients. That is a counterexample to `(TOE)` **as a statement about products** only if
`H(0) = h_0 ≠ 0` and `\deg H = q`. Both hold:

**`13/13` tested rectangle cells at `h = 16, 32, 64` yield a kernel vector with `h_0 ≠ 0` and
`h_q ≠ 0`, and the `q+1` consecutive vanishing coefficients of `E_S·H` are verified explicitly.**

So there really are pair-free `S` and polynomials `H` of degree `q < |S|` with `H(0) ≠ 0` for which
`E_S·H` is lacunary at exactly the forbidden width.

---

## 4. What survives

**(a) `(K1)` is untouched.** `(K1)` is `Q = 1`. Membership in the rectangle would need
`h-m+w ≤ 1`, i.e. `w ≤ m-h+1`; with `m ≤ h` that forces `m = h` and `w = 1`, hence `μ = 0`. But
`m = h` means `V = ℤ/h`, whose parity split is exactly `h/2 : h/2`, so `μ = h/2 > 0`. Contradiction.
**The rectangle never contains `Q = 1`.**

**(b) Parity-balanced folds are untouched**, and that is exactly why the hypothesis looked true.
Every family the campaign actually closed is parity-balanced:

| closed family | parity split | rectangle |
|---|---|---|
| `\|U\| = 128` at conductor `256` (THE_SYNTHESIS `:550`) | `U = ℤ/128`, split `64:64` | **empty** |
| odd-step AP folds, every size (same line) | steps of odd length alternate parity, so `\|\#\text{even}-\#\text{odd}\| ≤ 1` | **empty** |
| `n = 16`, every pair-free `S`, `\|S\| ≤ 6`, sizes `Q ≤ 4` (§76(b), `62\,704` cases) | `m = 6` in `ℤ/8` forces `μ ≥ 2`, so the rectangle starts at `Q = 5` | **outside the tested sizes** |
| `138\,128` minors at `n = 16` (NS1002 §27) | same | **outside** |

No banked closed case is contradicted. The conjecture survived because every family ever tested was
either parity-balanced or too small to reach the rectangle.

**(c) The repaired hypothesis.** What the evidence supports is
> **`(TOE‖)`** — for **parity-balanced** folds `V` (`\#\text{even} = \#\text{odd}`), every Toeplitz
> minor `τ(Q,w)` with `Q ≤ m` is nonzero.

`0/38` balanced folds vanish in the scan; outside the rectangle the accidental-zero rate is
`8/10\,768 ≈ 0.07\%` and every observed accidental zero is at an unbalanced fold.

---

## 5. What it costs the chain

`(TOE)` is the **general-line** coverage of the safety half — NS1002 §27 calls it "the quantitative
base" of the fold descent, and NS1003 §76(b) calls it "the keystone's difficulty in Toeplitz form".
That route is now dead **as stated**: for the prize's own range (conductor `256`, `h = 128`,
pair-free `U` with `|U| ≤ 128`), the rectangle is non-empty whenever `2|U| ≥ 128 + μ + 1`, i.e. for
essentially every parity-unbalanced `U` of size `≥ 65`.

Consequences, stated conservatively:

1. **`[X]` §77's `(TOE)`** and NS1002 §27's use of it as the quantitative base: refuted as stated.
   Any chain step citing "(TOE)" must now cite `(TOE‖)` and carry the parity-balance hypothesis, or
   restrict `Q < h-m+μ+1`.
2. **The `S2` row of the safety half** (general lines) loses one of its two candidate owners. The
   surviving owner is the **O026 pencil line** (§123, §§124–125, 136–146, 162–164 → `(IB′)` at
   conductor `256`), which does not route through `(TOE)`.
3. **Nothing in the attack half moves**; nothing in `(K1)` moves; the `(E0)` equality is untouched.

---

## 6. Verification

`experiments/ns1003cr_toe_refuted.py`, 3 s, PASS:

- **R1** the column relation `s_c^{e+h} = (-1)^c s_c^e` for every sign — `180/180`;
- **R2** every rectangle cell vanishes — `298/298` at `h = 8,16,32,64`, ground and flipped sections;
  outside the rectangle `8/10\,768` zero (accidental);
- **R3** exact in `ℤ[ζ_{16}]` by permutation expansion, `h = 8`, even walls, ground and flipped —
  `12/12` rectangle cells identically zero;
- **R4** a legitimate `H` (`\deg H = q < m`, `H(0) ≠ 0`) with a genuine `q+1` gap — `13/13`;
- **R5** `Q = 1` is never in the rectangle — `(K1)` safe.

Independently cross-checked three ways: exact arithmetic in `ℤ[ζ_{2h}]`, reduction modulo primes
`p ≡ 1 \pmod{2h}` with `ζ ↦` a primitive `2h`-th root in `𝔽_p`, and the eigenspace proof above.

**Fence.** The theorem and the `(K1)` scoping are proved. The repaired hypothesis `(TOE‖)` is
**measured only** — `0/38` balanced folds vanish — and is not proved here. The impact assessment in
§5 is a reading of the cited sections, not a re-derivation of them.

**The prize is not proved.**
