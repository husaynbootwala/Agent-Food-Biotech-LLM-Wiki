---
title: "Pseudomonas putida"
type: entity
category: organism-strain
aliases: ["P. putida", "Pseudomonas putida KT2440"]
sources: [li-2024-phenolic-acids]
engineering_approach: [Rational metabolic engineering, Heterologous expression]
created: 2026-10-25
updated: 2026-10-25
---

# Pseudomonas putida

**Definition:** The review's industrial workhorse for aromatic compounds: "*Pseudomonas* spp. are
considered excellent production platforms for industrial applications because of their fast growth rate,
simple nutritional requirements, ease of genetic manipulation, and low cellular maintenance", with
"*P. putida* KT2440, a nonpathogenic type strain" as the usual starting point
([[li-2024-phenolic-acids]] §4.1, p. 6).

## Profile

| Field | Value |
|---|---|
| Species | *Pseudomonas putida*; the strain named throughout is KT2440, with derivatives PCA07, PCA08, S6 and KT17 ([[li-2024-phenolic-acids]] §3.1, p. 2; §4.1, p. 6; §4.2, p. 6) |
| Food role | not a food organism itself: a chassis for making [[phenolic-acid]]s that are used as food additives, flavourings and preservatives. The review states no food-safety status for it (ingest observation) |
| Parent strain | KT2440 for every derivative reported; KT2440's own parent is not given |
| Genetic modifications | pyruvate kinase genes pykA and pyk deleted (PCA07, PCA08); product-degradation and precursor-competing pathways disrupted, ubiC and aroG^D146N overexpressed, the glucose repressor hexR deleted (S6); vanAB deleted to accumulate [[vanillic-acid]]; pcaGH deleted for the lignin route; a p-CA-responsive biosensor driving pobA, vanAB^opt and hcnK (KT17) (§3.1, p. 2; §4.1, p. 6; §4.4, pp. 6-7; §7, p. 10; Table 2, p. 3) |
| Products | [[protocatechuic-acid]] (21.7 g/L with added aromatic amino acids; 12.7 g/L from mixed p-CA and FA; 6.73 mg/L from depolymerized lignin), [[4-hydroxybenzoic-acid]] (1.7 g/L), [[vanillic-acid]] (>95 % yield from ferulic acid), [[gallic-acid]] (from crude glycerol, no titer given). Titres in Quantitative Data |
| Approach combination | delete what consumes the precursor or the product, overexpress the rate-limiting step with a feedback-resistant allele, then — in the authors' own work — hand control of the whole branch to a substrate-responsive circuit rather than a constitutive promoter (§3.1, p. 2; §4.1, p. 6; §7, p. 10) |
| Source wording | "*P. putida* KT2440, a nonpathogenic type strain, was selected as the starting strain to engineer 4-HBA production" (§4.1, p. 6); "Recently, *P. putida* KT2440, a robust microbial platform, was engineered to produce GA" (§4.3, p. 6) |
| Classification rationale | `Rational metabolic engineering` for the targeted deletions and overexpressions, `Heterologous expression` for the foreign synthetic operons and the *A. thaliana*- and *Acinetobacter*-derived genes; no evolution, mutagenesis or ML-guided work is reported in this host (unambiguous) |

## Key Details

### Why this host ([[li-2024-phenolic-acids]] §4.1, p. 6)

Fast growth, simple nutrition, easy genetics and low maintenance — and, implicitly, tolerance: it is the
host chosen for the lignin-derived and aromatic feedstocks, which are the toxic ones (§4.2, p. 6;
ingest inference).

### What it is used for

- **Protocatechuic acid** is its main product, by three routes: from glucose with added aromatic amino
  acids (21.7 g/L, but the additives "increased production costs"), from a p-coumaric and ferulic acid
  mixture under the autoregulatory circuit (12.7 g/L in a 5 L reactor), and from depolymerized
  [[lignin]] (6.73 mg/L) (§4.2, p. 6; Table 2, p. 3).
- **Vanillic acid** by subtraction: deleting vanAB stops the host degrading it, giving over 95 % yield
  from ferulic acid (§4.4, pp. 6-7).
