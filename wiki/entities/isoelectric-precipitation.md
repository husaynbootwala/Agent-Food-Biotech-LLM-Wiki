---
title: "Isoelectric precipitation"
type: entity
category: process
aliases: ["isoelectric point precipitation"]
sources: [guo-2026-milk-proteins, lu-2026-microbial-proteins]
approach: Not stated
created: 2026-10-22
updated: 2026-10-26
---

# Isoelectric precipitation

**Definition:** Precipitating a milk protein by bringing the broth to the protein's
[[isoelectric-point]]; in the review's comparison of purification routes it "is selective for casein,
bringing it down near pH 4.5 at about 77% purity without resolving the other targets"
([[guo-2026-milk-proteins]] §3.4, p. 10).

## Profile

| Field | Value |
|---|---|
| Steps or unit operations | a single precipitation step in the [[downstream-processing]] train, listed under precipitation in Fig. 2E ([[guo-2026-milk-proteins]] Fig. 2, p. 6; §3.4, p. 10); the review gives no further unit operations |
| Key parameters | pH, set near the target's isoelectric point (pH 4.5 for [[casein]]). [[lu-2026-microbial-proteins]] groups the method with the other solubility-based bulk steps that "exploit solubility differences for rapid bulk extraction", and its two worked cases turn on the precipitant rather than pH — ammonium sulfate with dialysis for [[phycocyanin]], and ammonium sulfate with ethanol for [[resilin-like-protein]] (§3.5, p. 17; §2.6.2, pp. 12–13); for the related salt and polysaccharide routes, the precipitant and the pH (hexametaphosphate; alginate at pH 3) (§3.4, p. 10) |
| Scale | not stated (§3.4, p. 10); not stated either for the two [[lu-2026-microbial-proteins]] cases, though the resilin one is described as a "column-free purification protocol" that replaced chromatography outright — the review's clearest such case, in a review that otherwise calls chromatography "indispensable" (§3.5, p. 17) |
| Approach combination | n/a: the review reports the purity and recovery figures from cited studies and does not describe how any precipitation route was designed or optimized (§3.4, p. 10) |
| Source wording | "whereas isoelectric precipitation is selective for casein, bringing it down near pH 4.5 at about 77% purity without resolving the other targets" (§3.4, p. 10) |
| Classification rationale | `Not stated`: no optimization approach is attributed to the precipitation routes (ingest inference) |
| Sources reviewed | [[guo-2026-milk-proteins]], [[lu-2026-microbial-proteins]] |

## Key Details

### Selective for casein only ([[guo-2026-milk-proteins]] §3.4, p. 10)

- One of three routes in a recent comparison of purification options for precision-fermented milk
  proteins, next to anion-exchange [[ion-exchange-chromatography]] and size-based membrane separation
  ([[ultrafiltration]]).
- It brings [[casein]] down near pH 4.5 at about 77% purity, but does not resolve the other targets.
- Selective precipitation of [[alpha-lactalbumin]] is listed separately as one of the two routes that
  have been used to fractionate α-lactalbumin from [[beta-lactoglobulin]] (§3.4, p. 10).

### Cheaper precipitation routes that trade purity for cost (§3.4, p. 10)

Because chromatography "is an awkward economic fit" for bulk milk proteins, "[c]heaper routes that give
up some purity are therefore attractive, and several work by precipitating the protein while leaving
soluble mannan behind":

- The food-grade salt hexametaphosphate "raises β-lactoglobulin from 26 to 72 wt%".
- Complex coacervation with alginate "has very recently recovered about 95% of recombinant
  β-lactoglobulin at pH 3".
- Because alginate is itself a food-grade gelling agent it need not be fully removed: "retaining a
  residual fraction gave a protein that gelled earlier and more strongly than the reference, whereas
  the unpurified protein could not gel at all".
- The review reads these as evidence of "a broader shift in downstream processing strategy, from
  maximizing purity toward delivering the functionality required in the final food matrix".
- Among the commercialization barriers, the same trade-off is stated plainly: "cheaper routes such as
  chemical precipitation lower cost and retain functionality but call for some sacrifice of purity"
  (§4.2, p. 13).

## Quantitative Data

Every value below is reported second-hand by this review from a cited primary study; the review states
no further conditions, so `Conditions` is `not stated` except where the review gives one.

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Casein purity by isoelectric precipitation | about 77% | % purity | not stated | not stated | near pH 4.5 | [[guo-2026-milk-proteins]] §3.4, p. 10 |
| beta-Lactoglobulin purity before hexametaphosphate precipitation | 26 | wt% | not stated | not stated | food-grade salt hexametaphosphate | [[guo-2026-milk-proteins]] §3.4, p. 10 |
| beta-Lactoglobulin purity after hexametaphosphate precipitation | 72 | wt% | not stated | not stated | food-grade salt hexametaphosphate | [[guo-2026-milk-proteins]] §3.4, p. 10 |
| Recovery of recombinant beta-lactoglobulin by complex coacervation | about 95% | % recovery | recombinant protein from yeast (species not stated) | not stated | alginate, pH 3; residual alginate retained | [[guo-2026-milk-proteins]] §3.4, p. 10 |

### In [[lu-2026-microbial-proteins]] (§2.6.2, pp. 12–13; §3.5, p. 17)

- Grouped with the other solubility-based bulk steps: "Precipitation techniques such as salting-out,
  isoelectric precipitation, and organic solvent fractionation exploit solubility differences for
  rapid bulk extraction" (§3.5, p. 17).
- **Two worked cases.** [[phycocyanin]] was isolated from cyanobacteria by "ammonium sulfate
  precipitation combined with overnight dialysis"; and [[resilin-like-protein]] was recovered by "a
  simplified, column-free purification protocol employing ammonium sulfate and ethanol
  precipitation", which "enabled efficient recovery of functional RLPs" (§3.5, p. 17; §2.6.2,
  pp. 12–13).
- The resilin case is the review's clearest example of precipitation replacing chromatography
  outright, in a review that otherwise calls chromatography "indispensable for obtaining
  research-grade and therapeutic proteins" (§3.5, p. 17). See [[downstream-processing]].

## Relationships

- **part-of** [[downstream-processing]]
- **used-in-process** [[precision-fermentation]]
- **produces** precipitated [[casein]], [[beta-lactoglobulin]]
- **measured-by** [[isoelectric-point]]
- **contrasts-with** [[ion-exchange-chromatography]], [[ultrafiltration]]

## Sources

- [[guo-2026-milk-proteins]] (`rational design milk proteins.pdf`): Fig. 2, p. 6; §3.4, p. 10;
  §4.2, p. 13
- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §2.6.2, pp. 12–13; §3.5, p. 17
