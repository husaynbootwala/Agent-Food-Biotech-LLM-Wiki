---
title: "Ultrafiltration"
type: entity
category: process
aliases: ["UF"]
sources: [guo-2026-milk-proteins]
approach: Not stated
created: 2026-10-22
updated: 2026-10-22
---

# Ultrafiltration

**Definition:** Size-based membrane separation used in the [[downstream-processing]] of
precision-fermented milk proteins, both for clarification and for fractionating the whey proteins.
The review's verdict on it as a purification step is negative for the main impurity: "Because mannan
overlaps the proteins in size, roughly 2–242 kDa, size-based membrane separation removes it poorly, so
charge-based methods work better" ([[guo-2026-milk-proteins]] §3.4, p. 10).

## Profile

| Field | Value |
|---|---|
| Steps or unit operations | micro-/ultrafiltration for clarification, as an alternative to centrifugation for removing cells from the broth ([[guo-2026-milk-proteins]] §3.4, p. 10; Fig. 2, p. 6); cascaded ultrafiltration as a fractionation step for the whey proteins (§3.4, p. 10) |
| Key parameters | the size difference between the species to be separated; the review gives no membrane cut-offs, pressures or stage numbers, only that the mannan range of roughly 2–242 kDa overlaps the target proteins and that [[alpha-lactalbumin]] and [[beta-lactoglobulin]] are close in size (§3.4, p. 10) |
| Scale | not stated (§3.4, p. 10) |
| Approach combination | n/a: the review reports the use of cascaded ultrafiltration from a cited study and does not describe how it was designed or optimized (§3.4, p. 10) |
| Source wording | "Because mannan overlaps the proteins in size, roughly 2–242 kDa, size-based membrane separation removes it poorly, so charge-based methods work better" (§3.4, p. 10) |
| Classification rationale | `Not stated`: no optimization approach is attributed to the filtration steps anywhere in the article (ingest inference) |

## Key Details

### Why it fails on mannan ([[guo-2026-milk-proteins]] §3.4, p. 10)

- Mannans are the dominant impurity of yeast broths, at 52%–66% of the dry matter, and span roughly
  2–242 kDa, overlapping the target proteins in size.
- Size-based membrane separation therefore removes mannan poorly, and the review puts charge-based
  methods ([[ion-exchange-chromatography]]) and precipitation
  ([[isoelectric-precipitation]]) ahead of it for that job.

### Where it is still used (§3.4, p. 10)

- **Clarification.** When the host secretes the protein, as [[komagataella-phaffii]] and
  [[trichoderma-reesei]] do, "the cells are removed by centrifugation or microfiltration and the
  protein is captured from the clarified broth". Fig. 2E lists micro-/ultrafiltration among the
  downstream operations for protein clarification and purification (Fig. 2, p. 6).
- **Whey protein fractionation.** α-Lactalbumin and β-lactoglobulin "are harder to separate from one
  another, since [they] are close in size and both acidic"; cascaded ultrafiltration and selective
  precipitation of α-lactalbumin "have both been used to fractionate them".
- Membrane separation is also listed among the measures that reduce production cost, alongside
  low-cost feedstocks, high-density or continuous fermentation and simplified purification (§4.2,
  p. 12).

## Quantitative Data

Every value below is reported second-hand by this review from a cited primary study; the review states
no further conditions, so `Conditions` is `not stated` except where the review gives one.

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Mannan molecular-weight range | roughly 2–242 | kDa | yeast systems (species not stated) | not stated | not stated | [[guo-2026-milk-proteins]] §3.4, p. 10 |
| Mannan share of broth dry matter | 52%–66% | % of dry matter | yeast systems (species not stated) | not stated | not stated | [[guo-2026-milk-proteins]] §3.4, p. 10 |

## Relationships

- **part-of** [[downstream-processing]]
- **used-in-process** [[precision-fermentation]]
- **contrasts-with** [[ion-exchange-chromatography]], [[isoelectric-precipitation]]
- **produces** fractionated [[alpha-lactalbumin]] and [[beta-lactoglobulin]], [[whey-protein]]

## Sources

- [[guo-2026-milk-proteins]] (`rational design milk proteins.pdf`): Fig. 2, p. 6; §3.4, p. 10;
  §4.2, p. 12
