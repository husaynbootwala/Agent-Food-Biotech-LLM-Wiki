---
title: "Ancestral sequence reconstruction"
type: entity
category: engineering-method
aliases: ["ASR"]
sources: [wu-2026-food-enzymes, shi-2026-ai-enzyme-engineering]
created: 2026-10-16
updated: 2026-10-26
---

# Ancestral sequence reconstruction

**Definition:** A computational strategy for inferring the amino acid sequences of ancestral enzymes from a
phylogeny, used in food enzyme engineering because ancestral enzymes tend to be more thermostable than modern
homologues ([[wu-2026-food-enzymes]] §2.2, pp. 3–4).

## Key Details

### In [[wu-2026-food-enzymes]] (§2.2, pp. 3–4; Fig. 2d, p. 4)

- The six-step workflow: collect enzyme sequences, align them, build a phylogenetic tree, infer ancestral
  sequences computationally, clone the genes, and characterise the enzymatic properties (§2.2, p. 4).
- The rationale: ancestral enzymes may have adapted to ancient extreme temperatures, so their inherent
  stability suits harsh food production conditions; superior thermodynamic stability relative to modern
  homologues has motivated extensive application (§2.2, pp. 3–4).
- Inference methods shown in Fig. 2d are maximum likelihood, Bayesian inference and maximum parsimony, with
  tools GRASP, Ancescon, PAML, MEGA 11 and FastML (Fig. 2d, p. 4).
- Reported cases: [[xylanase]] TmxN3 (half-life at 100 °C extended from 55 to 330 min; the range is
  Table 1, p. 2, while §2.2 gives only the 330 min endpoint),
  [[glycosyltransferase]] UGTAn85 (thermostable and alkali-tolerant), and the
  [[deoxynivalenol-degrading-enzyme]] Anc216 (§2.2, p. 4).
- The review's general conclusion: the core advantage is not one high-performance enzyme but "an ancestral
  protein scaffold with both stability and plasticity, laying a solid foundation for subsequent design and
  directed molecular evolution" (§2.2, p. 4).
- ASR is also used to generate training data: it enriches the fitness landscape with stable ancestral nodes,
  providing robust data that lets machine learning capture higher-order epistatic effects (§2.3.3, p. 6).

### In [[shi-2026-ai-enzyme-engineering]] (§3.1.3, pp. 5–6)

- **Described as resurrection:** when combined with consensus design, "researchers can “resurrect” highly
  stable ancestral versions of modern enzymes" (§3.1.3, pp. 5–6). See [[consensus-sequence-design]].
- **Its case here is [[d-amino-acid-oxidase]]:** "ASR revealed that certain ancestral mutations were
  naturally conserved for stability, allowing for the design of a variant with a significant increase in
  both half-life and Tm" (§3.1.3, pp. 5–6). No value is given for either gain (ingest observation).
- Both sources treat ancestral sequences as intrinsically more stable than modern ones; this one adds no
  mechanism beyond that premise (ingest observation).

## Relationships

- **used-by** [[xylanase]], [[glycosyltransferase]], [[deoxynivalenol-degrading-enzyme]]
- **part-of** sequence-based [[rational-design]]
- **contrasts-with** [[consensus-sequence-design]]
- **improves** [[melting-temperature]], [[half-life]]
- **used-in-process** hybrid ML strategies — see [[model-based-optimization]]

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §2.2, pp. 3–4; §2.3.3, p. 6;
  Fig. 2, p. 4
- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §3.1.3, pp. 5–6
