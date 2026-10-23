---
title: "Beta-lactoglobulin"
type: entity
category: gene-protein
aliases: ["β-LG", "beta-LG", "BLG"]
sources: [guo-2026-milk-proteins]
created: 2026-10-22
updated: 2026-10-23
---

# Beta-lactoglobulin

**Definition:** "β-Lactoglobulin constitutes approximately 50% of the total whey protein and belongs to
the lipid-binding protein family. It primarily functions to bind and transport hydrophobic molecules
such as retinol and fatty acids" ([[guo-2026-milk-proteins]] §2.3, p. 4).

## Key Details

### Distribution, allergenicity and sequence

- β-LG "is present in relatively high concentrations in cow's and goat's milk, approximately 2–4 g/L,
  while it is naturally absent in human milk"
  ([[guo-2026-milk-proteins]] §2.3, p. 4; [[milk]]).
- It is "one of the most prominent allergenic proteins in dairy products" (§2.3, p. 4;
  [[allergenicity-assessment]]).
- "All three species share a highly conserved signal-peptide region at the N-terminus, indicating that
  their secretion pathways and endoplasmic reticulum transport mechanisms are largely consistent"
  (§2.3, p. 4; Fig. 1C, p. 3; [[signal-peptide]]).
- "The sequence length of ruminant β-lactoglobulin is highly consistent, at approximately 162 amino
  acids, with high overall homology across species" (§2.3, p. 4).

### Expression advantage of the bovine sequence

- "From a bioengineering and precision fermentation perspective, cow-derived β-lactoglobulin offers a
  more pronounced expression advantage. Its coding sequence has a GC content and codon usage pattern
  that closely match common industrial hosts, such as Escherichia coli and Komagataella phaffii"
  ([[guo-2026-milk-proteins]] §2.3, p. 4; [[escherichia-coli]], [[komagataella-phaffii]],
  [[codon-optimization]]).
- "Furthermore, the protein does not rely on complex PTMs, containing only two pairs of critical
  disulfide bonds. Its folding pathway is relatively straightforward. Cow-derived β-lactoglobulin is
  therefore a viable target for producing high-yield, low-cost whey protein ingredients with emulsifying
  and foaming properties" (§2.3, p. 4; [[post-translational-modification]], [[whey-protein]]).

### Structure and the monomer–dimer equilibrium

- "β-Lactoglobulin belongs to the lipocalin family and adopts a canonical eight-stranded antiparallel
  β-barrel fold. Structural stability is maintained cooperatively by two internal disulfide bonds
  (Cys66–Cys160 and Cys106–Cys119) and a free cysteine residue"
  ([[guo-2026-milk-proteins]] §5.2, p. 14; [[disulfide-bond-engineering]]).
- "In native milk, β-LG exists predominantly as a noncovalent dimer; the monomer–dimer equilibrium is
  modulated by pH and ionic strength, with stable dimers forming under neutral conditions. Upon heating
  or adsorption at interfaces, partial unfolding is triggered, enabling the protein to participate in
  intermolecular network formation. These properties collectively underpin the emulsification, foaming,
  and heat-induced gelation performance characteristic of whey protein systems" (§5.2, p. 14).
- Its functional properties "depend on correct tertiary folding and disulfide bond pairing, processes
  completed within the endoplasmic reticulum of mammary epithelial cells" (§5.2, pp. 14–15).

