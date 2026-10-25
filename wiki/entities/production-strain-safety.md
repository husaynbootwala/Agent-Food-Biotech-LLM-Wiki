---
title: "Production strain safety"
type: entity
category: regulatory-safety
aliases: ["genetic safety of production strains"]
sources: [wu-2026-food-enzymes, lu-2026-microbial-proteins]
created: 2026-10-16
updated: 2026-10-23
---

# Production strain safety

**Definition:** The requirement that the organism producing a food enzyme be characterised genomically, to
confirm the absence of functional antibiotic resistance genes or potentially toxic gene clusters
([[wu-2026-food-enzymes]] §5.2, p. 13).

## Key Details

### In [[wu-2026-food-enzymes]] (§5.2, p. 13; §5.4, p. 14)

- The requirement is attributed to the latest scientific guidelines of the European Food Safety Authority:
  production strains must be systematically characterised using whole-genome sequencing (§5.2, p. 13).
- The two genomic hazards named are functional antibiotic resistance genes and potentially toxic gene
  clusters (§5.2, p. 13; Fig. 8 Section 2, p. 13).
- Most food-engineering enzymes are expressed in well-characterised heterologous hosts, which the review
  names as [[bacillus-subtilis]] and [[komagataella-phaffii]] (§5.2, p. 13).
- In the tiered regulatory assessment, hazard identification focuses on the safety background of production
  strains: pathogenicity, toxigenic potential and antibiotic resistance (§5.4, p. 14).
- The review treats host safety as one of three parallel checks in the in-silico screening stage, beside
  [[allergenicity-assessment]] and [[toxicity-assessment]] (Fig. 8, p. 13).

### In [[lu-2026-microbial-proteins]]: a named assessment pipeline (§4.4, p. 20; §4.5.2.1, p. 21)

- **The backbone is sequencing.** "Whole-genome sequencing serves as the cornerstone for risk
  assessment, with strategy varying by microbial complexity": high-coverage short reads suffice for
  prokaryotes "to verify insert structure and exclude major off-target events", while "complex
  fungal hosts often require telomere-to-telomere assemblies using long-read platforms to resolve
  repetitive regions and structural variations". See [[whole-genome-sequencing]].
- **The screens that follow**, each named with its database or tool: antimicrobial resistance and
  virulence factors via CARD and AMRFinderPlus; horizontal gene transfer potential and mobile
  genetic elements via MOB-suite and geNomad; biosynthetic gene clusters via antiSMASH; ecological
  implications through genome-scale metabolic reconstructions with COBRA/memote; and, after release,
  "event-specific colony PCR, dPCR, and qPCR… complemented by metagenomic surveillance" (§4.4,
  p. 20). See [[horizontal-gene-transfer]], [[genome-scale-metabolic-model]], [[metagenomics]].
- **Containment is part of the answer, not just characterization:** "physical barriers in
  fermentation systems and biological containment through auxotrophic strains that cannot survive
  outside controlled conditions" (§4.4, p. 20). See [[biocontainment]].
- **The regulatory hook:** EFSA's 2025 guidance makes whole-genome sequencing the standard method,
  adds "more detailed scrutiny of safety-related genes" and mandates "testing viable microorganisms
  and residual DNA in final products" (§4.5.2.1, p. 21). See [[efsa]].

## Relationships

- **regulated-by** [[efsa]]
- **part-of** the safety framework with [[allergenicity-assessment]] and [[toxicity-assessment]]
- **used-in-process** the assessment of [[bacillus-subtilis]] and [[komagataella-phaffii]] as hosts
- **validated-by** whole-genome sequencing

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §5.2, p. 13; §5.4, p. 14;
  Fig. 8, p. 13
- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §4.4, p. 20; §4.5.2.1, p. 21
