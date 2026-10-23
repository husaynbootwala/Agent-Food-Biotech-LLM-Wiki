---
title: "Taste recognition threshold"
type: entity
category: metric
aliases: ["taste threshold", "TT", "bitter taste threshold"]
sources: [steuer-2026-bitter-peptides]
created: 2026-10-20
updated: 2026-10-23
---

# Taste recognition threshold

**Definition:** The lowest concentration at which a panel recognises a taste quality; here "the geometric
mean of the individual threshold concentrations of all panelists", each panelist's own threshold being "the
geometric mean of the first missed and the last correctly identified concentration"
([[steuer-2026-bitter-peptides]] §Methods, p. 6).

## Key Details

### In [[steuer-2026-bitter-peptides]]

- **Units:** reported in both µmol/L and mg/L (Tables 1 and 2). The two columns are mutually inconsistent
  for ten peptides — see the callout.
- **Determination:** by [[duo-trio-test]] on a 1:2 dilution series against a blank, with a trained
  [[sensory-panel]] (§Methods, p. 6).
- **Interpretation:** a lower threshold means a more potent tastant. WWW, at 4.13 µmol/L, is about 25 times
  more potent than the next lowest value in the study (WF, 102 µmol/L) and roughly 250 times more potent
  than the weakest (RQPF, 1093 µmol/L) (Table 1, p. 2; Table 2, p. 4; synthesis of the citations above).
- The eight tripeptide-library peptides confirmed non-bitter carry no threshold in either unit (Table 2,
  p. 4). Non-bitter perception does not exclude a threshold, though: KAP (bitter detected by 4 panelists;
  793 µmol/L) and VAEQ (bitter detected by 2 panelists; 1059 µmol/L, no mg/L value) meet the paper's
  non-bitter criterion of n ≤ 4 (§Results and discussion, p. 4) and still carry a printed bitter threshold,
  as does GDFF (bitter detected by 4 panelists; 435 µmol/L) (Table 2, p. 4; ingest observation).
- A threshold value does not by itself settle the bitter/non-bitter call: KAP, TAEQ and KALPQ all carry
  thresholds while being predicted or classified non-bitter or inconclusive (Table 2, p. 4;
  ingest observation).
- Sour thresholds are said to have been documented for EVF, FPE, LEQ and PEV, but none is printed anywhere
  in the article (§Results and discussion, p. 5;
  [[extracted/steuer-2026-bitter-peptides/gaps.md|gaps]] item 8).

## Quantitative Data

The full per-peptide table is on the source page ([[steuer-2026-bitter-peptides]] §Quantitative Results).
Summary values:

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Lowest threshold in the study (WWW) | 4.13 | µmol/L | n/a (human sensory panel) | human sensory | pH 5.5; 22–25 °C; 12 panelists; duo-trio | [[steuer-2026-bitter-peptides]] Table 1, p. 2 |
| Lowest threshold in the study (WWW), mass basis | 2.38 | mg/L | n/a (human sensory panel) | human sensory | as above | [[steuer-2026-bitter-peptides]] Table 1, p. 2 |
| Highest threshold in the study (RQPF) | 1093 | µmol/L | n/a (human sensory panel) | human sensory | pH 5.5; 22–25 °C; 11 panelists; duo-trio | [[steuer-2026-bitter-peptides]] Table 2, p. 4 |
| Peptides with a reported threshold | 27 | peptides | n/a (human sensory panel) | human sensory | 5 in Table 1, 22 in Table 2 (µmol/L); 26 carry both µmol/L and mg/L (VAEQ has no mg/L value) | [[steuer-2026-bitter-peptides]] Table 1, p. 2; Table 2, p. 4 |

> [!uncertain] The molar and mass columns disagree for ten peptides
> The implied molar mass (mg/L ÷ µmol/L) matches the peptide for 16 of the 26 peptides with both values
> across Tables 1 and 2 (all 5 in Table 1; 11 of 21 in Table 2) but deviates by more than 5 % for FRP, RPL, RAPF, RQPF, GDFF, GPPG, TAEQ, LDL, RPY and KALPQ, by +105 % for
> KALPQ (Table 2, p. 4; ingest observation; residue masses are background, not from sources). For those ten
> it cannot be determined from the article which printed value is intended, so neither should be used
> without this caveat. See [[contradictions#threshold-unit-mismatch-in-table-2]].

## Agreements & Contradictions

Register entries that involve this page:
- [[contradictions#threshold-unit-mismatch-in-table-2]]: tension (within one source, uncertain); status open

## Relationships

- **measured-by** [[duo-trio-test]] with a [[sensory-panel]]
- **measures** the potency of [[bitter-peptide]]s and [[tas2r]] agonists
- **contrasts-with** receptor-assay activity, which the paper treats as a different kind of evidence

## Sources

- [[steuer-2026-bitter-peptides]] (`de novo bitter peptides.pdf`): §Results and discussion, pp. 2, 4, 5;
  §Methods, p. 6; Table 1, p. 2; Table 2, p. 4
