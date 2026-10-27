---
title: "In situ product recovery"
type: entity
category: process
aliases: ["ISPR", "in situ extraction", "two-phase fermentation", "organic overlay"]
sources: [chen-2020-terpenoid-flavor]
approach: [Not stated]
created: 2026-10-27
updated: 2026-10-27
---

# In situ product recovery

**Definition:** Capturing a secreted product into a second phase during the fermentation itself: "By
introducing an organic layer to in situ capture the secreted terpenoids, the toxic effect on the host
cells can be reduced" ([[chen-2020-terpenoid-flavor]] §Genomic and Strain Optimization, p. 8).

## Profile

| Field | Value |
|---|---|
| Steps or unit operations | an organic layer is introduced into the fermentation and the volatile product partitions into it as it is secreted; the one worked example uses "green and cheap vegetable oils to extract >98% (−)-α-bisabolol from fermentation broth" ([[chen-2020-terpenoid-flavor]] §Genomic…, p. 8). No separation of the two phases afterwards is described |
| Key parameters | none given. The review names no solvent-to-broth ratio, no addition time, no temperature and no partition coefficient; the only parameter implied is the choice of organic phase (ingest observation) |
| Scale | `not stated`. Neither the bisabolol example nor the limonene organic-layer row in Table 2 states a vessel or volume ([[chen-2020-terpenoid-flavor]] §Genomic…, p. 8; Table 2, p. 3) |
| Approach combination | n/a; a single strategy, applied without an optimization procedure being described |
| Source wording | "Most monoterpenes and sesquiterpenes are volatile and can be secreted outside the cells. By introducing an organic layer to in situ capture the secreted terpenoids, the toxic effect on the host cells can be reduced"; Table 2 records it as "in situ recovery of product with vegetable oil to reduce toxicity" (§Genomic…, p. 8; Table 2, p. 3) |
| Classification rationale | `Not stated`: the review describes the strategy and its result but no optimization method — no factor design, no model, no iteration — so none of the `approach` values applies on the evidence given (ingest inference) |

## Key Details

### In [[chen-2020-terpenoid-flavor]]

- **It works because of what the products are.** Monoterpenes and sesquiterpenes are volatile and
  secreted, so a second phase can reach them; the carotenoids are not, which is why they need
  [[membrane-engineering]] and [[lipid-engineering]] instead (§Genomic…, p. 8).
- **Its stated purpose is toxicity relief, not yield.** It is introduced as one of the ways round
  [[product-toxicity]], alongside efflux transporters and tolerance evolution (§Genomic…, p. 8).
- **Two results rest on it**: 9.1 g/L [[bisabolol]] in *E. coli*, with >98% of the (−)-α-bisabolol
  recovered from the broth into vegetable oil, and the 2.7 g/L [[limonene]] figure, which Table 2
  reports explicitly as "2.7 g/L in organic layer" rather than as a broth titer (Table 2, p. 3;
  §Genomic…, p. 8). The limonene row's strategy cell credits the glycerol medium rather than the
  overlay, so the overlay's own contribution there is not separated (ingest observation).
- **The vegetable-oil choice is argued on cost and greenness**, not only on partitioning (§Genomic…,
  p. 8).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| (−)-α-Bisabolol extracted from broth by vegetable oil | more than 98 | % | [[escherichia-coli]] | not stated | green and cheap vegetable oils | [[chen-2020-terpenoid-flavor]] §Genomic…, p. 8 |
| Bisabolol titer with in situ recovery | 9.1 | g/L | [[escherichia-coli]] | not stated | glycerol | [[chen-2020-terpenoid-flavor]] Table 2, p. 3 |
| Limonene reported in the organic layer | 2.7 | g/L in organic layer | [[escherichia-coli]] | not stated | glycerol | [[chen-2020-terpenoid-flavor]] Table 2, p. 3 |

## Relationships

- **part-of** [[downstream-processing]]
- **used-by** [[bisabolol]], [[limonene]]
- **improves** [[titer]]
- **contrasts-with** [[membrane-engineering]], [[lipid-engineering]] (storage inside the cell, for
  products that are not secreted)
- **used-in-process** [[fed-batch-fermentation]]

## Sources

- [[chen-2020-terpenoid-flavor]] (`12 terpenoid flavor and fragrance.pdf`): §Genomic and Strain
  Optimization, p. 8; Table 2, p. 3
