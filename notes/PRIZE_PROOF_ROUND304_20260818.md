# THE PRIZE — ROUND 304 (brainstorm): seven directions at the selection problem, ranked — led by a candidate theorem with real teeth: **304-A (the generator/conspiracy lemma): a weight-16 relation has norm `≤ 16^{64} = 2^{256} ≤ 4p`, so its ideal is `𝔭𝔮^{≤2}` — every low-weight relation *generates* `𝔭` up to the ramified prime — hence any two weight-16 relations at the same prime differ by a unit of height `≤ 2\log 16`, and the number of weight-16 orbits per prime is bounded by a **char-0, `p`-independent unit count**; since moving the prize's answer needs `≈ 1143` such orbits, **low-weight dirt can never move the answer — uniformly in `p`**; plus: the answer-as-function framing (a profile-conditional determination is a legitimate resolution, and 304-A restores uniformity at low weight anyway); the three-band certificate split for 301-A; the tower-monotonicity of dirtiness (deployed Proth fields are exposed at every level — R117's band ladder *is* the tower of relation risks); four routes priced dead; and the Lean note

**2026-08-18.** Brainstorm round: generation, ranked, each with what it needs and what kills it.
Everything aims at the one wall (selection), which after R303 lives in the weight band of the seam.

---

## 1. ★ 304-A — the generator/conspiracy lemma (candidate theorem, top of the queue)

**The cofactor computation (exact).** For a ternary relation `ε` of weight `w` at an admissible
prime `p ≥ 2^{254}`: `p \mid N(D_ε)` and `|N(D_ε)| ≤ w^{64}`. So the ideal `(D_ε(ζ)) = 𝔭\,𝔠` with
`N(𝔠) ≤ w^{64}/p`:

| `w` | 16 | 18 | 20 | 24 | 32 | 40 |
|---|---|---|---|---|---|---|
| `N(𝔠) ≤` | **`4`** | `2^{12.9}` | `2^{22.6}` | `2^{39.4}` | `2^{66}` | `2^{86.6}` |

> ### At `w = 16` the cofactor is `≤ 4`, i.e. `𝔠 = 𝔮^{≤2}` (only the ramified prime has norm `≤ 4`): **every weight-16 relation generates `𝔭` up to `𝔮`** — R170's measured `\mathrm{Res}/p = 1` is *forced*, not typical. Hence two weight-16 relations `d_1, d_2` at the same prime satisfy `d_2/d_1 = u\cdot(1-ζ)^{±≤2}` with `u` a **unit of Weil height `≤ 2\log 16`** — and the number of weight-16 orbits at any single prime is at most
> `\;C_0 := \#\{u ∈ O_K^\times : h(u) ≤ 2\log 16,\ u\cdot(\text{tern}_{16})\ \text{tern}_{16}\}\big/2h + O(1)` — **a characteristic-zero constant, uniform in `p`.**

**Why it has teeth.** One weight-16 orbit adds `2h\cdot W(16) = 2^{116.2}` to a class, against the
`2^{126.4}` gap between crystal and allowance: **moving the answer needs `≈ 1143` orbits at one
prime.** If `C_0 < 1143` — and the candidate value is `C_0 = O(1)` (torsion only: multiplication by
a non-torsion unit is a convolution, which should destroy ternarity; provable by the 281-A
vanishing-sum toolkit applied to `u\,d - d' = 0`) — then:

> ### **low-weight dirt can never move the answer, uniformly in every admissible prime.** The most dangerous terms of the seam (the `2^{-16}`-scale ones) would be closed by a theorem, no computation, no density.

*Degradation profile*: the same argument at weight `w` gives `S`-unit quotients with `S` = primes
of norm `≤ w^{64}/p`; the bounded-height `S`-unit count grows with `w` (small primes like `𝔮` have
small-height generators), so the mechanism is strong at the floor and dissolves by `w ≈ 24$–$32`.
*Kills it*: a small-height non-torsion unit that genuinely preserves ternarity (then `C_0` large).
*Needs*: the `C_0` evaluation — one round, 281-A-style.

## 2. The answer-as-function framing (the endgame's legal form)

The challenge says *determine* `δ^*_𝒞` for the given code. A determination **conditional on a
decidable arithmetic profile of `p`** is a legitimate resolution: "`δ^* = 125/256` for every clean
prime (density `1 - 2^{-46}`), and for a dirty prime the answer is this explicit function of its
relation profile" — with cleanliness decidable (301-A). Two sharpenings: (i) 304-A would prove the
answer *uniform* across low-weight dirt anyway; (ii) genuine answer-movement needs mid-weight
conspiracies (`w ∈ [17, ~92]`), so **the selection problem's live zone is one weight band**, and
even failure there yields a resolution-with-dictionary rather than no resolution.

