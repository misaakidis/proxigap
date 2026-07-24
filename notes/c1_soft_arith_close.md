# Soft arithmetic close — unique dens≥6 cell with m < cool_k

*2026-07-24. Script: `experiments/c1_soft_arith_close.py`.
Parents: `c1_approach_review_ladder.md`, `c1_wick_ladder_arith.md`. C1 [OPEN].*

---

## 1. Approach review (verdict)

The HC₂→π₁ ladder **successfully fingerprints Soft** but had drifted into
microscopy. Closing move: treat Soft as an **arithmetic exceptional
`(n,p,m)`**, not a new dual disease class — then prove the ladder bound
off that Exc.

---

## 2. Exhaustive `cool_k` on prize `(n,p)`  [EMP]

50 pairs with some dens≳6 eligible `m` (ops≤2e8):

| class | count | notes |
|---|---|---|
| `cool_k ≥ 8` | 9 | `(24,73)` + eight `(30,p)` |
| `cool_k ≥ 7` | 11 | + `(30,271)`, `(30,421)` |

Among `cool_k≥8`, **only `(24,73)`** has an eligible dens≳6 fibre size
**strictly below** `cool_k`:

```text
below_cool = {7}   on (24,73)
below_cool = ∅     on all (30,p) with cool_k=8
```

(Those `(30,p)` have eligible `m ≥ 9` or `m ≥ 10` ≥ `cool_k`.)

**Classification:**

```text
dens≳6 and m < cool_k(n,p)   ⟺   (n,m,p) = (24,7,73)
```

on this prize scan (1 cell). Soft = that singleton.

---

## 3. Lift has no mid-band holes  [EMP]

On 114 mid dens≥6 `F∈[0.15,0.9)` cells:

| implication | holes |
|---|---|
| `W(m)≤2.2 ⇒ E₄¹≤3` | **0** |
| `E₄¹≤3 ⇒ κ₄/σ⁴≤3` | **0** |
| `W(m)≤2.2 ⇒ κ₄/σ⁴≤3` | **0** |

Soft: `W=2.64`, `E₄¹=4.34`, `κ₄/σ⁴=4.52` (all supercritical).

So on the scanned band, **bounding `W≤2.2` off Soft is equivalent to
HC₂**, and Soft is already classified by `m < cool_k`.

---

## 4. Remaining proof work (ordered)

1. **Lemma (Soft Exc).** On dens≥6 prize range, `m < cool_k(n,p)` only at
   `(24,7,73)`. *Status: emp on ops≤2e8; widen ops / prove no other
   `(n,p)` with `cool_k > m_min(n,p,dens≥6)`.*

2. **Lemma (ladder).** If `m ≥ cool_k(n,p)` or `(n,p)≠(24,73)` in danger
   class, then `W(m)≤2.2`. *Or:* prove `W(m)≤2.2` directly for dens≥6
   off Soft.

3. **Lemma (lift).** `W≤2.2 ⇒ κ₄/σ⁴≤3` under `F<0.9` (emp; want analytic
   via Newton split / E₄¹).

4. **Lemma (HC₂→max).** Existing `C_*` / pois path.

---

## 5. Status

| claim | status |
|---|---|
| Soft = unique dens≳6 `m < cool_k` | **[EMP]** ops≤2e8 |
| lift `W→E₄¹→κ₄` hole-free mid-band | **[EMP]** |
| stop Soft microscopy | **[DONE]** this note |
| prove Exc uniqueness / ladder / lift | **[OPEN]** |

C1 [OPEN].
