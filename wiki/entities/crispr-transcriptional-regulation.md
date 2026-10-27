---
title: "CRISPR transcriptional regulation"
type: entity
category: engineering-method
aliases: ["CRISPRi", "CRISPRa", "CRISPR interference", "CRISPR activation", "dCas9", "bifunctional regulation system"]
sources: [yin-2024-dcpf1-glutamicum]
created: 2026-10-27
updated: 2026-10-27
---

# CRISPR transcriptional regulation

**Definition:** Using a catalytically dead CRISPR nuclease as a programmable DNA-binding protein to
turn transcription down (CRISPRi) or up (CRISPRa) without changing the genome. The dead enzyme "loses
the ability to cut DNA" but "retains its capability to bind target DNA with the guidance of crRNAs,
making it suitable for transcriptional regulation and gene interference"
([[yin-2024-dcpf1-glutamicum]] §1, p. 1).

## Key Details

### The one thing that decides repression or activation is where the guide binds

This is the finding that makes the method a dial rather than a switch
([[yin-2024-dcpf1-glutamicum]] §3.2, pp. 5–7; Fig. 2a):

- **Inside the coding region → repression.** "The fusion dCpf1-SoxS binds to the target genomic DNA
  sequence, creating a steric hindrance that prevents other DNA-binding proteins from promoting gene
  expression" (§3.2, p. 7).
- **Upstream of the transcription start site → activation.** "While it binds to the position of 61−132
  bp upstream of the TSS, it will show a good activation effect on the transcriptional activation of
  downstream genes by recruiting RNAP" (§3.2, p. 7).
- **The same protein does both at once, in the same cell.** With a crRNA array carrying one guide
  against the *rfp* coding region and one against −91 of the *gfp* promoter, "this led to the
  simultaneous occurrence of repression in the expression of RFP and activation in the transcription
  of GFP" (§3.2, p. 6).

### The binding site is not monotonic

Six crRNA positions were tested from −66 to −132 bp. **−91 was best** and **−72 was indistinguishable
from the control**, which the authors read as a periodicity: "the intensity of GFP expression at the
crRNA sites positioned at −72 relative to the TSS appeared to be comparable to that of the control
group; it is plausible that the binding site efficiency of CRISPRa exhibits periodic fluctuations"
(§3.1, p. 5; Fig. 1d). A site has to be found empirically, not calculated.

### Activation is the weaker half, and the paper says so

- Activation tops out at **1.41-fold** on a reporter and repression at **0.08×** natural expression
  (the extremes of the five fusions tested; ingest observation) (§3.1, p. 4; §3.2, p. 7). Stated as fold
  changes those are 1.41× up against 12.5× down, so repression is roughly ten times the larger effect
  (1 ÷ 0.08 against 1.41; ingest observation).
- "due to the selection of transcriptional activators and the limited adaptability of targeted binding
  sites, the enhancement of transcriptional activation can be further optimized" (§3.1, p. 5). Two
  alternatives are named but not tried: recruiting activators "through molecular linkage mechanisms,
  such as VPR, SunTag, and SAM", and fusing several transcription factors at once (§3.1, p. 5).

### Why it is offered in place of knockout and overexpression

The argument is about side effects, not convenience
([[yin-2024-dcpf1-glutamicum]] §1, p. 1; §3.3, p. 7):

- "the traditional optimization of target gene expression levels through gene knockouts and
  overexpression is time-consuming and labor-intensive" (§1, p. 1);
- "the conventional gene knockout strategy invariably results in the imbalance of intracellular
  metabolic flux, thereby detrimentally impacting the growth of strains and the conversion of
  fermentation substrates" (§3.3, p. 7);
- and the evidence offered for the alternative is the L-serine case, where a 6.73-fold increase came
  and, the source says, "did not significantly affect the growth and glucose consumption of the
  strain" (§3.4, p. 8) —
  though that claim rests on Figure S4a,b, which is not in `raw/`
  ([[extracted/yin-2024-dcpf1-glutamicum/gaps.md|gaps]] item 1).

The paper does not claim the method replaces knockout, and proposes combining them: "the integration
of this system can be synergistically employed in conjunction with the conventional approach of gene
knockout" (§3.3, p. 7).

