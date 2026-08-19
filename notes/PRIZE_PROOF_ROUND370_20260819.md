# THE PRIZE — ROUND 370 (Lean): **the pigeonhole collapse is machine-checked** — `terminal-lean` gains a module `Filtration` proving, over any linear code, that **a line's close set is either everything or exactly its Definition-4.3 bad set** (`certifiedSet_dichotomy`), that **without a correlated witness at most `C(n,s)` challenges can be close** (`ncard_certifiedSet_le_choose`, one challenge per size-`s` set via 331-A1), and hence that **when `C(n,s) < |𝔽|` the conclusions of the proximity gap and of correlated agreement are equivalent line by line** (`certifiedSet_eq_univ_iff`, `ε_pg = ε_ca` with no loss); instantiated at the prize in `Obligations`: `C(256,128) < 2^254` is **kernel-checked by `decide`** on the descending factorial, so the collapse holds at **every** grid threshold of the prize instance (`certified_collapse`) — build clean, `0` sorries, `0` warnings, axioms `[propext, Classical.choice, Quot.sound]` only

**2026-08-19.** Formalization round: THE_FILTRATION.md §2's "pigeonhole collapse (proved)" is now
proved in the machine-checked sense as well. New: `terminal-lean/TerminalLean/Filtration.lean`
(236 lines); additions to `Obligations.lean`; imports wired; README updated.

---

## 1. What was formalized

`Filtration.lean`, over any `Submodule F (ι → F)` (grid form, no proximity loss, lines):

| theorem | statement |
|---|---|
| `certifiedSet` | the close set of a line: `{γ \| ∃ S, s ≤ \|S\| ∧ AgreesOn C S (f₁ + γ•f₂)}` — the object `p(L)` measures, no mutual clause |
| `mcaBadSet_subset_certifiedSet` | the mca census is a sub-census of the pg one |
| `agreesOn_combo_of_pairAgreesOn` | rank `0` certifies everything: pair agreement on `S` ⟹ every member of the line agrees on `S` |
| **`certifiedSet_dichotomy`** | every line's close set `= Set.univ` **or** `= mcaBadSet` — the proximity-gap dichotomy in census form; on the second branch `pg`, `ca`, `mca` count one set |
| `exists_witness_card_eq` | agreement is monotone (`AgreesOn.mono`), so every certified `γ` has a witness of size exactly `s` |
| **`ncard_certifiedSet_le_choose`** | **the pigeonhole**: no correlated witness ⟹ `\|certifiedSet\| ≤ C(n,s)`. Proof: `γ ↦ S_γ` (a chosen size-`s` witness) is injective, because a shared witness forces `γ = γ'` by `badGamma_unique` (331-A1). Also a crude unconditional CA bound for lines: `ε_ca ≤ C(n,s)/\|𝔽\|` |
| `exists_pairAgreesOn_of_choose_lt` | contrapositive: more close challenges than sets ⟹ a correlated witness exists |
| **`certifiedSet_eq_univ_iff`** | **the collapse**: `C(n,s) < \|𝔽\|` ⟹ (close set `= univ` ⟺ `∃` correlated witness). The conclusions of `pg` and `ca` are equivalent line by line — `ε_pg = ε_ca`, no loss |
| `forall_certified_iff_pairAgreesOn` | the same in `∀`-form |

`Obligations.lean` additions (inside `PrizeField`):

| theorem | statement |
|---|---|
| **`choose_256_128_lt`** | `C(256,128) < 2^254` — **kernel-checked**: `Nat.choose_eq_descFactorial_div_factorial` turns Pascal's recursion (`≈ 2^{251.67}` additions, infeasible) into `256` bignum multiplications, and `decide` (with `maxRecDepth 8000`) hands them to the kernel's GMP arithmetic. No `native_decide`; the axiom print confirms no `ofReduceBool` |
| `choose_lt_card` | `C(256, s) ≤ C(256, 128) < 2^254 < p` for **every** `s` (`Nat.choose_le_middle` + the structure field `lower`) |
| **`certified_collapse`** | the collapse at the prize: for every line of `P.code` and every grid threshold `s` — both `sAttack = 129` and `sAnswer = 130` included — "all of `𝔽_p` close" ⟺ "one common correlated witness" |
| `certified_dichotomy` | the dichotomy at the prize: every line's close set is all of `𝔽_p` or exactly its Definition-4.3 bad set — so T4's rank-1 count is simultaneously the `pg` and `ca` count of every non-correlated line |

## 2. Why the proof is three lines of mathematics

The whole content is 331-A1 plus counting: a non-correlated set certifies **at most one**
challenge (`badGamma_unique`, proved in `Basic` since the module's first day), witnesses shrink
to the grid line `|S| = s` (monotonicity), and `C(256,s) ≤ 2^{251.67}` sets cannot certify
`p > 2^{254}` challenges. The pigeonhole room at the prize is `2.33` bits at the worst threshold
(`s = 128`) and `≈ 127` bits at the answer point (`C(256,130)/p`... the *census* room; the
set-count room is `p/C(256,130) = 2^{3.4}`). The collapse is therefore not deep — its value is
that it is *structural*: it removes one of the paper's three error notions at the prize's own
parameters, for every line and every radius at once, and it is now checked by a kernel.

## 3. Build

```
lake build          Build completed successfully (3007 jobs) — 0 sorries, 0 warnings
#print axioms       ncard_certifiedSet_le_choose      [propext, Classical.choice, Quot.sound]
                    certifiedSet_eq_univ_iff          [propext, Classical.choice, Quot.sound]
                    PrizeField.choose_256_128_lt      [propext, Classical.choice, Quot.sound]
                    PrizeField.certified_collapse     [propext, Classical.choice, Quot.sound]
                    PrizeField.certified_dichotomy    [propext, Classical.choice, Quot.sound]
```

## Fences

The formalization is the **no-loss, lines** form throughout, and it *defines* the
correlated-agreement conclusion as pair agreement on a common set (`PairAgreesOn`), which for
lines is the paper's own span remark ("`L` is `(S,δ)`-close iff both `f₁` and `f₂` are" —
[ABF26] §1, footnote 2 context); the paper's full Definition 4.1 hierarchy with proximity loss
(`δ'` in the conclusion) is **not** formalized, and with loss the collapse needs the loss taken
in the witness size — stated in THE_FILTRATION.md's fences, unchanged here. `certifiedSet` is
the *bad-γ census object*, not a definition of `ε_pg` itself (no probability layer is built).
Nothing here touches T3/T4/T5, O2, (H), or `PrizeFieldInhabited`; the collapse constrains the
*shape* of the remaining MCA work (two error numbers, not three), not its size.

**The prize is not proved.** But one of its three error notions is now, at the prize's own
parameters, machine-checked to be redundant: proximity gap and correlated agreement are the same
question on every line of the prize code, at every radius, because a non-correlated set can
certify only one challenge and there are `2^{2.33}` times fewer sets than challenges.
