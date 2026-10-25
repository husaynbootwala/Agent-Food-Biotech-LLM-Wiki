---
title: "Alpha-S1-casein"
type: entity
category: gene-protein
aliases: ["CSN1S1", "αs1-casein", "alpha-S1-casein"]
sources: [guo-2026-milk-proteins, lu-2026-microbial-proteins]
created: 2026-10-22
updated: 2026-10-23
---

# Alpha-S1-casein

**Definition:** "Casein alpha S1 (CSN1S1) is the second most abundant casein in mammals. Highly
phosphorylated and strongly calcium-sensitive, αS1-casein cannot form micelles independently but acts as
a major scaffold within supramolecular casein micelles composed of αS1-, αS2-, β-, and κ-caseins and
colloidal calcium phosphate (CCP) nanoclusters" ([[guo-2026-milk-proteins]] §2.1, p. 4).

## Key Details

### Cross-species sequence and structure

- In human [[milk]], "casein composition is dominated by β-casein, while CSN1S1 is present only in trace
  amounts", which "makes CSN1S1 a less suitable target for precision fermentation systems intended to
  replicate human milk proteins" ([[guo-2026-milk-proteins]] §2.1, p. 4).
- The mature human CSN1S1 protein is "approximately 170 amino acids in length, substantially shorter than
  the 199-amino-acid mature bovine form" (§2.1, p. 4; Fig. 1A, p. 3). The review states that "this
  pronounced structural divergence may underlie the high allergenicity of bovine CSN1S1" (§2.1, p. 4;
  [[allergenicity-assessment]]).
- "Compared with ruminants, human CSN1S1 contains cysteine residues that enable disulfide-mediated
  dimerization and requires more complex oxidative folding, likely contributing to slower biosynthesis"
  (§2.1, p. 4; [[disulfide-bond-engineering]]).
- Human CSN1S1 "exhibits mid- and C-terminal segmental deletions, including loss of a serine/threonine-
  rich region, resulting in reduced phosphorylation. Lower phosphorylation decreases Ca2+ sensitivity,
  thereby enhancing ER solubility and reducing aggregation propensity" (§2.1, p. 4;
  [[phosphorylation]]).
- Consequently "the casein system in human milk tends to form a softer, more digestion-friendly
  structure, unlike the casein in ruminants, which emphasizes processing and coagulation properties"
  (§2.1, p. 4).
- Camel CSN1S1 "displays unique structural characteristics, such as a distinct C-terminal extension and
  variations in its amphipathic region, making its overall protein composition more similar to human
  β-casein"; the review suggests it "may represent an alternative species source worth exploring for
  bridging the gap between 'human CSN1S1 functionality' and 'ruminant processing feasibility'"
  (§2.1, p. 4; [[beta-casein]]).

### Phosphorylation and micellar role

- αs1-casein "harbors canonical phosphoserine clusters, is highly calcium-sensitive and functions as a
  principal scaffold within the micellar core" ([[guo-2026-milk-proteins]] §5.1, p. 13;
  [[casein-micelle]]).
- Phosphorylation was reconstituted inside a prokaryotic host: "By coexpressing αs1-casein in
  Escherichia coli alongside the Bacillus subtilis Ser/Thr kinases PrkD or YabT, site-specific
  phosphorylation was reconstituted within the host cell; PrkD covered all native phosphorylation sites,
  while YabT covered the majority" (§5.1, pp. 13–14; [[escherichia-coli]], [[bacillus-subtilis]]). The
  same work is summarized earlier as having "achieved the phosphorylation pattern of bovine αs1-casein in
  Escherichia coli through the coexpression of Bacillus subtilis kinases PrkD and YabT" (§3.1, p. 8).
- "Reconstruction of phosphorylation modifications via heterologous kinase coexpression has thus emerged
  as a compelling frontier in the precision fermentation of functional milk proteins" (§5.1, p. 14).
- In the conclusions, caseins "particularly αs1-casein, represent an intermediate case, where
  heterologous kinase coexpression enables partial reconstruction of native phosphorylation patterns,
  although its stability and scalability under industrial conditions remain to be validated"
  (§7, p. 19).

### Recombinant production (Table 1)

The review tabulates four αs1-casein programmes ([[guo-2026-milk-proteins]] Table 1, pp. 11–12):

| Source species | Host | Engineering strategy | Expression level | Key outcome |
|---|---|---|---|---|
| Bovine | [[escherichia-coli]] | bovine-like phosphorylation via *B. subtilis* kinases PrkD and YabT | Not reported | native phosphorylation reconstituted; Ca2+-binding and stability approached native |
| Bovine | [[bacillus-subtilis]] | genome-reduced *Bacillus* strains | 12-L fed-batch fermentation 56.9 mg/L | ζ-potential and particle-size distribution closely matched native |
| Human | [[bacillus-subtilis]] | tightly controlled T7-BOOST expression system | (cell empty in the printed table) | enabled secretory casein production in *B. subtilis* |
| Human | [[escherichia-coli]] | lignocellulosic hydrolysates as a carbon source | 2-L bioreactor yield 1.45 g/L | demonstrated low-cost-feedstock feasibility for casein |

- The review's own synthesis of this evidence is that "the gram-per-liter casein made in Escherichia coli
  is unphosphorylated, with native phosphorylation reconstituted only at small scale" (§4.1,
  pp. 10–12), so "titer alone is thus an unreliable proxy for a market-ready product" (§4.1, p. 12).

