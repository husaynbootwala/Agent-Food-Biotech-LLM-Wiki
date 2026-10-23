---
title: "Komagataella phaffii"
type: entity
category: organism-strain
aliases: ["Pichia pastoris", "P. pastoris"]
sources: [wu-2026-food-enzymes, guo-2026-milk-proteins]
engineering_approach: [Heterologous expression, CRISPR/genome editing]
created: 2026-10-16
updated: 2026-10-23
---

# Komagataella phaffii

**Definition:** A yeast production host for food enzymes, named by the review both as an industrial microbial
cell factory and as a well-characterised host whose genomic safety regulators scrutinise
([[wu-2026-food-enzymes]] §4.1, p. 12; §5.2, p. 13).

## Profile

| Field | Value |
|---|---|
| Species | *Komagataella phaffii*; [[wu-2026-food-enzymes]] uses the older name *Pichia pastoris* throughout (§4.1, p. 12; §5.2, p. 13), while [[guo-2026-milk-proteins]] uses the current binomial (§3.1, p. 6) |
| Food role | production host (microbial cell factory) for heterologously expressed food enzymes ([[wu-2026-food-enzymes]] §4.1, p. 12); "the most widely used eukaryotic expression system" and the default milk-protein chassis, carrying the review's highest milk-protein titers ([[guo-2026-milk-proteins]] §3.1, p. 6; Table 1, pp. 11–12) |
| Parent strain | not stated in either source; no strain designation is given ([[wu-2026-food-enzymes]] §4.1, p. 12; [[guo-2026-milk-proteins]] Table 1, pp. 11–12) |
| Genetic modifications | [[wu-2026-food-enzymes]] discusses the host generically (§5.2, p. 13). [[guo-2026-milk-proteins]] records expression-cassette and secretion engineering in Table 1 rows — coexpression of disulfide isomerase (PDI), a glucose-inducible expression system, signal-peptide screening with coexpressed protein kinases (Table 1, pp. 11–12) — and notes CRISPR/Cas9-based seamless knockout and multigene integration in this host (§3.1, p. 6). See [[crispr-cas9]] |
| Products | food enzymes expressed heterologously, none named ([[wu-2026-food-enzymes]] §5.2, p. 13); human [[alpha-lactalbumin]] (0.056 g/L with PDI coexpression; 0.6 g/L methanol-free), human [[lactoferrin]] (3.1 g/L) and porcine lactoferrin (2.8 g/L) ([[guo-2026-milk-proteins]] Table 1, pp. 11–12) |
| Approach combination | design-side in [[wu-2026-food-enzymes]]: generative models such as [[proteinmpnn]] can be conditioned on host translational machinery and codon usage, and glycosylation sites can be introduced at solvent-exposed regions in yeast systems to improve thermal stability and solubility (§4.1, p. 12). Host- and cassette-side in [[guo-2026-milk-proteins]]: promoter choice (PAOX1 vs PGAP), signal-peptide choice (α-factor presequence, PHO1), folding-helper and kinase coexpression, with chassis engineering aimed at methanol-independent promoters (§3.1, pp. 6–7; Table 1, pp. 11–12) |
| Source wording | "industrial microbial cell factory (e.g., *Escherichia coli*, *Bacillus subtilis*, or *Pichia pastoris*)"; "well-characterized heterologous hosts, such as *Bacillus subtilis* and *Pichia pastoris*" ([[wu-2026-food-enzymes]] §4.1, p. 12; §5.2, p. 13); "the most widely used eukaryotic expression system"; "the preferred platform for the expression of thousands of heterologous proteins" ([[guo-2026-milk-proteins]] §3.1, p. 6) |
| Classification rationale | `Heterologous expression` covers both sources: the organism is used as a host for foreign enzymes ([[wu-2026-food-enzymes]] §4.1, p. 12) and for foreign milk proteins ([[guo-2026-milk-proteins]] Table 1, pp. 11–12). `CRISPR/genome editing` is added because [[guo-2026-milk-proteins]] describes CRISPR/Cas9 knockout and multigene integration as the host's current genetic toolkit (§3.1, p. 6), although no Table 1 row attributes a titer to a genome edit (ingest inference) |
| Sources reviewed | [[wu-2026-food-enzymes]], [[guo-2026-milk-proteins]] |

## Key Details

### In [[wu-2026-food-enzymes]] (§4.1, p. 12; §5.2, p. 13)

- Host choice imposes sequence-level constraints on design, which is why the review treats it as part of the
  computational problem rather than a downstream detail (§4.1, p. 12).
- Yeast-specific design advice: introduce glycosylation sites at solvent-exposed regions to enhance thermal
  stability and solubility without occluding the active site — the opposite of the advice for prokaryotic
  hosts, where N-linked glycosylation motifs should be avoided (§4.1, p. 12).
- Regulatory requirement: production strains must be characterised by whole-genome sequencing to confirm the
  absence of functional antibiotic resistance genes or potentially toxic gene clusters
  (§5.2, p. 13; see [[production-strain-safety]]).
