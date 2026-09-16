# Negative ledger, 2026-09-14 … 16 — nine closures, with witnesses

*Companion to `notes/LEAN_YIELD_20260916.md`. Every entry is asserted in
`experiments/ns1003es_yield.py` (`N1 … N9`) so that none of these is re-derived.*

**Reading rule, from the corpus:** *REFUTED = false, never cite as true. TERMINAL = true but leads
nowhere; cite freely, never build on it.* A recorded refutation is a **true** result — it is what stops
the next attempt. That is why these are on the lean branch and the claims they killed are not.

---

## The closures

**N1 `[X]` (ZOS) — "a pair-free DFT minor is zero or shallow" — the depth half is FALSE.**
Witness, verified in exact integer arithmetic at the ramified prime:
`S = {0, 1, 5, 7, 10, 11, 12, 13, 18, 19, 20, 24, 25, 31}`, `h = 16`, pair-free. Its Toeplitz minor
`τ(Q = 5, w = 3)` is **nonzero**, is **divisible by 8**, and has `v = 50 ≥ 3h = 48`.
Sweep: at `h = 8`, exhaustively, 1408 of 187 024 minors were `0 mod 8` and all 1408 were exactly zero;
at `h = 16` over 40 000 random pair-free `S`, 16 203 of 1 762 893 minors were `0 mod 8` and only 148
were zero — **16 055 kills**.
**What survives:** the `Q = 1` case, i.e. **(DEPTH2)**, is untouched. On the same witness the maximum
over all layers at `Q = 1` is **24 < 48**, every kill is at `Q ≥ 2`, and an exhaustive `Q = 1` sweep at
`h = 8` (10 206 layers) finds none. (DEPTH2), not (ZOS), is what crystalline needs and what implies
(K1). It remains a **conjecture**.

**N2 `[X]` (THRESH) is FALSE as stated.** Witness at `h = 8`: `S = {0, 4}`, pair-free, with
`τ(Q = 3, w = 1) = 0` while `Q = 3 ≤ h − m = 6`. The failing family is the `μ_4`-coset pairs
`{c, c + n/4}` — combs. The **dense** form survives as a conjecture, and the prize instance is dense.

**N3 `[X]` The middle-window trichotomy does not exhaust.** Three families — unions of antipodal
pairs, sets containing a `μ_d`-coset, and `{r, r+n/2} ⊔ B` with `B` reflective about `r` — are each
**proved sufficient**, and they account for the entire solution set of `e_{t/2}(T) = 0` at `(16,4)`,
`(16,6)`, `(32,4)`, `(32,6)`: 5 492 solutions, zero unexplained. At **`(32,8)` they fail: 384 of
11 188.** Witnesses, each with `e_4 = 0` and `e_1, e_2, e_3` all nonzero, containing two antipodal
pairs but no `μ_d`-coset and reflective about neither partner:

```
    (0, 1, 2, 3,  9, 16, 18, 23)
    (0, 1, 2, 3, 12, 17, 19, 26)
    (0, 1, 2, 4,  8, 17, 18, 22)
```

Four agreeing instances were not evidence — they were all one step too small.

**N4 `[X]` The uncertainty principle is not restored on the fold-injective locus.** The Tao route to
(K1) is closed: fold-injectivity is not the hypothesis that replaces primality. The obstruction is full
combs, not half-combs.

**N5 `[X]` The parity engine cannot fire at the self-dual layer, for *any* bipartition.** Every
bipartition of the class set carries the same complementation involution, so the minimiser count among
the terms is always even and `M.parity_dichotomy` returns only `v > min`. **What this leaves** is the
next digit — §89's cancellation rule, generalised, which is `notes/ROUTE_A_DIGIT_LAW_20260915.md`.

**N6 `[X]` Norm-coherence up the Coleman tower is not a new engine.** Re-posed correctly it **is**
`M.parity_dichotomy`.

**N7 `[X]` The log-h depth law does not resume at `k = 8`:** measured **644** against a predicted
**896**.

**N8 `[X]` The wall family is not the global argmax at `h = 16`:** global **30** against the wall's
**24**, the argmax fold being `ℤ/16 ∖ {4, 9, 11, 12, 13, 15}`. Every `k ≥ 5` number quoted from that
family is therefore a lower bound for a **non-optimal** family.

**N9 `[X]` The `h(k−1)/2` law.** Fitted exactly on four points — 8, 24, 64, 160 — it predicted 384 at
`k = 7`; measured **324**. Four exact points were not evidence either.

---

## The pattern, which is the ledger's real content

N3, N8 and N9 are the same failure: a law fitted or verified at small conductor, broken at the next
octave. The corpus already records this as the campaign's characteristic failure mode —

- `M.bounded_flip_weight_suffices` — *"FALSE from h = 32 on, though exhaustively TRUE at h = 8 and
  h = 16 — a small-conductor accident."*
- `M.dichotomy_conjecture` — *"one octave short: exhaustive support at one merge, refuted at the next."*
- `M.tie_free_coordinates` — the tie *"sits exactly where the argument does not reach."*
- `K.crystalline.the_locus_generation_conjecture_is_false_at_32` — orbit count grows `1, 4, 16 = 4^{k−3}`;
  *"a CENSUS, conductor by conductor, not a theorem."*
- `M.echo_does_not_recurse` — *"the folded system is NOT a smaller member's system (0/40), so (ONE
  OCTAVE) is FLAT, not inductive."*

**Operational rule this implies:** agreement at `h ≤ 16`, or at four instances, is not evidence for a
structural law on this object. Either prove it parametrically, or test it at the next octave **before**
banking it. Both N3 and N9 would have been caught by one more conductor.

**The prize is not proved.**
