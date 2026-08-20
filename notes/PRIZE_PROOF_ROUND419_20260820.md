# THE PRIZE — ROUND 419 (analytic; the `j ≡ 1 mod 4` converse attacked via 418-F rigidity — one third of it falls, and the rest is localised to a single polynomial): **the converse does not fall whole, but it falls in pieces and the pieces name the finish: (i) **reciprocity** is one line the campaign never used — `e_{m-j}(T) = e_m(T)\overline{e_j(T)}` with `e_m(T) = \prod T ≠ 0`, so `\;ℱ_j = ℱ_{m-j}\;` **as sets**, for every `j` (confirmed exactly by the `n=32` run: `|ℱ_1| = |ℱ_{13}| = 11440`, `|ℱ_3| = |ℱ_{11}| = 28048`, `|ℱ_5| = |ℱ_9| = 11440`, `j=7` self-paired) — this halves the open cases and preserves the `\bmod 4` class since `m ≡ 2 \bmod 4`; (ii) the pair `j = 1 \leftrightarrow j = m-1` is **PROVED**: at `i = 0` the condition is `e_1(Z) = 0` outright, and at the top degree `i = I` the only surviving term is `C_I = e_{a-1}(Z)\prod_{y∈Y}(-y)`, whence `e_{a-1}(Z) = e_a(Z)\overline{e_1(Z)} = 0 \Rightarrow e_1(Z) = 0 \Rightarrow Z = ∅` by the `2`-power kernel `(x^{n/2}+1)` against pair-freeness; (iii) **`a = 2` is impossible for EVERY `j ≡ 1 \bmod 4`** — with two singles `V` degenerates to the constant `e_1(Z) ≠ 0` (pair-freeness *is* `z_2 ≠ -z_1`), so `C_i = \pm e_1(Z)e_i(Y)` factors, and `e_i(Y)` is a sum of `\binom bi = \binom Ii` roots of unity which is **odd** exactly when `i` is even — a vanishing sum of `2`-power roots of unity must have an even number of terms, so `e_i(Y) ≠ 0` and the domain finishes it: **the `j \bmod 4` class is a parity-of-term-count obstruction, derived rather than observed**; (iv) the weight `\binom Ii` is intrinsic, not an artifact of `m`: mod `𝔮` every coefficient of `V` lies in `𝔮` (because `a` is even), and one digit down `\bar V\bar G = u|A_{\rm odd}|(1+w)^{a/2-1}(1+w)^{b} + O(u^2) = u|A_{\rm odd}|(1+w)^I + O(u^2)`, with `I/2 = 2^{k-3}-1` all-ones — the attack-radius shape two levels down; and (v) a **no-go**: the digit ladder cannot finish, since `A = \{1,3,5,7\}` has every bit-count `N_s` even while `A ≠ ∅`, so the finish must be characteristic-zero rigidity on the self-inversive polynomial `VG`, not more digits** — **(419-A reciprocity)**; **(419-B the `1 \leftrightarrow m-1` pair, proved)**; **(419-C `a=2` excluded, proved)**; **(419-D the intrinsic weight)**; **(419-E the digit no-go)**; **(419-F the exact gap)**; **(419-G the shape of the finish)**

**2026-08-20.** Analytic and symbolic only; **no experiments run** (per instruction). Small-order
figures quoted are the exhaustive runs already in the ledger (`n = 16`, `n = 32`), used only to
confirm 419-A. Continues 418-F.

---

## 0. Setting

`n = 2^k`, rate `1/2`, `m = n/2 - 2` (even). Write `T = Z \sqcup \{\pm ζ^c\}_{c∈B}` with `Z`
**pair-free** of size `a` (one point per singly-occupied cell), `Y = \{ζ^{2c}\}_{c∈B}` of size
`b`, `m = a + 2b`. Split the singles' generating function by parity,
`\prod_{z∈Z}(1+zt) = U(t^2) + t\,V(t^2)`, and set `G(w) = \prod_{y∈Y}(1-yw)`. Then (418-F)

> `e_{2i+1}(T) = C_i := [w^i](VG) = \sum_{p+q=i}(-1)^q e_{2p+1}(Z)\,e_q(Y)`, and `V ≡ 0 \iff a = 0`.

Put `I := \deg(VG) = \tfrac a2 - 1 + b = \tfrac m2 - 1`, **independent of `a`**.

