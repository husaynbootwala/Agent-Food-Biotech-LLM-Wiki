---
title: "Glycosyltransferase"
type: entity
category: enzyme
aliases: ["UGTAn85", "GT1 family glycosyltransferases"]
sources: [wu-2026-food-enzymes]
engineering_approach: [Ancestral sequence reconstruction, Semi-rational design]
created: 2026-10-16
updated: 2026-10-23
---

# Glycosyltransferase

**Definition:** A sugar-transferring enzyme family; the review's cases are the ancestral enzyme UGTAn85 for
green biocatalysis and GT1-family enzymes as targets for machine-learning discovery
([[wu-2026-food-enzymes]] §2.2, p. 4; Table 2, p. 5).

## Profile

| Field | Value |
|---|---|
| EC number | not stated |
| Source organism | not stated; UGTAn85 is a reconstructed ancestral sequence (§2.2, p. 4) |
| Mutations | none listed for UGTAn85 (it is an inferred ancestral sequence, not a variant); a separate case improves a *Panax ginseng* glycosyltransferase by semi-rational design for rebaudioside D synthesis, without listing residues (§2.2, p. 4; Table 3, p. 7) |
| Screening or selection method | ancestral inference for UGTAn85; ML classifiers (GT-Predict, GASP) to identify GT1 enzymes acting on novel substrates and reactive GT1:acceptor pairs (§2.2, p. 4; Table 2, p. 5) |
| Library size | not stated |
| Rounds | not stated |
| Measured improvements | UGTAn85: high thermostability and alkali tolerance, efficient synthesis of phenylethyl glucoside from phenylethanol; no values given (§2.2, p. 4) |
| Approach combination | three separate lines of work on one family: ancestral reconstruction (UGTAn85), semi-rational design with [[foldx]]-style stability tools (Panax ginseng enzyme, via FireProt in Table 3), and ML-based discovery of GT1 substrate specificity (§2.2, p. 4; Table 2, p. 5; Table 3, p. 7) |
| Source wording | "The ancestral glycosyltransferase UGTAn85 … exhibits high thermostability and alkali tolerance" (§2.2, p. 4); "Improving thermostability and catalytic activity of glycosyltransferase from *Panax ginseng* by semi-rational design for rebaudioside d synthesis" (reference title cited in Table 3, p. 7) |
| Classification rationale | `Ancestral sequence reconstruction` for UGTAn85 (stated) and `Semi-rational design` for the ginseng enzyme (stated in the cited title). The GT1 work is discovery rather than engineering, so it adds no approach value (ingest inference) |

## Key Details

### Ancestral UGTAn85 ([[wu-2026-food-enzymes]] §2.2, p. 4)

- The review presents it as evidence that ASR can resurrect enzymes with enhanced catalytic efficiency for
  industrial processes such as glycoside synthesis, offering "a novel route for large-scale green
  biocatalysis" (§2.2, p. 4).
- The reaction given is synthesis of phenylethyl glucoside from phenylethanol (§2.2, p. 4).

### GT1 family and AI ([[wu-2026-food-enzymes]] Table 2, p. 5)

- GT-Predict (decision tree) identifies GT1 enzymes for novel substrates and annotates uncharacterised GT1s;
  GASP (random forest) identifies reactive GT1:acceptor pairs (Table 2, p. 5).
- These are the review's examples of classical ML, as opposed to [[deep-learning|deep learning]], still doing useful work in
  enzyme discovery (§2.3.1, p. 5).
- Glycosyltransferase also appears as a FireProt application for folding free energy (Table 3, p. 7).

## Variants

| Variant | Mutations or genotype | Parent | Approach | Measured change | Conditions & scale | Source |
|---|---|---|---|---|---|---|
| UGTAn85 | reconstructed ancestral sequence | inferred ancestral node | Ancestral sequence reconstruction | high thermostability and alkali tolerance; efficient phenylethyl glucoside synthesis (not quantified) | not stated | [[wu-2026-food-enzymes]] §2.2, p. 4 |

## Relationships

- **is-a** example of [[ancestral-sequence-reconstruction]]
- **produces** phenylethyl glucoside (from phenylethanol)
- **measured-by** [[melting-temperature]] (thermostability, not quantified here)

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §2.2, p. 4; §2.3.1, p. 5;
  Table 2, p. 5; Table 3, p. 7
