---
title: "Komagataella phaffii"
type: entity
category: organism-strain
aliases: ["Pichia pastoris", "P. pastoris"]
sources: [wu-2026-food-enzymes, guo-2026-milk-proteins, lu-2026-microbial-proteins]
engineering_approach: [Heterologous expression, CRISPR/genome editing, Rational metabolic engineering]
created: 2026-10-16
updated: 2026-10-26
---

# Komagataella phaffii

**Definition:** A yeast production host for food enzymes, named by the review both as an industrial microbial
cell factory and as a well-characterised host whose genomic safety regulators scrutinise
([[wu-2026-food-enzymes]] §4.1, p. 12; §5.2, p. 13).

## Profile

| Field | Value |
|---|---|
| Species | *Komagataella phaffii*. [[wu-2026-food-enzymes]] and [[lu-2026-microbial-proteins]] use the older name *Pichia pastoris* throughout ([[wu-2026-food-enzymes]] §4.1, p. 12; [[lu-2026-microbial-proteins]] §2.1.1, p. 4); [[guo-2026-milk-proteins]] uses the current binomial (§3.1, p. 6) |
| Food role | production host (microbial cell factory) for heterologously expressed food enzymes ([[wu-2026-food-enzymes]] §4.1, p. 12); "the most widely used eukaryotic expression system" and the default milk-protein chassis ([[guo-2026-milk-proteins]] §3.1, p. 6; Table 1, pp. 11–12); in [[lu-2026-microbial-proteins]] the dominant host across every protein class, named in 16 of the 29 Table 1 rows and "a particularly versatile platform capable of supporting glycosylation while maintaining high-density fermentation capacity" (§3.2, p. 14; Table 1, pp. 5–8) |
| Parent strain | mostly not stated. Named strains: GS115 for [[beefy-meaty-peptide]] and [[collagen]], KM71H for [[lysozyme]] ([[lu-2026-microbial-proteins]] §2.2.2, p. 9; §2.3.2, p. 9; §2.4.2, p. 11); none in [[wu-2026-food-enzymes]] (§4.1, p. 12) or [[guo-2026-milk-proteins]] (Table 1, pp. 11–12) |
| Genetic modifications | [[wu-2026-food-enzymes]] discusses the host generically (§5.2, p. 13). [[guo-2026-milk-proteins]] records cassette and secretion engineering — PDI coexpression, a glucose-inducible system, signal-peptide screening with coexpressed kinases — plus CRISPR/Cas9 seamless knockout and multigene integration (§3.1, p. 6; Table 1, pp. 11–12). [[lu-2026-microbial-proteins]] adds KU70 deletion to raise homologous recombination, integration of eight heme biosynthesis genes, [[multicopy-integration]] (double-copy S-Hb, six-copy lysozyme, multicopy thaumatin and amylase) and [[chaperone-coexpression]] (Hac1p; Pdi1 and Ero1; 31 chaperones and 11 vesicle transport factors) (§2.1.1, p. 4; §2.4.2, p. 11; §2.5.2, p. 11; §3.3.2, p. 15). See [[crispr-cas9]] |
| Products | food enzymes, none named ([[wu-2026-food-enzymes]] §5.2, p. 13); human [[alpha-lactalbumin]], human and porcine [[lactoferrin]] ([[guo-2026-milk-proteins]] Table 1, pp. 11–12); and, in [[lu-2026-microbial-proteins]], [[soy-leghemoglobin]], *Vigna angularis* and *Vitreoscilla* [[hemoglobin]], [[thaumatin]], [[monellin]], [[brazzein]], [[beefy-meaty-peptide]], [[beta-casein]], [[collagen]], [[lactoferrin]], [[lysozyme]], [[chymosin]], [[protease]], [[alpha-amylase]] and [[lipase]] (Table 1, pp. 5–8). Titres in Quantitative Data |
| Approach combination | design-side in [[wu-2026-food-enzymes]]: generative models conditioned on host codon usage, glycosylation sites placed at solvent-exposed regions (§4.1, p. 12). Cassette-side in [[guo-2026-milk-proteins]]: promoter (PAOX1 vs PGAP) and signal peptide (α-factor, PHO1), folding helpers, chassis work towards methanol-free promoters (§3.1, pp. 6–7). [[lu-2026-microbial-proteins]] combines the same levers in a standard order — raise dosage, then folding and secretion capacity, then ferment at high cell density — and reports the methanol-free motive twice more, as glycolytic promoters for [[chymosin]] and a glucose-inducible G1 promoter for porcine lactoferrin (§2.4.1, p. 10; §2.4.2, p. 11; §2.5.1, p. 11) |
| Source wording | "industrial microbial cell factory (e.g., *Escherichia coli*, *Bacillus subtilis*, or *Pichia pastoris*)" ([[wu-2026-food-enzymes]] §4.1, p. 12); "the most widely used eukaryotic expression system" ([[guo-2026-milk-proteins]] §3.1, p. 6); "*P. pastoris* is an industrially validated host, achieving high-yield secretory production of heme proteins (up to 6000 mg/L) with FDA approval and commercial success" ([[lu-2026-microbial-proteins]] §2.1.3, p. 4) |
| Classification rationale | `Heterologous expression` covers all three sources. `CRISPR/genome editing` rests on [[guo-2026-milk-proteins]] §3.1 (p. 6) and, more concretely, on [[lu-2026-microbial-proteins]], where KU70 deletion and the integration of eight heme genes are credited with a 3500 mg/L titer (§3.3.2, p. 15). `Rational metabolic engineering` is added for the heme-pathway reconstruction that this source attributes to the host's globin titers (§2.1.1, p. 4) (ingest inference) |
| Sources reviewed | [[wu-2026-food-enzymes]], [[guo-2026-milk-proteins]], [[lu-2026-microbial-proteins]] |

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
  higher eukaryotes" (§3.1, p. 6) — which is why the review's highest-titer recombinant lactoferrin, the 3.1 g/L case (Table 1,
  pp. 11–12; count over Table 1, ingest observation), "carries predominantly non-native
  high-mannose glycans" (§4.1, p. 12). See [[glycosylation]],
  [[glycoengineering]].