**Target.** For `j ≡ 1 \bmod 4` (equivalently `i = (j-1)/2` even), show `C_i = 0 \Rightarrow a = 0`.

## 1. 419-A — reciprocity [proved]

Applying the inverse-set identity (R377-A) to `T` itself, since `T^{-1} = \bar T`:

> ### `\;e_{m-j}(T) = e_m(T)\cdot\overline{e_j(T)},\qquad e_m(T) = \textstyle\prod T ≠ 0\;\Longrightarrow\; ℱ_j = ℱ_{m-j}\ \text{as sets.}`

One line, every `j`, every configuration. It halves the open cases, and since `m ≡ 2 \bmod 4` it
preserves the class (`j ≡ 1 \Rightarrow m-j ≡ 1`).

*Confirmation (ledger data, not a new run).* At `n = 32` (`m = 14`): `|ℱ_1| = |ℱ_{13}| = 11440`,
`|ℱ_3| = |ℱ_{11}| = 28048`, `|ℱ_5| = |ℱ_9| = 11440`, and `j = 7` is self-paired — exact.

## 2. 419-B — the pair `j = 1 \leftrightarrow j = m-1` [proved]

**`j = 1` (`i = 0`).** `C_0 = V_0G_0 = e_1(Z)`. So `e_1(T) = 0 \Rightarrow \sum_{z∈Z} z = 0`. The
kernel of `ℤ[x]/(x^n-1) \to ℤ[ζ_n]` is `(x^{n/2}+1)`, so a vanishing sum of `n`-th roots of unity
is a union of antipodal pairs — which pair-freeness forbids unless `Z = ∅`. ∎

**`j = m-1` (`i = I`).** Since `\deg V \le a/2-1` and `\deg G = b`, the unique `(p,q)` with
`p+q = I` is `(a/2-1, b)`, so

> `C_I = V_{a/2-1}G_b = e_{a-1}(Z)\cdot\textstyle\prod_{y∈Y}(-y)`,

and the second factor is a root of unity. Hence `C_I = 0 \iff e_{a-1}(Z) = 0`. By the inverse-set
identity `e_{a-1}(Z) = e_a(Z)\overline{e_1(Z)}` with `e_a(Z) = \prod Z ≠ 0`, so
`e_{a-1}(Z) = 0 \iff e_1(Z) = 0 \iff Z = ∅`. ∎

*(By 419-A these are the same statement — a consistency check, not two results.)*

## 3. 419-C — `a = 2` is impossible for every `j ≡ 1 \bmod 4` [proved]

With two singles, `e_3(Z) = 0`, so `V = e_1(Z)` is a **constant** and `C_i` factors:

> `C_i = (-1)^i\,e_1(Z)\,e_i(Y).`

* `e_1(Z) = z_1 + z_2 ≠ 0`: `z_2 = -z_1` is precisely what pair-freeness forbids.
* `e_i(Y)` is a sum of `\binom bi` roots of unity. A vanishing sum of `2`-power roots of unity
  satisfies `c_r = c_{r+n/4}`, hence has an **even** number of terms. So `\binom bi` odd
  `\Rightarrow e_i(Y) ≠ 0`.
* Here `b = (m-2)/2 = I`, and `I = 2^{k-2}-2` has bit `0` clear with bits `1..k-3` set, so
  `\binom Ii` is odd **exactly when `i` is even**, i.e. exactly when `j ≡ 1 \bmod 4`.

`ℤ[ζ_n]` is a domain, so `C_i ≠ 0`. ∎

> ### The `j \bmod 4` class is a **parity-of-term-count** obstruction — derived, not observed.

## 4. 419-D — the weight `\binom Ii` is intrinsic [proved]

Mod `𝔮`, `(1+t)^a = (1+t^2)^{a/2}` has no odd part (`a` is even), so **every coefficient of `V`
lies in `𝔮`** — which is why the naive term count of `C_i` is always even (`\binom{a}{2p+1}` is
even for `a` even) and the parity obstruction is silent for `a \ge 4`. One digit down,

> `\bar V\bar G \;=\; u\,|A_{\rm odd}|\,(1+w)^{a/2-1}(1+w)^{b} + O(u^2) \;=\; u\,|A_{\rm odd}|\,(1+w)^{I} + O(u^2),`

