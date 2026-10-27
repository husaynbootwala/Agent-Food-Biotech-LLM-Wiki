---
title: "Shikimate pathway"
type: entity
category: pathway
aliases: ["shikimate biosynthesis module"]
sources: [li-2024-phenolic-acids, yin-2024-dcpf1-glutamicum]
created: 2026-10-25
updated: 2026-10-27
---

# Shikimate pathway

**Definition:** The route from phosphoenolpyruvate (PEP) and erythrose-4-phosphate (E4P) to chorismate
and the aromatic amino acids: "widely distributed in plants and microorganisms, [it] is used for the
biosynthesis of necessary aromatic compounds", and "the biosynthesis of phenolic acids starts with the
shikimate pathway" ([[li-2024-phenolic-acids]] §3, p. 2).

## Key Details

### Steps, as the review draws them ([[li-2024-phenolic-acids]] Fig. 1, p. 4; §3.3, p. 5)

PEP + E4P →([[dahp-synthase]], AroF/G/H) DAHP →(AroB) 3-dehydroquinate →(AroD) 3-dehydroshikimate (DHS)
→(AroE) shikimate →(AroL) chorismate. DHS and chorismate are the two branch points to the
[[phenolic-acid]]s: DHS →(DSD) [[protocatechuic-acid]]; chorismate →(CPL)
[[4-hydroxybenzoic-acid]], →(Hyg5) [[3-hydroxybenzoic-acid]], →(ICS, IPL) [[salicylic-acid]], and on
through prephenate and tyrosine or phenylalanine to the hydroxycinnamic and hydroxyphenylacetic families
(Fig. 2, p. 5).

### Feeding it: the two precursors (§3.1–3.2, pp. 2–5)

- **PEP.** The glucose phosphotransferase system "consumes almost 50% intracellular PEP as the phosphate
  donor for glucose absorption and transport" in [[escherichia-coli]] and
  [[corynebacterium-glutamicum]]. The standard fix is to disrupt it (ptsH, ptsI, crr) and restore uptake
  with galactose permease plus a glucose facilitator and glucokinase, with
  [[adaptive-laboratory-evolution]] to recover growth. In *C. glutamicum* the equivalent edit is ΔptsI
  ΔiolR, giving strain P25 with a 38 % higher protocatechuic acid titer. Further PEP is freed by deleting
  pyruvate kinase and overexpressing PEP synthetase (ppsA). Hosts that do not use the system —
  [[saccharomyces-cerevisiae]] and *Pseudomonas* — need no such edit.
- **E4P.** Raised through the [[pentose-phosphate-pathway]] (extra copies of tkt and tal) or by a
  heterologous phosphoketolase that "divert[s] more glycolytic flux toward E4P formation by splitting
  fructose-6-phosphate into E4P and acetyl phosphate".
- **Balance.** "balancing of the supply of intracellular … PEP and E4P also was an effective strategy":
  an E4P:PEP ratio of 0.78 gave a tryptophan strain 4.7 g/L, 14.6 % above its control (§3.2, p. 4).

### Relieving its controls (§3.3, p. 5)

- **[[feedback-inhibition]]** of [[dahp-synthase]], shikimate dehydrogenase (AroE), 3-dehydroquinate
  synthase (AroB), prephenate dehydrogenase (TyrA), chorismate mutase (PheA) and chorismate pyruvate
  lyase (CPL) has been mapped "over approximately 60 years of research", and feedback-resistant variants
  are standard.
- **Transcriptional repression** by TyrR, "the 513-amino-acid [protein that] mediates the transcriptional
  expression of the aroF, aroG, and aroL genes", and TrpR, "the 108-amino-acid [protein that] represses
  the expression of the trpEDCBA operon and the aroH and aroL genes".

### In [[yin-2024-dcpf1-glutamicum]] (§3.3, pp. 7–8; Fig. 3a, p. 6)

The second source on this page, and the first to engineer the pathway by **transcription** rather than
by deletion and overexpression. It also names the steps in a form the earlier review does not: the
figure draws aroG^fbr^ → DAHP → (*aroB*) → DHQ → (*aroD*) → DHS → (*aroE*) → **[[shikimic-acid]]**, and
then *aroK* → S3P → Phe/Tyr/Trp, with the aromatic amino acids feeding back on aroG^fbr^.

