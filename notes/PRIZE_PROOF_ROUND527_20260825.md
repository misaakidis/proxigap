# PRIZE ROUND 527 — extremality tested and **NOT confirmed**: the bracket structure appears from the pair side, but the coordinate section is *not* always maximal. R526's sentence is corrected; the attack is unaffected, the safety half's residue is restated

**2026-08-25. Exact scan over all monomial pairs + random pairs at six parameter points, with
the correlated-agreement filter.** Continuing the attack thread into the statement both halves
were said to rest on (R526 §3b: *the deep-hole pair is the adversary's optimum*). The test was
designed to support it. It did not. One measurement correction, one confirmed structure, one
retraction.

---

## 0. The measurement correction (which changed the verdict)

A first scan counted, for each pair, the challenges admitting a witness. That over-counts: when
the **whole line** lies in one `W_S` (rank 0), *every* challenge is close — but that is
**correlated agreement**, the protocol's *good* event, not an attack. Brute force exposed it:
at `(n,k,a) = (16,4,4)` the pairs `(x^9,x^8), (x^{11},x^8), (x^{10},x^9)` show `97/97`
challenges close — all rank-0. **An attacking pair must have no rank-0 configuration.** With
that filter (and only with it) the scan measures the adversary's true optimum.

## 1. What the scan says `[M — exact]`

| `n` | `k` | `a` | `ρ` | `\|T\|` | max attack | winners' spread `d_0−d_1` | `2^{⌈\log_2a⌉}` |
|---|---|---|---|---|---|---|---|
| 16 | 8 | 3 | ½ | 5 | 4 | **4** | 4 ✓ |
| 16 | 8 | 4 | ½ | 4 | 4 | **4** | 4 ✓ |
| 16 | 12 | 2 | ¾ | 2 | 8 | **2** | 2 ✓ |
| 32 | 24 | 4 | ¾ | 4 | 8 | **4** | 4 ✓ |
| 16 | 4 | 4 | ¼ | 8 | 9 | **2, 6** | 4 ✗ |
| 32 | 25 | 3 | 0.78 | 4 | 65 | **2** | 4 ✗ |

Random pairs are far weaker throughout (max 0–6 vs 4–65): **the threat is structured pairs, not
generic ones** — the adversary must align with the tree.

**Confirmed — the bracket, from the pair side.** At `n = 16`, rungs 3 and 4 give the *same*
maximum (4) attained at the *same* spread (4 = the bracket modulus `2^{⌈\log_2a⌉}`), while the
anchored spread-3 pair gives **0**. This is the staircase's defining property — the census is
constant on a dyadic rung bracket — appearing independently, in the attack's own coordinates.
It also confirms B127's construction: its pair uses `m = a^*−1 = 2^{s^*−1}`, a 2-power, i.e.
exactly the bracket modulus.

**Not confirmed — extremality.** At two of six points the maximum is attained at a spread other
than the bracket modulus, i.e. at a **non-coordinate** section:
`(16,4,4)` → spreads 2 and 6 with count 9 (> the spread-4 count), and `(32,25,3)` → spread 2
with count 65.

## 2. The retraction `[correction]`

> **R526 §3(b) is withdrawn as stated.** "No codimension-`(a−1)` linear section of the locator
> variety carries more admissible configurations than the coordinate one" is **false as a
> general statement over parameters** — two explicit counterexample points above. R526's cited
> evidence (rung-4 generic `0` vs monomial `4`) was *correct but narrow*: it compared the
> coordinate section against **random** sections, not against **other structured** ones. The
> generalization was mine, and it was wrong.

Both failing points are far from the deployed regime (`a/n = 0.25` and `0.09` versus
`a^*/n ≈ 4·10^{−3}`; one is near field-saturation, `65/97`), so this does **not** falsify the
deployed claim — but it removes its support, and it shows the statement needs the regime as a
hypothesis rather than holding structurally.

## 3. Consequences, split by half

**The attack half is unaffected — arguably strengthened.** An attack needs *one* pair achieving
`≥ 2^A` challenges; other pairs doing better only adds attackers. B127's construction stands as
verified, and §1 confirms its spread choice is optimal at four of six points (and never beaten
in the `ρ = ½` rows that the menu actually asks about).

**The safety half's residue, restated honestly.** Safety must hold for **every** pair, so it
needs a bound on `\max_{\text{sections}}`, and the chain evaluates the **coordinate** section
only. The needed statement is therefore *not* the general extremality just retracted, but:

> ### Either **(A)** extremality **in the deployed regime** — with `a/n → 0` (equivalently: the window is short relative to the mass) and the Lucas alignment as explicit hypotheses, the coordinate section dominates; or **(B)** a **section-free** uniform bound — one that bounds `\#\{T\ \text{admissible}\}` for *every* codim-`(a−1)` section at once.

Route (B) is the more elegant and may be the true one: the rank-`≤1` stratum is cut by `a−1`
conditions *whatever* the section, and the chain's real content — the fold, the gate, the slack
law — is about how many configurations can satisfy `a−1` independent conditions **at all**, not
about which coordinates express them. The (A)/(B) choice is the safety half's open question.

## 4. Status ledger after this round

- `[P]` unchanged: the bridge (B128), the dual-is-locator identities (B129), the attack (B127),
  the fold/gate/slack/corner machinery.
- `[retracted]`: R526 §3(b)'s general extremality (B129's closing clause).
- `[open, restated]`: the safety half needs (A) or (B) above. This is now the **only**
  mathematical residue on the safety side — but it is a real one, not bookkeeping.

## Fences

§1's table is exact enumeration at the stated parameters, with the CA filter and a brute-force
cross-check at two points. §2 is a retraction. §3's (A)/(B) formulation is a statement of what
is needed, not a proof of either. **The prize is not proved**, and the distance grew by one
honest item: the safety half's uniform section bound.
