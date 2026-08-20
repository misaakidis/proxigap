# THE PRIZE — ROUND 421 (analytic; char-`0` rigidity on `VG` — `a = 4` falls, `a = 2` collapses to one line, and the residue is a single valuation comparison): **the converse advances by two cases and acquires the lemma that makes the machine run: (i) **pair-freeness is rigidity** — a common root of `U` and `V` would force both `\pm\sqrt{w_0}` to be roots of `\prod_{z∈Z}(1+zt)`, i.e. both `z` and `-z` in `Z`, so `\gcd(U,V) = 1` and hence `\gcd(V,N) = 1`; (ii) the **termination lemma**, which is what 419-E showed the digits could never supply: in `R/2R = 𝔽_2[x]/(x^d-1)`, `a_1 = \sum_{c∈A}(x^c-1) = \sum_{c∈A}x^c` (`a` even), a sum of **distinct monomials**, so `\;a_1 = 0 \iff A = ∅\;` — linear independence converts "a digit vanishes" into "the configuration is empty"; (iii) the **master reduction** `\;\bar C_i = \sum_{r\ \rm odd}a_r\Theta_r\;` with `\mathrm{ord}_u(a_r)\ge r` and `\Theta_r \equiv \binom{I-s}{i-s} \pmod 𝔮`, `s = (r-1)/2` — and by Kummer the complement `(I-s)-(i-s) = I-i` is **again a fixed mask**, so `\Theta_r` is a unit iff `\mathrm{bits}(i-s)\cap\mathrm{bits}(I-i) = ∅`; (iv) whence **`a = 2` in one line** (`a_r = 0` for `r\ge3`, `\Theta_1` a unit for even `i`, so `a_1 = 0`, so `A = ∅`) — replacing 419-C's term count; and (v) the round's theorem, **`a = 4` is excluded for EVERY even `i`**: the inverse-set identity `e_3(Z) = e_4(Z)\overline{e_1(Z)}` makes both coefficients of `V` share one valuation, `b = 2^{k-2}-3` has **bit 1 clear**, so exactly one of `\binom bi,\binom b{i-1}` is odd for every even `i`, the two terms of `C_i` have different `𝔮`-orders, and the strong triangle inequality gives `C_i ≠ 0` — closing the case that was open at `n = 32`; the residue is named exactly: `a = 4` works because `α = a/2 = 2` makes the palindrome `v_p = v_{α-1-p}` force **all** of `V`'s coefficients to share a valuation, and at `a = 6` the palindrome leaves `v_1` free, so the whole remaining gap is the single comparison `\;v_𝔮(e_1(Z)) \le v_𝔮(e_3(Z))\;`** — **(421-A the two rigidity lemmas)**; **(421-B the master reduction)**; **(421-C `a=2` in one line)**; **(421-D `a=4`, complete)**; **(421-E the exact residue)**; **(421-F an under-testing flag)**

**2026-08-20.** Analytic and symbolic only; **no experiments run**. Continues 419/420. Notation
as in 419 §0: `Z` pair-free of size `a` (even), `Y = \{ζ^{2c}\}_{c∈B}` of size `b`, `m = a+2b`,
`\prod_{z∈Z}(1+zt) = U(t^2)+tV(t^2)`, `G(w) = \prod_{y∈Y}(1-yw)`, `C_i = [w^i](VG)`,
`I = \tfrac m2 - 1`, `α = a/2`. Target: `i` even (i.e. `j ≡ 1 \bmod 4`) `\Rightarrow a = 0`.

---

## 1. 421-A — two rigidity lemmas [proved]

**(i) `\gcd(U,V) = 1`.** A common root `w_0` makes `\prod_{z∈Z}(1+zt)` vanish at **both**
`t = \pm\sqrt{w_0}`, i.e. puts both `z` and `-z` in `Z` for some `z` — forbidden by
pair-freeness. Hence also `\gcd(V,N) = \gcd(V,U^2) = 1`, with `N(w) = U^2-wV^2 = \prod_{z∈Z}(1-z^2w)`.

