---
title: "3-Hydroxybenzoic acid"
type: entity
category: compound-metabolite
aliases: ["3-HBA"]
sources: [li-2024-phenolic-acids]
created: 2026-10-25
updated: 2026-10-25
---

# 3-Hydroxybenzoic acid

**Definition:** A hydroxybenzoic-family [[phenolic-acid]] with its hydroxyl at R4 on the shared skeleton;
its benefits "include blood lipid control, antioxidant activity, and stress response desensitization",
and it is "utilized as a key precursor in the chemical synthesis of industrial chemicals"
([[li-2024-phenolic-acids]] §4.6, p. 7; Table 1, p. 2).

## Key Details

### In [[li-2024-phenolic-acids]] (§4.6, p. 7)

- **Route:** chorismate →(3-HBA synthase, Hyg5) 3-HBA. A codon-optimized hyg5 in [[escherichia-coli]]
  gave 2.2 g/L after 72 h batch fermentation; the same enzyme has been moved into
  [[corynebacterium-glutamicum]].
- **Coculture as an alternative to one strain:** "a microbial coculture composed of engineered multiple
  microbial cells … [has] a lower metabolic burden and a more balanced metabolic flux between cell growth
  and product synthesis." An *E. coli*−*E. coli* pair, splitting the work into a 3-dehydroshikimate-
  producing module and a module converting it to 3-HBA, gave 294 mg/L, "5.3-fold higher than that of the
  monoculture system" — lower in absolute terms than the single-strain result above, because the two
  experiments differ in host engineering and carbon source (glycerol vs. glucose), so they are not
  directly comparable (ingest observation).
- **Verdict:** "the biosynthesis of 3-HBA exhibits good industrialization prospects. However, the current
  understanding of the subject is inadequate and requires more research."

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Titer | 2.2 | g/L | [[escherichia-coli]] | not stated | 72 h batch, glucose; codon-optimized hyg5; ΔptsHI ΔpykAF ΔpheA ΔtyrA | [[li-2024-phenolic-acids]] §4.6, p. 7; Table 2, p. 3 |
| Titer, two-strain coculture | 294 | mg/L | *E. coli*−*E. coli* coculture | not stated | batch, glycerol; DHS module plus conversion module; 5.3-fold over monoculture | [[li-2024-phenolic-acids]] §4.6, p. 7; Table 2, p. 3 |

## Relationships

- **produced-by** [[shikimate-pathway]] via chorismate and 3-HBA synthase (Hyg5)
- **produced-by** [[escherichia-coli]], [[corynebacterium-glutamicum]]
- **is-a** [[phenolic-acid]] of the hydroxybenzoic acid family
- **contrasts-with** [[gentisate]] (the other Hyg5-derived product, reached by a further hydroxylation)

## Sources

- [[li-2024-phenolic-acids]] (`08 metabolic engineering phenolic acids.pdf`): §4.6, p. 7; Table 1, p. 2;
  Table 2, p. 3; Fig. 1, p. 4