so `C_i = 0 \Rightarrow |A_{\rm odd}|\binom Ii ≡ 0 \pmod 2` (418-E, now structural: the weight is
`(1+w)^{\deg V}(1+w)^{\deg G}`, not a feature of `m`). Note `I/2 = 2^{k-3}-1` is **all-ones** —
the attack-radius shape two levels down, which is why `\binom Ii` is odd iff `i` is even.

## 5. 419-E — the digit ladder cannot finish [proved]

The digits yield parity constraints on `N_s = \#\{c ∈ A : \text{bit } s\}`. These cannot suffice:

> `A = \{1,3,5,7\}` has `N_0 = 4,\ N_1 = 2,\ N_2 = 2` — **all even, and `A ≠ ∅`.**

So the finish is characteristic-zero rigidity, not more digits.

## 6. 419-F — the exact remaining gap

**Proved:** `a = 0` (trivial); `a = 2` for all `j ≡ 1 \bmod 4` (419-C); all `a` for
`j ∈ \{1, m-1\}` (419-B).
**Open:** `a \ge 4` at the intermediate `j ≡ 1 \bmod 4`. At `n = 32`, 419-A collapses `j = 5, 9`
to the single case `i = 2`:

> ### `e_1(Z)e_2(Y) - e_3(Z)e_1(Y) + e_5(Z) = 0`, `Z` pair-free with `|Z| = a \ge 4`, `\{z^2\} \cap Y = ∅` — show this is impossible.

419-C breaks for one identifiable reason: **it needed `C_i` to factor.** For `a = 2` the domain
argument applies; for `a \ge 4`, `\deg V \ge 1` and `C_i` is a genuine sum with an even term count.

## 7. 419-G — the shape the finish must have

1. **Characteristic zero** — the digits are exhausted (419-E) and the live obstruction is a
   *domain* argument (419-C), not a count.
2. **`VG` is self-inversive.** `V` and `G` each satisfy `e_{w-p} = e_w\overline{e_p}`, so `VG` has
   roots symmetric under `w \mapsto 1/\bar w`, with all of `G`'s roots *on* the unit circle.
   Killing one coefficient of a self-inversive polynomial of known degree is where a
   rigidity/Bezout argument belongs, with `\deg V = a/2-1` the induction parameter.
3. **Two levels, not one.** `I/2 = 2^{k-3}-1` being all-ones is a *second-level* signature, so the
   finish is plausibly a two-level descent — consistent with R4 (halve the degree as well as the
   domain).

## 8. Status

```
419-A  PROVED: e_{m-j}(T) = e_m(T) * conj(e_j(T))  =>  F_j = F_{m-j} as sets, every j.
       Halves the open cases; preserves the mod-4 class.  Confirmed by the n=32 ledger data.
419-B  PROVED: j = 1 and j = m-1 (the same case by 419-A) force Z = empty, via the top
       coefficient + the inverse-set identity + the 2-power kernel against pair-freeness.
419-C  PROVED: a = 2 is impossible for EVERY j = 1 mod 4.  V degenerates to a nonzero
       constant, C_i factors, and e_i(Y) is a sum of C(I,i) roots of unity with C(I,i) ODD
       exactly for i even.  The mod-4 class = parity of a term count.
419-D  PROVED: the weight C(I,i) is (1+w)^{deg V}(1+w)^{deg G}, intrinsic; I/2 all-ones.
419-E  NO-GO: bit-count parities cannot force A = empty ({1,3,5,7} is a counterexample).
419-F  OPEN: a >= 4 at intermediate j = 1 mod 4; one displayed equation at n = 32.
419-G  The finish is char-0 rigidity on the self-inversive VG, induct on deg V = a/2 - 1.
```

## Fences

419-A/B/C/D/E are complete proofs as displayed. 419-A is R377-A applied to `T`; it was available
to the campaign throughout and appears not to have been used in this form. 419-C's parity
obstruction uses only that a vanishing sum of `2`-power roots of unity has an even number of
terms; it does **not** extend to `a \ge 4`, where the term count is always even. 419-E's
counterexample rules out the digit route for *this* target only. Everything is at rate `1/2` on a
`2`-power domain and none of it transfers to non-`2`-power orders (R1). **The `j ≡ 1 \bmod 4`
converse is not proved.**

**The prize is not proved.** But the converse is now one polynomial statement in one open regime:
`a \ge 4`, one coefficient of a self-inversive product, and the two boundary cases already closed.
