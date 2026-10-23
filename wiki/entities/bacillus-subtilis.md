---
title: "Bacillus subtilis"
type: entity
category: organism-strain
aliases: ["B. subtilis"]
sources: [wu-2026-food-enzymes, guo-2026-milk-proteins]
engineering_approach: [Heterologous expression, CRISPR/genome editing]
created: 2026-10-16
updated: 2026-10-23
---

# Bacillus subtilis

**Definition:** A bacterial production host for food enzymes, named by the review as an industrial microbial
cell factory and as one of the well-characterised heterologous hosts used for food-engineering enzymes
([[wu-2026-food-enzymes]] §4.1, p. 12; §5.2, p. 13).

## Profile

| Field | Value |
|---|---|
| Species | *Bacillus subtilis* ([[wu-2026-food-enzymes]] §4.1, p. 12; [[guo-2026-milk-proteins]] §3.1, p. 8) |
| Food role | production host (microbial cell factory) for heterologously expressed food enzymes ([[wu-2026-food-enzymes]] §5.2, p. 13); "another classic prokaryotic host for recombinant-protein expression" and the lower-titer casein and α-lactalbumin chassis of the milk protein review, and the donor of the Ser/Thr kinases used in [[escherichia-coli]] ([[guo-2026-milk-proteins]] §3.1, p. 8; Table 1, p. 11; §5.1, pp. 13–14) |
| Parent strain | not stated in [[wu-2026-food-enzymes]] (§5.2, p. 13). [[guo-2026-milk-proteins]] names no parent either; one Table 1 row rests on "Genome-reduced *Bacillus* strains", with the designation appearing only in the reference title (Table 1, p. 11; reference list, p. 21). See Variants |
| Genetic modifications | not stated in [[wu-2026-food-enzymes]], which refers to the species generically (§5.2, p. 13). In [[guo-2026-milk-proteins]]: expression cassettes under the strong constitutive P43 and Pveg or the inducible PxylA and Pspac promoters, a tightly controlled T7-BOOST system, stable integration at neutral sites by double crossover, and CRISPR/Cas9 for multisite integration or gene-dose amplification at single loci; genome reduction in one cited strain (§3.1, p. 8; Table 1, p. 11) |
| Products | food enzymes, none named ([[wu-2026-food-enzymes]] §5.2, p. 13); bovine [[alpha-s1-casein]] at 56.9 mg/L, human αs1-casein (expression level cell left blank) and human [[alpha-lactalbumin]] at 122.04 µg/mL ([[guo-2026-milk-proteins]] Table 1, p. 11); the kinases PrkD and YabT as donor genes for use in another host (§5.1, pp. 13–14) |
| Approach combination | design-side in [[wu-2026-food-enzymes]]: inverse folding models conditioned on the host's translational machinery and codon usage bias, with signal peptides designed for Sec or Tat translocation (§4.1, p. 12). Host-side in [[guo-2026-milk-proteins]]: promoter and secretion-system choice, genomic integration or dose amplification, and in one case a genome-reduced background, with fed-batch fermentation supplying the scale (§3.1, p. 8; Table 1, p. 11) |
| Source wording | "most food-engineering enzymes are expressed in well-characterized heterologous hosts, such as *Bacillus subtilis* and *Pichia pastoris*" ([[wu-2026-food-enzymes]] §5.2, p. 13); "Genome-reduced Bacillus strains enable recombinant-protein production"; "Bacterial titers trail yeast systems substantially" ([[guo-2026-milk-proteins]] Table 1, p. 11) |
| Classification rationale | `Heterologous expression` covers both sources: the organism is a host for foreign enzymes ([[wu-2026-food-enzymes]] §5.2, p. 13) and foreign milk proteins ([[guo-2026-milk-proteins]] Table 1, p. 11). `CRISPR/genome editing` is added because [[guo-2026-milk-proteins]] gives CRISPR/Cas9 multisite integration and gene-dose amplification as part of this host's standard toolkit (§3.1, p. 8), though no Table 1 titer is attributed to a specific edit (ingest inference) |
| Sources reviewed | [[wu-2026-food-enzymes]], [[guo-2026-milk-proteins]] |

