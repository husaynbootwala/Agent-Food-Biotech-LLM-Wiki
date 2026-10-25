---
title: "Bacillus subtilis"
type: entity
category: organism-strain
aliases: ["B. subtilis"]
sources: [wu-2026-food-enzymes, guo-2026-milk-proteins, lu-2026-microbial-proteins]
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
| Food role | production host for heterologously expressed food enzymes ([[wu-2026-food-enzymes]] §5.2, p. 13); "another classic prokaryotic host for recombinant-protein expression", the lower-titer casein and α-lactalbumin chassis, and the donor of the Ser/Thr kinases used in [[escherichia-coli]] ([[guo-2026-milk-proteins]] §3.1, p. 8; Table 1, p. 11; §5.1, pp. 13–14); in [[lu-2026-microbial-proteins]] a GRAS-certified food host "with efficient protein secretion and absence of endotoxins", carrying the review's best umami-peptide and one of its amylase results (§2.2.2, p. 9; §2.5.2, p. 11; §3.2, p. 13) |
| Parent strain | not stated in [[wu-2026-food-enzymes]] (§5.2, p. 13). [[guo-2026-milk-proteins]] names no parent either; one Table 1 row rests on "Genome-reduced *Bacillus* strains", with the designation appearing only in the reference title (Table 1, p. 11; reference list, p. 21). See Variants |
| Genetic modifications | not stated in [[wu-2026-food-enzymes]] (§5.2, p. 13). In [[guo-2026-milk-proteins]]: P43, Pveg, PxylA and Pspac cassettes, a T7-BOOST system, integration at neutral sites by double crossover, CRISPR/Cas9 multisite integration and gene-dose amplification, and genome reduction in one strain (§3.1, p. 8; Table 1, p. 11). [[lu-2026-microbial-proteins]] adds a self-inducible PsrfA promoter driving multicopy expression, and [[crispr-cas9]] genomic integration of the native PPIase chaperone (§2.2.2, p. 9; §2.5.2, p. 11) |
| Products | food enzymes, none named ([[wu-2026-food-enzymes]] §5.2, p. 13); bovine and human [[alpha-s1-casein]] and human [[alpha-lactalbumin]] ([[guo-2026-milk-proteins]] Table 1, p. 11); the kinases PrkD and YabT as donor genes (§5.1, pp. 13–14); and, in [[lu-2026-microbial-proteins]], [[beefy-meaty-peptide]] at 3160 mg/L, *Pyrococcus furiosus* [[alpha-amylase]] at 3806.7 U/mL and bovine αS1-casein at 56.9 mg/L from a genome-reduced strain (Table 1, pp. 6–7). Titres in Quantitative Data |
| Approach combination | design-side in [[wu-2026-food-enzymes]]: inverse folding conditioned on host codon usage, signal peptides designed for Sec or Tat translocation (§4.1, p. 12). Host-side in [[guo-2026-milk-proteins]]: promoter and secretion-system choice, genomic integration or dose amplification, a genome-reduced background, fed-batch for scale (§3.1, p. 8; Table 1, p. 11). In [[lu-2026-microbial-proteins]] two further combinations: a self-inducible promoter with multicopy expression and fed-batch for the umami peptide, and chaperone coexpression plus a post-culture heat treatment (90 °C, 15 min) that exploits the target enzyme's hyperthermophilic origin (§2.2.2, p. 9; §2.5.2, p. 11) |
| Source wording | "most food-engineering enzymes are expressed in well-characterized heterologous hosts, such as *Bacillus subtilis* and *Pichia pastoris*" ([[wu-2026-food-enzymes]] §5.2, p. 13); "Genome-reduced Bacillus strains enable recombinant-protein production"; "Bacterial titers trail yeast systems substantially" ([[guo-2026-milk-proteins]] Table 1, p. 11); "For food-grade production, GRAS-certified *B. subtilis* presents an attractive alternative with efficient protein secretion and absence of endotoxins" ([[lu-2026-microbial-proteins]] §3.2, p. 13) |
| Classification rationale | `Heterologous expression` covers both sources: the organism is a host for foreign enzymes ([[wu-2026-food-enzymes]] §5.2, p. 13) and foreign milk proteins ([[guo-2026-milk-proteins]] Table 1, p. 11). `CRISPR/genome editing` is added because [[guo-2026-milk-proteins]] gives CRISPR/Cas9 multisite integration and gene-dose amplification as part of this host's standard toolkit (§3.1, p. 8), though no Table 1 titer is attributed to a specific edit (ingest inference) |
| Sources reviewed | [[wu-2026-food-enzymes]], [[guo-2026-milk-proteins]], [[lu-2026-microbial-proteins]] |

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

