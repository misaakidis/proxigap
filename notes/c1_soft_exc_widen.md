# Soft Exc uniqueness widened — only (24,73) has positive dens gap

*2026-07-24. Script: `experiments/c1_soft_exc_widen.py`.
Parent: `c1_soft_arith_close.md`. C1 [OPEN].*

---

## 1. Approach stance

Continue closing Soft as arithmetic Exc (no new Soft gadgets). Widen
census; sharpen `cool_k` semantics.

---

## 2. Widened uniqueness  [EMP]

| ops max | #(n,p) | Soft-shaped (`dens≳6`, `m<cool_k`) | `cool_k≥8` with `below≠∅` |
|---|---|---|---|
| 2e8 | 50 | **1 = Soft** | **1 = (24,73)** |
| **5e8** (cert band) | 56 | **1 = Soft** | **1 = (24,73)** |

So Soft Exc uniqueness survives the certificate ops band.

---

## 3. Danger class: only Soft has `gap > 0`  [EMP]

`gap = cool_k − m6min` on index ∈ {2,3}, ops≤5e8:

| (n,p) | idx | cool_k | m6min | gap |
|---|---|---|---|---|
| **(24,73)** | 3 | **8** | **7** | **+1** |
| (26,53) | 2 | 4 | 6 | −2 |
| all other idx 2/3 | | | | **≤ −3** |

**Lemma shape:** among prize `(n,p)` with index 2 or 3, only `(24,73)`
satisfies `cool_k > m6min` (room for a dens≥6 hot rung). Soft is that
rung `m=7`.

`|π₁|/√p` stats do **not** mark `(24,73)` (zmean≈0.51 like other idx-3).

---

## 4. Caveat — `cool_k` first-crossing

`cool_k = min{k≥3: W(k)≤2.2}` fails on non-monotone ladders (e.g. `(20,61)`
has `cool_k=3` but `W(7)=3.63`). Safe certificate predicate remains

```text
W(m) ≤ 2.2
```

not `m ≥ cool_k`. The Exc classification
`dens≥6 ∧ m < cool_k` still uniquely hit Soft on the scan because
reheat examples lack dens≥6 `m` in the hot zone — but proofs should
bound **`W(m)`**, using `cool_k` only as a heuristic for `(n,p)` danger.

Optional strengthened definition:

```text
cool*_k = min{ k≥3 : max_{j∈[k, J]} W(j) ≤ 2.2 }
```

(with `J=n/2` or dens window). Not needed for emp Soft uniqueness.

---

## 5. Next P0

1. Prove: dens≥6 prize ⇒ `W(m)≤2.2` except `(24,7,73)`  
   (finite check Soft; bound elsewhere — start with index ≥4 and
   index 2/3 with `m6min ≥ cool*_k`).
2. Analytic lift `W≤2.2 ⇒ κ₄≤3` under `F<0.9`.
3. HC₂ → pois.

---

## 6. Status

| claim | status |
|---|---|
| Soft unique Soft-shaped through ops≤5e8 | **[EMP]** |
| only `(24,73)` has `gap>0` in idx 2/3 | **[EMP]** |
| use `W(m)` not raw `cool_k` in proofs | **[NOTE]** |
| prove `W≤2.2` off Soft | **[OPEN] P0** |

C1 [OPEN].