- Process notes: no endotoxins or comparable harmful metabolites, high cell yield, recovery by
  centrifugation or microfiltration, but "the culture process requires high oxygenation" (§3.1, p. 7).
  Chassis engineering is aimed at methanol-independent strong promoters and at regulating AOX1 through
  overexpression of a single transcription factor (§3.1, p. 7).
- It carries four of the sixteen rows of Table 1, including the two highest milk protein titres in
  the review — human lactoferrin at 3.1 g/L and porcine lactoferrin at 2.8 g/L, against 1.45 g/L
  for the next (count over Table 1; ingest observation) (Table 1, pp. 11–12). See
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

### In [[lu-2026-microbial-proteins]] (§2.1.1–§2.6.1, pp. 4–13; §3.2, p. 14; §3.3.2, p. 15; Table 1, pp. 5–8)

- **The default host of the whole review.** It is named for 16 of the 29 Table 1 rows (count of rows
  naming *P. pastoris*, alone or with other hosts; ingest observation), across every
  one of the six protein classes, and each class summary ends by recommending it for some part of the
  problem: "an industrially validated host, achieving high-yield secretory production of heme
  proteins (up to 6000 mg/L) with FDA approval and commercial success" (§2.1.3, p. 4); "the preferred
  host for sweet-tasting proteins, achieving the highest titers for monellin (2710 mg/L) and brazzein
  (639.11 mg/L) with FDA GRAS approval" (§2.2.2, p. 9); "preferred when PTMs are required" for
  structural proteins (§2.3.3, p. 10); the host of choice for nutritional proteins, "which offers
  high-yield secretory expression, eukaryotic PTMs, and established regulatory pathways" (§2.4.2,
  p. 11); and the top performer for processing enzymes, with "exceptionally high titers for proteases
  (12,870 mg/L) and amylases (25,000 U/mL)" (§2.5.3, p. 12).
- **Why, in the review's own terms:** "a particularly versatile platform capable of supporting
  glycosylation while maintaining high-density fermentation capacity, making it especially suitable
  for complex proteins" (§3.2, p. 14).
- **Secretion is the argument that recurs.** "The secretion of Hb produced by *P. pastoris* eliminates
  the need for cell disruption, substantially reduces purification complexity, and consequently
  lowers the overall cost of industrial-scale manufacturing. This advantage makes secretion-competent
  hosts particularly attractive for large-scale applications" (§3.2, p. 14). It is why 6000 mg/L
  secreted S-Hb here is treated as better than 7270 mg/L intracellular in
  [[kluyveromyces-marxianus]] (§2.1.3, p. 4).
