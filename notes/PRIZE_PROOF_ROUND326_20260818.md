# THE PRIZE — ROUND 326 (recalibration): **Open 287-B is a theta bound, its mass sits at weight `≈64`, and every instrument the campaign built sits at the floor** — the terminal statement `\sum_{ε∈𝔮𝔭∖0\ \text{tern}}2^{-w(ε)} ≤ 0.918` is `Θ_{𝔮𝔭}(\tfrac12)-1 ≤ 0.918`, whose unrestricted Gaussian estimate is `2^{-115.46}` (mass at `\|v\|^2 = 92 = d/2\ln2`) and whose **ternary-restricted** heuristic is `\sum_wC(128,w)/p = 2^{128}/p = 2^{-127.00}` **exactly** — reproducing R303's "`127` bits of average room" to the digit, with the mass at `w = 64`; and the recalibration that follows is uncomfortable and load-bearing: **317-B's `2^{28.63}`-node certificate proves emptiness at radius² `= 16`, which the AM–GM floor `w ≥ p^{1/64} = 15.83` already proves** — reaching the theta mass costs `2^{64.70}` (radius² `64`) or `2^{77.86}` (radius² `92`), so **certified enumeration cannot be the instrument for 287-B**, and what 287-B needs is a *theta-series upper bound*, not an emptiness certificate

**2026-08-18.** Instruction: recalibrate to the terminal architecture proof chain of rounds 302–306
and continue. Done — and the recalibration relocates the target by 48 units of weight.

---

## 1. The chain, as it stands after this session

```
281-B  (unconditional, char 0)   the crystal is classified: antipodal, two lines
281-C                            the ONLY char-p escape is sparse p-divisibility
287-A  (VERIFIED in R303)        max_lambda N(lambda) <= crystal x 3.760 x (1 + sum 2^-w)
303-A  (parity refinement)       only EVEN weights enter -> the sum runs over the ideal q*p
302-A  (ladder collapse)         all rungs reduce to one rung-1 program
304-A  (generator lemma)         low-weight relations generate p; low-weight dirt is
                                 p-independent and cannot move the answer
305-A  (flatness forced)         a weight-w relation has autocorrelation energy
                                 <= ln2 w^2 Delta_w / 64   -- binding below w = 26
--------------------------------------------------------------------------------
OPEN 287-B                       sum_{eps in q*p \ 0, ternary} 2^{-w(eps)}  <=  0.918
```

Everything above 287-B is proved or verified. **287-B is the terminal statement**, and this round
asks what shape it actually has.

## 2. 326-A — it is a theta series at `q = 1/2`

`w(ε) = \|ε\|_2^2` for ternary `ε`, so the terminal statement is exactly

> `\displaystyle Θ_{𝔮𝔭}\!\left(\tfrac12\right) - 1 \;=\; \sum_{v ∈ 𝔮𝔭∖0}2^{-\|v\|^2} \;≤\; 0.918`

restricted to ternary `v`. R303 §1 already recorded the equivalent form (`Θ^{(0)}(\tfrac12) ≤ 1.919`);
naming it a **theta series** is what this round adds, because it fixes which instrument applies.

| estimate | value | where the mass sits |
|---|---|---|
| **unrestricted**, continuous: `(π/\ln2)^{d/2}/\det` | `2^{-115.46}` | `\|v\|^2 = 92`, matching the closed form `d/(2\ln2) = 92.3` |
| **ternary-restricted**, heuristic `\sum_w C(128,w)2^w/p \cdot 2^{-w}` | `\;=\;2^{128}/p\;=\;\mathbf{2^{-127.00}}` | `w = 64` |

> ### **326-B.** The ternary-restricted budget is `2^{128}/p = 2^{-127}` **exactly** — R303's "`127` bits of average room", now with a closed form and a location. The ternary restriction is worth `11.5` bits over the plain lattice theta, and it moves the mass from `w = 92` to `w = 64`.

## 3. 326-C — every instrument we built sits at the floor

| instrument | reach |
|---|---|
| AM–GM / norm window (I1) | `w ≥ p^{1/64} = 15.83` — excludes `w ≤ 15` |
| 305-A, forced flatness | binding below `w = 26`, **vacuous above** |
| 310, Algorithm F (run) | the band is **`w = 16` alone** |
| 317-B, certified enumeration | radius² `= 16` |
| **the theta mass** | **`w = 64`** (ternary) / `92` (unrestricted) |

> ### **326-C.** Open 287-B is **not a low-weight question and never was.** Its mass sits `48` units of weight above the floor, and every tool the campaign has built operates at the floor.

## 4. 326-D — and certification cannot be extended to reach it

317's GSA node model, at `d = 128`, `\det = 2^{255}`, on a BKZ-40 basis:

