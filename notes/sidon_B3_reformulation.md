# The Sidon / B_h[g] reformulation: leverage on the char-0 defect, vocabulary on the gas

*2026-07-21. Recasts `R_2`/`R_3` in Sidon / `B_h[g]` language, whose native object is the MAX
representation count (= `Λ_max`), not the average. Deliverable ordered as instructed — **job (3),
leverage-vs-vocabulary, first**, because it is the thing to settle. Dictionary verified exactly
(job 1); size threshold (job 2) and algebraic structure (job 4) worked out. Scripts inline /
`experiments`. Adversarial standard. `tex/` untouched.*

Dictionary. `P=\{(a,a^2):a\in\mu_n\}\subset\mathbb F_p^2`, sums vectorwise. A `k`-fold sum is
`(a_1+\dots+a_k,\ a_1^2+\dots+a_k^2)=(e_1,p_2)\leftrightarrow(e_1,e_2)` by Newton, so the `B_k`
representation function of `P` **is** the `E_{k-1}`-fibre count on `k`-subsets of `\mu_n`.

---

## 0. JOB 3 FIRST — is `B_3[g]` leverage or vocabulary?

**Verdict: VOCABULARY for the open (mod-`p`) part; genuine LEVERAGE only for the char-0 part, which
we already hold.** Precisely:

- **Every `B_3[g]` *upper*-bound technique in the additive-combinatorics literature routes through
  energy.** The max representation `g=\max_z r(z)` is bounded either by (i) `g\le(\sum_z r(z)^k)^{1/k}`
  — Cauchy–Schwarz / higher moments — which is exactly the `\Lambda_{\max}\le R_3^{1/2}\sim n^{3/2}`
  step we documented (`fibre_max_sharpening.md`), the average-vs-max wall; or (ii) size-extremal
  counts (Cilleruelo, Ruzsa, Green), which bound `g` *from below* given `|P|` (or the number of large
  fibres on average), not the per-set worst case. **No literature `B_3[g]` bound gives a worst-case
  max that beats the energy route for a fixed structured set.** So as a tool for the mod-`p` defect,
  `B_3[g]` is renaming, not new leverage — it hits the same wall, restated.

- **The one genuinely max-based, non-energy technique is ALGEBRAIC (Bose–Chowla lineage), and it is
  exactly our char-0 classification.** Bose–Chowla makes the conic/parabola a *perfect* Sidon set
  (`B_2[1]`) by an algebraic identity, not by counting — and we verified `R_2=2n^2-n` exactly, i.e.
  `P` is `B_2[1]` (job 1). Its `B_3` analogue is *not* `g=1` (there are forced coincidences), and the
  exact `B_3`-defect over `\mathbb C` **is** `char0_general_mw.md`: the only threefold coincidences are
  `\mu_{d_0}`-coset exchanges, giving `g_{\mathbb C}=\binom{A+B}{A}\le 2^{1/\gamma}`. This is a genuine,
  worst-case, algebraically-derived `B_3[g]` bound — the "find" the framework offers — **but it is the
  characteristic-zero part, already a theorem.**

- **The mod-`p` `B_3`-defect (the gas) has no algebraic handle**, because the Bose–Chowla / char-0
  argument does **not** reduce mod `p` (`gas_window_vanishing.md` §1: `\mathbb Z[\zeta_n]\to\mathbb
  F_p` collapses rank `\varphi(n)` to rank `1`). So for the gas, `B_3[g]` offers only the
  energy-derived bounds = the wall.

> **Net:** the reframing is a *correct and clarifying dictionary* — it names the target exactly
> (`P` is `B_3[O(1)]` mod `p`), and it correctly localizes the only max-based leverage (the algebraic
> curve structure = char-0 = `\Lambda_0`). It does **not** supply a new technique for the residual
> (mod-`p`/gas) defect. Vocabulary there, leverage only where we already have a proof.

---

## 1. Job 1 — the dictionary, verified exactly

