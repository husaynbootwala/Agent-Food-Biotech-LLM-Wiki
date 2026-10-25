---
title: "Heme biosynthesis pathway"
type: entity
category: pathway
aliases: ["heme pathway", "C4 pathway", "C5 pathway", "coproporphyrin-dependent pathway"]
sources: [lu-2026-microbial-proteins]
created: 2026-10-23
updated: 2026-10-23
---

# Heme biosynthesis pathway

**Definition:** The biosynthetic route to heme, the cofactor every globin needs. In the review it is
the single most-engineered pathway: reconstructing or amplifying it is the strategy Table 1 gives for
soybean, *Vigna angularis*, porcine and bovine globin production, and the route choice within it
"critically determines the efficiency of heme production, which in turn directly influences the
successful expression and assembly of functional Hb"
([[lu-2026-microbial-proteins]] §3.3.1, p. 15; Table 1, p. 5).

## Key Details

### The route choice ([[lu-2026-microbial-proteins]] §3.3.1, p. 15)

"A case in point is the choice between the C4 and C5 pathways for heme synthesis. This selection
critically determines the efficiency of heme production." The review names the two routes and the
consequence, and gives no comparison of their yields. A third variant appears in the
[[corynebacterium-glutamicum]] work: "implementation of the coproporphyrin-dependent pathway",
part of the package that gave a 90.75-fold heme titer increase (§3.3.2, p. 15).

### How it is engineered, host by host

| Host | Intervention | Result |
|---|---|---|
| [[kluyveromyces-marxianus]] | heme biosynthesis modules integrated via yeast artificial chromosomes; more active heme synthases screened; lsc1 and ssn3 deleted | 7270 mg/L S-Hb, heme 66.32 mg/L (§2.1.1, p. 4; §3.3.1, p. 15) |
| [[saccharomyces-cerevisiae]] | δ-aminolevulinic acid supplementation and HEM1 overexpression; strategic subcellular localization of heme enzymes; CRISPR disruption of heme-degrading genes | 85.9 and 68.9 mg/L myoglobin (§2.1.2, p. 4; §3.3.1, p. 15; §3.3.2, p. 16) |
| [[komagataella-phaffii]] | KU70 deletion to raise homologous recombination, then stable integration of eight heme biosynthesis genes | 3500 mg/L Hb in a 10-L bioreactor (§3.3.2, p. 15) |
| [[corynebacterium-glutamicum]] | iterative multimodule optimization: precursor supply, metabolic flux redirection, coproporphyrin-dependent pathway, ΔhrtBA | 90.75-fold heme increase; S-Hb 1100, clover Hb 1120, porcine Mb 1140 mg/L in shake flasks (§3.3.2, p. 15) |

### Two levers, not one

The review separates supply from loss. Supply is raised by precursor feeding
(δ-aminolevulinic acid), gene dosage (eight genes integrated), better enzymes (heme synthase
screening) and compartmentalization ("strategic subcellular localization of these enzymes
significantly improved the efficiency of heme production", §3.3.1, p. 15). Loss is cut by deleting
heme-degrading genes in *S. cerevisiae* and the heme-export system hrtBA in *C. glutamicum*
(§3.3.2, pp. 15–16; ingest inference on the hrtBA function, which the review names without
explaining).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Heme titer increase, iterative multimodule optimization | 90.75 | -fold | [[corynebacterium-glutamicum]] | flask | precursor supply, flux redirection, coproporphyrin-dependent pathway; baseline strain not described | [[lu-2026-microbial-proteins]] §3.3.2, p. 15 |
| Heme content alongside the record S-Hb titer | 66.32 | mg/L | [[kluyveromyces-marxianus]] | not stated | heme modules on yeast artificial chromosomes; Δlsc1 Δssn3 | [[lu-2026-microbial-proteins]] §2.1.1, p. 4 |
| Heme biosynthesis genes integrated after KU70 deletion | 8 | count | [[komagataella-phaffii]] | bench | 10-L bioreactor; gave 3500 mg/L Hb | [[lu-2026-microbial-proteins]] §3.3.2, p. 15 |

## Relationships

- **part-of** the metabolic engineering of every globin host in the review
- **used-by** [[hemoglobin]], [[soy-leghemoglobin]], [[myoglobin]]
- **uses** [[crispr-cas9]] (for the knockouts and integrations that modify it)
- **produces** heme, the cofactor that limits functional globin assembly
- **used-in-process** [[precision-fermentation]]

## Sources

- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §2.1.1, p. 4; §2.1.2, p. 4;
  §3.3.1, p. 15; §3.3.2, pp. 15–16; Table 1, p. 5
