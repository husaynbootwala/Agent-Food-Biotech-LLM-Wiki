---
title: "Aspergillus oryzae"
type: entity
category: organism-strain
aliases: ["A. oryzae", "koji mold"]
sources: [lu-2026-microbial-proteins]
engineering_approach: [Heterologous expression]
created: 2026-10-23
updated: 2026-10-26
---

# Aspergillus oryzae

**Definition:** A filamentous fungal production host used in the review for glycosylated taste
proteins and for lipase; the review's verdict is that "*Aspergillus* species are suited for
glycosylated proteins like miraculin but yield low titers (2 mg/L)"
([[lu-2026-microbial-proteins]] §2.2.2, p. 9).

## Profile

| Field | Value |
|---|---|
| Species | *Aspergillus oryzae*; the review writes *A. oryzae* throughout ([[lu-2026-microbial-proteins]] Table 1, pp. 5–7) |
| Food role | production host for glycosylated proteins that yeast cannot make correctly, and an industrial lipase host; part of the filamentous-fungal group the review credits with "remarkable secretion capacity" for industrial scale (§3.2, p. 14) |
| Parent strain | not stated (Table 1, pp. 5–7) |
| Genetic modifications | expression of the heterologous gene in each case; for curculin, "sophisticated coexpression strategies involving glycosylated subunits and UPR modulation"; no genome editing is described in this host (§2.2.1, p. 9) |
| Products | [[miraculin]] 2 mg/L; [[curculin]] 2.0 mg/L; [[lipase]] 550 U/mL; and, per Table 1 but not per the text, [[thaumatin]] — see the callout below (Table 1, pp. 5–7) |
| Approach combination | host chosen for its glycosylation machinery, then folding and secretion addressed inside it: subunit coexpression plus modulation of the [[unfolded-protein-response]] for curculin; nothing further for miraculin (§2.2.1, p. 9) |
| Source wording | "*Aspergillus* species are suited for glycosylated proteins like miraculin but yield low titers (2 mg/L…)"; "filamentous fungal systems such as *Aspergillus* have long served as important industrial hosts for large-scale lipase production… owing to their strong protein secretion capacity and well-established fermentation processes" ([[lu-2026-microbial-proteins]] §2.2.2, p. 9; §2.5.3, p. 12) |
| Classification rationale | `Heterologous expression`: every use in the review is expression of a foreign gene in an unmodified host. The curculin case adds chaperone and UPR work, which is cassette- and folding-side rather than a genome modification (ingest inference) |

## Key Details

### Glycosylation is the reason to use it ([[lu-2026-microbial-proteins]] §2.2.1, p. 9; §2.2.2, p. 9)

Both taste proteins it makes are glycoproteins — [[miraculin]] (24.6 kDa, pH-dependent
taste-modifying activity retained) and [[curculin]] (a 12.4 kDa dimer). Both came out at 2 mg/L, three
orders of magnitude below the yeast titers for non-glycosylated sweet proteins (2 against
2620–2710 mg/L for [[monellin]] in [[komagataella-phaffii]]; ingest observation). The review accepts
that trade-off explicitly rather than treating the low titer as a failure. See [[glycosylation]].

### Lipase, at the other end of the scale ([[lu-2026-microbial-proteins]] §2.5.3, p. 12)

For lipase the same genus is an industrial workhorse: 550 U/mL, credited to "strong protein secretion
capacity and well-established fermentation processes". The review names the host for this result only
as "*Aspergillus*" in the text and as *A. oryzae* in Table 1 (p. 7).

> [!contradiction] Thaumatin: which *Aspergillus*
> Table 1 lists *A. oryzae* as a thaumatin host (p. 5), against "Lombraña et al. (2004)". The body
> text attributes that study to *Aspergillus awamori* (§2.2.1, p. 8), as does the title of the cited
> reference (p. 27). The 2- to 2.5-fold secretion gain is therefore not attributed to this page's
> organism here.
> See [[contradictions#thaumatin-host-awamori-vs-oryzae]].

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Titer of miraculin | 2 | mg/L | [[aspergillus-oryzae]] | not stated | miraculin gene overexpression; pH-dependent activity retained | [[lu-2026-microbial-proteins]] §2.2.1, p. 9; Table 1, p. 5 |
| Titer of curculin | 2.0 | mg/L | [[aspergillus-oryzae]] | not stated | coexpression of glycosylated subunits with UPR modulation | [[lu-2026-microbial-proteins]] §2.2.1, p. 9; Table 1, p. 6 |
| Activity of lipase | 550 | U/mL | [[aspergillus-oryzae]] | not stated | large-scale fungal production; unit not defined | [[lu-2026-microbial-proteins]] §2.5.3, p. 12; Table 1, p. 7 |

## Agreements & Contradictions

Register entries that involve this page:

- [[contradictions#thaumatin-host-awamori-vs-oryzae]]: contradiction (within one source); status open

## Relationships

- **produces** [[miraculin]], [[curculin]], [[lipase]]
- **used-in-process** [[precision-fermentation]]
- **uses** [[glycosylation]], [[unfolded-protein-response]]
- **contrasts-with** [[komagataella-phaffii]] (higher titers, but yeast glycosylation);
  **is-a** filamentous fungal host, with [[aspergillus-niger]]

## Sources

- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §2.2.1, pp. 8–9; §2.2.2, p. 9;
  §2.5.3, p. 12; §3.2, p. 14; Table 1, pp. 5–7