| p | n | `R_2` | `2n^2-n` | max `B_2`-rep (ordered) | max `B_3`-rep (multiset) | max `E_2`-fibre (subset) | `R_3` |
|---|---|---|---|---|---|---|---|
| 257 | 16 | 496 | 496 | 2 | 2 | 1 | 22480 |
| 97 | 16 | 496 | 496 | 2 | 2 | 2 | 23776 |
| 1217 | 32 | 2016 | 2016 | 2 | 2 | 2 | 192128 |
| 929 | 32 | 2016 | 2016 | 2 | **1** | 1 | 187520 |
| 4289 | 64 | 8128 | 8128 | 2 | **1** | 1 | 1536256 |

- **`R_2=2n^2-n` `\iff` `P` is `B_2[1]` (perfect Sidon).** The max `B_2` ordered-rep is `2` at every
  prime (the two orderings of `\{a,b\}=\{c,d\}`); as unordered representations that is `g=1`. This is
  Bose–Chowla: two points of a conic plus their vector sum determine the pair. Confirmed.
- **`R_3` `\iff` `B_3`-representation energy**; **`\max_z r_3(z)` = max fibre = `\Lambda_{\max}`**. The
  multiset max-rep equals the subset `E_2`-fibre max up to repeats, and both are `1`–`2` at critical
  density (`P` is `B_3[1]` at `n=32,64,p=929,4289`; at worst `B_3[2]`). So the target
  `\Lambda_{\max}=O(1)` **is** "`P` is `B_3[O(1)]` mod `p`", and:
  - `\Lambda_0` (char-0, coset-exchange reps) = the **char-0 `B_3`-defect** (`\le2^{1/\gamma}`, proved);
  - gas (extra mod-`p` reps) = the **mod-`p` `B_3`-defect** (open).

  (Bookkeeping: ordered `k!`-fold vs multiset vs subset differ only by the repeat/diagonal terms; the
  max over `z\ne` diagonal is the same object in all three normalizations, which is why the columns
  agree.)

## 2. Job 2 — the size check

Ambient `N=|\mathbb F_p^2|=p^2`. Extremal `B_3[1]` size `\sim N^{1/3}=p^{2/3}`; `|P|=n=\sqrt p=p^{1/2}<
p^{2/3}` — **`P` is comfortably below the `B_3` threshold**, the regime where `B_3[O(1)]` is expected.
Quantitatively, the random/Poisson model for a size-`M` set in `N` points:
```
   \#\{z:\ r_3(z)\ge g\}\ \approx\ \frac{M^{3g}}{N^{\,g-1}g!}\ ;
   \quad M=\sqrt p,\ N=p^2\ \Rightarrow\ \frac{M^{3g}}{N^{g-1}}=p^{\,2-g/2}=n^{\,4-g}\ (p=n^2),
```
so `\#\{r_3\ge g\}\approx n^{4-g}`: nonzero for `g\le4`, `<1` for `g\ge5`. **The model predicts
`\max r_3\approx4=O(1)`** — matching the measured `1`–`3`.

**But this is exactly the Poisson/Sidon heuristic already in `fibre_max_sharpening.md` (`n^{4-k}`),
restated.** It is a *random-model* prediction: it says a **random** set of size `p^{1/2}` in `p^2`
points is `B_3[O(1)]`, and structured sets **can violate it** (an arithmetic progression of size
`\sqrt p` is `B_3[\Theta(\sqrt p)]`). So the size framework **predicts the target for random sets and
is consistent with our measurement, but is neutral on the structured parabola** — proving `P` matches
the random prediction is exactly the open arithmetic. Not leverage; a consistency check.

## 3. Job 4 — does the parabola's algebraic structure give a `B_3[g]` bound a generic subset would not?

