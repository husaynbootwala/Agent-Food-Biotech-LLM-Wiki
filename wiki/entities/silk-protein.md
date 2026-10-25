---
title: "Silk protein"
type: entity
category: gene-protein
aliases: ["spider silk", "spidroin", "MaSp1s", "recombinant silk"]
sources: [lu-2026-microbial-proteins]
created: 2026-10-23
updated: 2026-10-23
---

# Silk protein

**Definition:** Recombinant spider silk proteins (spidroins), "attracted significant interest due to
their exceptional mechanical strength, biocompatibility, and biodegradability", produced in bacterial
hosts as a special functional [[alternative-protein]]
([[lu-2026-microbial-proteins]] §2.6.1, p. 12).

## Key Details

### Production ([[lu-2026-microbial-proteins]] §2.6.1, p. 12; Table 1, p. 8)

- **[[bacillus-megaterium]], ~100 mg/L in flask culture.** Secretory production "via the Sec secretion
  pathway, with signal sequence selection identified as critical for successful extracellular
  localization". "Targeted amino-acid supplementation in minimal media dramatically increased
  production by 135%… potentially by alleviating metabolic bottlenecks in ATP and NADPH regeneration."
  Secretion also "mitigate[d] silk protein toxicity and enhance[d] host performance in glucose-based
  media" — the review's clearest case of secretion solving a toxicity problem rather than a
  purification one.
- **[[escherichia-coli]], up to 1112.2 mg/L.** A strain engineered for spidroin production "achieved
  titers 4–33 times higher than conventional BL21(DE3), while bioprocess optimization utilizing
  extended culturing and attenuated induction further increased recombinant silk titers sevenfold".
  For the low-molecular-weight spidroin MaSp1s, "soluble expression was enabled by SUMO fusion tags and
  self-shearing intein peptides. RSM optimization in shake-flask fermentation yielded 218.9 mg/L for
  rMaSp1 and 95.76 mg/L for its dimer rMaSp1s-2Core, with scale-up to 5-L fermenters achieving
  impressive titers of 1112.2 mg/L and 297.8 mg/L, respectively, through metal ion supplementation and
  feeding strategy optimization." See [[response-surface-methodology]].
- Table 1 gives a third *E. coli* value, 201 mg/L, for the extended-culturing study; the text reports
  that work only as relative improvements, so the absolute number exists only in the table (ingest
  observation; [[extracted/lu-2026-microbial-proteins/gaps.md|gaps]] item 12).

### Food applications are material, not nutritional ([[lu-2026-microbial-proteins]] §2.6.1, p. 12)

- **Sericin**, "typically discarded as waste by the sericulture and textile industries during the
  degumming process, can be repurposed for food packaging and as a functional food component", and
  works in "films, coatings, or packaging materials" when combined with other biomaterials.
- **Silk fibroin**, "the most abundant protein in raw silk fiber", self-assembles into films and
  coatings for fruit and vegetables that "slow down water loss and reduce oxidative stress, thereby
  extending the shelf life of produce". See [[shelf-life]].
- Both routes are framed as valorizing waste cocoons and silk by-products rather than as fermentation
  products — the spidroin work above is the fermentation route.
- "Regulatory acceptance for recombinant silk and RLP in food applications remains nascent" (§2.6.2,
  p. 13). No approval is named in any jurisdiction.

## Variants

| Variant | Mutations or genotype | Parent | Approach | Measured change | Conditions & scale | Source |
|---|---|---|---|---|---|---|
| rMaSp1 (low-molecular-weight spidroin MaSp1s) | SUMO fusion tag plus self-shearing intein | n/a | Heterologous expression | 218.9 mg/L → 1112.2 mg/L | shake flask → 5-L fermenter with metal ion supplementation; [[escherichia-coli]] | [[lu-2026-microbial-proteins]] §2.6.1, p. 12 |
| rMaSp1s-2Core (dimer) | as above, dimeric construct | rMaSp1s | Heterologous expression | 95.76 mg/L → 297.8 mg/L | shake flask → 5-L fermenter; [[escherichia-coli]] | [[lu-2026-microbial-proteins]] §2.6.1, p. 12 |
| Spidroin in an engineered *E. coli* strain | not stated | BL21(DE3) comparison strain | Heterologous expression | 4–33× over BL21(DE3); a further sevenfold from extended culturing and attenuated induction; 201 mg/L in Table 1 | not stated; [[escherichia-coli]] | [[lu-2026-microbial-proteins]] §2.6.1, p. 12; Table 1, p. 8 |
| Secreted spider silk | Sec-pathway signal sequence | n/a | Heterologous expression | ~100 mg/L, +135% from amino-acid supplementation | flask, minimal medium; [[bacillus-megaterium]] | [[lu-2026-microbial-proteins]] §2.6.1, p. 12; Table 1, p. 8 |

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Titer of rMaSp1 spidroin | 1112.2 | mg/L | [[escherichia-coli]] | bench | 5-L fermenter; SUMO fusion and self-shearing intein; metal ion supplementation and feeding optimization | [[lu-2026-microbial-proteins]] §2.6.1, p. 12; Table 1, p. 8 |
| Titer of rMaSp1 before scale-up | 218.9 | mg/L | [[escherichia-coli]] | flask | shake flask; RSM optimization | [[lu-2026-microbial-proteins]] §2.6.1, p. 12 |
| Titer of the rMaSp1s-2Core dimer | 297.8 | mg/L | [[escherichia-coli]] | bench | 5-L fermenter; from 95.76 mg/L in shake flask | [[lu-2026-microbial-proteins]] §2.6.1, p. 12 |
| Titer of recombinant silk | 201 | mg/L | [[escherichia-coli]] | not stated | extended culturing and attenuated induction; printed only in Table 1 | [[lu-2026-microbial-proteins]] Table 1, p. 8 |
| Titer of secreted spider silk | ~100 | mg/L | [[bacillus-megaterium]] | flask | minimal medium with targeted amino-acid supplementation; Sec secretion pathway | [[lu-2026-microbial-proteins]] §2.6.1, p. 12; Table 1, p. 8 |
| Production increase from amino-acid supplementation | 135 | % | [[bacillus-megaterium]] | flask | minimal media | [[lu-2026-microbial-proteins]] §2.6.1, p. 12 |
| Titer of the engineered strain vs. BL21(DE3) | 4–33 | × | [[escherichia-coli]] | not stated | strain engineering only | [[lu-2026-microbial-proteins]] §2.6.1, p. 12 |

## Relationships

- **produced-by** [[escherichia-coli]], [[bacillus-megaterium]]
- **part-of** the special functional class of [[alternative-protein]]
- **uses** [[response-surface-methodology]], [[signal-peptide]]
- **improves** [[shelf-life]] of produce, as fibroin films and coatings
- **contrasts-with** [[resilin-like-protein]] (the other special functional protein here)
- **used-in-process** [[precision-fermentation]]

## Sources

- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §2.6.1, p. 12; §2.6.2, p. 13;
  Table 1, p. 8
