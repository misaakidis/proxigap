# THE PRIZE — ROUND 688 (2026-08-29): **THE GENERAL BOUND IS BLOCKED** — the containment route is structurally false, the descent recursion is vacuous, and R687's bound is exactly as general as it looked

**Symbolic round — no computations run.** Attempts the general form of R687's branching bound
(`dim ker Ψ ≤ p(S)` unconditionally). It **fails**, for a reason worth recording.

---

## 1. THE DESCENT RECURSION `[P — valid but vacuous]`

From the banked descent identity `π∘Ψ = Ψ'∘π` and `dim(ker π ∩ V) = p(S)` (R686):
`rank Ψ ≥ rank(Ψ'|_{V'})` with `dim V' = |π(S)| = m − p(S)`, hence

> ### `dim ker Ψ ≤ p(S) + dim ker Ψ'`.

**But it telescopes to nothing.** `|π^{k+1}S| = |π^k S| − p(π^k S)`, so `Σ_k p(π^k S) = m − |π^κ S|`
and the unrolled bound is `≈ m` — weaker than the trivial `dim ker ≤ m`. Recorded so it is not
re-derived and mistaken for progress.

## 2. CONTAINMENT IS FALSE OFF THE GAUSSIAN STRATUM `[P]`

The natural route to `dim ker Ψ ≤ p(S)` is `ker Ψ ⊆ ker π`. But

> `e₁(S) ∈ ker Ψ` **always** (that is the phase, R685), while `π(e₁(S)) = 0` **iff every cell is evenly covered — iff `S` is Gaussian**.

So off the Gaussian stratum `e₁` is a kernel element that does not fold to zero, and the
containment fails. **This is structural, not a gap in an argument.**

## 3. WHAT THAT SAYS ABOUT R687 `[P — self-consistency]`

R687 proved `dim ker Ψ ≤ p(S)` under `β > h/4`, and showed that hypothesis forces `α = h/2` —
i.e. exactly the Gaussian condition. §2 now shows the bound **could not** have held more generally.
The two agree: R687's hypothesis was not a convenience, it was the exact boundary of the statement.

## 4. THE SUB-QUESTION `[C]`

`dim ker Ψ ≤ p(S)` fails immediately for any phase member with `p(S) = 0` (since `dim ker ≥ 1`
always, via `e₁`). Hence:

> ### **Does every phase member contain an antipodal pair (`p(S) ≥ 1`)?**

Partial: coherence forces `p(π^k S) > 0` for some `k` (the folds cannot stay injective once
`h/2^k < m`), but that says nothing about level 0. Every census member inspected so far has
`p(S) > 0` — the `h = 8` member has three pairs — but that is observation, not proof.

## 5. WHERE THE POLE COST STANDS `[C]`

- **Gaussian stratum:** `dim ker Ψ ≤ p(S)` `[P, R687]` — and this is the stratum where certificates
  are weakest, so the two difficulties remain complementary.
- **Off it:** no bound proved. The descent recursion is vacuous; containment is false; the
  quantization theorem (R686) still applies but leaves the shallow branch open.
- **Next lever:** the shallow branch needs `2^{v₂(v)} ≥ β = min(2^{v₂(α)}, v(c(u₁)))` (R687's
  formula), so a bound on `v(c(u₁))` — the defect depth of `e₁`'s unit part — would close it. That
  is the one quantity in the ledger never yet estimated.

## 6. STATUS

`[P]` §§1–3; `[C]` §§4–5. Asserts owed: the recursion; the `p(S) ≥ 1` question over the h = 16, 32
censuses (cheap, and it decides §4 either way).

**Safety(3) is not proved; the prize is not proved.**
