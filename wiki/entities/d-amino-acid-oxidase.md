---
title: "D-Amino acid oxidase"
type: entity
category: enzyme
aliases: ["DAAO"]
sources: [shi-2026-ai-enzyme-engineering]
engineering_approach: [Ancestral sequence reconstruction]
created: 2026-10-25
updated: 2026-10-25
---

# D-Amino acid oxidase

**Definition:** The enzyme the review uses to illustrate ancestral sequence reconstruction: "In the case
of D-amino acid oxidase (DAAO), ASR revealed that certain ancestral mutations were naturally conserved
for stability, allowing for the design of a variant with a significant increase in both half-life and Tm"
([[shi-2026-ai-enzyme-engineering]] §3.1.3, pp. 5–6).

## Profile

| Field | Value |
|---|---|
| EC number | not stated |
| Source organism | not stated; the work reconstructs ancestral versions of the modern enzyme (§3.1.3, pp. 5–6) |
| Mutations | not stated as residues — "certain ancestral mutations were naturally conserved for stability" (§3.1.3, pp. 5–6) |
| Screening or selection method | [[ancestral-sequence-reconstruction]], combined in the review's account with [[consensus-sequence-design]] (§3.1.3, pp. 5–6) |
| Library size | not stated |
| Rounds | not stated |
| Measured improvements | "a significant increase in both half-life and Tm", with no value for either (§3.1.3, pp. 5–6) |
| Approach combination | the review presents ASR as the partner of consensus design: conserved residues give stability, and reconstructed ancestors supply a whole stable scaffold rather than isolated substitutions (§3.1.3, pp. 5–6) |
| Source wording | "When combined with ancestral sequence reconstruction (ASR), researchers can “resurrect” highly stable ancestral versions of modern enzymes." (§3.1.3, pp. 5–6) |
| Classification rationale | `Ancestral sequence reconstruction`: the review names ASR as the method that produced the variant (§3.1.3, pp. 5–6) |

## Key Details

### In [[shi-2026-ai-enzyme-engineering]] (§3.1.3, pp. 5–6)

- **The section's premise is that "Evolutionary history provides a blueprint for robustness"**, with
  consensus design and ASR as its two tools (§3.1.3, pp. 5–6).
- **What ASR contributed here was evidence, not just a variant:** it "revealed that certain ancestral
  mutations were naturally conserved for stability", which is what justified designing from them
  (§3.1.3, pp. 5–6).
- **Both stability measures improved together** — [[half-life]] and [[melting-temperature]] — but
  neither is quantified, and no activity measurement is reported, so whether the
  [[stability-activity-tradeoff]] was avoided cannot be told from this review (ingest observation).
- This enzyme does not appear in Table 2, so it has no counterpart row with numbers (ingest
  observation).

## Quantitative Data

No numeric result is reported for this enzyme: the increase in half-life and Tm is described as
"significant" without values (§3.1.3, pp. 5–6) (ingest observation).

## Relationships

- **uses** [[ancestral-sequence-reconstruction]]; related to [[consensus-sequence-design]], its partner
  method in this section
- **improves** [[half-life]] and [[melting-temperature]]
- **contrasts-with** [[superoxide-dismutase]] (the consensus-design case, which reports a number)

## Sources

- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §3.1.3, pp. 5–6