- **Methanol is the recurring liability.** Three results in this source work around the
  methanol-inducible PAOX1 promoter: constitutive glycolytic promoters (PTEF, PGAP, PPGK) for
  [[chymosin]] (§2.5.1, p. 11), a glucose-inducible G1 promoter for porcine [[lactoferrin]] (§2.4.1,
  p. 10), and a methanol/glycerol 4:1 feeding strategy for human lactoferrin (§2.4.1, p. 10). This
  continues the chassis direction [[guo-2026-milk-proteins]] describes (§3.1, pp. 6–7).
- **The engineering grammar is consistent across its targets** (ingest inference): raise gene dosage
  by [[multicopy-integration]], raise folding and secretion capacity by [[chaperone-coexpression]],
  then scale up by high-cell-density fermentation. The lysozyme series shows all three steps with
  numbers attached (§2.4.2, p. 11).
- **Commercially:** the host of the [[impossible-foods]] S-Hb process under PAOX1 (§2.1.1, p. 4), of
  the Motif FoodWorks GRAS bovine [[myoglobin]] (§2.1.2, p. 4), and, per the GRAS notices the
  reference list cites, of approved [[brazzein]], [[monellin]], bovine [[lactoferrin]] and
  [[lipase]] preparations (reference list, p. 26).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Titer of human α-lactalbumin (PDI coexpression) | 0.056 | g/L | *Komagataella phaffii*; strain not stated | bench | 3-L bioreactor; disulfide isomerase coexpressed; +27% titer | [[guo-2026-milk-proteins]] Table 1, p. 11 |
| Titer of human α-lactalbumin | 0.6 | g/L | *Komagataella phaffii*; strain not stated | bench | 3-L bioreactor; methanol-free expression | [[guo-2026-milk-proteins]] Table 1, p. 11 |
| Titer of porcine lactoferrin | 2.8 | g/L | *Komagataella phaffii*; strain not stated | bench | 5-L bioreactor; glucose-inducible system; >30-fold over methanol induction (87 mg/L) | [[guo-2026-milk-proteins]] Table 1, p. 12 |
| Titer of human lactoferrin | 3.1 | g/L | *Komagataella phaffii*; strain not stated | bench | 3-L bioreactor; signal-peptide screening and coexpressed protein kinases | [[guo-2026-milk-proteins]] Table 1, p. 12 |
| Experiments needed for Bayesian media and feeding optimization | 90 | experiments | *Komagataella phaffii*; strain not stated | not stated | carbon source concentrations and feeding strategies; 3- to 30-fold fewer than conventional DoE | [[guo-2026-milk-proteins]] §6.3, p. 19 |
| Titer of soy leghemoglobin, secreted | 6000 | mg/L | *Komagataella phaffii*; strain not stated | not stated | alpha-Mat V50A signal peptide; optimized methanol feeding; mu-STAT; double-copy integration | [[lu-2026-microbial-proteins]] §2.1.1, p. 4; Table 1, p. 5 |
| Titer of hemoglobin, KU70-deletion strain | 3500 | mg/L | *Komagataella phaffii*; strain not stated | bench | 10-L bioreactor; eight heme biosynthesis genes integrated | [[lu-2026-microbial-proteins]] §3.3.2, p. 15 |
| Titer of monellin | 2620–2710 | mg/L | *Komagataella phaffii*; strain not stated | not stated | low-cell-density induction | [[lu-2026-microbial-proteins]] §2.2.1, p. 8; Table 1, p. 5 |
| Titer of brazzein | 639.11 | mg/L | *Komagataella phaffii*; strain not stated | bench | 5-L bioreactors; specialized expression cassettes | [[lu-2026-microbial-proteins]] §2.2.1, pp. 8–9; Table 1, p. 5 |
| Titer of human collagen alpha-1(III) chain | 4680 | mg/L | *Komagataella phaffii* GS115 | not stated | COL3A1 cDNA in pPIC9K; secreted, unhydroxylated | [[lu-2026-microbial-proteins]] §2.3.2, p. 9; Table 1, p. 6 |
| Titer of porcine lactoferrin | 2800 | mg/L | *Komagataella phaffii*; strain not stated | bench | 5-L fermenter; glucose-inducible G1 promoter | [[lu-2026-microbial-proteins]] §2.4.1, p. 10; Table 1, p. 6 |
| Titer of human lysozyme | 2340 | mg/L | *Komagataella phaffii*; strain not stated | bench | 5-L bioreactor; six copies plus Pdi1 and Ero1; 1.76 × 10⁵ U/mL | [[lu-2026-microbial-proteins]] §2.4.2, p. 11; Table 1, p. 7 |
| Yield of protease | 12,870 | mg/L | *Komagataella phaffii*; strain not stated | not stated | activity about 49,370 U/mL | [[lu-2026-microbial-proteins]] §2.5.1, p. 11; Table 1, p. 7 |
| Activity of a deep-sea acid-resistant alpha-amylase | 25,000 | U/mL | *Komagataella phaffii*; strain not stated | bench | 3-L bioreactor; 3.4-fold increase; unit not defined | [[lu-2026-microbial-proteins]] §2.5.2, p. 11; Table 1, p. 7 |
| Activity of *Yarrowia lipolytica* Lip2 lipase | 38,500 | U/mL | *Komagataella phaffii*; strain not stated | bench | PAOX1; 96-h methanol induction; wet cell weight 262 g/L; protein 2820 mg/L | [[lu-2026-microbial-proteins]] §2.5.3, p. 12; Table 1, p. 7 |
| Titer of thaumatin | 300 | mg/L | *Komagataella phaffii*; strain not stated | not stated | multicopy vectors | [[lu-2026-microbial-proteins]] §2.2.1, p. 8; Table 1, p. 5 |
| Titer of beefy–meaty peptide | 160 | mg/L | *Komagataella phaffii* GS115 | not stated | cassette integration at the alcohol oxidase 1 locus | [[lu-2026-microbial-proteins]] §2.2.2, p. 9; Table 1, p. 6 |
| Titer of bovine β-casein | 700–1000 | mg/L | *Komagataella phaffii*; strain not stated | not stated | alcohol oxidase 1 promoter; largely intracellular | [[lu-2026-microbial-proteins]] §2.3.1, p. 9; Table 1, p. 6 |
| Titer of *Vigna angularis* hemoglobin | 117.7 | mg/L | *Komagataella phaffii*; strain not stated | not stated | globin overexpression with heme pathway reconstruction | [[lu-2026-microbial-proteins]] §2.1.1, p. 4; Table 1, p. 5 |
| Titer of *Vitreoscilla* hemoglobin | 17.8 | nmol/g DCW | *Komagataella phaffii*; strain not stated | not stated | heterologous VHb expression at lower temperature | [[lu-2026-microbial-proteins]] §2.1.1, p. 4; Table 1, p. 5 |
| Soy leghemoglobin purity after lysis and ultrafiltration | > 65 | % | *Komagataella phaffii*; strain not stated | industrial | Impossible Foods process; PAOX1 promoter | [[lu-2026-microbial-proteins]] §2.1.1, p. 4 |

