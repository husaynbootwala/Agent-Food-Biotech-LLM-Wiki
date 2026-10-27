---
title: "Cas12a (Cpf1)"
type: entity
category: enzyme
aliases: ["Cpf1", "Cas12a", "dCpf1", "dCas12a", "CRISPR/Cpf1"]
sources: [yin-2024-dcpf1-glutamicum]
engineering_approach: [Rational design]
created: 2026-10-27
updated: 2026-10-27
---

# Cas12a (Cpf1)

**Definition:** "a novel class 2 type II effector protein" of CRISPR systems that "possesses both
DNase and RNase activities, allowing it to process pre-crRNA arrays into mature crRNAs independently
and uses crRNA alone as a guide rather than tracrRNA" ([[yin-2024-dcpf1-glutamicum]] §1, p. 1). Its
catalytically dead form, dCpf1, is the scaffold for [[crispr-transcriptional-regulation]].

## Profile

| Field | Value |
|---|---|
| EC number | not stated. It is a nuclease, but no source on this page assigns an EC number |
| Source organism | not stated in [[yin-2024-dcpf1-glutamicum]]; the Cas9 it is contrasted with is credited to *Streptococcus pyogenes* (§1, p. 1) |
| Mutations | **D917A and E1006A in the RuvC domain**, which give dCpf1: "By inactivating specific domains of Cpf1, such as D917A and E1006A in the RuvC domain, the Cpf1 mutant (dCpf1) loses the ability to cut DNA" and "it retains its capability to bind target DNA with the guidance of crRNAs" (§1, p. 1). Five C-terminal fusions were then built on dCpf1; see Variants |
| Screening or selection method | none in the usual sense: five activator candidates were chosen rationally — "transcription factors SigH and Lrp from *C. glutamicum*, SoxS from *E. coli*, as well as RNA polymerase subunits Sigma and Omega of *C. glutamicum*", picked because "the potential of these candidate activator proteins to facilitate transcriptional activation has been demonstrated in other organisms such as *E. coli* and *B. subtilis*" (§3.1, p. 4) — and all five were built and assayed |
| Library size | 5 fusions, plus unmodified dCpf1 as the control. Not a library (ingest observation) |
| Rounds | one. No iteration is reported |
| Measured improvements | activation, as GFP per OD₅₆₂ against the control: dCpf1-SigH 1.36-fold, dCpf1-SoxS 1.41-fold; at the transcript level dCpf1-Lrp 1.07-, dCpf1-SigH 1.46-, dCpf1-SoxS 1.42-fold. Repression, as *rfp* transcript remaining: dCpf1-Sigma 0.21×, dCpf1-Omega 0.08×, dCpf1-SoxS 0.24× ([[yin-2024-dcpf1-glutamicum]] §3.1, p. 4; §3.2, p. 7) |
| Approach combination | `Rational design` only: a known inactivating double mutation, then a C-terminal fusion through a GGGGS linker (encoded GGTGGCGGTGGAAGC) to five pre-selected activators, each tested individually in a dual-reporter strain before one was carried forward (§2.2, p. 3; §3.1, p. 4) |
| Source wording | "Cpf1 possesses both DNase and RNase activities"; "the direct repeat sequence of Cpf1 crRNA(∼20 nt) is much shorter than the handle sequence of Cas9 crRNA (∼60 nt), which makes synthesis and assembly of the Cpf1 crRNA array cheaper and easier" ([[yin-2024-dcpf1-glutamicum]] §1, p. 1) |
| Classification rationale | `Rational design`: every change is a designed, hypothesis-driven edit — a published inactivating mutation pair and five named fusion partners chosen from the literature — with no randomisation, no selection pressure and no model in the loop (unambiguous). Filed as an `enzyme` rather than an engineering method because the page is about the protein and its variants; the method built on it is [[crispr-transcriptional-regulation]] (ingest inference) |

## Key Details

### Why Cpf1 rather than Cas9 ([[yin-2024-dcpf1-glutamicum]] §1, p. 1)

Two reasons are given, and both are about the guide RNA rather than the protein:

- **It processes its own arrays.** Cpf1's RNase activity lets it "process pre-crRNA arrays into mature
  crRNAs independently" — so one transcript can carry guides for several genes. That is what makes the
  nine-target strain of §3.3 possible with a single crRNA plasmid (ingest inference, from the array
  construction in Table 1 against the stated RNase activity).
- **Its guides are cheaper.** "the direct repeat sequence of Cpf1 crRNA(∼20 nt) is much shorter than
  the handle sequence of Cas9 crRNA (∼60 nt)", and it needs no tracrRNA.

Against this, the source treats [[crispr-cas9]] as the incumbent: "Among the various CRISPR systems,
Cas9 is the most commonly used effector protein", and dCas9 — Cas9 with D10A and H840A — is the basis
of the CRISPRi systems the paper is improving on (§1, p. 2).

### The fusion is the engineering ([[yin-2024-dcpf1-glutamicum]] §3.1–§3.2, pp. 4–7)

- All five fusions repress, but **three of them repress worse than bare dCpf1**: "after fusing the
  dCpf1 protein with Sigma, Lrp, and SigH transcription activators, the resulting fusions were less
  effective in weakening the target gene than the unmodified dCpf1 protein", which the authors
  attribute to "the influence of transcription factor recruitment on the inhibition of RNA polymerase"
  (§3.2, p. 6). Fusing an activator is not free.
- The activation and repression strengths trade off across the five: "The fusion of dCpf1 with Sigma
  and Omega exhibited a robust inhibitory impact and a comparatively modest activation capacity.
  Conversely, dCpf1 fused with Lrp and SigH demonstrated a notable activation effect but a relatively
  weaker inhibition effect" (§3.2, p. 6).