| radius² | certified nodes |
|---|---|
| 16 | `2^{28.63}` |
| 32 | `2^{44.01}` |
| 64 | `2^{64.70}` |
| 92 | `2^{77.86}` |
| 128 | `2^{91.31}` |

> **[CORRECTED IN ROUND 329.]** "Certified enumeration is not the instrument for 287-B" is too
> strong. The *emptiness* statement (`N_w = 0` for **all** `w`) makes 287-B's sum empty and proves
> it outright, so the certificate is a **partial step on a sufficient route** — it just covers the
> `16` weights that carry no mass, buying `0.00` bits of the budget. See
> `notes/PRIZE_PROOF_ROUND329_20260818.md` §2.

> ### **326-D.** Reaching the theta mass by enumeration costs `2^{64.70}`–`2^{77.86}`. **Certified enumeration is not the instrument for 287-B** — and, sharper: **317-B's `2^{28.63}` certificate at radius² `= 16` proves exactly what the AM–GM floor `w ≥ 15.83` already proves.** It is a genuine certificate of the *zero-relation* statement (288-A/301-A's form), and it does nothing for the *mass* statement.

This is the uncomfortable half of the recalibration, and it is stated plainly because the session
spent four rounds making that certificate cheap.

## 5. 326-E — what 287-B actually needs

An **upper bound on the lattice's theta series at `q = 1/2`**, which is a different object from an
emptiness certificate and takes different tools:

1. **Smoothing / Banaszczyk.** The natural instrument: `2^{-\|v\|^2} = e^{-π\|v\|^2/s^2}` with
   `s = \sqrt{π/\ln2} = 2.129`, so the demand is that `𝔮𝔭` be *smooth* at parameter `2.129`. But
   287-A's whole achievement (R287, verified R303) was to close the structured gate
   **Banaszczyk-free**. Reintroducing it here would undo that, and it should be attempted only after
   route 2 is priced.
2. **Use the ternary restriction.** The Gaussian estimate throws it away and still lands at
   `2^{-115.5}`; keeping it gives `2^{-127.0}`. **`11.5` bits currently sit unused in every bound we
   have** — and the ternary structure is the one place a *proof* can beat the Gaussian estimate
   without a smoothing argument. Concretely: bound `\#\{v ∈ 𝔮𝔭 : v\ \text{ternary},\ w(v) = w\}`
   for `w` near `64`, where the heuristic says `C(128,w)/p`.
3. **The `𝔮` factor, unused.** 303-A restricts the sum to the ramified ideal `𝔮𝔭`, one norm factor
   smaller a haystack. No bound in the campaign has yet cashed that in.

> ### **326-E, the recalibrated program.** The terminal statement is a **counting bound at weight `≈64` for ternary vectors in `𝔮𝔭`**. Not a norm question (the window closes at 15.83), not a flatness question (vacuous above 26), not an enumeration question (`2^{64.7}`). The three unused assets are the **ternary restriction** (`11.5` bits), the **`𝔮` factor** (303-A), and the **even-weight parity** (also 303-A).

---

## 6. What this changes about the session's own results

- **317-B stands as a computation and is relabelled.** `2^{28.63}` certifies the *zero-relation*
  form for a given field — which is 301-A's statement and feeds 288-A/143-A. It does **not** feed
  287-B. Both notes are patched to say so.
- **310's "the band is `w = 16` alone"** now reads as a *stronger* negative than it did: the
  flatness mechanism does not merely die at `w = 18`, it dies `46` units below where the mass is.
- **312-B's `(3/4)^{128} = 2^{-53.12}`** counts *all* ternary relations; the budget weights them by
  `2^{-w}`, which is why the budget (`2^{-127}`) has `74` more bits of room than the count.

---

## Fences

- **Both theta estimates are heuristics**, not bounds: the continuous approximation for (A), and the
  `C(128,w)2^w/p` count for (B). 287-B needs a **bound**, and producing one is the open problem this
  round relocates rather than solves.
- The node counts in §4 are 317's GSA extrapolation, validated only to `d = 32`.
- `326-C/D`'s claim that "every instrument sits at the floor" is about the *instruments this campaign
  built*; it is not a claim that no instrument exists.
- §5's route 1 (smoothing) would reintroduce Banaszczyk, which 287-A removed — it is listed as
  available, not recommended, and it has not been priced.
- The `w = 64` location is where the ternary-restricted *heuristic* mass sits; the true maximiser for
  a given prime is not known.
- No subagents, no workflows, no ledger claims.

**The prize is not proved.** But the terminal statement has a name, a shape and an address: it is a
theta bound at `q = 1/2`, its mass is at weight `64`, and the three assets that could produce a real
bound — ternarity, the `𝔮` factor, and even parity — are all still on the shelf.
