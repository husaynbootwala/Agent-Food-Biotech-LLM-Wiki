---
title: "Saccharomyces cerevisiae"
type: entity
category: organism-strain
aliases: ["S. cerevisiae", "baker's yeast"]
sources: [xiao-2025-ml-omics, kim-2026-genai-synbio, guo-2026-milk-proteins, lu-2026-microbial-proteins, li-2024-phenolic-acids, chen-2020-terpenoid-flavor, du-2024-synthetic-promoter]
engineering_approach: [Heterologous expression, CRISPR/genome editing, Computational/ML-guided, Rational metabolic engineering, Adaptive laboratory evolution]
created: 2026-10-22
updated: 2026-10-27
---

# Saccharomyces cerevisiae

**Definition:** Baker's yeast; a eukaryotic expression host and model organism across seven sources: the
organism of a fed-batch fermentation whose feeding was optimised by [[deep-learning|deep learning]]
([[xiao-2025-ml-omics]] §3, p. 5), one of the two standard hosts for validating AI-designed regulatory DNA
([[kim-2026-genai-synbio]] p. 7), a milk protein chassis with an established promoter and secretion
toolkit ([[guo-2026-milk-proteins]] §3.1, p. 7), and one of "the two industrial platform microorganisms"
for metabolite production ([[chen-2020-terpenoid-flavor]] Abstract, p. 1).

## Profile

