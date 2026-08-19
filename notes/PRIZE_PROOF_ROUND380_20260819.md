# THE PRIZE — ROUND 380 (analytic; correction — the user's direction is the right one): **there are two folds, and Landauer is paid at the merge: the split (butterfly, both outputs) is reversible and is the prover's fold; the merge (Merkle-style 2-to-1 — the domain descent `t \mapsto t^2` on configurations, and the verifier's `γ`-combination on words) is where the erasure happens — the per-pair `4 \to 3` collapse *is* the merge's erasure of pair orientation; the "image" is literally a hash image: the certificate map is a linear hash (a syndrome) factoring through the merges, whose entire loss is exactly ONE merge — the first one the family has not pre-paid; "the shadow" was this hash image under another name; and `ε_{\rm mca}` is the collision probability of the folding hash at the invariant that matters** — **(380-A)** the two folds distinguished: the **split** `f \mapsto (f_e, f_o)` keeps both halves — invertible, zero erasure (379-A stands *for this map*: it is why the prover can always continue FRI); the **merge** takes one output — on words the verifier's `f \mapsto f_e + γ f_o` (kernel of dimension `n/2`: half the word erased), on configurations the push-forward of the indicator under `t \mapsto t^2`, which per antipodal pair maps the four states `\{∅, +, -, \text{both}\}` to the three multiplicities `\{0, 1, 2\}` — **erasing exactly the orientation of singly-occupied pairs: `\log_2(4/3)` Hartley bits per pair, at the merge, as the user said**; **(380-B, the one-merge theorem, assembled)** over ternary-generic fields, at the dyadic rung `a = 2^h` the certificate map factors as `\;(\text{h lossless merges}) \circ (\text{ONE lossy merge}) \circ (\text{an injective read})\;`: the cell-closed family has **pre-paid** the first `h` merges (closure = zero entropy in those pair orientations — every pair full or empty), the `(h{+}1)`-st merge erases its `4 \to 3` per pair (all of `D`), and on the merge's residue (the pair-free core) the sum is **injective** (365-A: distinct cores, distinct sums) — no further loss: `\;\log_2 D = (\text{one merge's bill})\;` and 378-B's "the image is the next level's object" is the same sentence as "the erasure is the next merge"; **(380-C)** "image = hash image" — yes, with one refinement: the fold is a Merkle tree whose hash is **linear** (a syndrome), so instead of collision *resistance* it has computable collision *structure* — the fibres are the hash buckets, the list challenge asks for the largest bucket, the MCA challenge for the number of realized hash values, and **the prize is the exact collision census of the folding hash**; **(380-D)** the FRI-soundness reading: a bad `γ` is a merge choice under which the hash collides *at the invariant that matters* (the distance data — the pair `(f_e, f_o)`'s joint disagreement erased by `f_e + γf_o`), so `ε_{\rm mca}` is the **collision probability of the folding hash family at the distance invariant** — which is literally how the protocols consume it

**2026-08-19.** Analytic; no computation. Corrects the *location* of R379's erasure (notice
added there); the amount was right, the address was wrong. Answers: what is the shadow (= the
hash image = the syndrome value), is the image a hash image (yes, of a linear hash), and
confirms the user's direction: Landauer at the merge.

---

## 1. 380-A — two folds: split (reversible) and merge (lossy)