**(ii) Termination.** In `R/2R = 𝔽_2[x]/(x^d-1)`, with `a_r := e_r(\{φ_c\}_{c∈A})`, `φ_c = x^c-1`:

> ### `a_1 = \sum_{c∈A}(x^c-1) = \sum_{c∈A}x^c + a = \sum_{c∈A}x^c` (`a` even), a sum of **distinct monomials**, hence `\;a_1 = 0 \iff A = ∅.`

Distinct monomials are `𝔽_2`-independent in `𝔽_2[x]/(x^d-1)`. **This is the step that turns a
vanishing digit into an empty configuration** — exactly what 419-E proved the digit ladder alone
could never do.

## 2. 421-B — the master reduction [proved]

From 418-A, `P_{2p+1} = \sum_{r\ \rm odd}a_r\binom{a-r}{2p+1-r}`, and folding the `w`-sum
(`\sum_p\binom{a-r}{2p+1-r}w^p = w^{s}(1+w)^{α-1-s}`, `s = \tfrac{r-1}2`):

> ### `\;\bar C_i = \sum_{r\ \rm odd} a_r\,\Theta_r,\qquad \Theta_r = [w^{\,i-s}]\bigl((1+w)^{\,α-1-s}\bar Q(w)^2\bigr),\qquad \mathrm{ord}_u(a_r)\ge r.`

Reducing mod `𝔮` (`x\to1`, `\bar Q^2 \to (1+w)^b`): `\;\Theta_r \equiv \binom{I-s}{\,i-s}`. By
Kummer the complement `(I-s)-(i-s) = I-i` is **independent of `r`**, exactly as in 418-B:

> ### `\Theta_r` is a **unit** `\iff \mathrm{bits}(i-s)\cap\mathrm{bits}(I-i) = ∅`. In particular `\Theta_1` is a unit `\iff i` is even.

## 3. 421-C — `a = 2`, in one line [proved]

`a_r = 0` for `r \ge 3`, so `\bar C_i = a_1\Theta_1`. For `i` even `\Theta_1` is a unit, so
`a_1 = 0`, so `A = ∅` by 421-A(ii) — contradicting `a = 2`. ∎

