# PRIZE ROUND 512 — the witness is an extension after all: the gap propagates down, appending degenerates, and the leak lives only above the pinning threshold

**2026-08-25. Extraction run + symbolic verification + a corrected prediction.** The
witness-structure extraction at `(a = 4, n = 32, j = 5)` overturns R508's nonlocality conclusion
*for the pencils that actually occur*, exposes the true mechanism (gap propagation, powered by
the resultant), and re-attributes the rung-3 leak — R507's degrees-of-freedom prediction was
inverted, and is corrected here with the general pinning threshold.

---

## 1. The extraction: 100 % containment `[M]`

For every one of the 42,632 rung-4 family members (`u = 0`: 392, `u = 2`: 10,560, `u = 4`:
31,680): **`π𝒫` is contained in at least one base witness** — the witness is
`W = π𝒫 ∪ \{(u/2)\text{ extra points}\}`, at every stratum, with no exceptions. (The extra
points are mostly *not* the carry cells — 18 %/9 % only — so the witness is an extension of the
shared locator by nearly-free points.) **The appending completion exists on-domain after all.**

## 2. The resolution: `d`-parity, and the gap propagates `[P — verified symbolically]`

R508's falsification used the even-`d` elimination. The measured pencils all have **odd `d`**
(the alive-parity forces it), and there the elimination is different — the channel conditions
couple through the resultant and **force window zeros on the shared locator itself**:

> `(3,3)`: the 2×2 window system has `\det = ε_1ε_2 − ε_3 = ±\mathrm{Res} ≠ 0` ⟹ `V_2 = V_3 = 0`
> and `γ = V_1`. `(4,4)`: the residual condition equals `\mathrm{Res}·v_0/ε_1^2` ⟹
> `v_0 = v_1 = v_2 = 0` and `γ = v_3`. **The gap propagates down** — B81's coprimality
> (`\mathrm{Res} ≠ 0`, the pair-free theorem) is exactly the engine that pushes it — and the
> certificate is a **plain coefficient of the gapped smaller locator**: no twist survives.

## 3. Absorption by degenerate appending `[P at the computed cases]`

Appending a point to a **gapped** `V` makes the base equations degenerate:
`[y^k](V·(y−c)) = V_{k−1} − cV_k` — if `V`'s inherited gap covers the base gap position, the gap
equation holds **for every `c`**, and the value equation is `c`-independent
(`= V_{k_b−2}`, exactly `γ`). So *any* appended point is a witness:

> ### On the pinned strata, absorption is automatic: gapped locator ⟹ append-anything witnesses ⟹ the stratum's values lie in the base set. Proved, not counted — the fold lemma's absorbed range, analytically.

This matches the extraction (§1) and explains why the extra points looked free — they are.

## 4. The leak re-attributed, and the pinning threshold `[M + P]`

Per-stratum census at the rung-3 deep pencil (`j = 6`, 173,088 members, exhaustive):

| stratum | members | not-in-copy | new values |
|---|---|---|---|
| `u = 1` | 7,840 | **0** | 0 |
| `u = 3` | 63,360 | **0** | 0 |
| `u = 5` | 101,888 | **512** | **32 canonical (= the 64 with signs)** |

**R507's prediction is inverted**: `u = 3` is *fully absorbed* (as §2–§3 prove — the window pins,
appending degenerates), and the entire leak is the `u = 5` stratum. The corrected law:

> ### **The pinning threshold.** The window pins (⟹ absorption) iff the channel degrees fit the conditions: `⌈u/2⌉ ≤ ⌈(a−1)/2⌉` — roughly `u ≤ a`. Above it one window direction survives free and a *thin* sub-stratum leaks (512 of 101,888 members).

## 5. The emerging closed structure — and one honest caution

- Leak strata have `u > a`, so they renormalize to **higher** rungs at half length
  (`(a+u)/2 > a`) — deeper into absorbed territory: **the recursion can eat its own boundary**
  (the `u = 5` leak values are banded-rung-4 values at 16, and rung 4 absorbs...). The fold
  lemma's remaining content is this recursive digestion of the thin leak, plus the base.
- **Caution**: rung 4's own leak candidate (`u = 6`) is *empty* at `n = 32` — a Lucas kill, not
  the threshold — so rung-4 exactness at larger `n` still rests on the recursion, not on
  smallness. The kills-accident warning (B107) stays alive for the boundary bookkeeping.

## 6. Owed

1. The general pinning elimination at odd `d` (the threshold law of §4 for all `(a, u)` — the
   same 3-line linear algebra, to write once).
2. The leak digestion: show the `u > a` leak values are absorbed one level down (check the 32
   new values against the embedded rung-2-at-8 set — one small computation).
3. The even-`d` pencils: confirm they are always dead (alive-parity bookkeeping) so R508's
   elimination never occurs on live pencils — closing that loop.
4. The base evaluation, unchanged.

## Fences

§1 and §4's tables are exhaustive and exact. §2's eliminations are symbolically verified. §3 is
proved at the computed cases (the degenerate-appending argument is three lines given §2); its
general form rides §6.1. §5's digestion is a route with one measured hint, not a theorem; the
caution is real. **The prize is not proved.**