| Field | Value |
|---|---|
| Species | *Saccharomyces cerevisiae*, the binomial used by [[guo-2026-milk-proteins]] (§3.1, p. 7) and [[kim-2026-genai-synbio]] (p. 7). [[xiao-2025-ml-omics]] prints only "baker's yeast" (§3, p. 5), and reading that as this species is background, not from sources |
| Food role | production organism for yeast biomass by fed-batch fermentation ([[xiao-2025-ml-omics]] §3, p. 5); host chassis for heterologous milk and food proteins ([[guo-2026-milk-proteins]] §3.1, p. 7); host for designed promoters and regulatory architectures ([[kim-2026-genai-synbio]] pp. 6–8); in [[lu-2026-microbial-proteins]] a food-grade host for coloring and sweet proteins, "benefit[ing] from extensive characterization" while "its nonmammalian glycosylation patterns may limit certain applications" (§3.2, p. 14). In [[li-2024-phenolic-acids]] it is a cell factory for aromatic metabolites, chosen because it "is highly robust against the toxicity of secondary metabolites and exhibits superior expression of membrane-bound cytochrome P450 oxidases" (§5.2, p. 8). [[chen-2020-terpenoid-flavor]] uses it the same way for [[terpenoid]]s — one of "the two industrial platform microorganisms" — and carries 12 of that review's 34 tabulated titers against 20 for *E. coli* (count of Table 2 rows naming the organism; ingest observation); it agrees on the P450 point and qualifies the tolerance one, reporting growth inhibited by [[limonene]] at 60 mg/L (Abstract, p. 1; §Diversification…, p. 4; §Genomic…, p. 7; Table 2, p. 3). [[du-2024-synthetic-promoter]] gives it no role as an organism at all: it appears only as the source of two benchmark sequence sets (80 bp core promoters and 1,000 bp regulatory sequences) against which a generative model is scored, with no yeast strain grown, engineered or assayed (p. 4; ingest observation) |
| Parent strain | not stated in any source ([[xiao-2025-ml-omics]] §3, p. 5; [[kim-2026-genai-synbio]] p. 7; [[guo-2026-milk-proteins]] §3.1, p. 7); [[li-2024-phenolic-acids]] names strain RB209HU for caffeic acid without giving its parent (§5.3, p. 8); [[chen-2020-terpenoid-flavor]] names no strain designation for any of its 12 yeast results (ingest observation) |
| Genetic modifications | none in [[xiao-2025-ml-omics]], where the process changes rather than the strain (§3, p. 5); designed promoters, UTRs and terminators in [[kim-2026-genai-synbio]] (pp. 6–7); TEF1, PGK1, GPD and GAL1/GAL10 cassettes, the α-factor secretion signal, and CRISPR-Cas as the species' standard editing tool in [[guo-2026-milk-proteins]] (§3.1, p. 7). [[lu-2026-microbial-proteins]] adds globin expression under the GAL1 promoter with δ-aminolevulinic acid supplementation and HEM1 overexpression, subcellular relocation of heme enzymes, and [[crispr-cas9]] disruption of heme-degrading genes (§2.1.2, p. 4; §3.3.1, p. 15; §3.3.2, p. 16). See [[heme-biosynthesis-pathway]]. [[li-2024-phenolic-acids]] adds pathway-level edits: a heterologous phosphoketolase with phosphotransacetylase to raise erythrose-4-phosphate, tyrosine ammonia lyase from two source organisms, and cofactor supply and recycling for caffeic acid (§3.2, p. 4; §5.2, p. 8; §5.3, p. 8). [[chen-2020-terpenoid-flavor]] adds terpenoid edits: the orthogonal [[neryl-pyrophosphate]] route that bypasses the native FPP synthase, engineering of geraniol synthase together with erg20, deletion of Prb1, rox1, yjl064w and ypl062w, peptide-tag fusion of Idi to CrtE, lipid-droplet formation for carotenoid storage, the trifunctional CRISPR-AID system, and a Tcb3p truncation obtained by 200 generations of evolution under limonene (§Diversification…, p. 3; §Translational…, pp. 6–7; §Genomic…, pp. 7–8; Table 2, p. 3). None in [[du-2024-synthetic-promoter]], which performs no yeast experiment (p. 4) |
| Products | yeast biomass with ethanol as a byproduct ([[xiao-2025-ml-omics]] §3, p. 5); therapeutic and food proteins, α-amylase in the secretion studies ([[guo-2026-milk-proteins]] §3.1, p. 7; §3.2, p. 9); expression itself is the readout in [[kim-2026-genai-synbio]] (p. 7); human, porcine and bovine [[hemoglobin]], porcine and bovine [[myoglobin]], [[monellin]] and bovine [[beta-casein]] in [[lu-2026-microbial-proteins]] (Table 1, pp. 5–6); the metabolites [[p-coumaric-acid]] (12.5 g/L, the review's the highest p-CA titre the review reports, though not its highest phenolic-acid titre, which is 36.6 g/L 4-HBA in *P. putida*; ingest observation) and [[caffeic-acid]] (5.5 g/L) in [[li-2024-phenolic-acids]] (§5.2, p. 8; §5.3, p. 8); the terpenoids [[limonene]], [[geraniol]], [[beta-ionone]], [[beta-farnesene]], [[lycopene]], [[beta-carotene]] and [[astaxanthin]] in [[chen-2020-terpenoid-flavor]] (Table 2, p. 3). Titres in Quantitative Data. None in [[du-2024-synthetic-promoter]]: its yeast sequences are generated *in silico* and never expressed (pp. 4–5) |
| Approach combination | no strain engineering in [[xiao-2025-ml-omics]]: the process was optimised by deep learning, by deep reinforcement learning per the reference title (§3, p. 5; reference 56, p. 22). In [[kim-2026-genai-synbio]] the design is computational and the yeast is the test host (p. 7). In [[guo-2026-milk-proteins]] host-side engineering is layered: promoter and signal-peptide choice, then constraint-model-guided tuning of central metabolic nodes (pcSecYeast: LPD1, MDH1, ACS1), then chaperone and [[unfolded-protein-response]] engineering (§3.1, p. 7; §3.2, p. 9). In [[li-2024-phenolic-acids]] the host is picked for tolerance and P450 expression, then precursor supply is balanced through the [[pentose-phosphate-pathway]] and cofactors are recycled; no phosphotransferase-system edit is needed, since this species does not use one for glucose uptake (§3.1, p. 2; §3.2, p. 4; §5.2–5.3, p. 8). [[chen-2020-terpenoid-flavor]] layers four tiers in a stated order — precursor route, then transcriptional, then translational and post-translational, then genomic and strain-level — and reaches for [[adaptive-laboratory-evolution]] only where the problem is tolerance rather than flux (§Pathway Design, p. 2; §Genomic…, p. 7; Fig. 3, p. 4). No strain work in [[du-2024-synthetic-promoter]]; yeast data are used only to test whether a model trained on bacterial promoters generalises to another species and to kilobase lengths (p. 4) |
| Source wording | "DL has been applied to optimize fed-batch fermentation processes for baker's yeast" ([[xiao-2025-ml-omics]] §3, p. 5); "high-activity yeast promoters through screening, in silico evolution, and gradient-based optimization" ([[kim-2026-genai-synbio]] p. 7); "a proteomic constraint model, pcSecYeast, based on *Saccharomyces cerevisiae* protein secretion" ([[guo-2026-milk-proteins]] §3.2, p. 9); "The yeast *S. cerevisiae*, which is highly robust against the toxicity of secondary metabolites and exhibits superior expression of membrane-bound cytochrome P450 oxidases, is an attractive platform" ([[li-2024-phenolic-acids]] §5.2, p. 8); "the two industrial platform microorganisms: *Escherichia coli* and *Saccharomyces cerevisiae*"; limonene "inhibits *S. cerevisiae* growth at 60 mg/L" ([[chen-2020-terpenoid-flavor]] Abstract, p. 1; §Genomic…, p. 7) |
| Classification rationale | `Heterologous expression` from [[guo-2026-milk-proteins]], which treats the species as a host for foreign proteins (§3.1, p. 7); `CRISPR/genome editing` from the same source's account of CRISPR-Cas as the species' standard editing toolkit (§3.1, p. 7); `Computational/ML-guided` from [[kim-2026-genai-synbio]]'s DL-designed promoters tested in yeast (p. 7) and from the constraint-model-guided metabolic tuning in [[guo-2026-milk-proteins]] (§3.2, p. 9). [[xiao-2025-ml-omics]] supports no organism-level engineering value, only process optimisation (§3, p. 5) (ingest inference). `Rational metabolic engineering` is added for [[li-2024-phenolic-acids]], which describes targeted precursor-pathway and cofactor edits in this host (§3.2, p. 4; §5.2–5.3, p. 8). [[chen-2020-terpenoid-flavor]] adds `Adaptive laboratory evolution`, stated by name and quantified — 200 generations under limonene for a 9-fold fitness gain, with the causal Tcb3p truncation identified afterwards (§Genomic…, p. 7) — and independently supports `CRISPR/genome editing` (the CRISPR-AID trifunctional system, p. 7) and `Rational metabolic engineering` (the orthogonal NPP route and the erg20 edits, §Diversification…, p. 3). [[du-2024-synthetic-promoter]] adds no value here, since it engineers no yeast; the existing values stand unchanged (ingest observation) |
| Sources reviewed | [[xiao-2025-ml-omics]], [[kim-2026-genai-synbio]], [[guo-2026-milk-proteins]], [[lu-2026-microbial-proteins]], [[li-2024-phenolic-acids]], [[chen-2020-terpenoid-flavor]], [[du-2024-synthetic-promoter]] |

## Key Details

Seven sources use this yeast for four different purposes — a protein host, a small-molecule host, a
design target for generative models, and benchmark data — and they disagree about its tolerance.
Grouped by theme rather than by source (§6.3); every bullet cites the source it comes from.

### As a protein host

- **A milk-protein chassis** in [[guo-2026-milk-proteins]]: promoters TEF1, PGK1 and GPD
  (constitutive) and GAL1/GAL10 (galactose-inducible), with α-factor as the universal secretion
  signal; heterologous protein expression "can reach 49.3% (w/w) of its native protein content"
  (§3.1, p. 7).
- **The host for globins that do not need to be secreted.** It carries human (174.2 mg/L), porcine
  (258.2 mg/L) and bovine (203.9 mg/L) [[hemoglobin]], and porcine (85.9 mg/L) and bovine
  (68.9 mg/L) [[myoglobin]] — roughly an order of magnitude below [[corynebacterium-glutamicum]] for
  the same myoglobins, which Table 1 gives as 1140 and 560 mg/L (ingest observation)
  ([[lu-2026-microbial-proteins]] §2.1.1–§2.1.2, p. 4; Table 1, p. 5).
- **The myoglobin route is cofactor engineering:** "codon-optimized porcine and bovine myoglobin
  genes under the GAL1 promoter… accomplished through δ-aminolevulinic acid supplementation and HEM1
  gene overexpression to enhance heme biosynthesis. The recombinant proteins demonstrated functional
  oxygen-binding capacity and meat-like coloration properties" ([[lu-2026-microbial-proteins]]
  §2.1.2, p. 4). CRISPR/Cas9 was later "employed to disrupt genes encoding heme-degrading proteins,
  thereby reducing heme turnover and further increasing Hb accumulation" (§3.3.2, p. 16), and
  "strategic subcellular localization of these enzymes significantly improved the efficiency of heme
  production" (§3.3.1, p. 15).
