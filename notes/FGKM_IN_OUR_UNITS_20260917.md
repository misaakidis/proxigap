# FGKM15 and KMM13's valuation lemmas, converted to our units

*2026-09-17. Harness `experiments/ns1003fo_fgkm.py` (`PASS F1 … F5`, 10 s, stdlib). Primary sources
read in full for this note: **FGKM15** (Forest–Gosset–Kliuchnikov–McKinnon, *Exact synthesis of
single-qubit unitaries over Clifford-cyclotomic gate sets*, J. Math. Phys. **56**, 082201 (2015),
arXiv:1501.04944, ar5iv full text) and **KMM13** as transcribed in
`notes/litreview_20260908/item7a` rows 19–20. **`(K1)` and the prize are not proved** — none of
these lemmas is a non-vanishing statement.*

---

## 0. The conversion, in one sentence

Match conductors: their ring is `ℤ[ζ_{2n}]`, ours is `ℤ[ζ_H]` with `H = 2h = 2^{k+1}`, so `n = h`,
`s = 1`, and their `k` is our `k`. Then

$$β \;=\; 2\cos\!\left(\tfrac{π}{2^{k}}\right) \;=\; ζ_H + ζ_H^{-1}$$

lies in the **maximal real subfield** `K^+`, and

> **`β` is a uniformizer of `K^+`, `e(K/K^+) = 2`, so `v_K = 2\,v_{K^+}`.**
> Their denominator exponent `r` is `−v_{K^+}`, hence **`v_K = −2r`, exactly.**

The factor of two between their ruler and ours is the **ramification index of `K` over its maximal
real subfield** — nothing more. There is no `±1` slack, because the Bloch-sphere representation is
real and lives in `K^+`. Verified `k = 2…6`: `v(β) = 2`, `v(2) = h`, and `v(α) = v(2)/2^{k-1} = 2`
for `α = 2^{1/2^{k-1}}` (F1).

## 1. `[X]` A correction to our own litreview

`item7a` row 21 glosses `c_a, s_a` as *"`= 2\cos(aπ/n)·α^{q_a}` type quantities"*. The paper defines

$$\cos\!\left(\tfrac{aπ}{n}\right) = c_a\,α^{-q_a},\qquad \sin\!\left(\tfrac{aπ}{n}\right) = s_a\,α^{-q_a}$$

— **`\cos`, not `2\cos`**. Not cosmetic: with `2\cos` the unit claim does not balance; with `\cos` it
balances exactly. Corrected in place in `item7a`.

## 2. `q_a` in our units `[P]`

At `s = 1`, `n/\gcd(a,n) = 2^{k-v_2(a)}` is always a two-power, so the second branch never fires and

$$\boxed{\;q_a \;=\; \tfrac h2 - \gcd(a,h),\qquad \text{cost in our units } \;2q_a \;=\; h - 2\gcd(a,h).\;}$$

Verified for every `1 ≤ a < h/2`, `k = 2…5`. Since `a < h/2` forces `\gcd(a,h) ≤ h/4`:

> **A non-Clifford generator costs between `h/2` and `h-2` of our `𝔭`-units — between half an octave
> and one octave minus two.**

At `h = 16`: `a = 1,3,5,7 → 14`; `a = 2,6 → 12`; `a = 4 → 8`.

## 3. Lemma 6.1 **is** our gcd law `[P]`

> **FGKM15 Lemma 6.1.** For `1 ≤ a < n/2`, `c_a` and `s_a` are algebraic integers coprime to `α`,
> and **units** when `n/\gcd(a,n)` is a power of 2 (always, at `s = 1`).

Converted and verified (`k = 2…5`, every `a`):

$$v\!\left(\cos\tfrac{aπ}{h}\right) \;=\; v\!\left(\sin\tfrac{aπ}{h}\right) \;=\; 2\gcd(a,h) - h \;=\; -2q_a,$$

