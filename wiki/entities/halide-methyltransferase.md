---
title: "Halide methyltransferase"
type: entity
category: enzyme
aliases: ["BxHMT"]
sources: [shi-2026-ai-enzyme-engineering]
engineering_approach: [Semi-rational design]
created: 2026-10-25
updated: 2026-10-25
---

# Halide methyltransferase

**Definition:** The enzyme the review uses to demonstrate distal-site engineering: Dynamic
Cross-correlation Network Analysis ([[dccna]]) "has been employed to engineer Halide Methyltransferases
(BxHMT)" for "efficient biocatalytic alkylation"
([[shi-2026-ai-enzyme-engineering]] §3.1.1, p. 5; Table 2, p. 7).

## Profile

| Field | Value |
|---|---|
| EC number | not stated |
| Source organism | not stated; the enzyme is designated BxHMT (§3.1.1, p. 5) |
| Mutations | not stated — "distal mutation sites that are dynamically coupled to the active site" are identified, but no residue is named (§3.1.1, p. 5) |
| Screening or selection method | computational: [[dccna]], a network analysis of dynamic cross-correlation (§3.1.1, p. 5; Table 4, p. 10) |
| Library size | not stated |
| Rounds | not stated |
| Measured improvements | reported only as "identification of distal mutations for catalytic enhancement"; no value is given (Table 2, p. 7) |
| Approach combination | one computational strategy: map the enzyme's dynamic coupling network, then mutate positions distal to the active site that the network links to it (§3.1.1, p. 5) |
| Source wording | "the Dynamic Cross-correlation Network Analysis (DCCNA) strategy has been employed to engineer Halide Methyltransferases (BxHMT). By identifying distal mutation sites that are dynamically coupled to the active site, DCCNA enables the modification of catalytic proficiency without disrupting the core structural integrity." (§3.1.1, p. 5) |
| Classification rationale | `Semi-rational design`: computation narrows the search to a network-defined set of distal positions, but the review reports no library, screen or evolution round (ingest inference) |

## Key Details

### In [[shi-2026-ai-enzyme-engineering]] (§3.1.1, p. 5; §3.5.1, pp. 8–9; Table 2, p. 7)

- **Why the case matters to the review's argument:** it "highlights the importance of allosteric
  regulation and long-range epistatic interactions in enzyme redesign" (§3.1.1, p. 5) — the shift from
  local hotspots to networks that §3.5.1 then generalises.
- **It is paired with [[icase]]** as the two strategies that "[treat] the enzyme as a dynamic
  communication network", identifying "distal mutations that act as “hubs” for allosteric signals,
  allowing for the reorganization of the protein's internal network to improve efficiency without
  disrupting the core catalytic residues" (§3.5.1, pp. 8–9).
- **The stated engineering objective is alkylation chemistry**, "efficient biocatalytic alkylation"
  (Table 2, p. 7); the review gives no food application for this enzyme (ingest observation).
- Table 3 records the general limitation of this family of methods: the iCASE/network row lists
  "requires complex MD data" against the advantage "predicts mutation synergy" (Table 3, p. 8).

## Quantitative Data

No numeric result is reported for this enzyme; Table 2's performance cell states only "identification of
distal mutations for catalytic enhancement" (Table 2, p. 7) (ingest observation).

## Relationships

- **is-a** example of [[distal-site-engineering]]
- **uses** [[dccna]]; **validated-by** no experiment reported in this review
- **contrasts-with** [[active-site-engineering]] (the local alternative the review sets it against)
- **improves** catalytic proficiency "without disrupting the core structural integrity"

## Sources

- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §3.1.1, p. 5; §3.5.1, pp. 8–9;
  Table 2, p. 7; Table 3, p. 8; Table 4, p. 10