- **Food-grade status is why it is used for monellin:** "The development of a single-chain variant
  enabled efficient expression in food-grade *S. cerevisiae* (675 mg/L)" — against 2620–2710 mg/L for
  the same protein in [[komagataella-phaffii]] ([[lu-2026-microbial-proteins]] §2.2.1, p. 8). It is
  also listed among the "GRAS-certified strains (*B. subtilis*, *S. cerevisiae*, *K. marxianus*)…
  preferred for food applications" (§3.2, p. 15).
- FDA GRAS status and the absence of endotoxins are given as its biosafety advantages
  ([[guo-2026-milk-proteins]] §3.1, p. 7). See [[gras]].

### Secretion and glycosylation, the limit every protein source names

- It keeps the conserved intracellular modification machinery, including phosphorylation, but "its
  N-glycosylation is characterized by excessive mannose, which differs significantly from that of
  mammals" — the same limit [[guo-2026-milk-proteins]] records for [[komagataella-phaffii]] (§3.1,
  p. 7). See [[glycosylation]].
- **[[lu-2026-microbial-proteins]] states the same limit** — "While *S. cerevisiae* benefits from
  extensive characterization, its nonmammalian glycosylation patterns may limit certain applications"
  (§3.2, p. 14) — and the β-casein result is the illustration: 10 mg/L with "O-glycosylation of about
  7 kDa", against 700–1000 mg/L in *P. pastoris* (§2.3.1, p. 9).
