---
title: "Kluyveromyces lactis"
type: entity
category: organism-strain
aliases: ["K. lactis"]
sources: [lu-2026-microbial-proteins]
engineering_approach: [Heterologous expression]
created: 2026-10-23
updated: 2026-10-26
---

# Kluyveromyces lactis

**Definition:** A yeast production host, named in the review for brazzein production and listed among
the yeast systems that "offer specialized advantages ranging from thermostability to food-grade
safety" ([[lu-2026-microbial-proteins]] §2.2.1, p. 8; §3.2, p. 13).

## Profile

| Field | Value |
|---|---|
| Species | *Kluyveromyces lactis*; the review writes *Kluyveromyces lactis* once in full and *K. lactis* elsewhere ([[lu-2026-microbial-proteins]] §2.2.1, p. 8; Table 1, p. 5) |
| Food role | production host for a sweet-tasting protein; grouped with [[kluyveromyces-marxianus]] among the "other yeast systems" offering thermostability or food-grade safety (§3.2, p. 13) |
| Parent strain | not stated (§2.2.1, p. 8; Table 1, p. 5) |
| Genetic modifications | none described beyond expression of the brazzein gene; the reported gain came from the medium, not the genome — "optimized growth media" (§2.2.1, p. 8; Table 1, p. 5) |
| Products | [[brazzein]], 107 mg/L, non-secreted per Table 1 (p. 5) |
| Approach combination | single-lever: express the heterologous gene, then optimize the medium. No pathway, genome or secretion engineering is reported for this host (§2.2.1, p. 8) |
| Source wording | "Recent production breakthroughs include *Kluyveromyces lactis* systems achieving a titer of 107 mg/L through optimized growth media" ([[lu-2026-microbial-proteins]] §2.2.1, p. 8) |
| Classification rationale | `Heterologous expression` only: the review reports a foreign gene expressed in this host and no genetic modification of the host itself (ingest inference) |

## Key Details

- The 107 mg/L brazzein titer is roughly a sixth of what [[komagataella-phaffii]] reached for the same
  protein (639.11 mg/L in 5-L bioreactors against medium optimization at a scale this review leaves
  unstated, so the conditions differ and the ratio is not a like-for-like comparison, §7.7), and the
  review's verdict for the class follows: "*P.
  pastoris* is the preferred host for sweet-tasting proteins" (§2.2.2, p. 9). Table 1 records the
  *K. lactis* product as non-secreted and the *P. pastoris* product as secreted (p. 5), which is part
  of the same gap.
- In Figure 3's host panel, *K. lactis* is drawn among the eukaryotic chassis (Fig. 3, p. 14; image),
  but §3.2 discusses it only in the single clause quoted above, and attaches no property or titer to
  it there (ingest observation;
  [[extracted/lu-2026-microbial-proteins/gaps.md|gaps]] item 11).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Titer of brazzein | 107 | mg/L | [[kluyveromyces-lactis]] | not stated | optimized growth media; non-secreted per Table 1 | [[lu-2026-microbial-proteins]] §2.2.1, p. 8; Table 1, p. 5 |

## Relationships

- **produces** [[brazzein]]
- **used-in-process** [[precision-fermentation]]
- **contrasts-with** [[komagataella-phaffii]] (six times the brazzein titer, and secreted)
- **is-a** food-grade yeast host, with [[kluyveromyces-marxianus]]

## Sources

- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §2.2.1, p. 8; §2.2.2, p. 9;
  §3.2, p. 13; Table 1, p. 5; Fig. 3, p. 14