### Where it stood before this source

- CRISPRi in *C. glutamicum* existed and was unidirectional: "the transcriptional regulations were
  unidirectional, lacking the ability to precisely control regulation" (§3.2, p. 7).
- CRISPRa had been "successfully applied in Escherichia coli and yeast" ([[escherichia-coli]]) and "utilized in
  [[bacillus-subtilis]]", where its effectiveness "in synthesis pathways of *N*-acetylglucosamine and
  acetoin has been verified" (§1, p. 1) — but, the paper states, "CRISPRa has been widely used in
  eukaryotes, but applications in bacterial systems have remained limited" (§3.1, p. 5).
- The gap this source fills is stated twice: "the simultaneous utilization of CRISPRi and CRISPRa for
  bidirectional gene regulation in *C. glutamicum* remains unreported" (§1, p. 1), and "The CRISPRa
  system was constructed in *C. glutamicum* and the precise activation of target genes was achieved for
  the first time" (§3.1, p. 5).

### What it achieved on a pathway

Ten targets regulated in one strain for [[shikimic-acid]] (27-fold) and six for [[l-serine]]
(10-fold) ([[yin-2024-dcpf1-glutamicum]] §3.3, p. 7; §3.4, p. 8), with the strain genotypes on
[[yin-2024-dcpf1-glutamicum]] and [[corynebacterium-glutamicum]]. **No absolute titer is reported for either**
([[extracted/yin-2024-dcpf1-glutamicum/gaps.md|gaps]] item 2), so the method's effect on this page is
recorded as fold change only.

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Best crRNA binding position for activation | −91 | bp upstream of the TSS | *C. glutamicum* ATCC 13032::*rfp*::*gfp* | microplate | six positions tested, −66 to −132; dCpf1-SoxS; LBG + 1 mM IPTG, 30 °C, 200 rpm, 24 h | [[yin-2024-dcpf1-glutamicum]] §3.1, p. 5; Fig. 1d, p. 4 |
| Window over which activation is reported to work | 61–132 | bp upstream of the TSS | as above | microplate | as printed in the text and the Fig. 1 caption; the axis of Fig. 1d reads −66 as its shortest | [[yin-2024-dcpf1-glutamicum]] §3.2, p. 7 |
| Strongest activation achieved | 1.41 | -fold vs control | as above | microplate | dCpf1-SoxS, GFP per OD₅₆₂ | [[yin-2024-dcpf1-glutamicum]] §3.1, p. 4 |
| Strongest repression achieved | 0.08 | × natural expression | as above, with pcrRNA-*rfp* | in vitro | dCpf1-Omega, *rfp* transcript by RT-qPCR | [[yin-2024-dcpf1-glutamicum]] §3.2, p. 7 |
| Targets regulated simultaneously in one strain | 10 | genes (4 repressed, 6 activated) | *C. glutamicum* SYY-17 | flask | one crRNA array plus plasmid-borne *aroG*^S180^ | [[yin-2024-dcpf1-glutamicum]] §3.3, p. 8 |

## Relationships

- **uses** [[cas12a]] in its dead form, dCpf1, as the DNA-binding scaffold
- **uses** [[soxs]] as the fused activator
- **contrasts-with** [[crispr-cas9]] (editing the genome against regulating transcription on it)
- **used-in-process** [[metabolic-engineering]] of [[corynebacterium-glutamicum]]
- **improves** the production of [[shikimic-acid]] and [[l-serine]]
- **introduced-in** [[yin-2024-dcpf1-glutamicum]] (the bifunctional form; CRISPRi and CRISPRa separately predate it)

## Sources

- [[yin-2024-dcpf1-glutamicum]] (`16 rewiring metabolic flux crispr.pdf`): §1. INTRODUCTION, p. 1; §3.1. Construction and Evaluation of the CRISPRa System…, pp. 4–6; §3.2. Development of the CRISPR/dCpf1-Based Bifunctional Regulation System…, pp. 5–7; §3.3, p. 7; §3.4, p. 9; Figs 1–2, pp. 4–5