### In [[lu-2026-microbial-proteins]] (§2.2.2, p. 9; §2.3.1, p. 9; §2.5.2, p. 11; §3.2, p. 13; §4.3, p. 19)

- **Why it is chosen:** "For food-grade production, GRAS-certified *B. subtilis* presents an
  attractive alternative with efficient protein secretion and absence of endotoxins" (§3.2, p. 13).
  It is listed with [[saccharomyces-cerevisiae]] and [[kluyveromyces-marxianus]] among the
  "GRAS-certified strains… preferred for food applications" (§3.2, p. 15). See [[gras]].
- **Its best result in this review is the umami peptide:** "a self-inducible PsrfA promoter enabled
  multicopy expression of the beefy–meaty peptide with 3160 mg/L in fed-batch fermentation", and the
  class summary reads "*B. subtilis* achieved exceptional titers for umami peptides (3160 mg/L…)"
  (§2.2.2, p. 9). See [[beefy-meaty-peptide]], [[multicopy-integration]].
- **The amylase case pairs chaperone work with a heat step:** "Coexpression of the native chaperone
  peptidyl–prolyl cis–trans isomerase via… (CRISPR/Cas9) genomic integration, combined with culture
  heat treatment (90°C for 15 min) and fermentation optimization, yielded a soluble activity of
  3806.7 U/mL" (§2.5.2, p. 11). See [[alpha-amylase]], [[chaperone-coexpression]].
- **Caseins remain its weak point,** which agrees with [[guo-2026-milk-proteins]]: 56.9 mg/L bovine
  αS1-casein from a genome-reduced strain under high-cell-density fed-batch, against 1130 mg/L for
  the same protein in [[escherichia-coli]] (§2.3.1, p. 9; Table 1, p. 6). Both reviews report the
  same Biermann et al. 2025 result.
- **As a hazard rather than a host:** the species also appears in the spoilage comparison, where
  *B. subtilis*, [[listeria-monocytogenes]], *Salmonella enterica* and *Paenibacillus* grew faster in
  plant-based beverages than in bovine milk at 8 °C and 20 °C (§4.3, p. 19).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Titer of beefy–meaty peptide | 3160 | mg/L | *Bacillus subtilis*; strain not stated | not stated | self-inducible PsrfA promoter; multicopy expression; fed-batch fermentation | [[lu-2026-microbial-proteins]] §2.2.2, p. 9; Table 1, p. 6 |
| Soluble activity of *Pyrococcus furiosus* α-amylase | 3806.7 | U/mL | *Bacillus subtilis*; strain not stated | not stated | PPIase coexpressed via CRISPR/Cas9 integration; heat treatment 90 °C, 15 min; unit not defined | [[lu-2026-microbial-proteins]] §2.5.2, p. 11; Table 1, p. 7 |
| Titer of bovine αS1-casein | 56.9 | mg/L | *Bacillus subtilis*, genome-reduced | not stated | high-cell-density fed-batch | [[lu-2026-microbial-proteins]] §2.3.1, p. 9; Table 1, p. 6 |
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
- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §2.2.2, p. 9; §2.3.1, p. 9;
  §2.5.2, p. 11; §3.2, pp. 13–15; §4.3, p. 19; Table 1, pp. 6–7