- **4-HBA** at 1.7 g/L in strain S6, where the review notes the product's toxicity to the host as the
  reason the record was set in [[corynebacterium-glutamicum]] instead (§4.1, p. 6).
- **Precursor work:** deleting pyruvate kinase gave strain PCA08 a 2.7-fold PCA increase after 72 h in
  shake flasks (§3.1, p. 2).
- As a host that does not use the glucose phosphotransferase system, it needs none of the PTS
  replacement that *E. coli* and *C. glutamicum* do (§3.1, p. 2).

## Variants

| Variant | Mutations or genotype | Parent | Approach | Measured change | Conditions & scale | Source |
|---|---|---|---|---|---|---|
| PCA08 | Δpyk | KT2440 | Rational metabolic engineering | 2.7-fold higher PCA titer | 72 h shake flask | [[li-2024-phenolic-acids]] §3.1, p. 2 |
| PCA07 | ΔpykA | KT2440 | Rational metabolic engineering | not stated | not stated | [[li-2024-phenolic-acids]] §3.1, p. 2 |
| S6 | ΔpheA ΔtrpE ΔhexR ΔpobA; ubiC and aroG^D146N overexpressed | KT2440 | Rational metabolic engineering, Heterologous expression | 1.7 g/L 4-HBA at 18.1 % (mol/mol) | fed-batch, glucose | [[li-2024-phenolic-acids]] §4.1, p. 6; Table 2, p. 3 |
| KT17 | p-CA-responsive biosensor driving pobA, vanAB^opt and hcnK | KT2440 | Rational metabolic engineering, Synthetic biology circuit design | 12.7 g/L PCA from mixed p-CA and FA | 5 L reactor, fed-batch | [[li-2024-phenolic-acids]] §4.2, p. 6; §7, p. 10 |

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Protocatechuic acid titer | 21.7 | g/L | KT2440 | bench | reactor with added aromatic amino acids; DHS route | [[li-2024-phenolic-acids]] §4.2, p. 6 |
| Protocatechuic acid titer, strain KT17 | 12.7 | g/L | KT17 | bench | 5 L reactor; mixed p-CA and FA; autoregulatory circuit | [[li-2024-phenolic-acids]] §4.2, p. 6; §7, p. 10 |
| Protocatechuic acid titer from depolymerized lignin | 6.73 | mg/L | *P. putida* | not stated | fed-batch; ΔpcaGH; yield 17.5 % (w/w) | [[li-2024-phenolic-acids]] Table 2, p. 3 |
| 4-HBA titer, strain S6 | 1.7 | g/L | S6 | not stated | fed-batch, glucose; yield 18.1 % (mol/mol) | [[li-2024-phenolic-acids]] §4.1, p. 6; Table 2, p. 3 |
| Vanillic acid yield from standard ferulic acid; from corn-bran ferulic acid | more than 95; 87 | % | KT2440 ΔvanAB | not stated | batch; no titer printed | [[li-2024-phenolic-acids]] §4.4, pp. 6-7 |
| PCA titer increase from pyruvate kinase deletion | 2.7 | -fold | PCA08 | flask | 72 h shake flask | [[li-2024-phenolic-acids]] §3.1, p. 2 |

## Relationships

- **produces** [[protocatechuic-acid]], [[4-hydroxybenzoic-acid]], [[vanillic-acid]], [[gallic-acid]]
- **uses** [[shikimate-pathway]], [[dynamic-regulation]] (strain KT17)
- **substrate-of** — grows on glucose, glycerol, crude glycerol, [[lignin]]-derived
  [[p-coumaric-acid]] and [[ferulic-acid]]
- **contrasts-with** [[escherichia-coli]] and [[corynebacterium-glutamicum]], which need their glucose
  phosphotransferase system replaced to free phosphoenolpyruvate
- **used-in-process** [[metabolic-engineering]] of aromatics

## Sources

- [[li-2024-phenolic-acids]] (`08 metabolic engineering phenolic acids.pdf`): §3.1, p. 2; §4.1, p. 6;
  §4.2, p. 6; §4.3, p. 6; §4.4, pp. 6-7; §7, p. 10; Table 2, p. 3; Fig. 3, p. 9
