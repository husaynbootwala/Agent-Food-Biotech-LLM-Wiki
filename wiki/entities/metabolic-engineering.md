---
title: "Metabolic engineering"
type: entity
category: engineering-method
aliases: ["microbial cell factory engineering"]
sources: [li-2024-phenolic-acids, chen-2020-terpenoid-flavor, yin-2024-dcpf1-glutamicum]
created: 2026-10-25
updated: 2026-10-27
---

# Metabolic engineering

**Definition:** Redesigning a microbe's metabolism so that it overproduces a chosen compound: "The
development of microbial cell factories using metabolic engineering and [[synthetic-biology]]
approaches, to produce phenolic acids, has become a research focus" ([[li-2024-phenolic-acids]] §1,
p. 1).

## Key Details

### The repertoire, as this review orders it ([[li-2024-phenolic-acids]] §3–§7, pp. 2–10)

1. **Precursor supply.** Free the precursor from competing uses — replacing the glucose
   phosphotransferase system to stop it consuming phosphoenolpyruvate, deleting pyruvate kinase,
   overexpressing PEP synthetase — and raise the second precursor through the
   [[pentose-phosphate-pathway]]. Then balance the two (§3.1–3.2, pp. 2–5).
2. **Regulatory relief.** Feedback-resistant enzyme variants ([[dahp-synthase]]) and deletion of the
   TyrR and TrpR repressors (§3.3, p. 5). See [[feedback-inhibition]].
3. **Branch construction.** Express the heterologous enzymes of the target branch, delete the branches
   that compete, and delete the enzymes that degrade the product — vanAB for [[vanillic-acid]], pobA
   for [[4-hydroxybenzoic-acid]], pcaGH for the lignin route (§4–§6, pp. 5–9; Table 2, p. 3).
4. **Cofactor engineering.** Raise [[s-adenosylmethionine]] for the methylated products, NADPH and
   FADH₂ for [[caffeic-acid]] (§5.3–5.4, p. 8).
5. **[[dynamic-regulation]].** Put the branch under a biosensor or [[quorum-sensing]] circuit so growth
   and production are separated in time (§7, pp. 9–10).
6. **Non-rational methods**, when the rational ones run out: error-prone PCR, atmospheric and room
   temperature plasma mutagenesis, high-throughput screening, [[adaptive-laboratory-evolution]] and
   genome shuffling (§6.2, p. 9; §8, p. 11).

### What the review says limits it

The three obstacles of §8 (pp. 10–11): pathways that are still partly unknown, so that "numerous phenolic
acids and derivatives still cannot be biosynthesized by engineered microbes"; cytotoxicity of the
products; and titres "typically too low" for industry. The proposed remedies are omics-based pathway
decoding, "enzyme mining and in silico tools" for designing artificial pathways, and the non-rational
methods above.

### Process modes that change the result

Table 2's cultivation column distinguishes batch, fed-batch and "growth-arrested production" — and the
two highest titres in the review, 82.7 g/L [[protocatechuic-acid]] and 36.6 g/L
[[4-hydroxybenzoic-acid]], are both growth-arrested, where the cells are no longer dividing while they
convert (Table 2, p. 3; §4.1–4.2, pp. 5–6). The review does not comment on this pattern (ingest
observation).


### In [[chen-2020-terpenoid-flavor]]

- **Its own definition of the discipline**, and the review's organizing claim: metabolic engineering
  "applies genetic engineering tools to modulate existing and heterologous pathways in living cells
  (cell factories) to overproduce chemicals and pharmaceutical products with high titers, rates, and
  yields (TRYs)". What the field has learned is that "achieving high TRYs for commercial production is
  more than simply overexpressing the pathway enzymes. The desirable metabolic flux needs to be
  harmonized with cell growth in order to maximize the overall productivity" (§INTRODUCTION, p. 1).
- **A three-tier toolbox**, drawn as such: transcriptional control, translational and
  post-translational control, and genomic engineering, the first two "mainly applied to balance and
  optimize biosynthetic pathways" and the third "mainly focused on improving the chassis organisms"
  (Fig. 3 caption, p. 4). See [[dynamic-regulation]], [[enzyme-fusion]], [[crispr-cas9]].
- **Pathway choice is treated as a design decision with an energetic answer**, not an inherited one:
  four routes to the same two C5 precursors are scored on steps, carbon efficiency, ATP and redox
  balance (Table 1, p. 2). See [[mevalonate-pathway]], [[isoprenoid-alcohol-pathway]].
