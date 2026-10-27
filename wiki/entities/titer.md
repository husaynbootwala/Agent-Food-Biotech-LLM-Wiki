---
title: "Titer"
type: entity
category: metric
aliases: ["expression level", "titre"]
sources: [guo-2026-milk-proteins, lu-2026-microbial-proteins, chen-2020-terpenoid-flavor]
created: 2026-10-22
updated: 2026-10-27
---

# Titer

**Definition:** The concentration of target protein reached in a fermentation, reported in Table 1 as
the "Expression level" of each precision-fermentation study, in g/L, mg/L, µg/mL or, for the plant
routes, as mg/g or µg/g with no basis stated ([[guo-2026-milk-proteins]] Table 1, pp. 11-12). The review's central caution about it: "Titer
alone is thus an unreliable proxy for a market-ready product" (§4.1, p. 12).

## Key Details

### Expression is no longer the bottleneck ([[guo-2026-milk-proteins]] §4.1, pp. 10-12)

- "[E]xpression is no longer the principal obstacle for most targets, with yeast and filamentous fungi
  as the leading high-titer chassis" (§4.1, p. 10).
- [[komagataella-phaffii]] reaches about 0.6 g/L human [[alpha-lactalbumin]] (§4.1, p. 10) and
  2.8–3.5 g/L recombinant [[lactoferrin]]; [[trichoderma-reesei]] and [[aspergillus-niger]] yield about
  1 g/L bovine [[beta-lactoglobulin]] and more than 1 g/L human lactoferrin (§4.1, p. 12).
- "Caseins span a wider band, from tens of mg/L in [[bacillus-subtilis]] to ∼1.45 g/L in
  [[escherichia-coli]] on lignocellulosic hydrolysate" ([[casein]], §4.1, p. 12).
- "Nonmicrobial routes—plant chloroplasts, *Nicotiana benthamiana*, and transgenic silkworm—remain
  lower yielding alternatives" ([[molecular-farming]], §4.1, p. 12).

### Why titer is an unreliable proxy (§4.1, p. 12)

> [!tension] High titer does not mean a native-like product
> "[T]iter and product fidelity are not inherently linked—high expression levels do not guarantee
> native-like modifications or function" (§4.1, p. 12). The decoupling is favourable for whey
> proteins, where recombinant β-lactoglobulin reproduces native structure, dimerization and
> emulsifying behaviour and recombinant α-lactalbumin retains native-like folding and activity. It is
> unfavourable for caseins and lactoferrin: "the gram-per-liter casein made in *Escherichia coli* is
> unphosphorylated, with native phosphorylation reconstituted only at small scale, and the highest
> titer lactoferrin carries predominantly non-native high-mannose glycans"
> ([[phosphorylation]], [[glycosylation]]). See [[post-translational-modification]].

- The gains behind Table 1 "are concentrated upstream": the table "reflects strain, signal peptide, and
  feeding optimization, whereas the determinants of commercial viability—performance in
  industrial-scale, gradient-rich bioreactors, downstream removal of host impurities such as yeast
  mannans, and process economics remain comparatively neglected. These, not expression titer, are now
  the binding constraints on commercialization" ([[fermentation-scale-up]],
  [[downstream-processing]], §4.1, p. 12).
- The same caution governs sequence design: future [[codon-optimization]] frameworks "should
  incorporate evaluation metrics that extend beyond expression yield to include solubility, secretion
  efficiency, the proportion of correctly folded conformers, and retention of end-use functionality"
  (§6.1, p. 18).
- And the review's conclusions: reported titers "are largely achieved under optimized laboratory or
  pilot-scale conditions", so translation to industrial bioreactors "remains an underappreciated
  challenge" (§7, p. 19).

### The economic threshold (§4.2, p. 12)

- Food proteins "have to be made at far higher titer, yield, and volumetric productivity" than
  pharmaceutical recombinant proteins.
