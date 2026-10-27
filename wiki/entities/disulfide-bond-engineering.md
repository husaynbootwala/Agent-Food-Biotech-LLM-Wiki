---
title: "Disulfide bond engineering"
type: entity
category: engineering-method
aliases: []
sources: [wu-2026-food-enzymes, guo-2026-milk-proteins]
created: 2026-10-16
updated: 2026-10-26
---

# Disulfide bond engineering

**Definition:** Introducing covalent disulfide bridges into an enzyme, which stabilises it mainly by reducing
the entropy of the unfolded state rather than by adding enthalpy
([[wu-2026-food-enzymes]] §3.1.2, p. 8).

## Key Details

### In [[wu-2026-food-enzymes]] (§3.1.2, p. 8; Fig. 4, p. 7)

- The thermodynamic distinction the review draws: non-covalent bonds add enthalpy, while disulfide bridges
  reduce the entropy of the unfolded state (§3.1.2, p. 8).
- Computational workflow: homology modelling with explicit disulfide constraints (Modeller), topology repair
  and visualisation (Swiss-PdbViewer, iCn3D), and prediction of candidate bonds (DISULFIND, DeepSulf,
  DbDv2.0, DiANNA) (§3.1.2, p. 8).
- Reported cases:
  - [[phytase]] LpPH — optimal reaction temperature raised by 15 °C (§3.1.2, p. 8).
  - [[nattokinase]] — variants F50C-N109C and A15C-Q271C, half-lives at 55 °C up 2.50-fold and 5.17-fold,
    specific activities up 2.37-fold and 1.66-fold (§3.1.2, p. 8).
  - [[xylanase]] rMxylcd — one extra disulfide bond raised the half-life at 80 °C more than five-fold
    (§3.1.2, p. 8).
  - Named without values: *Rhizopus oryzae* [[lipase]], [[transglutaminase]] and carrageenase
    (§3.1.2, p. 8).
- It is one of the two branches of [[distal-site-engineering]] in Fig. 4, the other being enhancement of
  non-covalent interactions (Fig. 4, p. 7).
- The review reports only successes here; it gives no case where an introduced disulfide bond reduced
  activity or failed to form (ingest observation).


### In [[guo-2026-milk-proteins]] (§5.2, pp. 14–15; §3.1, p. 8; Table 1, p. 11)

- A second source, which applies the technique to milk proteins rather than enzymes:
  - [[alpha-lactalbumin]]: four disulfide bonds constrain a two-domain fold around a Ca2+-binding loop
    (§5.2, p. 14).
  - [[beta-lactoglobulin]]: two internal bonds (Cys66–Cys160 and Cys106–Cys119) plus a free cysteine;
    "The functional properties of β-LG depend on correct tertiary folding and disulfide bond pairing"
    (§5.2, pp. 14–15).
  - [[lactoferrin]] needs 17–19 disulfide bonds together with glycosylation, which is why this source
    calls it the most constraining target (§2.4, p. 5).
- Two engineering routes are reported. Coexpressing the disulfide bond isomerase DsbC in an oxidizing
  *E. coli* strain (a *trxB/gor* double mutant), with low-pH salting-out purification, "promoted the
  rearrangement of incorrectly paired disulfide bonds" and yielded β-lactoglobulin with native-like
  connectivity (§5.2, p. 15). In [[komagataella-phaffii]], coexpressing protein disulfide isomerase
  raised α-lactalbumin titer by 27% (Table 1, p. 11).
- Note that Figure 4B labels DsbC a "kinase", contradicting the text; see
  [[contradictions#figure-4-dsbc-labelled-kinase]].

## Agreements & Contradictions

Register entries that involve this page:

- [[contradictions#figure-4-dsbc-labelled-kinase]]: contradiction (within one source, minor); status open
- [[contradictions#beta-lactoglobulin-disulfide-count]]: contradiction (within one source); status open

## Relationships

- **part-of** [[distal-site-engineering]]
- **used-by** [[phytase]], [[nattokinase]], [[xylanase]], [[lipase]], [[transglutaminase]]
- **improves** [[half-life]], [[optimal-temperature]]
- **contrasts-with** non-covalent interaction engineering — see [[distal-site-engineering]]

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §3.1.2, p. 8; Fig. 4, p. 7
- [[guo-2026-milk-proteins]] (`rational design milk proteins.pdf`): §5.2, pp. 14–15; §3.1, p. 8; Table 1, p. 11