> [!uncertain] "Two pairs" versus "two internal disulfide bonds"
> §2.3 (p. 4) says β-lactoglobulin contains "only two pairs of critical disulfide bonds", while §5.2
> (p. 14) names exactly two internal bonds, Cys66–Cys160 and Cys106–Cys119, plus a free cysteine. Read
> as two pairs of cysteines — the wiki's reading, not the source's wording (ingest inference) — the
> statements agree; read literally as four bonds they do not. This page
> follows the explicit §5.2 pairing (ingest observation).
> See [[contradictions#beta-lactoglobulin-disulfide-count]].

### Recombinant versus native β-LG

- One study "reported that recombinant β-LG closely resembles the native protein in secondary structure,
  dimer state, and acid solubility, though subtle physicochemical deviations persist"
  ([[guo-2026-milk-proteins]] §5.2, p. 15).
- "Specifically, the isoelectric point of the recombinant variant is elevated by approximately 12.5%
  relative to native β-LG, and thermal stability is marginally higher, with a denaturation temperature
  of approximately 78–80.5 °C compared to approximately 77 °C for the native protein, representing an
  increase of roughly 1.3%–4.6%" (§5.2, p. 15; [[isoelectric-point]]).
- "Although some variation in interfacial adsorption kinetics and interfacial film elasticity has been
  noted across samples, the emulsion droplet size distribution and storage stability of recombinant
  β-LG are broadly comparable to those of its native counterpart" (§5.2, p. 15).
- To reach native-like disulfide connectivity, one group "coexpressed disulfide bond isomerase DsbC in an
  oxidizing Escherichia coli strain (trxB/gor double mutant) and combined this with a low-pH
  salting-out purification strategy", which "promoted the rearrangement of incorrectly paired disulfide
  bonds and facilitated the removal of misfolded species" (§5.2, p. 15).
- At the review level, "recombinant β-lactoglobulin has been shown to reproduce native structure,
  dimerization, and emulsifying behavior" (§4.1, pp. 10–12), and β-LG together with α-lactalbumin are
  "the most tractable targets for industrial substitution due to their limited PTM dependence and
  well-characterized folding" (§7, p. 19; [[alpha-lactalbumin]]).

### Hosts, recovery and commercialization

- Table 1 lists two bovine β-LG programmes in [[trichoderma-reesei]], the first reaching 1 g/L in a 1-L
  bioreactor with "CD-confirmed native-like secondary structure; emulsification comparable to native",
  the second optimizing fermentation conditions (pH 6.9, 36 °C, C-factor 1.23×) for a carbon-conversion
  efficiency above 70% ([[guo-2026-milk-proteins]] Table 1, pp. 11–12; [[bioreactor]]).

> [!contradiction] Host of the fermentation-optimization row
> The second row's host is printed as *Trichoderma reesei* (Table 1, pp. 11–12), while its reference
> (M. B. Nielsen et al. 2025, reference list, p. 22) is titled "Enhanced Production of Bovine
> β-Lactoglobulin in an Industrial *Aspergillus oryzae* Host". *A. oryzae* appears nowhere else in the
> review, so the row's host is uncertain; the conditions and efficiency are recorded as printed.
> See [[contradictions#guo-beta-lactoglobulin-row-cited-to-aspergillus-oryzae]].
- *Corynebacterium glutamicum* "has already secreted recombinant β-lactoglobulin, although low target
  titers and high native protein secretion remain limiting" (§3.1.1, p. 8), and autotrophic
  hydrogen-oxidizing bacteria are "being engineered toward secreted recombinant milk proteins, with
  β-lactoglobulin as a first target" (§3.1.1, p. 8).
- Scale-up for milk proteins has been reported "in only a few cases, mainly the bioreactor-scale
  β-lactoglobulin and lactoferrin processes" (§3.3, p. 10; [[lactoferrin]]).
- In [[downstream-processing]], "the food-grade salt hexametaphosphate raises β-lactoglobulin from 26 to
  72 wt%", and "complex coacervation with alginate has very recently recovered about 95% of recombinant
  β-lactoglobulin at pH 3"; retaining a residual alginate fraction "gave a protein that gelled earlier
  and more strongly than the reference, whereas the unpurified protein could not gel at all"
  (§3.4, p. 10).
- "β-Lactoglobulin and casein, being comparatively simple molecules, have been the first to move into
  commercialization and GRAS review (GRN No. 863, GRN No. 1056, GRN No. 1312)" (§4.2, p. 13;
  [[gras]], [[casein]]); they are nonetheless "low-margin commodities" (§4.2, pp. 12–13).
- Allergenicity is retained: "the IgE-reactive epitopes that may persist in caseins and β-lactoglobulin"
  map to digestion- and epitope-prediction workflows "requiring experimental confirmation, not to any
  assumption that animal-free production removes allergenic risk" (§6, p. 16).

## Quantitative Data

Every number below is reported by this review from a cited primary study; the review itself measured
nothing.

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| β-LG share of total whey protein | approximately 50 | % of total whey protein | not stated (bovine whey implied) | not stated | not stated | [[guo-2026-milk-proteins]] §2.3, p. 4 |
| β-LG concentration in cow's and goat's milk | approximately 2–4 | g/L | bovine and goat | not stated | naturally absent in human milk | [[guo-2026-milk-proteins]] §2.3, p. 4 |
| Sequence length of ruminant β-LG | approximately 162 | amino acids | ruminants | not stated | sequences retrieved from UniProt and visualized with Protter v1.0 | [[guo-2026-milk-proteins]] §2.3, p. 4 |
| Internal disulfide bonds in β-LG | two | disulfide bonds | not stated (native β-LG) | not stated | pairings Cys66–Cys160 and Cys106–Cys119, plus one free cysteine | [[guo-2026-milk-proteins]] §5.2, p. 14 |
| Strands in the β-barrel fold | eight | antiparallel β-strands | not stated (native β-LG) | not stated | canonical lipocalin fold | [[guo-2026-milk-proteins]] §5.2, p. 14 |
| Elevation of isoelectric point, recombinant vs native | approximately 12.5 | % relative to native β-LG | not stated (host not named in this section) | in vitro | same comparative study; medium and ionic strength not stated | [[guo-2026-milk-proteins]] §5.2, p. 15 |
| Denaturation temperature of recombinant β-LG | approximately 78–80.5 | °C | not stated (host not named in this section) | in vitro | conditions of the thermal measurement not stated | [[guo-2026-milk-proteins]] §5.2, p. 15 |
| Denaturation temperature of native β-LG | approximately 77 | °C | bovine (native milk protein) | in vitro | conditions of the thermal measurement not stated | [[guo-2026-milk-proteins]] §5.2, p. 15 |
| Relative increase in denaturation temperature | roughly 1.3%–4.6 | % | recombinant vs native β-LG | in vitro | derived from the two denaturation temperatures above | [[guo-2026-milk-proteins]] §5.2, p. 15 |
| Titer of recombinant bovine β-LG | 1 | g/L | [[trichoderma-reesei]] | bench | 1-L bioreactor; CD-confirmed native-like secondary structure | [[guo-2026-milk-proteins]] Table 1, pp. 11–12 |
| Optimized fermentation pH | 6.9 | pH | [[trichoderma-reesei]] | not stated | fermentation-condition optimization run; working volume not stated | [[guo-2026-milk-proteins]] Table 1, pp. 11–12 |
| Optimized fermentation temperature | 36 | °C | [[trichoderma-reesei]] | not stated | same optimization run; printed as "36°C" | [[guo-2026-milk-proteins]] Table 1, pp. 11–12 |
| C-factor of the optimized run | 1.23× | dimensionless (fold) | [[trichoderma-reesei]] | not stated | same optimization run; the review does not define C-factor | [[guo-2026-milk-proteins]] Table 1, pp. 11–12 |
| Carbon-conversion efficiency | > 70 | % | [[trichoderma-reesei]] | not stated | pH 6.9, 36 °C, C-factor 1.23× | [[guo-2026-milk-proteins]] Table 1, pp. 11–12 |
| Purity of β-LG before hexametaphosphate precipitation | 26 | wt% | not stated | not stated | food-grade hexametaphosphate precipitation, leaving soluble mannan behind | [[guo-2026-milk-proteins]] §3.4, p. 10 |
| Purity of β-LG after hexametaphosphate precipitation | 72 | wt% | not stated | not stated | food-grade hexametaphosphate precipitation, leaving soluble mannan behind | [[guo-2026-milk-proteins]] §3.4, p. 10 |
| Recovery of recombinant β-LG by alginate coacervation | about 95 | % recovery | not stated | not stated | complex coacervation with alginate at pH 3 | [[guo-2026-milk-proteins]] §3.4, p. 10 |
| pH of the alginate coacervation step | 3 | pH | not stated | not stated | residual alginate retained; protein gelled earlier and more strongly | [[guo-2026-milk-proteins]] §3.4, p. 10 |

## Agreements & Contradictions

Register entries that involve this page:

- [[contradictions#figure-4-dsbc-labelled-kinase]]: contradiction (within one source, minor); status open

- [[contradictions#beta-lactoglobulin-disulfide-count]]: tension (within one source, uncertain); status open
- [[contradictions#guo-beta-lactoglobulin-row-cited-to-aspergillus-oryzae]]: contradiction (within one source); status open

## Relationships

- **part-of** [[whey-protein]] — about half of the whey fraction (§2.3, p. 4)
- **part-of** [[milk]] protein composition; absent from human milk (§2.3, p. 4)
- **expressed-in** [[trichoderma-reesei]], [[escherichia-coli]], [[komagataella-phaffii]]
  (Table 1, pp. 11–12; §2.3, p. 4; §5.2, p. 15)
- **used-in-process** [[precision-fermentation]] (§2.3, p. 4; §4.1, pp. 10–12)
- **regulated-by** [[disulfide-bond-engineering]] — DsbC coexpression in an oxidizing *E. coli* strain
  corrected disulfide pairing (§5.2, p. 15)
- **measured-by** [[isoelectric-point]], [[titer]] (§5.2, p. 15; Table 1, pp. 11–12)
- **contrasts-with** [[alpha-lactalbumin]] — close in size and both acidic, hence hard to separate from
  one another (§3.4, p. 10)
- **regulated-by** [[gras]], [[allergenicity-assessment]] (§4.2, p. 13; §6, p. 16)
- **uses** [[codon-optimization]] — the bovine coding sequence already matches industrial host codon
  usage (§2.3, p. 4)
- **used-in-process** [[downstream-processing]] (§3.4, p. 10)

## Sources

- [[guo-2026-milk-proteins]] (`rational design milk proteins.pdf`): §1, p. 1; §2.3, p. 4; Fig. 1C, p. 3;
  §3.1.1, p. 8; §3.3, p. 10; §3.4, p. 10; §4.1, pp. 10–12; §4.2, pp. 12–13; Table 1, pp. 11–12;
  §5.2, pp. 14–15; §6, p. 16; §7, p. 19; reference list, p. 22