| map | on words | on configurations | erasure |
|---|---|---|---|
| **split** | `f \mapsto (f_e, f_o)` — the butterfly, both outputs | pair `\{x, -x\}` kept as a pair | **zero** (invertible; 379-A's statement, correctly scoped: the *prover's* fold) |
| **merge** | `f \mapsto f_e + γ f_o` — one combination (the verifier's fold) | `t \mapsto t^2` push-forward: per pair, states `\{∅, +, -, \text{both}\} \mapsto` multiplicities `\{0,1,2\}` | **words**: kernel of dimension `n/2` — half the word; **configurations**: the orientation of singly-occupied pairs — `\log_2(4/3)` Hartley (`0.5` Shannon) bits per pair |

The Merkle picture is exact: a parent cell's data is a compression of its two children's; the
split is the tree's *construction* (lossless), the merge is its *hashing* (lossy). R379 priced
the loss correctly and pinned it on "the read-out"; the loss is the merge's own — the read-out
merely performs the merges the configuration has not already performed.

## 2. 380-B — the one-merge theorem [assembled from proved parts]

At the dyadic rung `a = 2^h`, over a ternary-generic pair, the certificate map of the
cell-closed stratum factors:

> `\;T\ \xrightarrow{\ h\ \text{merges}\ }\ \bar T ⊂ μ_{n/2^h}\ \xrightarrow{\ \text{merge } h{+}1\ }\ \text{core } F\ \xrightarrow{\ \text{sum}\ }\ γ,`
>
> where: the first `h` merges are **lossless on the family** — cell-closure *is* the statement
> that every pair at those levels is full or empty, so there is no orientation entropy to erase
> (the family **pre-paid**); merge `h{+}1` erases `4 \to 3` per pair — the whole of
> `D = 2^{23.7}` at the prize; and the final read is **injective** (365-A: distinct pair-free
> cores have distinct sums). **The hash loses at exactly one level: the first merge the family
> has not pre-paid.**

This sharpens 378-B ("the image is the next level's object") into a conservation statement: the
challenge's Landauer bill is one merge, no more, no less — and it re-derives the level
separation `\log_2 D = (n/2^{h+1})\log_2(4/3) - O(\log n)` as the bill of that single merge.

## 3. 380-C — the image is a hash image; the shadow named

"The shadow" (R365, R379) is the same object the user recognizes as a **hash image**: the
certificate value is a *syndrome* — a linear hash of the configuration — computed by running
the Merkle merges and reading one coordinate. The refinement that makes the prize a theorem
rather than a cryptographic assumption: the hash is **linear**, so it is not collision-resistant
— it has *computable collision structure*, and:

| hash-language | prize-language |
|---|---|
| bucket (fibre of the hash) | the list of one word |
| largest bucket | the list challenge |
| number of realized hash values | the MCA challenge |
| collision census | the capacity profile |
| a collision the design did not schedule | a sporadic / char-`p` defect |

**The prize is the exact collision census of the folding hash.** In the paper's registers:
"syndrome" (coding) is the conventional name; "hash image" (CS) is the protocol reading;
"shadow" retires.

## 4. 380-D — `ε_{\rm mca}` as the collision probability at the invariant

On words, the merge `f \mapsto f_e + γf_o` erases half the data by design; soundness needs it
to *preserve one invariant* — the joint distance of `(f_e, f_o)` to the code. A **bad `γ`** is a
merge under which that invariant collides (the combination looks close while the pair is not):
`ε_{\rm mca}` is the collision probability of the folding hash family `\{·_e + γ ·_o\}_{γ}` at
the distance invariant. The protocols consume exactly this (the paper's two-censuses reading of
[ABF26] Lemma 6.8), and the domain-side one-merge theorem is its combinatorial engine: the
verifier's merge on words and the domain's merge on configurations are the same butterfly run
in two directions, and they lose at the same place.

## 5. Status

```
380-A  two folds: split reversible (prover), merge lossy (verifier / domain descent);
       Landauer at the MERGE -- the user's direction confirmed; 379 refined in place.
380-B  one-merge theorem: closure pre-pays h merges; merge h+1 erases 4->3 per pair (all
       of D); the core read is injective (365-A). The hash loses at exactly one level.
380-C  image = hash image of a LINEAR hash (syndrome): computable collision structure;
       the prize = the collision census. "Shadow" retires.
380-D  eps_mca = collision probability of the folding hash at the distance invariant.
OPEN   unchanged: the census of the un-pre-paid merges over ALL lines (the universal half),
       the w~64 shell, K5, kernel certificate.
```

## Fences

380-A/B assemble proved statements (Maschke invertibility; cell-closure; 365-A) — the new
content is the factorization's *location* claim, which at dyadic rungs on the cell-closed
stratum is exact as stated; on sporadic strata the first merges are *not* fully pre-paid and
the bill spreads across levels by the boundary tower (374-A) — the one-merge statement is the
stratum's, not the family's. The word-side kernel dimension `n/2` is the verifier's fold; FRI's
commitment to both halves via the split is what keeps the protocol complete despite it. The
hash language adds no bound; 374-D's image-forcing and the open items stand. No experiments.

**The prize is not proved.** Corrected ledger, one line: the split builds the tree for free;
each merge hashes two cells and pays `\log_2(4/3)` per pair; a family at closure height `h` has
pre-paid `h` merges and its challenge bills exactly the next one; and the universal half is the
statement that no line, sporadic strata included, can reclaim more than `2.2`–`2.85` bits of
anyone's bill at the named prime.