- **All four pathway genes were activated at once** — *aroG*, *aroB*, *aroD*, *aroE* — "comprising the
  synthesis pathway of SA … concurrently activated using the same strategy" (§3.3, p. 7), which is
  something transcriptional activation makes cheap and plasmid overexpression does not (ingest
  inference).
- **The exit was closed rather than deleted.** *aroK*, the shikimate kinase that carries shikimate on
  toward the aromatic amino acids, was repressed, and the paper's verdict is that it is "the most
  critical gene affecting the efficient production of SA" — 4.75-fold on its own, against 2.28–3.33
  for the three precursor-side genes (§3.3, p. 7).
- **The precursor side** is the familiar one: PEP protected by repressing *ptsH* and *pyk*, E4P raised
  by activating *tkt* and *iolP* (§3.3, p. 7; Fig. 3a). See [[pentose-phosphate-pathway]].
- **Feedback relief** is supplied the same way the earlier source does it, by a feedback-resistant
  [[dahp-synthase]] on a plasmid — written here *aroG*^S180^ against the earlier AroG^S180F^; see
  [[contradictions#arog-feedback-resistant-allele-designation]].
- **Combined, 27-fold** over the parent, with no titer reported
  ([[extracted/yin-2024-dcpf1-glutamicum/gaps.md|gaps]] item 2).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Intracellular PEP consumed by the glucose phosphotransferase system | almost 50 | % | [[escherichia-coli]], [[corynebacterium-glutamicum]] | not stated | glucose uptake | [[li-2024-phenolic-acids]] §3.1, p. 2 |
| E4P:PEP ratio giving strain TRP8 | 0.78 | ratio | [[escherichia-coli]] TRP8 | not stated | tryptophan production, batch | [[li-2024-phenolic-acids]] §3.2, p. 4 |
| Tryptophan titer at that ratio | 4.7 | g/L | [[escherichia-coli]] TRP8 | not stated | batch; +14.6 % vs. control | [[li-2024-phenolic-acids]] §3.2, p. 4 |
| PCA titer increase in strain P25 (ΔptsI ΔiolR) | 38 | % | [[corynebacterium-glutamicum]] P25 | not stated | vs. control; glucose yield +19.1 % | [[li-2024-phenolic-acids]] §3.1, p. 2 |
| Shikimate increase from feedback-resistant AroG^S180F | 85 | % | [[corynebacterium-glutamicum]] | not stated | multicopy plasmid pCRB237 | [[li-2024-phenolic-acids]] §3.3, p. 5 |
| Indirubin increase from TrpR inactivation (strain IND2) | up to 12.5 | % | not stated | flask | shake flasks | [[li-2024-phenolic-acids]] §3.3, p. 5 |
| TyrR; TrpR protein length | 513; 108 | amino acids | [[escherichia-coli]] | not stated | as stated | [[li-2024-phenolic-acids]] §3.3, p. 5 |

## Agreements & Contradictions

Register entries that involve this page:
- [[contradictions#arog-feedback-resistant-allele-designation]]: contradiction (minor); status open

## Relationships

- **produces** [[phenolic-acid]]s of all three families, via chorismate and 3-dehydroshikimate
- **uses** PEP and erythrose-4-phosphate from glycolysis and the [[pentose-phosphate-pathway]]
- **part-of** central carbon metabolism of [[escherichia-coli]], [[corynebacterium-glutamicum]],
  [[pseudomonas-putida]], [[saccharomyces-cerevisiae]]
- **regulated-by** [[feedback-inhibition]] and the TyrR/TrpR repressors
- **used-in-process** [[metabolic-engineering]] of aromatic compounds

## Sources

- [[li-2024-phenolic-acids]] (`08 metabolic engineering phenolic acids.pdf`): §3, pp. 2–5; §3.1, p. 2;
  §3.2, p. 4; §3.3, p. 5; Fig. 1, p. 4; Fig. 2, p. 5
- [[yin-2024-dcpf1-glutamicum]] (`16 rewiring metabolic flux crispr.pdf`): §3.3. Metabolic Pathway Modulation for SA Production…, pp. 7–8; Fig. 3, p. 6; Table 1, p. 2
