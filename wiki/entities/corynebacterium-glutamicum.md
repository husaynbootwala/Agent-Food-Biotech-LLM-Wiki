---
title: "Corynebacterium glutamicum"
type: entity
category: organism-strain
aliases: ["C. glutamicum"]
sources: [guo-2026-milk-proteins, lu-2026-microbial-proteins]
engineering_approach: [Heterologous expression, Rational metabolic engineering, CRISPR/genome editing]
created: 2026-10-22
updated: 2026-10-23
---

# Corynebacterium glutamicum

**Definition:** A food-grade, endotoxin-free bacterium long used industrially for amino-acid
production that the reviews list among the emerging [[precision-fermentation]] platforms, being
increasingly developed as a secretory host for recombinant proteins
([[guo-2026-milk-proteins]] §3.1.1, p. 8) and, for hemoproteins, already "a GRAS bacterium [that]
achieved promising Hb titers with simplified PTMs" ([[lu-2026-microbial-proteins]] §2.1.3, p. 8).

## Profile

| Field | Value |
|---|---|
| Species | *Corynebacterium glutamicum*. [[guo-2026-milk-proteins]] gives no strain (§3.1.1, p. 8); [[lu-2026-microbial-proteins]] names the engineered HEME3-ΔhrtBA strain (§3.3.2, p. 15) |
| Food role | established industrial amino-acid producer, now a secretory host for recombinant proteins ([[guo-2026-milk-proteins]] §3.1.1, p. 8) and a GRAS bacterial chassis for coloring proteins, where it gives the highest bacterial globin titers in [[lu-2026-microbial-proteins]] with "simplified PTMs" (§2.1.3, p. 4) |
| Parent strain | not stated in either source; HEME3-ΔhrtBA's parent is not named ([[lu-2026-microbial-proteins]] §3.3.2, p. 15) |
| Genetic modifications | [[guo-2026-milk-proteins]] names only fully synthetic [[signal-peptide]] libraries for secretion (§3.1.1, p. 8). [[lu-2026-microbial-proteins]] describes [[crispr-cas9]]-enabled "iterative multimodule optimization of heme biosynthesis, including precursor supply enhancement, metabolic flux redirection, and implementation of the coproporphyrin-dependent pathway", in the ΔhrtBA background (§3.3.2, p. 15). See [[heme-biosynthesis-pathway]] |
| Products | amino acids (industrially) and secreted recombinant [[beta-lactoglobulin]], level not given ([[guo-2026-milk-proteins]] §3.1.1, p. 8); clover [[hemoglobin]] 1120 mg/L, porcine [[myoglobin]] 1140 mg/L, bovine myoglobin 560 mg/L and [[soy-leghemoglobin]] 1100 mg/L ([[lu-2026-microbial-proteins]] Table 1, p. 5; §3.3.2, p. 15). Titres in Quantitative Data |
| Approach combination | the two sources describe different programmes in the same host. Milk proteins: express the foreign gene, then fix secretion by screening synthetic signal-peptide libraries ([[guo-2026-milk-proteins]] §3.1.1, p. 8). Globins: rebuild the cofactor supply first — precursor, flux, an alternative heme route and deletion of hrtBA — then express the globin, for a 90.75-fold heme increase ([[lu-2026-microbial-proteins]] §3.3.2, p. 15) |
| Source wording | "a food-grade, endotoxin-free organism long used industrially for amino-acid production, is increasingly developed as a secretory host for recombinant proteins" ([[guo-2026-milk-proteins]] §3.1.1, p. 8); "*C. glutamicum*, a GRAS bacterium, achieved promising Hb titers with simplified PTMs" ([[lu-2026-microbial-proteins]] §2.1.3, p. 8) |
| Classification rationale | `Heterologous expression` covers both sources. `Rational metabolic engineering` and `CRISPR/genome editing` are added for [[lu-2026-microbial-proteins]], which describes multimodule heme-pathway redesign and CRISPR/Cas9 engineering in this host (§3.3.2, p. 15) (ingest inference) |
| Sources reviewed | [[guo-2026-milk-proteins]], [[lu-2026-microbial-proteins]] |

## Key Details

### As an emerging precision-fermentation platform ([[guo-2026-milk-proteins]] §3.1.1, p. 8)

- The review places *C. glutamicum* in a group of emerging platforms that "address specific
  limitations of the conventional hosts while improving productivity, sustainability, or process
  economics" (§3.1.1, p. 8).
- Its named advantages are that it is food-grade and endotoxin-free, and that it has a long
  industrial record in amino-acid production (§3.1.1, p. 8).
- It has already secreted recombinant [[beta-lactoglobulin]]; no expression level is given for that
  result, and the host does not appear in Table 1 (§3.1.1, p. 8) (ingest observation).
- Two constraints are named as limiting: low target [[titer]] and high native protein secretion
  (§3.1.1, p. 8).
- Fully synthetic [[signal-peptide]] libraries are described as beginning to relieve those
  constraints (§3.1.1, p. 8).
- The review's closing judgment on this group of platforms is that they "remain less mature than the
  hosts discussed above", while their food-grade status, design flexibility, native modification
  capacity and lower carbon and land footprint make them important directions for next-generation
  milk protein precision fermentation (§3.1.1, p. 8).