- "Nielsen and colleagues set the titer needed for cost-efficiency at above roughly 50 g/L, which turns
  strain engineering, secretory expression, media cost, scale-up control, and downstream purification
  into the factors that decide success" (§4.2, p. 12). Every value in Table 1 sits far below that
  threshold (ingest observation; Table 1, pp. 11-12).
- [[lactoferrin]] is the exception to the economics rather than to the titer: scarce in milk, expensive
  to extract and high-priced, "so even at a moderate titer it is the target most likely to pay off
  through precision fermentation" (§4.2, p. 13).


### In [[chen-2020-terpenoid-flavor]]

- **It is one leg of a three-part target the review uses throughout**: "high titers, rates, and yields
  (TRYs)", the phrase appearing in the abstract, the introduction and the outlook
  (Abstract, p. 1; §INTRODUCTION, p. 1; §OUTLOOK, p. 8).
- **The review's own table reports titer almost alone.** Of the 34 rows of Table 2, every one gives a
  titer and none gives a temperature, pH, medium, process mode or duration; three give no carbon source
  either (count over Table 2; ingest observation) (Table 2, p. 3;
  [[extracted/chen-2020-terpenoid-flavor/gaps.md|gaps]] item 10). Titers from it therefore cannot be
  compared with one another (§7.7).
- **Two rows are not whole-cell titers at all** — the cell-free limonene and sabinene results — and one
  is reported "in organic layer" rather than in broth, so the quantity measured differs between rows
  carrying the same unit (Table 2, p. 3; ingest observation).
- **The review itself says titer is the wrong sole measure.** "Only a handful of reports demonstrated
  production yields anywhere near the theoretical yields of terpenoid compounds", and its one
  near-theoretical case is reported as a carbon yield, 0.22 g-viridiflorol/g-glucose, alongside the
  titer range 25.7−30 g/L (§OUTLOOK, p. 8). See [[viridiflorol]].
- **Its largest titer comes with its one stated vessel** (ranking and count over all 34 Table 2 rows and the body text; ingest observation): >130 g/L [[beta-farnesene]] in 200 000 L
  bioreactors (§Genomic…, p. 7) — the one row in the review that can be placed on an industrial scale.

## Quantitative Data

