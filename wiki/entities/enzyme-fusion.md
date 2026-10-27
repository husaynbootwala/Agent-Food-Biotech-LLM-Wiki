---
title: "Enzyme fusion"
type: entity
category: engineering-method
aliases: ["enzyme-fusion", "co-localization", "substrate channelling"]
sources: [chen-2020-terpenoid-flavor]
created: 2026-10-27
updated: 2026-10-27
---

# Enzyme fusion

**Definition:** Joining two pathway enzymes into one polypeptide, or anchoring one to a membrane
protein, so that the intermediate passes between them directly: "Fusion of enzymes is often used to
bring two pathway enzymes into close proximity, thereby reducing diffusional limitations and
overcoming intermediate toxicity effects by substrate channelling"
([[chen-2020-terpenoid-flavor]] §Translational and Post-Translational Control…, p. 7).

## Key Details

### In [[chen-2020-terpenoid-flavor]]

- **It is the review's post-translational tier**, the third of the three control layers of Fig. 3
  (p. 4), used when the problem is where an enzyme is rather than how much of it there is: "the spatial
  distribution of the biosynthetic pathway enzymes can be post-translationally controlled to increase
  pathway flux and minimize cross-talk. This strategy is particularly important when the pathway
  intermediates are toxic or less stable in the cellular environment or the substrates are localized in
  specialized compartments in the cell" (§Translational…, p. 7).
- **Three worked examples, all in carotenoid metabolism**, where the substrate sits in the membrane:
  1. **GlpF–CrtW–CrtZ**: the membrane-bound glycerol transporter GlpF fused to the N-terminus of CrtW
     and CrtZ "improved the yield of astaxanthin by more than 2-fold" (p. 7). See [[astaxanthin]].
  2. **CCD–LcyE**: fusing [[carotenoid-cleavage-dioxygenase]] to the membrane protein LcyE, which makes
     its substrate ε-carotene, "would localize the CCD enzyme to the membrane and bring the enzyme
     closer to its substrate"; consistent with that, "longer linker length were preferred and resulted
     in a 2.5-fold improvement in the overall productivity" (p. 7).
  3. **Idi–CrtE peptide tags**: fusing them "in a 1:2 stoichiometry, allowing efficient substrate
     transfer to CrtE and effectively improved lycopene titer by 58%" (p. 7). See [[lycopene]].
- **Linker length is a design variable with evidence behind it**, not a detail: the 2.5-fold gain is
  attributed to it directly (p. 7).
- **The stated aims are three**, and the review distinguishes them: reducing diffusion, overcoming
  intermediate toxicity, and reaching substrates held in a compartment (p. 7).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Astaxanthin yield improvement, GlpF–CrtW–CrtZ | more than 2 | -fold | not stated | not stated | transporter fused to the N-terminus of both enzymes | [[chen-2020-terpenoid-flavor]] §Translational…, p. 7 |
| Productivity improvement from longer linkers, CCD–LcyE | 2.5 | -fold | not stated | not stated | linker length regulates fusion protein activity | [[chen-2020-terpenoid-flavor]] §Translational…, p. 7 |
| Lycopene titer increase, Idi–CrtE peptide tags | 58 | % | [[saccharomyces-cerevisiae]] | not stated | 1:2 stoichiometry | [[chen-2020-terpenoid-flavor]] §Translational…, p. 7 |

## Relationships

- **part-of** [[metabolic-engineering]]
- **improves** [[titer]]
- **uses** [[carotenoid-cleavage-dioxygenase]], [[prenyltransferase]]
- **used-in-process** [[precision-fermentation]]
- **contrasts-with** [[dynamic-regulation]] (transcriptional control of the same pathways)

## Sources

- [[chen-2020-terpenoid-flavor]] (`12 terpenoid flavor and fragrance.pdf`): §Translational and
  Post-Translational Control and Enzyme Engineering, p. 7; Fig. 3, p. 4