> [!uncertain] Human CSN1S1 is deprioritized in the text but prominent in Table 1
> §2.1 (p. 4) calls human CSN1S1 "a less suitable target for precision fermentation systems intended to
> replicate human milk proteins" because it occurs only in trace amounts in human milk, yet Table 1
> (pp. 11–12) lists two human αs1-casein programmes, and the human-sequence *E. coli* work supplies the
> highest casein titer the review reports (1.45 g/L). §4.1 (pp. 10–12) cites that titer as "casein"
> without naming the source species (ingest observation).
> See [[contradictions#human-alphas1-casein-deprioritized-then-featured]].

## Quantitative Data

Every number below is reported by this review from a cited primary study; the review itself measured
nothing.

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Titer on wheat-straw hydrolysate | 1130 | mg/L | [[escherichia-coli]] BL21 | not stated | artificial wheat-straw hydrolysate medium | [[lu-2026-microbial-proteins]] §2.3.1, p. 9; Table 1, p. 6 |
| Titer in a genome-reduced bacterium | 56.9 | mg/L | [[bacillus-subtilis]], genome-reduced | not stated | high-cell-density fed-batch | [[lu-2026-microbial-proteins]] §2.3.1, p. 9; Table 1, p. 6 |
| Length of mature human CSN1S1 | approximately 170 | amino acids | human | not stated | sequences retrieved from UniProt and visualized with Protter v1.0 | [[guo-2026-milk-proteins]] §2.1, p. 4 |
| Length of mature bovine CSN1S1 | 199 | amino acids | bovine | not stated | sequences retrieved from UniProt and visualized with Protter v1.0 | [[guo-2026-milk-proteins]] §2.1, p. 4 |
| Titer of recombinant bovine αs1-casein | 56.9 | mg/L | [[bacillus-subtilis]], genome-reduced strain | bench | 12-L fed-batch fermentation; no temperature, pH or medium stated | [[guo-2026-milk-proteins]] Table 1, pp. 11–12 |
| Titer of recombinant human αs1-casein | 1.45 | g/L | [[escherichia-coli]] | bench | 2-L bioreactor; lignocellulosic hydrolysate as carbon source | [[guo-2026-milk-proteins]] Table 1, pp. 11–12 |
| Native phosphorylation sites covered by PrkD coexpression | all | sites (qualitative count, no number printed) | [[escherichia-coli]] expressing bovine αs1-casein with *B. subtilis* PrkD | not stated | intracellular kinase coexpression; site count not stated | [[guo-2026-milk-proteins]] §5.1, pp. 13–14 |
| Native phosphorylation sites covered by YabT coexpression | the majority | sites (qualitative count, no number printed) | [[escherichia-coli]] expressing bovine αs1-casein with *B. subtilis* YabT | not stated | intracellular kinase coexpression; site count not stated | [[guo-2026-milk-proteins]] §5.1, pp. 13–14 |

## Agreements & Contradictions

Register entries that involve this page:

- [[contradictions#human-alphas1-casein-deprioritized-then-featured]]: tension (within one source); status open

### In [[lu-2026-microbial-proteins]] (§2.3.1, p. 9; Table 1, p. 6)

- **On waste feedstock:** "*E. coli* BL21 cultivated in artificial wheat-straw hydrolysate produced
  bovine αS1-casein at 1130 mg/L" — the review's clearest case of a milk protein made on an
  agricultural residue rather than on sugar (§2.3.1, p. 9). See [[precision-fermentation]].
- **In a reduced genome:** "a genome-reduced *B. subtilis* strain produced 56.9 mg/L under
  high-cell-density fed-batch conditions" (§2.3.1, p. 9). This is the same Biermann et al. 2025
  result that [[guo-2026-milk-proteins]] reports, there with a 12-L fed-batch stated (Table 1,
  p. 11); the two agree on the number and differ only in the conditions each records.

## Relationships

- **is-a** [[casein]] — the second most abundant casein in mammals (§2.1, p. 4)
- **part-of** [[casein-micelle]] — principal scaffold of the micellar core (§2.1, p. 4; §5.1, p. 13)
- **expressed-in** [[escherichia-coli]], [[bacillus-subtilis]] (Table 1, pp. 11–12)
- **regulated-by** [[phosphorylation]], a form of [[post-translational-modification]] (§5.1, p. 13)
- **improves** — coexpression of *B. subtilis* kinases PrkD or YabT improves phosphorylation fidelity and
  Ca2+ binding (§5.1, pp. 13–14)
- **used-in-process** [[precision-fermentation]] (Table 1, pp. 11–12)
- **contrasts-with** [[beta-casein]] — camel CSN1S1 resembles human β-casein in overall composition
  (§2.1, p. 4)
- **regulated-by** [[allergenicity-assessment]] — bovine CSN1S1 is described as highly allergenic
  (§2.1, p. 4)
- **measured-by** [[titer]] (Table 1, pp. 11–12)

## Sources

- [[guo-2026-milk-proteins]] (`rational design milk proteins.pdf`): §2.1, p. 4; Fig. 1A, p. 3; §3.1,
  p. 8; §4.1, pp. 10–12; Table 1, pp. 11–12; §5.1, pp. 13–14; §7, p. 19
- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §2.3.1, p. 9; Table 1, p. 6