so `c_a = \cos·α^{q_a}` and `s_a = \sin·α^{q_a}` have `v = 0` — units, exactly as stated. **Cosine and
sine sit at equal depth.**

And `2\gcd(a,h) = \gcd(2a,H)`, so this is our own banked ramification law `v(1-ζ^u) = \gcd(u,H)`
transported to the real subfield and halved. **Same ruler; no content we do not already have** — but
now that is *established*, not a shortlist guess.

## 4. Theorem 4.1 in our units `[P]`

`N = \sum_i q_{a_i}`, and the deepest entry of the Bloch matrix sits at

$$v_K \;=\; -2N \;=\; -\sum_i\bigl(h - 2\gcd(a_i,h)\bigr),\qquad\text{i.e. } \frac{2N}{h}\ \text{octaves.}$$

| `h` | gates `a_i` | `N` | `v_K` | octaves |
|---|---|---|---|---|
| 8 | `[1]` | 3 | −6 | −0.75 |
| 8 | `[1,1]` | 6 | −12 | −1.50 |
| 16 | `[1,2,1]` | 20 | −40 | −2.50 |
| 32 | `[1,2,1]` | 44 | −88 | −2.75 |

**What it is not:** a statement that anything is nonzero. It bookkeeps the valuation of a *fixed*
matrix built from a *known word* in the generators.

## 5. KMM13 in our units, and why its best lemma does not transfer `[P]`

`v(√2) = 2` and `v(|z|^2) = 2v(z)` (their eq. 38, verified in our ring), so
`\mathrm{sde}(|z|^2) = -v(z)` and:

- **Lemma 2** (`|Δ\,\mathrm{sde}| ≤ 1`) reads: **one Clifford+`T` step moves `v(z)` by at most one
  `𝔭`.**
- **Lemma 5** reads
  $$v(x+y)\;\ge\;\min\Bigl(m,\;1+\bigl\lfloor\tfrac12(v(x)+v(y))\bigr\rfloor\Bigr),\qquad m = \tfrac12 v\bigl(|x|^2+|y|^2\bigr),$$
  a **quantitative** form of "a tie goes deeper": `v(x)=v(y)=t` forces `v(x+y) ≥ \min(m,t+1)`.

Lemma 5 is `item7a`'s rank-1 shortlist entry, and this is the first time its hypothesis has been
tested against our objects. **It fails outright:** the lemma needs `|x|^2+|y|^2 = (√2)^m`, a
unitarity condition on a **normalised two-component state**. For our records `|x|^2+|y|^2` is
generally **not even rational** (891 witnesses at `h = 4, 8`), so it cannot be a power of `√2`. A
merge node's terms are neither two in number nor normalised.

> That is the precise reason the rank-1 entry was never used — now recorded as a fact rather than an
> impression.

---

## 6. What this leaves

The ruler matches exactly, and that is the whole of it. In our units the FGKM/KMM toolkit says:
Lemma 6.1 = our gcd law; a non-Clifford gate costs half to one octave; Theorem 4.1 is an exact depth
for a known word; Lemma 2 bounds a step at one `𝔭`. **Every one of them measures the valuation of
something already determined; none bounds a valuation from above for an object not given as a word
in generators, which is what `(DEPTH2)` needs.**

The one structurally new shape — Lemma 5's floor-function lower bound on a sum — is now ruled out on
hypothesis. The honest residue is that `item7a`'s §3.1 suggestion (*"ask whether a Lemma-5-style
two-sided bound … suffices to prove the upper bound `v(e_j(T)) ≤ C`"*) would have to **re-prove** the
lemma under a different hypothesis, not cite it.

**Fence.** F1–F5 verified at the stated ranges; FGKM15 statements quoted from the ar5iv full text;
KMM13 statements from `item7a`'s transcription, not re-read here. **`(K1)`, `(KS)` and the prize are
not proved.**