## Key Details

### In [[wu-2026-food-enzymes]] (§4.1, p. 12; §5.2, p. 13)

- Secretion design is host-specific: for extracellular secretion, PLMs such as those underlying SignalP 6.0
  support the design of signal peptides compatible with Sec or Tat translocation pathways (§4.1, p. 12).
- As a prokaryotic host it constrains post-translational modification: generative pipelines may avoid
  N-linked glycosylation motifs when expressing eukaryotic enzymes in prokaryotes (§4.1, p. 12).
- Regulatory requirement: whole-genome sequencing must confirm the absence of functional antibiotic
  resistance genes or potentially toxic gene clusters (§5.2, p. 13).
- A prediction model for xylanase activity in strains of *Bacillus subtilis* is cited in the reference list,
  though the body text mentions only the model and not the organism (Table 2, p. 5; ingest observation).


### In [[guo-2026-milk-proteins]] (§3.1, p. 8; §5.1, pp. 13–14; Table 1, p. 11)

- A second source, which adds the secretion and codon arguments for this host: it "possesses a
  well-developed Sec/Tat secretion system, enabling it to naturally secrete foreign proteins", and it
  "does not exhibit significant codon usage bias, with a relatively balanced codon distribution and a
  wide coverage of corresponding tRNA types and abundances", so it tolerates non-optimal codons and
  depends less on [[codon-optimization]] (§3.1, p. 8).
- Expression control as given here: strong constitutive promoters (P43, Pveg) with inducible ones
  (PxylA, Pspac); stable genomic integration at neutral sites by double crossover, and CRISPR/Cas9 for
  multisite integration or gene-dose amplification (§3.1, p. 8). See [[crispr-cas9]].
- Its kinases are what make the casein phosphorylation result possible in another host: PrkD and YabT
  were coexpressed in [[escherichia-coli]] to reconstitute αs1-casein phosphorylation (§5.1, pp. 13–14).
- In Table 1 it is the lower-titer casein chassis — 56.9 mg/L of bovine αs1-casein in 12-L fed-batch
  from a genome-reduced strain — and the host of a 122.04 µg/mL α-lactalbumin result for which the
  review's verdict is that "Bacterial titers trail yeast systems substantially" (Table 1, p. 11).

## Variants

| Variant | Mutations or genotype | Parent | Approach | Measured change | Conditions & scale | Source |
|---|---|---|---|---|---|---|
| Genome-reduced *Bacillus subtilis* strain IIG-Bs-20-5-1 (designation printed only in the reference title) | genome-reduced; the extent of the reduction is not stated | not stated | Heterologous expression in a genome-reduced background | 56.9 mg/L bovine αs1-casein; ζ-potential and particle-size distribution "closely matched native" | 12-L fed-batch fermentation; bench; no temperature, pH, medium or time stated | [[guo-2026-milk-proteins]] Table 1, p. 11; reference list, p. 21 |

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Titer of bovine αs1-casein | 56.9 | mg/L | *Bacillus subtilis*, genome-reduced strain | bench | 12-L fed-batch fermentation; no other conditions stated | [[guo-2026-milk-proteins]] Table 1, p. 11 |
| Titer of human α-lactalbumin | 122.04 | µg/mL | *Bacillus subtilis*; strain not stated | not stated | promoter and signal-peptide screening; no vessel or other conditions stated | [[guo-2026-milk-proteins]] Table 1, p. 11 |

## Relationships

- **is-a** bacterial production host — see [[production-strain-safety]]
- **produces** heterologously expressed food enzymes
- **contrasts-with** [[komagataella-phaffii]] (prokaryotic versus eukaryotic host constraints)
- **regulated-by** [[efsa]] guidelines on production strains

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §4.1, p. 12; §5.2, p. 13;
  Table 2, p. 5; Fig. 8, p. 13
- [[guo-2026-milk-proteins]] (`rational design milk proteins.pdf`): §3.1, p. 8; §5.1, pp. 13–14; Table 1, p. 11