Every value below is reported second-hand by this review from a cited primary study; the review states
no further conditions, so `Conditions` carries only what the review prints. `Scale` is recorded as
`bench` where Table 1 states a laboratory bioreactor volume and `not stated` where it gives none; the
review does not itself classify the scale of these runs (ingest inference).

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Titer threshold for cost-efficiency | above roughly 50 | g/L | not stated | not stated | not stated | [[guo-2026-milk-proteins]] §4.2, p. 12 |
| Titer of human alpha-lactalbumin | ~ 0.6 | g/L | [[komagataella-phaffii]] | bench | methanol-free expression; 3-L bioreactor | [[guo-2026-milk-proteins]] §4.1, p. 10; Table 1, pp. 11-12 |
| Titer of recombinant lactoferrin | 2.8–3.5 | g/L | [[komagataella-phaffii]] | bench | range given in the text for two cited studies; Table 1 lists 2.8 and 3.1 g/L for the same two (see note below) | [[guo-2026-milk-proteins]] §4.1, p. 12 |
| Titer of bovine beta-lactoglobulin | ~ 1 | g/L | [[trichoderma-reesei]] | bench | 1-L bioreactor | [[guo-2026-milk-proteins]] §4.1, p. 12; Table 1, pp. 11-12 |
| Titer of human lactoferrin | > 1 | g/L | [[trichoderma-reesei]], [[aspergillus-niger]] | bench | 5-L bioreactor and 5-L fermenter | [[guo-2026-milk-proteins]] §4.1, p. 12; Table 1, pp. 11-12 |
| Titer of human alphas1-casein | 1.45 | g/L | [[escherichia-coli]] | bench | lignocellulosic hydrolysate as carbon source; 2-L bioreactor | [[guo-2026-milk-proteins]] §4.1, p. 12; Table 1, pp. 11-12 |
| Titer of bovine alphas1-casein | 56.9 | mg/L | [[bacillus-subtilis]] (genome-reduced strain) | bench | 12-L fed-batch fermentation | [[guo-2026-milk-proteins]] Table 1, pp. 11-12 |
| Titer of human alpha-lactalbumin with disulfide isomerase coexpression | 0.056 | g/L | [[komagataella-phaffii]] | bench | 3-L bioreactor; PDI coexpression | [[guo-2026-milk-proteins]] Table 1, pp. 11-12 |
| Titer gain from PDI coexpression | + 27% | % titer | [[komagataella-phaffii]] | bench | 3-L bioreactor | [[guo-2026-milk-proteins]] Table 1, pp. 11-12 |
| Titer of human alpha-lactalbumin in tobacco chloroplast | 2.34 | mg/g | *Nicotiana tabacum* cv. Perega | not stated | first expression of alpha-LA in tobacco | [[guo-2026-milk-proteins]] Table 1, pp. 11-12 |
| Titer of human alpha-lactalbumin from freeze-dried chloroplasts | 66.5 | mg/g | *Nicotiana tabacum* cv. Perega | not stated | freeze-dried tobacco chloroplast expression system | [[guo-2026-milk-proteins]] Table 1, pp. 11-12 |
| Titer of human alpha-lactalbumin | 122.04 | µg/mL | [[bacillus-subtilis]] | not stated | promoter and signal-peptide screening | [[guo-2026-milk-proteins]] Table 1, pp. 11-12 |
| Carbon-conversion efficiency for bovine beta-lactoglobulin | > 70% | % carbon conversion | [[trichoderma-reesei]] as printed; the cited study's title names *Aspergillus oryzae* | not stated | pH 6.9; 36°C; C-factor 1.23x; expression level not reported | [[guo-2026-milk-proteins]] Table 1, pp. 11-12 |
| Titer of porcine lactoferrin | 2.8 | g/L | [[komagataella-phaffii]] | bench | 5-L bioreactor; novel glucose-inducible expression system | [[guo-2026-milk-proteins]] Table 1, pp. 11-12 |
| Gain over conventional methanol induction for porcine lactoferrin | more than 30-fold | fold | [[komagataella-phaffii]] | bench | glucose induction vs conventional methanol induction | [[guo-2026-milk-proteins]] Table 1, pp. 11-12 |
| Titer of porcine lactoferrin under conventional methanol induction | 87 | mg/L | [[komagataella-phaffii]] | not stated | conventional methanol induction | [[guo-2026-milk-proteins]] Table 1, pp. 11-12 |
| Titer of human lactoferrin in *N. benthamiana* | 40 | µg/g | *Nicotiana benthamiana* | not stated | antibacterial activity confirmed; the basis of the per-gram figure is not stated | [[guo-2026-milk-proteins]] Table 1, pp. 11-12 |
| Titer of human lactoferrin | 3.1 | g/L | [[komagataella-phaffii]] | bench | 3-L bioreactor; signal-peptide screening and coexpressed protein kinases | [[guo-2026-milk-proteins]] Table 1, pp. 11-12 |
| Titer of human lactoferrin | 1.349 | g/L | [[trichoderma-reesei]] | bench | 5-L bioreactor; first T. reesei lactoferrin platform | [[guo-2026-milk-proteins]] Table 1, pp. 11-12 |
| Titer of human lactoferrin | 1.02 | g/L | [[aspergillus-niger]] | bench | 5-L fermenter | [[guo-2026-milk-proteins]] Table 1, pp. 11-12 |