- **[[soxs]] is the exception**, and the paper says so with some surprise: "Surprisingly, the fusion
  dCpf1-SoxS exhibited noteworthy activation and inhibition effects, rendering it capable of
  facilitating effective bifunctional regulation" (§3.2, p. 6).
- One fusion separates transcript from protein: dCpf1-Lrp "exhibits a notable upregulation in
  transcriptional activity with a diminished fluorescence intensity, which suggests that the
  translation process may exert an influence on these outcomes" (§3.1, p. 4). It is the one place the
  paper's two readouts disagree.

### What the protein does not do here

- No structure, no kinetics, no EC number, no expression yield and no stability measurement is reported
  for Cpf1 or any fusion; the protein is characterised only by what it does to two reporter genes
  (ingest observation).
- Off-target binding is not assessed anywhere in the source (ingest observation).

## Variants

| Variant | Mutations or genotype | Parent | Approach | Measured change | Conditions & scale | Source |
|---|---|---|---|---|---|---|
| dCpf1 | D917A, E1006A in the RuvC domain | Cpf1 (Cas12a) | Rational design | loses DNA cleavage, retains crRNA-guided DNA binding; used as the repression control throughout | *C. glutamicum* ATCC 13032::*rfp*::*gfp*; microplate | [[yin-2024-dcpf1-glutamicum]] §1, p. 2; §3.2, p. 6 |
| dCpf1-Sigma | RNA polymerase σ subunit of *C. glutamicum* fused at the C-terminus through a GGGGS linker | dCpf1 | Rational design | strong repression (*rfp* to 0.21× natural); modest activation | LBG + 1 mM IPTG, 30 °C, 200 rpm, 24 h; microplate | [[yin-2024-dcpf1-glutamicum]] §3.2, p. 7 |
| dCpf1-Omega | RNA polymerase ω subunit of *C. glutamicum*, same linker | dCpf1 | Rational design | strongest repression of the five (*rfp* to 0.08× natural); modest activation | as above | [[yin-2024-dcpf1-glutamicum]] §3.2, p. 7 |
| dCpf1-Lrp | Lrp transcription factor of *C. glutamicum*, same linker | dCpf1 | Rational design | *gfp* transcript 1.07-fold, but fluorescence below the control; weak repression | as above | [[yin-2024-dcpf1-glutamicum]] §3.1, p. 4; §3.2, p. 7 |
| dCpf1-SigH | SigH transcription factor of *C. glutamicum*, same linker | dCpf1 | Rational design | GFP 1.36-fold, *gfp* transcript 1.46-fold; weak repression | as above | [[yin-2024-dcpf1-glutamicum]] §3.1, p. 4; §3.2, p. 7 |
| dCpf1-SoxS | [[soxs]] of *E. coli*, same linker | dCpf1 | Rational design | GFP 1.41-fold and *gfp* transcript 1.42-fold **with** *rfp* down to 0.24× natural — the only fusion strong in both directions, and the one carried into every pathway experiment | as above | [[yin-2024-dcpf1-glutamicum]] §3.1, p. 4; §3.2, p. 7 |

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| GFP activation by dCpf1-SigH | 1.36 | -fold vs control | *C. glutamicum* ATCC 13032::*rfp*::*gfp* with pcrRNA-*gfp* (G3) | microplate | LBG + 1 mM IPTG, 30 °C, 200 rpm, 24 h; 490/530 nm per OD₅₆₂ | [[yin-2024-dcpf1-glutamicum]] §3.1, p. 4 |
| GFP activation by dCpf1-SoxS | 1.41 | -fold vs control | as above | microplate | as above | [[yin-2024-dcpf1-glutamicum]] §3.1, p. 4 |
| *gfp* transcript by dCpf1-Lrp; -SigH; -SoxS | 1.07; 1.46; 1.42 | -fold vs natural expression | as above | in vitro | RT-qPCR, 16S rRNA internal reference | [[yin-2024-dcpf1-glutamicum]] §3.2, p. 7 |
| *rfp* transcript under dCpf1-Sigma; -Omega; -SoxS | 0.21; 0.08; 0.24 | × natural expression | as above, with pcrRNA-*rfp* | in vitro | RT-qPCR, 16S rRNA internal reference | [[yin-2024-dcpf1-glutamicum]] §3.2, p. 7 |
| Cpf1 crRNA direct repeat length | ~20 | nt | n/a (property of the protein's guide) | not stated | given in contrast with the ~60 nt Cas9 crRNA handle | [[yin-2024-dcpf1-glutamicum]] §1, p. 2 |

## Relationships

- **used-in-process** [[crispr-transcriptional-regulation]]
- **contrasts-with** [[crispr-cas9]] (shorter guide, self-processing crRNA arrays, no tracrRNA)
- **expressed-in** [[corynebacterium-glutamicum]] (from plasmid pdCpf1-07 and its fusion derivatives)
- **engineered-from** Cpf1 by the D917A/E1006A pair, then by C-terminal fusion
- **uses** [[soxs]] as the fusion partner that works in both directions
- **used-in-process** the production of [[shikimic-acid]] and [[l-serine]] in [[yin-2024-dcpf1-glutamicum]]

## Sources

- [[yin-2024-dcpf1-glutamicum]] (`16 rewiring metabolic flux crispr.pdf`): §1. INTRODUCTION, p. 2; §2.2. Plasmid Construction, p. 3; §3.1. Construction and Evaluation of the CRISPRa System…, pp. 4–6; §3.2. Development of the CRISPR/dCpf1-Based Bifunctional Regulation System…, pp. 6–7; Table 1, p. 2; Figs 1–2, pp. 4–5