- It is named for the proteomic constraint model pcSecYeast, "based on *Saccharomyces cerevisiae*
  protein secretion", used to enhance α-amylase secretion by fine-tuning the central metabolic nodes
  LPD1, MDH1 and ACS1 ([[guo-2026-milk-proteins]] §3.2, p. 9).
- The [[unfolded-protein-response]] results in the same section are reported in yeast (species not
  stated): HAC1 coexpressed with the folding enzyme PDI1 increased secretion by "approximately 2.2
  times", and full UPR-cascade engineering improved secretion of α-amylase and human serum albumin by
  "approximately 3.3-fold and 15.3-fold, respectively, outperforming single HAC1 overexpression"
  ([[guo-2026-milk-proteins]] §3.2, p. 9). The source introduces the cascade with "In yeast, this
  process is primarily mediated by HAC1" and names no species for either study (ingest observation).

### As a small-molecule host

- **The eukaryotic precursor route is why it is used.** Terpenoid engineering in
  [[chen-2020-terpenoid-flavor]] starts from the [[mevalonate-pathway]], which "has been more
  successfully overexpressed in bacteria" and in yeast, while the bacterial
  [[methylerythritol-phosphate-pathway]] "has not been commercially successful" in this species
  "because of the absence of an efficient [4Fe-4S] cluster system" (§Pathway Design, p. 2).
- **It holds that review's largest whole-cell titer**: >130 g/L [[beta-farnesene]] in 200 000 L
  bioreactors after >30 strain improvement steps that "reprogrammed central catabolism … to reduce ATP
  consumption and increase NADH availability" ([[chen-2020-terpenoid-flavor]] §Genomic…, p. 7).
- **Its own FPP synthase is the obstacle for monoterpenoids**, and the fix is to route around it:
  because "the endogenous yeast FPP synthase cannot metabolize NPP", an orthogonal
  [[neryl-pyrophosphate]] pathway "reduced carbon loss by avoiding the competition from FPP synthase
  and effectively improved the titer of limonene by 6-fold to nearly 1 g/L"
  ([[chen-2020-terpenoid-flavor]] §Diversification…, p. 3). The alternative is to engineer erg20
  directly, as in the 1.68 g/L geraniol result (Table 2, p. 3).
- **Storage, not synthesis, limits its carotenoids.** Lipid droplets created in this host raised the
  specific yield of [[lycopene]] from 56.2 to 73.5 mg/g dcw and gave ~2.4 g/L in a 5-day fed-batch
  ([[chen-2020-terpenoid-flavor]] §Genomic…, p. 8). See [[lipid-engineering]].
- **[[li-2024-phenolic-acids]]'s p-coumaric acid record.** 12.5 g/L at 154.9 mg/g glucose, from the
  phosphoketolase route of the [[pentose-phosphate-pathway]] with carbon distribution balanced between
  glycolysis and aromatic amino acid biosynthesis; the review says the study "laid the foundation for
  the industrial biosynthesis of p-CA" (§5.2, p. 8). An earlier strain with
  [[tyrosine-ammonia-lyase]] from *Flavobacterium johnsoniae* gave 1.93 g/L.
