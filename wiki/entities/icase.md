---
title: "iCASE"
type: entity
category: computational-model
aliases: ["isothermal compressibility-assisted dynamic squeezing index perturbation engineering"]
sources: [shi-2026-ai-enzyme-engineering]
model_class: [Machine Learning]
validation: experimentally validated
code_or_weights_available: Not stated
created: 2026-10-25
updated: 2026-10-25
---

# iCASE

**Definition:** "the iCASE (isothermal compressibility-assisted dynamic squeezing index perturbation
engineering) approach. iCASE constructs hierarchical modular networks to predict enzyme fitness by
simulating the structural response mechanisms under environmental stress"
([[shi-2026-ai-enzyme-engineering]] §3.1.1, p. 5).

## Profile

| Field | Value |
|---|---|
| Architecture | "supervised ML" (Table 4, p. 10); §2.5 describes "structure-based supervised machine learning" and §3.1.1 "hierarchical modular networks" that simulate structural responses under environmental stress (§2.5, p. 4; §3.1.1, p. 5) |
| Task | predicting enzyme fitness and thermostability, and identifying residues for "the simultaneous improvement of thermostability and activity" — Table 4 states it as "balancing stability−activity trade-off" (§2.5, p. 4; §3.1.1, p. 5; Table 4, p. 10). See [[stability-activity-tradeoff]] |
| Inputs | protein structure, from which isothermal compressibility is analysed to find residues contributing to a "dynamic squeezing" effect (§3.1.1, p. 5). Table 3 names the data requirement as a limitation: it "requires complex MD data" (p. 8) |
| Outputs | predicted fitness, and the residue positions whose perturbation improves stability and activity together (§3.1.1, p. 5) |
| Training data | not stated |
| Performance | no metric is reported. The claim is qualitative: validation "across diverse enzyme classes, including glycoside hydrolases and lipases, proving its universality as a machine learning-guided tool for industrial enzyme tailoring" (§3.1.1, p. 5) |
| Validation details | experimental, across enzyme classes including glycoside hydrolases and [[lipase|lipases]], with no assay, variant, fold-improvement or condition given (§3.1.1, p. 5; ingest observation) |
| Code or weights | not stated |
| Source wording | "AI models like iCASE utilize structure-based supervised machine learning to predict enzyme fitness and thermostability, demonstrating that adaptive evolution is often driven by structural response mechanisms among variants" (§2.5, p. 4); "the iCASE strategy provides a machine learning-guided framework for tailoring industrial enzymes, using structure-based supervised learning to balance activity and stability" (§4.5, pp. 9–10) |
| Classification rationale | `Machine Learning`: the review twice calls it supervised machine learning and Table 4's architecture column reads "supervised ML"; it is a predictor, not a generative or physics-based simulator, although it consumes MD-derived data (§2.5, p. 4; §4.5, pp. 9–10; Table 4, p. 10). `validation: experimentally validated` follows the stated validation across enzyme classes (§3.1.1, p. 5). `code_or_weights_available: Not stated` |

## Key Details

### In [[shi-2026-ai-enzyme-engineering]] (§2.5, p. 4; §3.1.1, p. 5; §3.5.1, pp. 8–9; §4.5, pp. 9–10; Tables 3–4, pp. 8, 10)

- **The mechanism it exploits:** "By analyzing isothermal compressibility, researchers can identify
  residues that contribute to a 'dynamic squeezing' effect, allowing for the simultaneous improvement of
  thermostability and activity" (§3.1.1, p. 5) — the review's leading answer to the trade-off in which
  "increased protein robustness frequently comes at the cost of catalytic turnover" (§3.1, p. 5).
- **It is the review's example of a shift in level.** With [[dccna]], iCASE is cited as evidence that
  design has moved "From Local Residues to Dynamic Network Analysis": these approaches "treat the enzyme
  as a dynamic communication network" and "identify distal mutations that act as 'hubs' for allosteric
  signals, allowing for the reorganization of the protein's internal network to improve efficiency
  without disrupting the core catalytic residues" (§3.5.1, pp. 8–9). See [[distal-site-engineering]].
- **Its stated advantage and limitation**, as Table 3 sets them out: AI feature "hierarchical modular
  epistasis", advantage "predicts mutation synergy", limitation "requires complex MD data" (p. 8).
- **Where it sits among workflows:** §4.5 lists it beside [[grace]] as an integrated engineering
  framework, the difference being that iCASE tailors existing industrial enzymes while GRACE generates
  new ones (pp. 9–10; ingest observation).
- It is also the tool behind the review's account of [[carbonyl-reductase]] engineering, where
  "the redesign of carbonyl reductase based on the modification of transition zones between flexible and
  rigid regions led to a variant with both enhanced thermal stability and catalytic activity for the
  synthesis of pharmaceutical intermediates" is given in the same section (§2.5, p. 4).

## Relationships

- **improves** [[stability-activity-tradeoff]] — it targets thermostability and activity together
- **uses** [[molecular-dynamics]] data (Table 3 names this as its limitation)
- **used-in-process** industrial enzyme tailoring, validated on glycoside hydrolases and [[lipase]]
- **contrasts-with** [[dccna]] (both treat the enzyme as a dynamic network; iCASE works from
  compressibility, DCCNA from cross-correlation)
- **is-a** supervised [[machine-learning]] predictor of enzyme fitness

## Sources

- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §2.5, p. 4; §3.1, p. 5;
  §3.1.1, p. 5; §3.5.1, pp. 8–9; §4.5, pp. 9–10; Table 3, p. 8; Table 4, p. 10