- **Its declared limits.** "Media optimization and bioprocess optimization, which are complementary to
  the genetic engineering effort, are not the focus of this review" (p. 2) — which is why none of the
  review's 34 tabulated titers carries a temperature, pH, medium or mode (ingest observation).
- **What it says is still missing** (§OUTLOOK, p. 8): screening throughput for non-coloured products,
  yields near theoretical for anything but C15 sesquiterpenoids, and strain stability at scale, where
  "strain stability and heterogeneity often leads to significantly reduced productivity".

### In [[yin-2024-dcpf1-glutamicum]] (§1, p. 2; §3.2–§3.4, pp. 7–9)

A primary study rather than a review, and the one source on this page that proposes **replacing the
field's two standard verbs — knock out and overexpress — with a third**.

- **The charge against knockout** is not that it is slow but that it is blunt: "the conventional gene
  knockout strategy invariably results in the imbalance of intracellular metabolic flux, thereby
  detrimentally impacting the growth of strains and the conversion of fermentation substrates"
  (§3.3, p. 8). A deleted gene cannot be turned down by 60%.
- **The charge against overexpression** is practical: "overexpression using high-copy plasmids or
  stronger promoters still dominates most efforts to enhance gene expression" (§1, p. 2) — a separate
  construct per gene, with copy number and promoter strength as the dials the source names.
- **The alternative offered** is [[crispr-transcriptional-regulation]]: one protein, one plasmid, a
  crRNA per target, and the direction set by where each guide binds. Nine targets were regulated in one
  strain (§3.3, p. 8).
- **The evidence that it costs less** is one comparison: the three-gene repression that raised
  [[l-serine]] 6.73-fold "did not significantly affect the growth and glucose consumption of the
  strain" (§3.4, p. 9). The panels behind that claim are in the Supporting Information and not in
  `raw/` ([[extracted/yin-2024-dcpf1-glutamicum/gaps.md|gaps]] item 1), so the wiki records the claim
  as made and unverified.
- **The paper does not claim a replacement**, and proposes a combination: "the integration of this
  system can be synergistically employed in conjunction with the conventional approach of gene
  knockout. In this way, the nonessential genes involved in cellular growth are destroyed to limit
  carbon distribution" (§3.3, p. 8).
- **And it ends on the limit of rational target choice**, which is where this page's other sources
  reach for models: better activators and targets might be found "through the establishment of large
  databases and the prediction of deep learning" (§3.4, p. 9). Nothing computational was done here.

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Engineered production results tabulated | 29 | count | various hosts | not stated | Table 2 rows, 14 products | [[li-2024-phenolic-acids]] Table 2, p. 3 |
| Highest titer reached | 82.7 | g/L | [[corynebacterium-glutamicum]] PCA3 | not stated | protocatechuic acid, growth-arrested cells | [[li-2024-phenolic-acids]] §4.2, p. 6 |
| Dencichine titer from a designed artificial pathway | 1.29 | g/L | [[escherichia-coli]] | not stated | glycerol; systematic metabolic engineering | [[li-2024-phenolic-acids]] §8, p. 11 |

## Relationships

- **used-in-process** production of [[phenolic-acid]]s in [[escherichia-coli]],
  [[pseudomonas-putida]], [[corynebacterium-glutamicum]], [[saccharomyces-cerevisiae]]
- **uses** [[shikimate-pathway]], [[pentose-phosphate-pathway]], [[dynamic-regulation]],
  [[adaptive-laboratory-evolution]], [[directed-evolution]]
- **part-of** [[synthetic-biology]]
- **contrasts-with** [[precision-fermentation]] (the same hosts engineered to secrete a protein rather
  than to accumulate a metabolite)
- **contrasts-with** [[rational-design]] of single enzymes, which changes the catalyst rather than the
  pathway around it

## Sources

- [[li-2024-phenolic-acids]] (`08 metabolic engineering phenolic acids.pdf`): §1, p. 1; §3, pp. 2–5;
  §4–§6, pp. 5–9; §7, pp. 9–10; §8, pp. 10–11; Table 2, p. 3
- [[chen-2020-terpenoid-flavor]] (`12 terpenoid flavor and fragrance.pdf`): §INTRODUCTION, p. 1; §Pathway Design, p. 2; §OUTLOOK, p. 8; Table 1, p. 2; Fig. 3, p. 4
- [[yin-2024-dcpf1-glutamicum]] (`16 rewiring metabolic flux crispr.pdf`): §1. INTRODUCTION, p. 2; §3.2, p. 7; §3.3, p. 8; §3.4, p. 9