- **Caffeic acid by cofactor engineering.** Strain RB209HU reached 5.5 g/L "via enhancing the supply and
  recycling of cofactors" such as NADPH and FADH₂ ([[li-2024-phenolic-acids]] §5.3, p. 8).
- **No phosphotransferase edit needed:** unlike [[escherichia-coli]] and
  [[corynebacterium-glutamicum]], this species does not use that system for glucose uptake, "so it is
  unnecessary to engineer the system" ([[li-2024-phenolic-acids]] §3.1, p. 2).

### Why cytochrome P450 work goes here

- **Chosen for tolerance and for P450s, not for folding.** The reason [[li-2024-phenolic-acids]] gives
  for using this yeast is the opposite of the protein sources' reason: it "is highly robust against the
  toxicity of secondary metabolites and exhibits superior expression of membrane-bound cytochrome P450
  oxidases" (§5.2, p. 8) — the two properties that matter when the product is a cytotoxic small
  molecule made by a P450-dependent pathway. Its glycosylation, the limitation the protein sources
  dwell on, is irrelevant there (ingest observation).
- **The two reviews agree, for different product classes.** "Instead of *E. coli*, *S. cerevisiae*
  would be a preferred host to overexpress CYPs, although a great deal of optimization of the redox
  partners is still required" ([[chen-2020-terpenoid-flavor]] §Diversification…, p. 5), against
  [[li-2024-phenolic-acids]]'s "superior expression of membrane-bound cytochrome P450 oxidases"
  (§5.2, p. 8). See [[cytochrome-p450]].

### Tolerance to its own products

- **A toxicity benchmark.** [[vanillin]] "significantly affected the growth of *S. cerevisiae* at
  0.5 g/L", while its β-D-glucoside "showed no effect on biomass up to 25 g/L" — the review's argument
  for glycosidation ([[li-2024-phenolic-acids]] §4.5, p. 7).
- **And tolerance is not unqualified.** [[limonene]] "inhibits *S. cerevisiae* growth at 60 mg/L",
  and tolerance had to be evolved: "after adapting *S. cerevisiae* to limonene through 200-generations
  of evolution, fitness of *S. cerevisiae* improved by 9-fold", traced to a truncated Tcb3p
  ([[chen-2020-terpenoid-flavor]] §Genomic…, p. 7).

