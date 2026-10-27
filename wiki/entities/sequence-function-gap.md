---
title: "Sequence-function gap"
type: entity
category: concept
aliases: ["sequence-function gap", "functional gap"]
sources: [shi-2026-ai-enzyme-engineering]
created: 2026-10-25
updated: 2026-10-26
---

# Sequence-function gap

**Definition:** "A critical issue is the sequence-function gap: while we can predict structure with high
fidelity, translating that structure into precise predictions of catalytic activity (kcat) or substrate
specificity remains difficult due to the dynamic and transient nature of transition states"
([[shi-2026-ai-enzyme-engineering]] §1, p. 2).

## Key Details

### The review's central problem ([[shi-2026-ai-enzyme-engineering]])

- **It is stated as a decoupling, with numbers.** "AI architectures have achieved substantial maturity
  in 'structural tasks', such as fold prediction (AlphaFold2/3) and backbone generation (RFdiffusion),
  where computational metrics (pLDDT > 90) and experimental folding success rates (30−80%) are
  consistently high. … However, a pronounced 'performance ceiling' persists in 'functional tasks',
  particularly in the de novo design of catalytic activity and the precise prediction of kinetic
  parameters (kcat, Km)" (§4.6, p. 10).
- **The size of the gap:** sequence-to-function models such as [[clean]] and [[dlkcat]] "demonstrate
  impressive correlation coefficients (r: 0.71−0.86) on curated data sets", yet "their experimental hit
  rates for designing novel, high-efficiency catalysts remain notably low (often <5%)" (§4.6, p. 10).
- **Why it persists**, in the review's explanation: "the inherent difficulty in modeling the dynamic
  nuances of the transition state, the subtle flexibility of active site loops, and the influence of the
  local microenvironment—factors that go beyond static structural coordinates" (§4.6, p. 10).
- **What it means for food biotechnology**, stated directly: "For the agricultural and food
  biotechnology sectors, these results suggest that while AI can now reliably 'scaffold' a potential
  enzyme, the transition from in silico folding to in vitro catalysis still requires extensive
  experimental directed evolution" (§4.6, p. 10). See [[directed-evolution]].

### The data side of the gap (§2.2, pp. 3–4; §5.1, p. 11)

- **A "data desert" for function:** "the prediction of enzyme kinetic parameters remains hindered by a
  profound 'data desert', where the volume of experimentally validated functional labels is several
  orders of magnitude smaller than known sequence data" (§2.2, pp. 3–4).
- **Structural data have outgrown functional data:** "While structural databases like the PDB have grown
  exponentially, high-quality, standardized functional data—specifically kinetic parameters (kcat, Km)
  and substrate specificity profiles-remain relatively sparse" (§5.1, p. 11).
- **Negative data are missing:** "the lack of 'negative data'-experimental results where mutations led
  to a loss of function-limits the ability of models to learn the boundaries of protein fitness"
  (§5.1, p. 11).
- **Three mitigations are named:** pre-training and knowledge transfer with [[protein-language-model]]s
  for zero-shot or transfer-learning inference (§2.2, pp. 3–4); [[active-learning]], which identified
  high-performance variants "by screening less than 1% of the potential sequence space" (§5.1, p. 11);
  and multimodal integration, "achieving over 90% accuracy in discriminating thermophilic enzymes"
  (§5.1, p. 11).

### How it is closed, in the review's view

- Not by better generation alone but by a hybrid: de novo design supplies "scaffold seeds", then
  "AI-guided in silico directed evolution, such as [[evolvepro]], will be employed to polish these
  artificial catalysts to industrial-grade efficiency" (§3.3, pp. 6–7).
- Natural enzymes remain the benchmark: "natural enzymes still generally outperform artificial ones in
  terms of kcat and Km", which the review attributes to active-site preorganization and second-shell
  residue effects (§3.3, pp. 6–7).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Correlation of sequence-to-function models on curated data sets | r: 0.71−0.86 | dimensionless | n/a (curated benchmarks) | in silico | CLEAN and DLKcat named as the examples | [[shi-2026-ai-enzyme-engineering]] §4.6, p. 10 |
| Experimental hit rate for designing novel, high-efficiency catalysts | often <5 | % | n/a | in vitro | functional tasks | [[shi-2026-ai-enzyme-engineering]] §4.6, p. 10 |
| Experimental folding success rate (structural tasks) | 30−80 | % | n/a | in vitro | reported alongside pLDDT > 90 | [[shi-2026-ai-enzyme-engineering]] §4.6, p. 10 |
| Sequence space screened by active learning to find high-performance variants | less than 1 | % | n/a | in silico | active-learning frameworks | [[shi-2026-ai-enzyme-engineering]] §5.1, p. 11 |
| Accuracy discriminating thermophilic enzymes, multimodal integration | over 90 | % | n/a | in silico | nucleotide, primary sequence and structural descriptors combined | [[shi-2026-ai-enzyme-engineering]] §5.1, p. 11 |

## Relationships

- **contrasts-with** structure prediction, which the review treats as largely solved ([[alphafold2]],
  [[rfdiffusion]])
- **part-of** the data bottleneck the review analyses in §5.1, with [[protein-hallucination]] as its
  design-side symptom
- **measured-by** [[catalytic-efficiency]] — kcat and Km are the quantities that remain hard to predict
- **used-by** [[active-learning]] and [[protein-language-model]] transfer learning as the proposed
  mitigations
- **contrasts-with** [[physics-informed-machine-learning]], the review's proposal for closing the
  related environmental-generalization gap

## Sources

- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §1, p. 2; §2.2, pp. 3–4;
  §3.3, pp. 6–7; §4.6, p. 10; §5.1, p. 11
