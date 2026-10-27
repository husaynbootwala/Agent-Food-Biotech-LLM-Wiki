---
title: "Asparaginase"
type: entity
category: enzyme
aliases: []
sources: [wu-2026-food-enzymes]
engineering_approach: [Natural/unengineered]
created: 2026-10-16
updated: 2026-10-26
---

# Asparaginase

**Definition:** An enzyme discovered in improved form by the protein-language-model pipeline [[esm-ezy]], and
used elsewhere in the review as a [[molecular-docking|docking]] and MD application
([[wu-2026-food-enzymes]] Table 2, p. 5; Table 3, p. 7).

## Profile

| Field | Value |
|---|---|
| EC number | not stated |
| Source organism | not stated (Table 2, p. 5) |
| Mutations | none: [[esm-ezy]] discovers novel asparaginases rather than mutating a parent (Table 2, p. 5; §2.3.2, p. 6). The review's reference list titles the cited study for multicopper oxidases, so the enzyme class rests on the review's text alone (References, p. 18; ingest observation) |
| Screening or selection method | ESM-1b embeddings used by [[esm-ezy]] to search for novel asparaginases with improved performance (Table 2, p. 5) |
| Library size | not stated |
| Rounds | not stated |
| Measured improvements | "improved performance" and "improved properties"; no values given (Table 2, p. 5; §2.3.2, p. 6) |
| Approach combination | single approach: PLM-based discovery (Table 2, p. 5) |
| Source wording | "Discovers novel asparaginases with improved performance" (Table 2, p. 5); "the ESM-Ezy model leverages the advanced protein language model ESM-1b to discover novel asparaginases with improved properties" (§2.3.2, p. 6) |
| Classification rationale | `Natural/unengineered`: the enzymes are found by searching sequence space, not engineered from a template (ingest inference) |

## Key Details

### In [[wu-2026-food-enzymes]] (§2.3.2, p. 6; Table 2, p. 5)

- Asparaginase is the review's example of a PLM doing discovery rather than classification, which it
  presents as the step beyond CNN-based annotation (§2.3.2, p. 6).
- The review never states what asparaginase is used for in food; it is relevant to acrylamide mitigation in
  baked and fried foods, which Fig. 3 lists as an application without naming the enzyme
  (ingest observation; Fig. 3, p. 5).
- Asparaginase also appears twice in Table 3, as an AutoDock docking application and an Amber MD application
  (Table 3, p. 7).

> [!contradiction] The enzyme class [[esm-ezy]] was demonstrated on
> [[wu-2026-food-enzymes]] names asparaginase as the [[esm-ezy]] target in its text and Table 2
> (§2.3.2, p. 6; Table 2, p. 5), but the study it cites is titled for multicopper oxidases
> (References, p. 18), so this page's asparaginase attribution rests on the review's text alone.
> See [[contradictions#esm-ezy-target-text-versus-reference-title]].

## Agreements & Contradictions

Register entries that involve this page:
- [[contradictions#esm-ezy-target-text-versus-reference-title]]: contradiction (within one source); status open


## Relationships

- **produced-by** n/a; **used-by** [[esm-ezy]] (discovery target)
- **used-by** [[molecular-dynamics]] (Amber application, Table 3)
- **is-a** target of [[protein-language-model]] based discovery

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §2.3.2, p. 6; Fig. 3, p. 5;
  Table 2, p. 5; Table 3, p. 7