### As a hemoprotein chassis ([[lu-2026-microbial-proteins]] §2.1.1–§2.1.3, p. 4; §3.3.2, p. 15)

- This source treats the host as proven for one protein class rather than emerging: it supplies four
  globin titers, three of which are above 1 g/L, and its summary of the coloring-protein class gives
  the organism a settled role — "*C. glutamicum*, a GRAS bacterium, achieved promising Hb titers with
  simplified PTMs" (§2.1.3, p. 8).
- The engineering is cofactor-side and extensive: "Through iterative multimodule optimization of heme
  biosynthesis, including precursor supply enhancement, metabolic flux redirection, and
  implementation of the coproporphyrin-dependent pathway, a 90.75-fold heme titer increase was
  achieved. The engineered HEME3-ΔhrtBA strain produced functional S-Hb (1100 mg/L), clover Hb
  (1120 mg/L), and porcine Mb (1140 mg/L) in shake flasks, with biochemical properties matching
  native proteins" (§3.3.2, p. 15).
- "Simplified PTMs" is given as an advantage here, not a limitation: the globins need heme, not
  glycosylation, so a bacterium loses nothing by lacking eukaryotic modification machinery (ingest
  inference from §2.1.3, p. 4 and §3.2, pp. 13–15).

> [!tension] How capable a host is it?
> [[guo-2026-milk-proteins]] names low target titer and high native protein secretion as the
> constraints that keep this organism "less mature" than the established hosts, with no expression
> level reported for its one milk-protein result (§3.1.1, p. 8).
> [[lu-2026-microbial-proteins]] reports 1100–1140 mg/L for three globins in shake flasks after
> heme-pathway engineering (§3.3.2, p. 15). The protein classes differ — secreted milk proteins
> against intracellular hemoproteins — so the two are not incompatible, but they give opposite
> impressions of the host's current standing.
> See [[contradictions#c-glutamicum-maturity-milk-versus-globins]].

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Titer of clover hemoglobin | 1120 | mg/L | [[corynebacterium-glutamicum]] HEME3-ΔhrtBA | flask | shake flasks; coproporphyrin-dependent heme pathway | [[lu-2026-microbial-proteins]] §3.3.2, p. 15; Table 1, p. 5 |
| Titer of porcine myoglobin | 1140 | mg/L | [[corynebacterium-glutamicum]] HEME3-ΔhrtBA | flask | shake flasks; optimized heme biosynthesis | [[lu-2026-microbial-proteins]] §3.3.2, p. 15; Table 1, p. 5 |
| Titer of soy leghemoglobin | 1100 | mg/L | [[corynebacterium-glutamicum]] HEME3-ΔhrtBA | flask | shake flasks | [[lu-2026-microbial-proteins]] §3.3.2, p. 15 |
| Titer of bovine myoglobin | 560 | mg/L | [[corynebacterium-glutamicum]] | not stated | optimized heme biosynthesis pathways | [[lu-2026-microbial-proteins]] §2.1.2, p. 4; Table 1, p. 5 |
| Heme titer increase from multimodule optimization | 90.75 | -fold | [[corynebacterium-glutamicum]] | flask | precursor supply, flux redirection, coproporphyrin-dependent pathway; baseline strain not described | [[lu-2026-microbial-proteins]] §3.3.2, p. 15 |

## Variants

| Variant | Mutations or genotype | Parent | Approach | Measured change | Conditions & scale | Source |
|---|---|---|---|---|---|---|
| HEME3-ΔhrtBA | multimodule heme-pathway engineering with hrtBA deleted | not stated | Rational metabolic engineering, CRISPR/genome editing | 90.75-fold heme increase; S-Hb 1100, clover Hb 1120, porcine Mb 1140 mg/L | shake flasks | [[lu-2026-microbial-proteins]] §3.3.2, p. 15 |

## Agreements & Contradictions

Register entries that involve this page:

- [[contradictions#c-glutamicum-maturity-milk-versus-globins]]: tension; status open

## Relationships

- **is-a** prokaryotic secretory production host for [[precision-fermentation]]
- **produces** recombinant [[beta-lactoglobulin]] (secreted) and, industrially, amino acids;
  [[hemoglobin]], [[soy-leghemoglobin]] and [[myoglobin]] after heme-pathway engineering
- **used-in-process** [[precision-fermentation]] of milk proteins and coloring proteins
- **uses** fully synthetic [[signal-peptide]] libraries to raise secretion;
  [[heme-biosynthesis-pathway]] and [[crispr-cas9]] for the globin work
- **contrasts-with** [[escherichia-coli]] (endotoxin-bearing Gram-negative host) and
  [[bacillus-subtilis]] (the review's classic secretory prokaryote)
- **contrasts-with** [[komagataella-phaffii]] and [[trichoderma-reesei]] (the established
  high-titer secretory eukaryotes)
- **regulated-by** [[gras]]

## Sources

- [[guo-2026-milk-proteins]] (`rational design milk proteins.pdf`): §3.1.1, p. 8
- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §2.1.1, p. 4; §2.1.2, p. 4;
  §2.1.3, p. 4; §3.2, pp. 13–15; §3.3.2, p. 15; Table 1, p. 5