*(Replaces 419-C's parity-of-term-count argument; same conclusion, two steps.)*

## 4. 421-D — `a = 4` is excluded for every even `i` [proved]

Here `\deg V \le 1`, so `C_i = e_1(Z)G_i + e_3(Z)G_{i-1}` with `G_q = (-1)^qe_q(Y)`.

**Step 1 — `V`'s coefficients share one valuation.** By the inverse-set identity
`e_3(Z) = e_4(Z)\overline{e_1(Z)}` with `e_4(Z)` a root of unity; `𝔮` is Galois-stable so
`v_𝔮(\bar\cdot) = v_𝔮(\cdot)`. Hence `v_𝔮(e_1(Z)) = v_𝔮(e_3(Z)) =: v`. Both are nonzero:
`e_1(Z) = 0` would make `Z` a union of antipodal pairs (the `2`-power kernel `(x^{n/2}+1)`),
forbidden by pair-freeness.

**Step 2 — `G`'s two valuations differ, by binomial parity.** `e_q(Y)\equiv\binom bq \pmod 𝔮`, so
`v_𝔮(e_q(Y)) = 0 \iff \binom bq` odd. Here `b = \tfrac{m-4}2 = 2^{k-2}-3`, whose bits are
`\{0\}\cup\{2,\dots,k-3\}` — **bit 1 is clear**. For even `i`:

| | `\binom bi` | `\binom b{i-1}` |
|---|---|---|
| `i \equiv 0 \ (\mathrm{mod}\ 4)` | **odd** | even (`i-1\equiv3`, bit 1 set) |
| `i \equiv 2 \ (\mathrm{mod}\ 4)` | even (bit 1 of `i` set) | **odd** |

Exactly one of `v_𝔮(G_i), v_𝔮(G_{i-1})` is zero.

**Step 3 — the ultrametric.** The two terms have `𝔮`-orders `v + v_𝔮(G_i)` and `v + v_𝔮(G_{i-1})`,
which differ; the minimum is attained once, so `v_𝔮(C_i) = v < ∞` and `C_i ≠ 0`. Boundaries:
`C_0 = e_1(Z) ≠ 0`; `C_I = e_3(Z)G_b ≠ 0`. ∎

> ### This closes the case that was open at `n = 32`: with `a\in\{0,2,4\}` done, any surviving configuration there for `j = 5, 9` needs `a \ge 6`.

## 5. 421-E — the exact residue

`a = 4` works for one structural reason: `α = 2`, so the palindrome `v_p = v_{α-1-p}` (inverse-set
identity) forces **all** of `V`'s coefficients to share a valuation, and the competition is decided
purely by `G`'s binomial parities — which the bit-1-clear shape of `b` always separates.

At `a = 6` (`α = 3`) the palindrome gives `v_0 = v_2` but leaves `v_1` free. With
`b = 2^{k-2}-4` (bits `\{2,\dots,k-3\}`) one gets `w_{i-1}\ge1` always and exactly one of
`w_i, w_{i-2}` zero, so the minimum is attained once **iff**

> ### `\;v_𝔮\bigl(e_1(Z)\bigr) \;\le\; v_𝔮\bigl(e_3(Z)\bigr).`

**That single comparison is the whole remaining gap for `a \ge 6`** — one inequality between two
symmetric functions of the same pair-free set, not a family of conditions.

## 6. 421-F — an under-testing flag

Reciprocity (419-A) identifies `i` with `I-i`, and `i \in \{0, I\}` are the boundary cases. So the
*intermediate* even-`i` cases number **zero** at `n = 16`, **one** at `n = 32` (`i = 2`, i.e.
`j = 5 \leftrightarrow 9`), and three at `n = 64`. **Every intermediate data point in the ledger is
that single `n = 32` case.** With `a \in \{2,4\}` now proved and `a \ge 6` open, the converse rests
on one measurement plus three proved sub-cases. An `n = 64` odd-`j` enumeration would take the
intermediate evidence from one point to four.

## 7. Status

```
421-A  PROVED: gcd(U,V) = 1 from pair-freeness; and the TERMINATION LEMMA
       a_1 = sum_{c in A} x^c in R/2R, distinct monomials => a_1 = 0 iff A = empty.
421-B  PROVED: Cbar_i = sum_{r odd} a_r Theta_r, ord_u(a_r) >= r,
       Theta_r = C(I-s, i-s) mod q with s = (r-1)/2 and FIXED mask I-i (Kummer).
421-C  PROVED: a = 2 in one line -- a_r = 0 for r >= 3, Theta_1 a unit, a_1 = 0, A empty.
421-D  PROVED: a = 4 excluded for EVERY even i.  V's coefficients share a valuation
       (inverse-set identity); b = 2^{k-2} - 3 has bit 1 CLEAR so exactly one of
       C(b,i), C(b,i-1) is odd; the strong triangle inequality finishes.
421-E  RESIDUE: a >= 6 needs exactly  v_q(e_1(Z)) <= v_q(e_3(Z)).  One inequality.
421-F  FLAG: only ONE intermediate even-i case (n=32, i=2) has ever been measured.
```

## Fences

421-A/B/C/D are complete proofs as displayed. 421-D uses that `𝔮` is Galois-stable (it is the
unique prime over `2`) and that `e_4(Z)`, being a product of roots of unity, is a unit. 421-E's
`a = 6` computation is displayed for the shape of the obstruction; the comparison it isolates is
**not** proved and nothing here supplies it. Everything is at rate `1/2` on a `2`-power domain and
none of it transfers to non-`2`-power orders (R1). **The `j ≡ 1 \bmod 4` converse is not proved**;
`a \ge 6` is open.

**The prize is not proved.** But the converse now has a working machine — pair-freeness gives
rigidity, distinct monomials give termination, and the `𝔮`-adic order decides the competition —
and the gap is one inequality in one regime.