> [!uncertain] Text and table differ on the lactoferrin range
> §4.1 gives "recombinant lactoferrin 2.8–3.5 g/L" in [[komagataella-phaffii]] citing two studies
> (§4.1, p. 12), while Table 1 lists those two studies at 2.8 g/L (porcine, 5-L bioreactor) and
> 3.1 g/L (human, 3-L bioreactor); no 3.5 g/L figure appears in the table (Table 1, pp. 11-12).
> (ingest observation)
> See [[contradictions#lactoferrin-titre-text-versus-table-1]].

> [!contradiction] Host of the β-lactoglobulin optimization row
> The row carrying the pH 6.9 / 36 °C / C-factor 1.23× conditions and the > 70% carbon-conversion
> efficiency gives [[trichoderma-reesei]] as the host (Table 1, pp. 11-12), while its reference
> (M. B. Nielsen et al. 2025, reference list, p. 22) is titled for an industrial *Aspergillus oryzae*
> host. The values are recorded as the table prints them.
> See [[contradictions#guo-beta-lactoglobulin-row-cited-to-aspergillus-oryzae]].

Table 1 records "Not reported" expression levels for two entries: the *E. coli* αs1-casein
phosphorylated via PrkD and YabT, and the fermentation-condition-optimized *T. reesei*
β-lactoglobulin; the human αs1-casein row for the T7-BOOST system in *B. subtilis* has an empty
expression-level cell in the printed table (Table 1, pp. 11-12).

## Agreements & Contradictions

Register entries that involve this page:

- [[contradictions#lactoferrin-titre-text-versus-table-1]]: contradiction (within one source); status open
- [[contradictions#guo-beta-lactoglobulin-row-cited-to-aspergillus-oryzae]]: contradiction (within one source); status open

### In [[lu-2026-microbial-proteins]]: the review's organising measure, and its limits (Table 1, pp. 5–8; §3.4, p. 16)

- Titer is the one quantity this review reports for almost every result: Table 1's Titers column
  carries a value for 28 of its 29 rows, and each class summary ranks hosts by it (Table 1,
  pp. 5–8). It is also one of the three fermentation outcomes the review names, with yield and
  productivity (§3.4, p. 16).
- **The units are not consistent.** The same column holds mg/L, U/mL, U/mg and nmol/g DCW, sometimes
  within one row (the protease row reads "5200 ± 230 U/mL; 12,870 mg/L"), and no activity unit is
  defined anywhere in the article. Values in different units cannot be compared (ingest
  observation; [[extracted/lu-2026-microbial-proteins/gaps.md|gaps]] item 8).
- **Nor are the conditions.** Table 1 gives a host and a value; temperature, pH, medium, feeding and
  duration appear only where the body text happens to add a vessel size, so even same-unit titers
  are not strictly comparable (gaps 9).
- **The review's own caution about scale:** "Shake-flask data are often poorly predictive of
  fermenter performance due to uncontrolled pH, limited aeration, inadequate mixing, and evaporation
  effects" (§3.4, p. 16) — a titer therefore belongs to its vessel. See [[fermentation-scale-up]].
- **And its conclusion that titer is no longer the binding constraint:** translation to food "remains
  fundamentally constrained by biological and process-level complexity rather than by protein yield
  alone" (§5, p. 23).

## Relationships

- **is-a** metric of [[precision-fermentation]]
- **measured-by** not stated in this source (Table 1 reports expression levels without assay detail)
- **used-by** [[codon-optimization]], [[signal-peptide]] engineering,
  [[unfolded-protein-response]] engineering, [[fed-batch-fermentation]] feeding optimization (the
  levers the review reports as raising it)
- **contrasts-with** [[post-translational-modification]] fidelity (not linked to titer)
- **part-of** the commercialization barriers discussed with [[fermentation-scale-up]] and
  [[downstream-processing]]

## Sources

- [[guo-2026-milk-proteins]] (`rational design milk proteins.pdf`): §4.1, pp. 10-12;
  Table 1, pp. 11-12; §4.2, pp. 12–13; §6.1, p. 18; §7, p. 19
- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §3.4, p. 16; §5, p. 23; Table 1,
  pp. 5–8
- [[chen-2020-terpenoid-flavor]] (`12 terpenoid flavor and fragrance.pdf`): Abstract, p. 1; §INTRODUCTION, p. 1; §Genomic and Strain Optimization, p. 7; §OUTLOOK, p. 8; Table 2, p. 3