> [!tension] How tolerant of its own products is this yeast?
> [[li-2024-phenolic-acids]] chooses this species because it "is highly robust against the toxicity of
> secondary metabolites" (§5.2, p. 8), while also reporting that [[vanillin]] "significantly affected
> the growth of *S. cerevisiae* at 0.5 g/L" (§4.5, p. 7). [[chen-2020-terpenoid-flavor]] reports
> growth inhibited by [[limonene]] at **60 mg/L**, an order of magnitude lower still, and treats
> tolerance as something that must be evolved rather than relied on (§Genomic…, p. 7). The compound
> classes differ — phenolic acids against monoterpenes — so the claims are not strictly incompatible,
> but a reader taking the robustness claim as general would be misled about monoterpenoids.
> See [[contradictions#yeast-robustness-to-product-toxicity]].

### As a design target for generative models

- In [[kim-2026-genai-synbio]] yeast is one of the two standard hosts for validating AI-designed
  regulatory DNA (pp. 7, 8):
  - "A foundational study by Kotopka and Smolke established sequence-to-expression predictive DL-guided
    iterative design frameworks for high-activity yeast promoters through screening, in silico evolution,
    and gradient-based optimization" (p. 7);
  - related work extended this "by simulating evolutionary regimes such as random genetic drift,
    directional adaptation, and stabilizing selection, providing a design framework for promoters with
    targeted expression levels and evolutionary properties" (p. 7);
  - models trained on native yeast genomic sequences and fine-tuned across the full transcriptional
    dynamic range "enabled the de novo synthesis of multi-component regulatory architectures comprising
    promoters, UTRs, and terminators" (p. 6);
  - [[promodgde]] designed promoters in *S. cerevisiae* as well as [[escherichia-coli]], "achieving over
    60% experimental success" (p. 7);
  - at circuit level, "a supervised DL framework to characterize the combinatorial regulatory effects of
    chromatin regulator pairs on transcriptional activity in yeast" (p. 8).
- [[evo-2]]-generated "entire yeast chromosomes (∼330 kb)" are in silico only, and the species is not
  stated ([[kim-2026-genai-synbio]] p. 9).
- No strain, medium or culture condition is given anywhere in that source (ingest observation).

### As benchmark data

[[du-2024-synthetic-promoter]] is the one source on this page that does no yeast experiment at all
(every other names a strain, a product or a measurement in this organism; ingest observation).
*S. cerevisiae* enters as **data**: two of the four benchmarks (count over the benchmark set the source
lists; ingest observation) a generative DNA model is measured on
(pp. 4–5; §Comparisons of GC content and §Comparisons of k-mer frequency, p. 14).

- **The two yeast benchmarks.** 102,954 80 bp core promoter sequences, taken from a dataset of more
  than 30 million random sequences assayed in YPD medium by a "gigantic parallel reporter assay"
  (GPRA) and trimmed from 110 bp by removing 30 bp flanks; and 4,238 sequences of 1,000 bp
  "encompassing promoters, coding regions, terminators, and untranslated regions", with expression
  measured by RNA-seq (p. 3).
- **Why they are there:** to test whether a model trained on bacterial promoters generalises across
  "DNA sequences of different species, lengths, and functional regions" (p. 4). Yeast supplies the
  species change and, at 1,000 bp, the length change.
- **The yeast benchmarks are where that paper's model is weakest.** On the 1,000 bp set
  [[multinomial-diffusion-model]] loses the [[gc-content]] comparison to
  [[dirichlet-diffusion-score-model]] — the one place in that source where a competitor is reported to
  beat it (ingest observation; the three knowledge-based criteria were run on the 50 bp *E. coli* set
  only, so most criterion-benchmark pairings were never compared) — and the source gives no reason for
  that one loss. It does state separately that sampling cost rises steeply with length — the batch on
  one GPU falls to 8 at 1,000 bp against 10,000 at 50 bp (p. 13) — but never connects the two (ingest
  observation). See [[multinomial-diffusion-model]].
- **No yeast sequence was built or expressed**, so nothing there bears on *S. cerevisiae* as a
  production host; the designed-and-tested promoters are all *E. coli* (ingest observation).

### Cultivation and process control

- "By dynamically adjusting feeding strategies in response to real-time metabolic cues, the system achieved a
  25.66% increase in yeast yield and significantly reduced ethanol byproduct formation"
  ([[xiao-2025-ml-omics]] §3, p. 5). No scale, medium, temperature or time is given. Details are on
  [[fed-batch-fermentation]].

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Titer of porcine hemoglobin | 258.2 | mg/L | *Saccharomyces cerevisiae*; strain not stated | not stated | not stated | [[lu-2026-microbial-proteins]] §2.1.1, p. 4; Table 1, p. 5 |
| Titer of bovine hemoglobin | 203.9 | mg/L | *Saccharomyces cerevisiae*; strain not stated | not stated | not stated | [[lu-2026-microbial-proteins]] §2.1.1, p. 4; Table 1, p. 5 |
| Titer of human hemoglobin | 174.2 | mg/L | *Saccharomyces cerevisiae*; strain not stated | not stated | not stated | [[lu-2026-microbial-proteins]] §2.1.1, p. 4; Table 1, p. 5 |
| Titer of porcine myoglobin | 85.9 | mg/L | *Saccharomyces cerevisiae*; strain not stated | not stated | GAL1 promoter; δ-aminolevulinic acid supplementation; HEM1 overexpression | [[lu-2026-microbial-proteins]] §2.1.2, p. 4; Table 1, p. 5 |
| Titer of bovine myoglobin | 68.9 | mg/L | *Saccharomyces cerevisiae*; strain not stated | not stated | as above | [[lu-2026-microbial-proteins]] §2.1.2, p. 4; Table 1, p. 5 |
| Titer of monellin, single-chain variant | 675 | mg/L | *Saccharomyces cerevisiae*; strain not stated | not stated | monellin gene overexpression; food-grade host | [[lu-2026-microbial-proteins]] §2.2.1, p. 8; Table 1, p. 5 |
| Titer of bovine β-casein | 10 | mg/L | *Saccharomyces cerevisiae*; strain not stated | not stated | wild-type β-casein; O-glycosylation of about 7 kDa observed | [[lu-2026-microbial-proteins]] §2.3.1, p. 9; Table 1, p. 6 |
| Increase in yeast yield from DL-optimised feeding | 25.66 | % | [[saccharomyces-cerevisiae]] (baker's yeast; strain not stated) | not stated | fed-batch; feeding adjusted to real-time metabolic cues; medium, temperature, time not stated | [[xiao-2025-ml-omics]] §3, p. 5 |
| Titer; yield of p-coumaric acid | 12.5; 154.9 | g/L; mg/g glucose | *Saccharomyces cerevisiae*; strain not stated | not stated | fed-batch; phosphoketolase pathway; E4P and PEP balanced | [[li-2024-phenolic-acids]] §5.2, p. 8; Table 2, p. 3 |
| Titer of p-coumaric acid, earlier strain | 1.93 | g/L | *Saccharomyces cerevisiae*; strain not stated | not stated | TAL from *F. johnsoniae* | [[li-2024-phenolic-acids]] §5.2, p. 8 |
| Titer of caffeic acid, strain RB209HU | 5.5 | g/L | *Saccharomyces cerevisiae* RB209HU | not stated | fed-batch; cofactor supply and recycling; yield 31.8 mg/g | [[li-2024-phenolic-acids]] §5.3, p. 8; Table 2, p. 3 |
| p-Coumaric acid improvement from phosphoketolase and phosphotransacetylase | >40 | % | *Saccharomyces cerevisiae*; strain not stated | not stated | heterologous PHK and PTA introduced | [[li-2024-phenolic-acids]] §3.2, p. 4 |
| Vanillin concentration significantly affecting growth; tolerated as the β-D-glucoside | 0.5; up to 25 | g/L | *Saccharomyces cerevisiae*; strain not stated | not stated | growth comparison; other conditions not stated | [[li-2024-phenolic-acids]] §4.5, p. 7 |
| Titer of β-farnesene | 130 (Table 2); more than 130 (text) | g/L | *Saccharomyces cerevisiae*; strain not stated | industrial | glucose; 200 000 L bioreactors; >30 strain improvement steps | [[chen-2020-terpenoid-flavor]] Table 2, p. 3; §Genomic…, p. 7 |
| Titer of bisabolene | 5.2 | g/L | *Saccharomyces cerevisiae*; strain not stated | not stated | glucose; Prb1, rox1, yjl064w, ypl062w deleted | [[chen-2020-terpenoid-flavor]] Table 2, p. 3 |
| Titer of lycopene | 3.28 | g/L | *Saccharomyces cerevisiae*; strain not stated | not stated | glucose; transcriptional control plus CrtE/CrtB/CrtI screening | [[chen-2020-terpenoid-flavor]] Table 2, p. 3 |
| Titer of lycopene, lipid body engineering | 2.37 | g/L | *Saccharomyces cerevisiae*; strain not stated | not stated | glucose; text gives ~2.4 g/L in a 5-day fed-batch | [[chen-2020-terpenoid-flavor]] Table 2, p. 3; §Genomic…, p. 8 |
| Titer of geraniol | 1.68 | g/L | *Saccharomyces cerevisiae*; strain not stated | not stated | glucose; geraniol synthase and erg20 engineered | [[chen-2020-terpenoid-flavor]] Table 2, p. 3 |
| Titer of β-carotene | 1.156 | g/L | *Saccharomyces cerevisiae*; strain not stated | not stated | glucose; sequential control of upstream, downstream and competing pathways | [[chen-2020-terpenoid-flavor]] Table 2, p. 3 |
| Titer of limonene, orthogonal NPP route | 0.9 | g/L | *Saccharomyces cerevisiae*; strain not stated | not stated | glucose; 6-fold over the GPP route | [[chen-2020-terpenoid-flavor]] Table 2, p. 3; §Diversification…, p. 3 |
| Titer of astaxanthin | 235 | mg/L | *Saccharomyces cerevisiae*; strain not stated | not stated | glucose; temperature control to decouple growth and production; no temperature printed | [[chen-2020-terpenoid-flavor]] Table 2, p. 3 |
| Titer of β-ionone | 183 | mg/L | *Saccharomyces cerevisiae*; strain not stated | not stated | glucose; CCD activity engineered | [[chen-2020-terpenoid-flavor]] Table 2, p. 3 |
| Lycopene specific yield, before and after lipid body engineering | 56.2 → 73.5 | mg/g dcw | *Saccharomyces cerevisiae*; strain not stated | not stated | lipid droplets created for storage | [[chen-2020-terpenoid-flavor]] §Genomic…, p. 8 |
| Growth-inhibiting concentration of limonene | 60 | mg/L | *Saccharomyces cerevisiae*; strain not stated | not stated | growth inhibition threshold | [[chen-2020-terpenoid-flavor]] §Genomic…, p. 7 |
| Fitness improvement after 200 generations of evolution to limonene | 9 | -fold | *Saccharomyces cerevisiae*; strain not stated | not stated | Tcb3p truncation identified by reverse engineering | [[chen-2020-terpenoid-flavor]] §Genomic…, p. 7 |
| Sequences in the 80 bp core-promoter benchmark | 102,954 | sequences | *Saccharomyces cerevisiae*; strain not stated | in silico | from a >30 million random-sequence GPRA in YPD medium; 110 bp trimmed by 30 bp flanks; from Vaishnav et al. | [[du-2024-synthetic-promoter]] p. 4 |
| Sequences in the 1,000 bp regulatory-sequence benchmark | 4,238 | sequences | *Saccharomyces cerevisiae*; strain not stated | in silico | RNA-seq expression; promoters, coding regions, terminators and UTRs; from Zrimec et al. | [[du-2024-synthetic-promoter]] p. 4 |
| Maximum generative sampling batch at 1,000 bp | 8 | sequences per batch | n/a (model on one GPU) | in silico | NVIDIA GeForce RTX 3090, single node; 10,000 at 50 bp | [[du-2024-synthetic-promoter]] p. 13 |

## Agreements & Contradictions

Register entries that involve this page:
- [[contradictions#yeast-robustness-to-product-toxicity]]: tension; status open

## Relationships

- **used-in-process** [[fed-batch-fermentation]]; [[metabolic-engineering]] of [[phenolic-acid]]s
- **produces** yeast biomass; ethanol (byproduct); [[p-coumaric-acid]] and [[caffeic-acid]]
- **uses** [[pentose-phosphate-pathway]] (phosphoketolase route) and the [[shikimate-pathway]]
- **produces** [[terpenoid]]s through the [[mevalonate-pathway]]: [[limonene]], [[geraniol]],
  [[beta-ionone]], [[beta-farnesene]], [[lycopene]], [[beta-carotene]], [[astaxanthin]]
  ([[chen-2020-terpenoid-flavor]])
- **uses** [[lipid-engineering]], [[enzyme-fusion]], [[adaptive-laboratory-evolution]],
  [[neryl-pyrophosphate]] routes in [[chen-2020-terpenoid-flavor]]
- **contrasts-with** [[escherichia-coli]] and [[corynebacterium-glutamicum]], which need their glucose
  phosphotransferase system replaced to free phosphoenolpyruvate

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §3, p. 5; reference 56, p. 22
- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): pp. 7, 8
- [[guo-2026-milk-proteins]] (`rational design milk proteins.pdf`): §3.1, p. 7; §3.2, p. 9
- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §2.1.1, p. 4; §2.1.2, p. 4;
  §2.2.1, p. 8; §2.3.1, p. 9; §3.2, pp. 14–15; §3.3.1, p. 15; §3.3.2, p. 16; Table 1, pp. 5–6
- [[li-2024-phenolic-acids]] (`08 metabolic engineering phenolic acids.pdf`): §3.1, p. 2; §3.2, p. 4;
  §4.5, p. 7; §5.2, p. 8; §5.3, p. 8; Table 2, p. 3
- [[chen-2020-terpenoid-flavor]] (`12 terpenoid flavor and fragrance.pdf`): §Pathway Design, p. 2;
  §Diversification of Terpenoid Structures, pp. 3–4; §Translational and Post-Translational Control…,
  pp. 6–7; §Genomic and Strain Optimization, pp. 7–8; Table 2, p. 3; Figs. 1–3, pp. 2, 4
- [[du-2024-synthetic-promoter]] (`15 synthetic promoter e.coli.pdf`): §AI-assisted promoter design process…, p. 4; §MDM generates sequences capturing essential biological features of high quality, pp. 4–5; §MDM training process, p. 13; §Comparisons of GC content and §Comparisons of k-mer frequency, p. 14; Figs 2D–2E, p. 5
