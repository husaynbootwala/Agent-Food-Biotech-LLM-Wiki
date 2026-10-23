---
title: "SPgo"
type: entity
category: computational-model
aliases: []
sources: [guo-2026-milk-proteins]
model_class: [GenAI, Deep Learning]
validation: experimentally validated
code_or_weights_available: Not stated
created: 2026-10-22
updated: 2026-10-23
---

# SPgo

**Definition:** A model for [[signal-peptide]] design: "a deep generative model integrating rule-based
constraints that designs signal peptides through partitioned modeling of the N-, H-, and C-regions of
Sec-type sequences" ([[guo-2026-milk-proteins]] §6.2, p. 18).

## Profile

| Field | Value |
|---|---|
| Architecture | "a deep generative model integrating rule-based constraints", modelling the N-, H- and C-regions of a Sec-type signal peptide separately; Table 2 describes it as "combining rule-based domain assembly with a Transformer-based generative model" (§6.2, p. 18; Table 2, pp. 17-18) |
| Task | de novo design of Sec-type signal peptides for secretory expression, replacing natural-sequence screening and empirical mutagenesis (§6.2, p. 18; Table 2, pp. 17-18) |
| Inputs | not stated; the only stated structure on the input side is the partition of a Sec-type signal peptide into its N-, H- and C-regions (§6.2, p. 18) |
| Outputs | designed signal-peptide sequences assembled from the three modelled regions (§6.2, p. 18; Table 2, pp. 17-18) |
| Training data | not stated in this source |
| Performance | designed peptides "consistently outperformed natural counterparts across fluorescent proteins, industrial enzymes, and bioactive peptides"; one designed sequence gave secretory expression of a snake venom peptide at 154 mg/L, approximately 150-fold above conventional intracellular systems (§6.2, p. 18; Table 2, pp. 17-18) |
| Validation details | experimental: secretory expression tests across diverse protein classes, with the snake venom peptide as the quantified case; host, medium, scale and conditions are not stated in this source (§6.2, p. 18) |
| Code or weights | not stated in this source |
| Source wording | "… SPgo, a deep generative model integrating rule-based constraints that designs signal peptides through partitioned modeling of the N-, H-, and C-regions of Sec-type sequences. SPgo-designed peptides outperformed native counterparts across diverse protein classes, with one designed sequence enabling secretory expression of a snake venom peptide at 154 mg/L, approximately 150-fold above conventional intracellular systems, demonstrating that computationally designed signal peptides can substantially surpass the performance ceiling imposed by natural sequences" (§6.2, p. 18) |
| Classification rationale | `GenAI`: the source's own term is "deep generative model", and Table 2 specifies "a Transformer-based generative model" for "de novo Sec-type signal peptides". `Deep Learning`: that generative model is a deep network; the rule-based domain-assembly layer is a constraint on it, not a separate predictive model, so `Hybrid` was not added. `experimentally validated`: secretory titers were measured in vivo, including the 154 mg/L case (§6.2, p. 18; Table 2, pp. 17-18) (ingest inference) |

## Key Details

### In [[guo-2026-milk-proteins]] (§6.2, p. 18; Table 2, pp. 17-18)

- The problem it addresses: signal peptides are "critical sequence determinants governing
  secretory-pathway entry, with selection directly affecting secretion efficiency, misfolding rates, and
  final protein yield", and historical optimization by natural-sequence screening or empirical
  mutagenesis was "constrained by large search spaces and modest efficiency gains" (§6.2, p. 18).
- Table 2 states the bottleneck more sharply — secretory [[titer]] is the limiting quantity:
  "Signal-peptide efficiency limits secretory titer; reliance on natural variants constrains sequence
  space" (Table 2, pp. 17-18).
- The design is modular rather than end-to-end: the N-, H- and C-regions of the Sec-type signal peptide
  are modelled separately and assembled under rules, which is how the generative model is kept inside
  the biologically allowed sequence space (§6.2, p. 18; Table 2, pp. 17-18).
- The breadth claim is across protein classes — fluorescent proteins, industrial enzymes and bioactive
  peptides — rather than within one cargo, which is the review's basis for saying designed peptides can
  "substantially surpass the performance ceiling imposed by natural sequences" (§6.2, p. 18;
  Table 2, pp. 17-18).
- Only the snake venom peptide result is quantified; the comparison baseline for it is conventional
  intracellular expression, not another signal peptide (§6.2, p. 18).
- The review pairs it with a separate machine-learning study that decoded sequence determinants of high
  secretion from a signal-peptide variant library in [[yarrowia-lipolytica|*Yarrowia lipolytica*]] and showed transferability to
  other cargoes; together these establish "that signal-peptide performance encodes learnable and
  reconstructible sequence logic" (§6.2, p. 18). That study is a distinct method and its numbers are not
  recorded here.
- [[signal-peptide]] design for secretory expression is one of the three applications the review calls
  "the most operationally tractable" at the current stage of adoption (§6, p. 16).
- No milk protein was among the validated cargoes (ingest observation); the review's general caveat on
  Table 2 methods applies — their value "lies in transferable strategies for analogous problems rather
  than in directly solving milk protein production" (§6, p. 16).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Secretory titer of a snake venom peptide with an SPgo-designed signal peptide | 154 | mg/L | not stated | not stated | secretory expression; host, medium, temperature, pH and time not stated | [[guo-2026-milk-proteins]] §6.2, p. 18 |
| Improvement over conventional intracellular expression (same peptide) | approximately 150 | -fold vs. conventional intracellular systems | not stated | not stated | not stated | [[guo-2026-milk-proteins]] §6.2, p. 18 |

## Relationships

- **produces** designed [[signal-peptide]] sequences for Sec-type secretion
- **uses** [[generative-ai]], [[transformer]], [[de-novo-protein-design]]
- **improves** secretory [[titer]] relative to native signal peptides
- **used-in-process** [[precision-fermentation]]
- **contrasts-with** machine-learning-guided signal-peptide screening of natural variants
  ([[machine-learning]] on existing sequence space rather than de novo design)

## Sources

- [[guo-2026-milk-proteins]] (`rational design milk proteins.pdf`): §6, p. 16; §6.2, p. 18;
  Table 2, pp. 17-18
