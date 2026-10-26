---
title: "Metabolic engineering"
type: entity
category: engineering-method
aliases: ["microbial cell factory engineering"]
sources: [li-2024-phenolic-acids]
created: 2026-10-25
updated: 2026-10-25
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
