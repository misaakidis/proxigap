# Audit: rs-mca unsafe-side staircase (partial, layer 1 of 3)

*2026-07-18. Discharges part of `descent_certificate_roadmap.md` §4.5(iii)
("treat a₀, B\* as [FACT-L pending audit]"). Sources:
`rs-mca/towards-prize.md` §0.1/§0.4,
`rs-mca/experimental/cap25_cap_v13_raw.tex` (Cor. `capff1-collision-head`
and frontier tables). Method: independent recomputation, no reliance on
their scripts.*

## What was audited (layer 1: collision pricing) — [FACT-C: PASS]

**Parameters (KoalaBear rows, N=2²¹).** All exact:
- \(p=2^{31}-2^{24}+1=2130706433\); \(d=(p-1)/N=1016\) exactly
  (\(2097152\cdot1016=2130706432\)) ✓
- \(B=\lceil\sqrt p\rceil=46160\) (\(46159^2<p\)) ✓
- consistency of the two fraction conventions:
  \(490553/1048576=981106/2097152\Rightarrow a_0^{\mathrm{list}}
  =2097152-981106=1116046\) ✓ matches the adjacent-pair table.

**Printed margins (Cor. capff1-collision-head(a)), reproduced
independently** with the candidate formula
\(\mathrm{margin}(w)=\log_2\binom Nm-w\log_2p-\bigl[\tfrac w2\log_2p+
\log_2\binom{wB+m-1}m\bigr]\), \(m=1116047\):

| \(w\) | printed | recomputed | Δ (bits) |
|---:|---:|---:|---:|
| 1 | +1810770 | +1810754 | 16 (their \(w{=}1\) bound is sharper: \(\pi_j\le\sqrt p+\ell\), no linearization) |
| 2 | +1620296 | +1620294 | 2 |
| 3 | +1462138 | +1462136 | 2 |
| 20 | +63888 | +63884 | 4 |
| 21 | **+11956** | **+11951** | 5 |
| 22 | fail by 38279 | fail by 38283 | 4 |

All within the \(\pm\log_2(M{+}1)\approx21\)-bit entropy-sandwich slop the
document itself declares; every sign correct; the nonvacuousness window
\(w\le21\) and the \(w=22\) failure crossover confirmed independently.
**The collision-pricing layer of the unsafe certificates is sound.**

## What was NOT audited (layers 2–3) — still [FACT-L pending]

1. **The identity-prefix floor lemma** (pigeonhole from priced prefix
   fibers to a large list at one word) — statement-level plausible,
   pigeonhole arithmetic not replayed.
2. **The deep-point conversion** (list mass → MCA/list unsafe edge; the
   comparison \(\binom nm>|B|^w\lfloor\varepsilon^*Q\rfloor\)) — the
   per-row \(|B|^w\) and \(Q=q_{\mathrm{line}}\) accounting (sextic
   extension for KoalaBear) is exactly the field-ledger discipline Paper
   C warns about; not yet replayed. This is where a₀ itself is minted.
3. **Scanner replay** of the four printed rows and the Mersenne-31
   circle-transport variants (margins there are only 3.3/3.1 bits — the
   thinnest claims in the package and the highest-priority remaining
   check).

## Implication for the Descent Certificate roadmap

The staircase targets gain one layer of independent credibility: the
entropy/Weil pricing that feeds the floors is reproducible to
interval-arithmetic accuracy. The integers \(a_0\) themselves remain
provisional until layer 2 is replayed — in particular, do **not** yet
hard-code \(a_0=1116047\) into assembly plans; carry it symbolically.
Next audit step: replay the deep-point conversion for the KoalaBear MCA
row with explicit \(q_{\mathrm{line}}=p^6\) accounting.
