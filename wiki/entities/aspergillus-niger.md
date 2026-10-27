---
title: "Aspergillus niger"
type: entity
category: organism-strain
aliases: ["A. niger"]
sources: [wu-2026-food-enzymes, guo-2026-milk-proteins, lu-2026-microbial-proteins]
engineering_approach: [Heterologous expression, Natural isolate]
created: 2026-10-16
updated: 2026-10-26
---

# Aspergillus niger

**Definition:** A filamentous fungus that appears in the wiki's sources in two roles: as the origin of the
mannanase gene stabilised by virtual saturation mutagenesis ([[wu-2026-food-enzymes]] §3.1.1, p. 7), and as
a filamentous-fungal expression platform for recombinant human [[lactoferrin]]
([[guo-2026-milk-proteins]] Table 1, p. 12).

## Profile

| Field | Value |
|---|---|
| Species | *Aspergillus niger*; the enzyme source is identified down to strain CBS513.8 ([[wu-2026-food-enzymes]] §3.1.1, p. 7); no strain is named for the lactoferrin platform ([[guo-2026-milk-proteins]] Table 1, p. 12) |
| Food role | origin of the wild-type gene for a food enzyme ([[mannanase]]) ([[wu-2026-food-enzymes]] §3.1.1, p. 7); expression host for human lactoferrin ([[guo-2026-milk-proteins]] Table 1, p. 12); in [[lu-2026-microbial-proteins]] an example of two things at once — a filamentous fungal host with "remarkable secretion capacity" for industrial scale, and a strain engineered with cellulases to grow on lignocellulose (§3.1, p. 13; §3.2, p. 14) |
| Parent strain | not stated in any of the three sources; CBS513.8 is cited only as the strain the enzyme sequence came from ([[wu-2026-food-enzymes]] §3.1.1, p. 7) |
| Genetic modifications | not stated: [[wu-2026-food-enzymes]] engineers only the enzyme, not the organism (§3.1.1, p. 7); [[guo-2026-milk-proteins]] records "filamentous-fungal expression" of human lactoferrin without naming any host modification (Table 1, p. 12) |
| Products | [[mannanase]] ([[wu-2026-food-enzymes]] §3.1.1, p. 7); recombinant human [[lactoferrin]], 1.02 g/L in a 5-L fermenter ([[guo-2026-milk-proteins]] Table 1, p. 12) |
| Approach combination | the two sources use the organism at different levels: the enzyme source supplies a wild-type sequence for protein-level engineering ([[wu-2026-food-enzymes]] §3.1.1, p. 7), while the lactoferrin work expresses a heterologous milk protein in it ([[guo-2026-milk-proteins]] Table 1, p. 12). Neither reports combining host- and protein-level engineering |
| Source wording | "virtual saturation mutagenesis on mannanase from *Aspergillus niger* CBS513.8" ([[wu-2026-food-enzymes]] §3.1.1, p. 7); "Filamentous-fungal expression"; "*A. niger* as an LF expression platform" ([[guo-2026-milk-proteins]] Table 1, p. 12) |
| Classification rationale | `Heterologous expression` for [[guo-2026-milk-proteins]], where the fungus expresses human lactoferrin as a heterologous product (Table 1, p. 12); `Natural isolate` for [[wu-2026-food-enzymes]], which uses the strain only as the origin of the mannanase gene and engineers the protein, not the organism (§3.1.1, p. 7) (ingest inference) |
| Sources reviewed | [[wu-2026-food-enzymes]], [[guo-2026-milk-proteins]], [[lu-2026-microbial-proteins]] |

## Key Details

### In [[wu-2026-food-enzymes]] (§3.1.1, p. 7)

- It is the only enzyme source organism in the review identified down to a strain designation
  (ingest observation).
- The enzyme from it, [[mannanase]], gained 70% thermal stability at 70 °C, +2 °C melting temperature and a
  7.8-fold half-life after five substitutions (§3.1.1, p. 7).
- The review says nothing about the organism's own safety status, which matters because *A. niger* is a
  common industrial enzyme source (ingest observation).


### In [[guo-2026-milk-proteins]] (§3.1, p. 6; §3.4, p. 10; §4.1, p. 12; Table 1, p. 12)

- A second source, in which this fungus appears as a lactoferrin expression platform as well as an
  enzyme-gene donor: Table 1 records filamentous-fungal expression of human [[lactoferrin]] reaching
  1.02 g/L in a 5-L fermenter, with the outcome summarized as "*A. niger* as an LF expression platform"
  (Table 1, p. 12).
- The body text groups it with [[trichoderma-reesei]] as the filamentous fungi that "yield ∼ 1 g/L bovine
  β-lactoglobulin and > 1 g/L human lactoferrin", that is, among the leading high-titer chassis
  (§4.1, p. 12).
- The review's CRISPR/Cas9 mycelial-dispersion knockouts (agsA, agsB, sph3, uge3) are described in the
  *T. reesei* paragraph but cited to a study whose title names *A. niger* (§3.1, p. 6; reference list,
  p. 24). See [[crispr-cas9]].

> [!contradiction] Host of the CRISPR/Cas9 knockout study
> The knockouts are placed in [[trichoderma-reesei]] by the text (§3.1, p. 6); the cited reference
> (Zhou et al. 2025, reference list, p. 24) is titled for *Aspergillus niger*. Only the primary study,
> which is not in `raw/`, can settle which organism was edited.
> See [[contradictions#guo-crispr-knockouts-cited-to-aspergillus-niger]].
- A patented large-scale process for recombinant lactoferrin produced in *Aspergillus*, including
  fermentation and downstream recovery, is cited as one of the few industrial-scale schemes on record
  (US 5,955,316 A) (§3.4, p. 10).

### In [[lu-2026-microbial-proteins]] (§3.1, p. 13; §3.2, p. 14)

- **On waste feedstock:** "*A. niger* engineered with cellulases achieved protein yields on
  lignocellulosic biomass comparable to glucose-based media, demonstrating the potential of
  waste-derived feedstock" (§3.1, p. 13). This is the review's main worked case for substituting
  agricultural residues for sugar. See [[precision-fermentation]].
- **As an industrial secretor:** "For industrial-scale production, filamentous fungi like *A. niger*
  demonstrate remarkable secretion capacity. Reported activity reaches up to 2500 mg/L for certain
  glycosylated proteins" (§3.2, p. 14). The protein is not named, and "reported activity" is given in
  mg/L, which is a mass concentration rather than an activity (ingest observation).

## Agreements & Contradictions

Register entries that involve this page:

- [[contradictions#guo-crispr-knockouts-cited-to-aspergillus-niger]]: contradiction (within one source); status open

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Secretion capacity for glycosylated proteins | up to 2500 | mg/L | *Aspergillus niger*; strain not stated | industrial | protein not named; the source calls this a "reported activity" | [[lu-2026-microbial-proteins]] §3.2, p. 14 |

## Relationships

- **produces** [[mannanase]], recombinant human [[lactoferrin]]
- **used-in-process** [[precision-fermentation]]
- **contrasts-with** [[komagataella-phaffii]] (yeast chassis with a different glycosylation profile)

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §3.1.1, p. 7
- [[guo-2026-milk-proteins]] (`rational design milk proteins.pdf`): §3.1, p. 6; §3.4, p. 10; §4.1, p. 12;
  Table 1, p. 12
- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §3.1, p. 13; §3.2, p. 14