## 3. The three-band certificate split (execution plan for 301-A)

- **`w ≤ 16`**: by 304-A — a theorem, no computation (pending `C_0`).
- **`w ∈ [17, 40]`**: R173 covers almost all primes; per-field, certified-BKZ ternary exclusion at
  radius `√{40}` in dimension 128 — near current practice.
- **`w ∈ [41, 128]`**: the honest hard band. Priced this round: peeling the tail to the rung-4
  budget (`Σ_{w≥41}2^{-w} ≤ 2^{-20.5}ρ_{0.707}`) **loses** (needs `2^{19.5}`, RSD gives `2^{42.5}`);
  ball-counting loses (Law 12). Live options: extend the `S`-unit mechanism structurally, or push
  the certified radius, or accept the band as the almost-all-only region and lean on 288-A's
  `2^{-113}`.

## 4. Tower-monotonicity of dirtiness (a protocol observation)

A level-`n` relation lifts to level `2n` (substitute `α = β^2`; sparsity preserved), so **dirtiness
climbs the 2-adic tower**: a prime dirty at 256 is dirty at every higher level it supports. The
deployed Proth fields have `v_2(p-1) ≥ 24` — they support the whole tower to `2^{24}`, and each
level has its own (weaker-floored: `w ≥ p^{2/h_{\text{level}}}`) relation risk. **R117's band
ladder is exactly this tower of risks** — the FFT-friendliness that makes these fields fast is the
same structure that multiplies their exposure. (For the prize: only level 256 matters; for protocol
designers: the certificate of 301-A should be run per supported level.)

## 5. Priced dead this round (recorded so nobody re-derives)

- **Chebotarev selection**: the bad set has density `2^{-46}`, not positive density — it is not a
  Frobenius class; splitting conditions cannot see it.
- **Zsygmondy/primitive-divisor framing**: our `N(D_ε)` family is not a single recurrence;
  large-prime-factor statistics are average-only.
- **Ball/packing counts for the tail**: `(w/16)^{64}`-type bounds are `2^{45+}` over budget at
  `w = 41` — Law 12's jurisdiction.
- **The 128-point equidistribution clothing**: pointwise equidistribution of a 128-element orbit in
  `ℤ/p` is absurd *and unnecessary* — the seam never needed the orbit equidistributed, only the
  absence of finitely many exact algebraic coincidences. **The analytic clothing of the seam was a
  red herring at fixed `n`; the algebraic clothing (301-A) is the true form** — worth stating once.

## 6. The Lean note (practical)

This repository is nominally a Lean formalization project. The new chain is *elementary*: 288-A is
five lines (Parseval + AM–GM + a size comparison), 287-A is three displayed steps, 281-A/B is two
lines of cyclotomic integer arithmetic, 290-A is linear algebra. **Formalizing the chain would make
the conditional resolution machine-checked** — the highest credibility-per-effort move available
when the analytic program pauses, and a natural fit for what the repo was set up to be.

## 7. Ranking

```
1. 304-A's C_0 evaluation            one round, 281-A-style; closes the w <= 16 band uniformly
2. the [17,40] band                  R173 + certified BKZ; specify the exact certificate
3. Lemma D / M's finite items        the S2 closers, conditional-on-clean
4. the [41,128] band                 the honest wall's last address; S-unit extension or computation
5. Lean pass on the five-line chain  credibility, machine-checked
6. protocol note (tower exposure)    write-up for the FRI-design audience
```

## Fences

§1's cofactor table is exact arithmetic; "generates `𝔭` up to `𝔮`" uses complete splitting (all
residue degrees 1, so no other prime has norm `≤ 4`) — displayed; the height bound
`h(d) ≤ \log 16` per relation uses `|d(ζ^j)| ≤ 16` at every embedding and `d` integral. `C_0`'s
finiteness is Northcott (bounded height, fixed field); its *evaluation* is the open bit, and the
"torsion only" candidate is a heuristic with a proposed proof route, not a result. §2's framing is
a reading of the challenge text ("determine"), flagged as such. §3's peeling computation is
displayed arithmetic. §4's lifting map is the substitution `α = β^2` (sparsity and weight
preserved; floors recomputed per level). §5's verdicts are pricings. No computation was run.

**The prize is not proved.** But the brainstorm found what a brainstorm should: one candidate
theorem (the conspiracy bound) that would close the seam's most dangerous band uniformly in the
prime — by the observation that a relation cheap enough to matter is expensive enough to *generate
the prime ideal*, and generators of the same ideal can only differ by the units the field already
owns.