- The review uses the name *Pichia pastoris*, which was reclassified as *Komagataella phaffii*; the page
  keeps the current name as the title and the source's name as an alias
  (background, not from sources).


### In [[guo-2026-milk-proteins]] (§3.1, pp. 6–7; §3.2, p. 9; §4.1, p. 12; §6.3, p. 19; Table 1, pp. 11–12)

- A second source, and the one that treats this yeast as the default milk-protein chassis: "the most
  widely used eukaryotic expression system", preferred because the protein is secreted directly: it "allows for the recovery of target proteins
  without cell disruption" (§3.1, p. 6).
- Promoters and signal peptides as this source gives them: the methanol-inducible PAOX1 and the
  constitutive PGAP, with the trade-off stated — the first gives high induced expression but needs a
  methanol process, the second is steadier and scales better; for secretion, the *S. cerevisiae*
  α-factor presequence, whose "cleavage and secretion efficiency [are] protein-dependent", often
  optimized in parallel with native signal peptides such as PHO1 (§3.1, p. 6). See [[signal-peptide]].
- Its PTM limit is the one that matters for milk proteins: it performs disulfide bond formation and
  N-glycosylation, but "its glycosylation profile is predominantly high-mannose, differing from that of
  higher eukaryotes" (§3.1, p. 6) — which is why the highest-titer recombinant lactoferrin "carries
  predominantly non-native high-mannose glycans" (§4.1, p. 12). See [[glycosylation]],
  [[glycoengineering]].
- Process notes: no endotoxins or comparable harmful metabolites, high cell yield, recovery by
  centrifugation or microfiltration, but "the culture process requires high oxygenation" (§3.1, p. 7).
  Chassis engineering is aimed at methanol-independent strong promoters and at regulating AOX1 through
  overexpression of a single transcription factor (§3.1, p. 7).
- It carries four of the sixteen rows of Table 1, including the highest milk protein titers in the
  review: human lactoferrin at 3.1 g/L and porcine lactoferrin at 2.8 g/L (Table 1, pp. 11–12). See
  [[lactoferrin]], [[titer]], and the Quantitative Data table below.
- Nitrogen-metabolism engineering: "Meng et al. (2023) improved the protein content of the HTX-33 strain
  by overexpressing GDH1 and GLN1 to regulate nitrogen metabolism" (§3.2, p. 9). The text names no
  organism for this study; the reference title is "Economical Production of *Pichia pastoris* Single Cell
  Protein From Methanol at Industrial Pilot Scale" (reference list, p. 22), so the work is recorded here
  rather than on another yeast page — host not named in the text; the reference title names *Pichia
  pastoris* (ingest observation).
- It is also the host of the Bayesian-optimization media and feeding study that needed "just 90
  experiments, a 3- to 30-fold reduction relative to conventional DOE" (§6.3, p. 19). See
  [[bayesian-optimization]].

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Titer of human α-lactalbumin (PDI coexpression) | 0.056 | g/L | *Komagataella phaffii*; strain not stated | bench | 3-L bioreactor; disulfide isomerase coexpressed; +27% titer | [[guo-2026-milk-proteins]] Table 1, p. 11 |
| Titer of human α-lactalbumin | 0.6 | g/L | *Komagataella phaffii*; strain not stated | bench | 3-L bioreactor; methanol-free expression | [[guo-2026-milk-proteins]] Table 1, p. 11 |
| Titer of porcine lactoferrin | 2.8 | g/L | *Komagataella phaffii*; strain not stated | bench | 5-L bioreactor; glucose-inducible system; >30-fold over methanol induction (87 mg/L) | [[guo-2026-milk-proteins]] Table 1, p. 12 |
| Titer of human lactoferrin | 3.1 | g/L | *Komagataella phaffii*; strain not stated | bench | 3-L bioreactor; signal-peptide screening and coexpressed protein kinases | [[guo-2026-milk-proteins]] Table 1, p. 12 |
| Experiments needed for Bayesian media and feeding optimization | 90 | experiments | *Komagataella phaffii*; strain not stated | not stated | carbon source concentrations and feeding strategies; 3- to 30-fold fewer than conventional DoE | [[guo-2026-milk-proteins]] §6.3, p. 19 |

## Agreements & Contradictions

Register entries that involve this page:

- [[contradictions#lactoferrin-titre-text-versus-table-1]]: contradiction (within one source); status open

## Relationships

- **is-a** yeast production host — see [[production-strain-safety]]
- **produces** heterologously expressed food enzymes
- **used-in-process** industrial enzyme production
- **contrasts-with** [[escherichia-coli]] and [[bacillus-subtilis]] (prokaryotic hosts with different
  glycosylation and secretion constraints)
- **regulated-by** [[efsa]] guidelines on production strains

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §4.1, p. 12; §5.2, p. 13;
  Fig. 8, p. 13
- [[guo-2026-milk-proteins]] (`rational design milk proteins.pdf`): §3.1, pp. 6–7; §3.2, p. 9; §4.1,
  p. 12; §6.3, p. 19; Table 1, pp. 11–12
