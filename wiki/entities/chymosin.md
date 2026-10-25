---
title: "Chymosin"
type: entity
category: enzyme
aliases: ["rennin", "bovine chymosin"]
sources: [lu-2026-microbial-proteins]
engineering_approach: [Natural/unengineered]
created: 2026-10-23
updated: 2026-10-23
---

# Chymosin

**Definition:** "A key protease in cheese production", expressed recombinantly in
[[komagataella-phaffii]] "using constitutive glycolytic promoters (PTEF, PGAP, PPGK) as methanol-free
alternatives to the traditional PAOX1 system" ([[lu-2026-microbial-proteins]] §2.5.1, p. 11).

## Profile

| Field | Value |
|---|---|
| EC number | not stated |
| Source organism | bovine; expressed in [[komagataella-phaffii]] ([[lu-2026-microbial-proteins]] §2.5.1, p. 11) |
| Mutations | none; the enzyme is unaltered and the work is on the expression system (§2.5.1, p. 11) |
| Screening or selection method | comparison of three constitutive glycolytic promoters, PTEF, PGAP and PPGK, against the methanol-inducible PAOX1 (§2.5.1, p. 11) |
| Library size | n/a (three promoters compared, not a library) |
| Rounds | n/a |
| Measured improvements | "The PTEF-driven system achieved superior production compared to PAOX1" — no value is given; Table 1 records the titer as `N.D.` with no key (§2.5.1, p. 11; Table 1, p. 7) |
| Approach combination | promoter swap only: replace methanol induction with constitutive glycolytic expression, then purify in one step by molecular exclusion chromatography (§2.5.1, p. 11) |
| Source wording | "using constitutive glycolytic promoters (PTEF, PGAP, PPGK) as methanol-free alternatives to the traditional PAOX1 system" ([[lu-2026-microbial-proteins]] §2.5.1, p. 11) |
| Classification rationale | `Natural/unengineered`: the protein sequence is wild-type bovine chymosin; only the host's expression cassette was changed (ingest inference) |

## Key Details

### Why methanol-free matters ([[lu-2026-microbial-proteins]] §2.5.1, p. 11)

The default *P. pastoris* promoter, PAOX1, is methanol-inducible, which brings a flammable, toxic
feedstock into a food process. The cited work replaced it with constitutive glycolytic promoters and
reported that the PTEF-driven system beat PAOX1, with "secreted chymosin demonstrating equivalent
substrate specificity and thermostability to commercial preparations after single-step molecular
exclusion chromatography purification". The same methanol-free motive appears elsewhere in the review
for porcine [[lactoferrin]], produced under a glucose-inducible G1 promoter (§2.4.1, p. 10).

### The one titer the review does not give

Chymosin is the only row in Table 1 whose Titers cell reads `N.D.`, and the article defines no key for
it; §2.5.1 gives no number either (ingest observation; see
[[extracted/lu-2026-microbial-proteins/gaps.md|gaps]] item 7). The claim of "superior production" is
therefore unquantified in this source.

### Regulatory position

No chymosin-specific approval is named. It falls under the review's general statement that "several
PF-derived proteases have obtained regulatory approval for food use, as evidenced by their GRAS
notifications (e.g., GRAS Notice (GRN) No. 1061)" (§2.5.1, p. 11), and Table 2 lists "Protease
approved" for the United States (p. 21). See [[protease]], [[gras]].

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Titer | N.D. | as printed; no key given | [[komagataella-phaffii]] | not stated | constitutive glycolytic promoters PTEF, PGAP, PPGK | [[lu-2026-microbial-proteins]] Table 1, p. 7 |
| Production under PTEF vs. PAOX1 | "superior" | not quantified | [[komagataella-phaffii]] | not stated | no value, baseline or assay given | [[lu-2026-microbial-proteins]] §2.5.1, p. 11 |

## Relationships

- **is-a** [[protease]]
- **produced-by** [[komagataella-phaffii]]
- **used-in-process** cheese production
- **part-of** the processing and enabling class of [[alternative-protein]]
- **regulated-by** [[gras]]

## Sources

- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §2.5.1, p. 11; Table 1, p. 7;
  Table 2, p. 21
