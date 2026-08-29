# THE PRIZE — ROUND 693 (2026-08-29): **SAFETY(3) IN ELEMENTARY FORM** — the triple-sum count cannot be half-turn periodic

**Symbolic round — no computations run.** Continues R692. The result is a restatement, not a new
theorem — but it removes every piece of machinery from the *statement*.

---

## 1. SIGNS ARE THE TOP ADDRESS BIT `[P]`

In `μ_{2h}`, `−1 = ζ^h`, so a signed point `±ζ^s` is `ζ^s` or `ζ^{s+h}`. A pair-free ternary
configuration is therefore exactly

> ### a set `T ⊆ ℤ/2h` containing **no two elements differing by `h`**.

The sign word is not extra data; it is the top bit of the address. (This is why the doubled
conductor is the natural home — R692's simplification and this one are the same observation.)

## 2. `e₃` IS A DIFFERENCE OF COUNTS `[P]`

Let `M_u := #\{\text{triples of } T \text{ summing to } u \pmod{2h}\}`. Since `ζ^{s+h} = −ζ^s` and
`\{ζ^s\}_{s<h}` is a `ℤ`-basis of `ℤ[ζ_{2h}]`:

> ### `e₃(U) = Σ_{s<h} (M_s − M_{s+h})·ζ^s`.

Hence, for every `k`: `e₃(U) ≡ 0 \pmod{2^k}` ⟺ `M_s ≡ M_{s+h} \pmod{2^k}` for all `s`.

- `k = 1`: **`M` is `h`-periodic mod 2** — the Boolean phase.
- `k = 2`: **`M` is `h`-periodic mod 4** — the phase plus the kill.
- exact: **`M` is `h`-periodic**.

## 3. THE STATEMENT `[P — equivalent to safety(3)]`

> ### **Safety(3) ⟺ for every `T ⊆ ℤ/2h` with no two elements `h` apart and `|T| ≥ 3`, the triple-sum count function `M` is not `h`-periodic.**

No ring, no valuation, no fold, no signs, no families, no conductor tower. *Count the triples by
their sum; the count cannot be invariant under the half-turn.*

## 4. WHAT THIS DOES AND DOES NOT CHANGE

**Does:** it fixes what the theorem *is*, in a form checkable by anyone, and it makes the two-digit
architecture transparent — the phase is `h`-periodicity mod 2, the kill is its failure mod 4. It
also explains why the doubled conductor keeps appearing: it is where the object actually lives.

**Does not:** it proves nothing. All the machinery (the fold tower, `Ψ`, the orbit-sum certificate,
the anchor, the ledger) remains the apparatus for *proving* this statement; the restatement simply
stops them from leaking into it. The ⟨3⟩-orbit structure, for instance, is invisible here — it
enters only when one asks *why* `M` cannot be periodic.

## 5. THE RUNG LADDER, FOR FREE `[P]`

Nothing above used `j = 3`. For any record `j`, with `M^{(j)}_u` the count of `j`-subsets summing
to `u`:

> ### safety(`j`) ⟺ `M^{(j)}` is never `h`-periodic on pair-free `T`.

One statement for the whole ladder, with `j` entering only through the subset size.

## 6. STATUS

`[P]` §§1–3, 5 (elementary; the `ℤ`-basis fact is standard). Asserts owed: `e₃(U) = Σ(M_s−M_{s+h})ζ^s`
against the banked `e₃` at `h = 8, 16`; and `M` `h`-periodic mod 2 ⟺ the banked Boolean phase — the
check that ties this restatement to the entire existing corpus.

**Safety(3) is not proved; the prize is not proved.**