**Yes, in char 0 — and it is our theorem.** A generic size-`n` subset of `\mu_n` has no reason to be
`B_3[O(1)]` (only the random heuristic, §2). The parabola does, because it is a **curve**: the char-0
classification (`char0_general_mw.md`, `CharZeroVacuity.lean`) proves the *only* threefold coincidences
are `\mu_{d_0}`-coset exchanges, so `P` is `B_3[\binom{A+B}{A}]=B_3[\le2^{1/\gamma}]` over `\mathbb C`
— a worst-case, algebraically-forced, non-energy bound. This is the correct `B_3` analogue of
Bose–Chowla's `B_2[1]`: the conic is a perfect `B_2` set and a near-perfect `B_3` set whose exact
defect is the coset structure.

**No, mod `p`.** The same algebraic identity does not survive reduction: the char-0 proof lives in
`\mathbb Z[\zeta_n]` (rank `\varphi(n)`), and mod `p` the parabola's points become `n` scalars in
`\mathbb F_p` with no residual curve structure controlling the defect (`gas_window_vanishing.md` §1).
So the mod-`p` `B_3`-defect (gas) is **not** distinguished from a generic subset's by any algebraic
`B_3` technique — it is the accident count, the wall. This is precisely why the char-0 defect is
`O(1)` (proved) while the mod-`p` defect is open.

## 4. Synthesis and ledger

`P` is `B_2[1]` (perfect Sidon, Bose–Chowla, proved) and `B_3[g_{\mathbb C}+\text{gas}]` mod `p`, with
```
   g_{\mathbb C}=\binom{A+B}{A}\le 2^{1/\gamma}\ \ (\textbf{proved, algebraic}),\qquad
   \text{gas}=\text{mod-}p\ B_3\text{-defect}\ \ (\textbf{open, }=\text{the wall}).
```
The Sidon/`B_h[g]` framework contributes: (i) the **correct name** for the target (`B_3[O(1)]` mod
`p`); (ii) the recognition that the char-0 result **is** the Bose–Chowla-style algebraic `B_3` bound
— a positive, unifying framing; (iii) a random-model size prediction consistent with the measurement.
It does **not** contribute a new max-based tool for the gas.

| item | tag |
|---|---|
| `R_2=2n^2-n` `\iff` `P` is `B_2[1]` (Bose–Chowla perfect Sidon) | **[THM, verified]** |
| `\max_z r_3(z)=\Lambda_{\max}`; target `=` "`P` is `B_3[O(1)]` mod `p`" | **[THM, dictionary verified]** |
| char-0 `B_3`-defect `=\mu_{d_0}`-coset exchange, `g_{\mathbb C}\le2^{1/\gamma}` | **[THM]** — algebraic, max-based, banked |
| size model: `\#\{r_3\ge g\}\approx n^{4-g}`, `\max\approx4` | **[heuristic]** — = the corpus Poisson heuristic, neutral for structured sets |
| a `B_3[g]` *upper* technique for the gas that beats energy | **[NONE FOUND]** — all route through energy = the wall |
| mod-`p` `B_3`-defect distinguished from generic by curve structure | **[NO]** — char-0 proof does not reduce mod `p` |

**Honest scope.** Job (3) is the operative answer: the framework is **leverage where we already have a
theorem (char-0, via the algebraic Bose–Chowla mechanism) and vocabulary where we do not (the gas)**.
The dictionary is verified exactly (small-`n`); the size prediction is the same random heuristic in new
words; no genuinely new worst-case technique for the mod-`p` defect emerged. The value is
clarificatory — the char-0 result is now correctly seen as "the parabola is a near-perfect `B_3` set",
and the open problem as "bound its mod-`p` `B_3`-defect" — but the wall is unchanged. Nothing here
bounds the gas.

*Artifacts:* verification inline (Sidon/`B_2`/`B_3`-rep counts, small `n`). Companions:
`fibre_max_sharpening.md` (max-fibre = `\Lambda_{\max}`, the `n^{4-g}` heuristic),
`char0_general_mw.md` / `CharZeroVacuity.lean` (the algebraic `B_3` bound), `gas_window_vanishing.md`
(why char 0 does not reduce mod `p`).
