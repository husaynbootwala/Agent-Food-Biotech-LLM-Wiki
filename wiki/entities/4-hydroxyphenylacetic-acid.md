---
title: "4-Hydroxyphenylacetic acid"
type: entity
category: compound-metabolite
aliases: ["4-HPA"]
sources: [li-2024-phenolic-acids]
created: 2026-10-25
updated: 2026-10-26
---

# 4-Hydroxyphenylacetic acid

**Definition:** A hydroxyphenylacetic-family [[phenolic-acid]] with a hydroxyl at R3, "a key element of
traditional Chinese medicinal herbs [that] exerts multiple pathophysiological effects, including
antimanic, antihypoxia, antiplatelet, and hepatoprotective activities, and has been developed as a drug";
also a precursor of penicillin G, benzoprofen and atenolol ([[li-2024-phenolic-acids]] §6.2, p. 9;
Table 1, p. 2).

## Key Details

### The review's showcase for combining rational and non-rational engineering ([[li-2024-phenolic-acids]] §6.2, p. 9)

- **Incumbent route:** chemical synthesis from hydroxymandelic acid or phenol "under harsh reaction
  conditions, for example the use of high-temperature and toxic reagents".
- **Enzymes:** phenylpyruvate decarboxylase (ARO10) of the Ehrlich pathway fused with
  phenylacetaldehyde dehydrogenase (FeaB), expressed in an L-DOPA-overproducing [[escherichia-coli]]
  strain DOPA-30N. The route from that background to 4-hydroxyphenylacetaldehyde is unclear as printed,
  and the product is written both "4HPAA" and "4-HPA" in neighbouring sentences
  ([[extracted/li-2024-phenolic-acids/gaps.md|gaps]] item 13).
- **Directed evolution plus dynamic control:** "the production was improved to 17.4 g/L through
  [[directed-evolution]] by error-prone PCR and [[dynamic-regulation]] by the Lux and Esa
  [[quorum-sensing]] systems" — the circuit drawn in Fig. 4 (p. 10), which alone gave a 46.4 % increase
  (§7, p. 10).
- **Cofactors:** yahK, fecE and pabA were identified "as key target genes for improving NADPH and ATP
  availability".
- **Toxicity, answered non-rationally:** "The toxicity of 4-HPA is regarded as the main factor limiting
  the increase in productivity." Atmospheric and room temperature plasma mutagenesis,
  [[adaptive-laboratory-evolution]] and genome shuffling gave mutant GS-2-4 at 25.4 g/L in a 2 L
  reactor — the higher of the two 4-HPA titres in Table 2 (17.4 and 25.4 g/L) and so the highest
  the review reports, reached without a designed pathway change (count over Table 2;
  ingest observation).
- **As a substrate:** overexpressing hpaBC in a 4-HPA strain gives
  [[3-4-dihydroxyphenylacetic-acid]] (§6.3, p. 9).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Titer, mutant GS-2-4 | 25.4 | g/L | [[escherichia-coli]] GS-2-4 | bench | 2 L reactor; ARTP mutagenesis, ALE and genome shuffling | [[li-2024-phenolic-acids]] §6.2, p. 9; Table 2, p. 3 |
| Titer after evolution and quorum-sensing control | 17.4 | g/L | [[escherichia-coli]], DOPA-30N background | not stated | fed-batch, glucose; error-prone PCR; Lux and Esa systems; yield 23.2 % | [[li-2024-phenolic-acids]] §6.2, p. 9; Table 2, p. 3 |
| Increase from the Esa quorum-sensing circuit | 46.4 | % | [[escherichia-coli]] | not stated | dynamic control by cell density | [[li-2024-phenolic-acids]] §7, p. 10 |
| Titer, strain LXL06 | 1.82 | g/L | [[escherichia-coli]] LXL06 | flask | shake flasks; intermediate strain of the 3,4-DHPA work | [[li-2024-phenolic-acids]] §6.3, p. 9 |

## Relationships

- **produced-by** the tyrosine branch of the [[shikimate-pathway]] through ARO10 and FeaB
- **produced-by** [[escherichia-coli]]
- **substrate-of** HpaBC on the way to [[3-4-dihydroxyphenylacetic-acid]]
- **uses** [[dynamic-regulation]], [[quorum-sensing]], [[adaptive-laboratory-evolution]],
  [[directed-evolution]]
- **is-a** [[phenolic-acid]] of the hydroxyphenylacetic acid family

## Sources

- [[li-2024-phenolic-acids]] (`08 metabolic engineering phenolic acids.pdf`): §6.2, p. 9; §6.3, p. 9;
  §7, p. 10; Table 1, p. 2; Table 2, p. 3; Fig. 2, p. 5; Fig. 4, p. 10
