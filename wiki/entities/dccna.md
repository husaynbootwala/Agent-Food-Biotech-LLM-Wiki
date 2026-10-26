---
title: "DCCNA"
type: entity
category: computational-model
aliases: ["Dynamic Cross-correlation Network Analysis"]
sources: [shi-2026-ai-enzyme-engineering]
model_class: [Other]
validation: experimentally validated
code_or_weights_available: Not stated
created: 2026-10-25
updated: 2026-10-25
---

# DCCNA

**Definition:** "the Dynamic Cross-correlation Network Analysis (DCCNA) strategy … By identifying distal
mutation sites that are dynamically coupled to the active site, DCCNA enables the modification of
catalytic proficiency without disrupting the core structural integrity"
([[shi-2026-ai-enzyme-engineering]] §3.1.1, p. 5).

## Profile

| Field | Value |
|---|---|
| Architecture | "network analysis" (Table 4, p. 10). The review gives no learning component, no layers and no training procedure; it is presented as an analysis strategy over the enzyme's dynamic couplings rather than as a trained model (§3.1.1, p. 5; ingest observation) |
| Task | "identification of distal mutation sites" that are dynamically coupled to the active site, so that catalytic proficiency can be altered without touching the catalytic core (Table 4, p. 10; §3.1.1, p. 5). See [[distal-site-engineering]] |
| Inputs | not stated explicitly; the cross-correlations it analyses are dynamic couplings between residues, which in this review's framing come from [[molecular-dynamics]] (§3.1.1, p. 5; ingest inference) |
| Outputs | a set of distal mutation sites proposed for engineering (§3.1.1, p. 5) |
| Training data | n/a — no trained model is described (ingest inference) |
| Performance | no metric is reported. Table 2's entry for the halide methyltransferase case states the outcome as "identification of distal mutations for catalytic enhancement", without a fold-improvement (p. 7) |
| Validation details | applied to engineer [[halide-methyltransferase]] (BxHMT), with no assay, variant, activity value or condition reported (§3.1.1, p. 5; Table 2, p. 7; ingest observation) |
| Code or weights | not stated |
| Source wording | "Similarly, the Dynamic Cross-correlation Network Analysis (DCCNA) strategy has been employed to engineer Halide Methyltransferases (BxHMT)" (§3.1.1, p. 5); "This approach highlights the importance of allosteric regulation and long-range epistatic interactions in enzyme redesign" (§3.1.1, p. 5) |
| Classification rationale | `Other` (ingest inference): the review labels its architecture only as "network analysis" and never calls it a machine-learning, statistical or physics-based model, so none of the specific vocabulary values can be asserted; it is filed under "strategy" in Table 4 (p. 10). `validation: experimentally validated` because the review reports it "has been employed to engineer" a named enzyme, which is an experimental act, although no measurement is given (§3.1.1, p. 5; ingest inference). `code_or_weights_available: Not stated` |

## Key Details

### In [[shi-2026-ai-enzyme-engineering]] (§3.1.1, p. 5; §3.5.1, pp. 8–9; Tables 2 and 4, pp. 7, 10)

- **What it is for:** finding mutation sites far from the active site that are nonetheless coupled to
  it, so an enzyme can be improved "without disrupting the core structural integrity" (§3.1.1, p. 5).
- **Its one worked case** is [[halide-methyltransferase]] (BxHMT), engineered for "efficient
  biocatalytic alkylation" (Table 2, p. 7).
- **It is half of the review's network-analysis argument.** With [[icase]], DCCNA exemplifies the shift
  "From Local Residues to Dynamic Network Analysis": "Early rational design focused on local flexibility
  identified via B-factors. However, the current trend, exemplified by the iCASE strategy and DCCNA,
  treats the enzyme as a dynamic communication network" (§3.5.1, pp. 8–9).
- **What the review takes it to show:** "the importance of allosteric regulation and long-range
  epistatic interactions in enzyme redesign" (§3.1.1, p. 5).
- No quantitative result is attached to DCCNA anywhere in the review, so this page carries no
  Quantitative Data section (ingest observation).

## Relationships

- **used-in-process** redesign of [[halide-methyltransferase]] for biocatalytic alkylation
- **uses** [[molecular-dynamics]]-derived dynamic couplings between residues
- **improves** catalytic proficiency through [[distal-site-engineering]] rather than active-site changes
- **contrasts-with** [[icase]] (both treat the enzyme as a dynamic network; DCCNA works from
  cross-correlation, iCASE from isothermal compressibility)
- **contrasts-with** [[active-site-engineering]] and B-factor-guided local design, which the review
  presents as the earlier paradigm

## Sources

- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §3.1.1, p. 5; §3.5.1, pp. 8–9;
  Table 2, p. 7; Table 4, p. 10
