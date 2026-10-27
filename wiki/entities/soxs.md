---
title: "SoxS"
type: entity
category: gene-protein
aliases: ["soxS"]
sources: [yin-2024-dcpf1-glutamicum]
created: 2026-10-27
updated: 2026-10-27
---

# SoxS

**Definition:** A transcription activator of [[escherichia-coli]], used in
[[yin-2024-dcpf1-glutamicum]] as the C-terminal fusion partner of a catalytically dead [[cas12a]].
Of the five activators tested, it is the one strong in both directions, and the component the paper's
whole system is built on (§3.1–§3.2, pp. 4–6; the other four are strong in one direction and weak in
the other; ingest observation).

## Key Details

### Why it was one of the five candidates

Chosen from the literature rather than screened: the five — "transcription factors SigH and Lrp from
*C. glutamicum*, SoxS from *E. coli*, as well as RNA polymerase subunits Sigma and Omega of
*C. glutamicum*" — were picked because "the potential of these candidate activator proteins to
facilitate transcriptional activation has been demonstrated in other organisms such as *E. coli* and
*B. subtilis*" (§3.1, p. 4). SoxS is the one of the five not native to the host (§3.1, p. 4; ingest observation).

### What makes it the one that worked

The five fusions split into two groups, and SoxS belongs to neither
([[yin-2024-dcpf1-glutamicum]] §3.2, p. 7):

- Sigma and Omega: "a robust inhibitory impact and a comparatively modest activation capacity"
  (§3.2, p. 6);
- Lrp and SigH: "a notable activation effect but a relatively weaker inhibition effect" (§3.2, p. 6);
- **SoxS: "Surprisingly, the fusion dCpf1-SoxS exhibited noteworthy activation and inhibition effects,
  rendering it capable of facilitating effective bifunctional regulation in *C. glutamicum*."**

In numbers: GFP activation 1.41-fold and *gfp* transcript 1.42-fold, with *rfp* transcript down to
0.24× natural expression in the same cell (§3.1, p. 4; §3.2, p. 7). dCpf1-SigH activates slightly
better at the transcript level (1.46×) but represses poorly; dCpf1-Omega represses three times harder
(0.08×) but barely activates. **The value of SoxS is that neither of its two numbers is the best one
in the table, and no other fusion is good at both** (ingest observation, from the five rows of the
Variants table on [[cas12a]]).

### Mechanism, as the paper states it

The explanation offered is RNA-polymerase recruitment: bound upstream of the transcription start site,
the fusion "will show a good activation effect on the transcriptional activation of downstream genes
by recruiting RNAP"; bound in a coding region it creates "a steric hindrance that prevents other
DNA-binding proteins from promoting gene expression" (§3.2, p. 7). The repression half is a property of
dCpf1, not of SoxS — which is why fusing the wrong activator *weakens* repression (§3.2, p. 6).

### What is not established

- No structure, binding affinity or stoichiometry is reported, and no SoxS variant is tested
  ([[yin-2024-dcpf1-glutamicum]] §3.1–§3.2, pp. 4–6; ingest observation).
- Whether a native *C. glutamicum* activator could be made to work as well is left open; the paper's
  own suggestion is to look further — "further investigation is warranted to screen more efficient
  dCpf1 fusion transcription factors" (§3.1, p. 5).
- Its native role in *E. coli* — the superoxide response regulon — is not mentioned anywhere in the
  source (ingest observation).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| GFP activation as a dCpf1 fusion | 1.41 | -fold vs control | *C. glutamicum* ATCC 13032::*rfp*::*gfp* with pcrRNA-*gfp* (G3) | microplate | LBG + 1 mM IPTG, 30 °C, 200 rpm, 24 h; 490/530 nm per OD₅₆₂ | [[yin-2024-dcpf1-glutamicum]] §3.1, p. 4 |
| *gfp* transcript as a dCpf1 fusion | 1.42 | -fold vs natural expression | as above | in vitro | RT-qPCR, 16S rRNA internal reference | [[yin-2024-dcpf1-glutamicum]] §3.2, p. 7 |
| *rfp* transcript under the same fusion | 0.24 | × natural expression | as above, with pcrRNA-*rfp* | in vitro | RT-qPCR, 16S rRNA internal reference | [[yin-2024-dcpf1-glutamicum]] §3.2, p. 7 |
| Coding-sequence length amplified from the *E. coli* genome | 324 | bp | *E. coli* MG1655 | in vitro | PCR, for fusion to dCpf1 via a GGGGS linker | [[yin-2024-dcpf1-glutamicum]] Fig. 1a, p. 4 |

## Relationships

- **part-of** [[cas12a]]'s dCpf1-SoxS fusion
- **used-in-process** [[crispr-transcriptional-regulation]]
- **expressed-in** [[corynebacterium-glutamicum]] (heterologously, from plasmid pdCpf1-SoxS)
- **produced-by** [[escherichia-coli]] natively; amplified from the MG1655 genome here
- **improves** the activation half of CRISPR transcriptional regulation

## Sources

- [[yin-2024-dcpf1-glutamicum]] (`16 rewiring metabolic flux crispr.pdf`): §2.2. Plasmid Construction, p. 3; §3.1. Construction and Evaluation of the CRISPRa System…, pp. 4–6; §3.2. Development of the CRISPR/dCpf1-Based Bifunctional Regulation System…, pp. 6–7; Table 1, p. 2; Figs 1–2, pp. 4–5