## Agreements & Contradictions

Register entries that involve this page:

- [[contradictions#lactoferrin-titre-text-versus-table-1]]: contradiction (within one source); status open

## Relationships

- **is-a** yeast production host — see [[production-strain-safety]]
- **produces** heterologously expressed food enzymes, milk proteins, and proteins of all six
  alternative-protein classes — see the Products row of the Profile
- **used-in-process** industrial enzyme production, [[precision-fermentation]] of
  [[alternative-protein]]s
- **uses** [[multicopy-integration]], [[chaperone-coexpression]], [[heme-biosynthesis-pathway]],
  [[signal-peptide]], [[unfolded-protein-response]]
- **used-by** [[impossible-foods]]
- **contrasts-with** [[escherichia-coli]] and [[bacillus-subtilis]] (prokaryotic hosts with different
  glycosylation and secretion constraints)
- **regulated-by** [[efsa]] guidelines on production strains

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §4.1, p. 12; §5.2, p. 13;
  Fig. 8, p. 13
- [[guo-2026-milk-proteins]] (`rational design milk proteins.pdf`): §3.1, pp. 6–7; §3.2, p. 9; §4.1,
  p. 12; §6.3, p. 19; Table 1, pp. 11–12
- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §2.1.1–§2.1.3, p. 4; §2.2.1,
  pp. 8–9; §2.2.2, p. 9; §2.3.1, p. 9; §2.3.2, p. 9; §2.4.1, p. 10; §2.4.2, p. 11; §2.5.1, p. 11;
  §2.5.2, p. 11; §2.5.3, p. 12; §3.2, p. 14; §3.3.2, p. 15; Table 1, pp. 5–8
