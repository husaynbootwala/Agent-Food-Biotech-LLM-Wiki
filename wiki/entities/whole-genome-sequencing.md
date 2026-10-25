---
title: "Whole-genome sequencing"
type: entity
category: analytical-method
aliases: ["WGS"]
sources: [lu-2026-microbial-proteins]
created: 2026-10-23
updated: 2026-10-23
---

# Whole-genome sequencing

**Definition:** Sequencing a production strain's entire genome, which "serves as the cornerstone for
risk assessment" of genetically modified production organisms
([[lu-2026-microbial-proteins]] §4.4, p. 20) and which EFSA's 2025 guidance has "established as the
standard method" for microbial characterization (§4.5.2.1, p. 21).

## Key Details

### The strategy depends on the host ([[lu-2026-microbial-proteins]] §4.4, p. 20)

- "For prokaryotic hosts, high-coverage short-read sequencing typically suffices to verify insert
  structure and exclude major off-target events."
- "However, complex fungal hosts often require telomere-to-telomere assemblies using long-read
  platforms to resolve repetitive regions and structural variations." The review's named filamentous
  and yeast hosts — [[aspergillus-oryzae]], [[aspergillus-niger]], [[komagataella-phaffii]],
  [[kluyveromyces-marxianus]] — therefore carry a heavier characterization burden than
  [[escherichia-coli]] or [[bacillus-subtilis]] (ingest inference).
- "Subsequent analytical pipelines utilize hybrid assemblers and specialized variant callers to
  achieve comprehensive genome characterization."

### What the sequence is then screened for ([[lu-2026-microbial-proteins]] §4.4, p. 20)

A named toolchain, which is the most specific safety-assessment pipeline in the wiki:

| Question | Resource the review names |
|---|---|
| Antimicrobial resistance and virulence factors | CARD, AMRFinderPlus |
| Horizontal gene transfer potential, mobile genetic elements | MOB-suite, geNomad |
| Metabolic risk, biosynthetic gene clusters | antiSMASH |
| Ecological implications | genome-scale metabolic reconstructions via COBRA/memote — see [[genome-scale-metabolic-model]] |
| Environmental monitoring after release | event-specific colony PCR, dPCR and qPCR, "complemented by metagenomic surveillance" — see [[metagenomics]] |

### Its regulatory weight ([[lu-2026-microbial-proteins]] §4.5.2.1, p. 21)

EFSA's updated "Guidance on the characterization of microorganisms in support of the risk assessment
of products used in the food chain" (EFSA 2025b) "imposes stricter microbial characterization
requirements with whole-genome sequencing established as the standard method and more detailed
scrutiny of safety-related genes", alongside "clear mandates for testing viable microorganisms and
residual DNA in final products". See [[efsa]], [[production-strain-safety]],
[[novel-food-authorization]].

## Relationships

- **validated-by** nothing in this source: the review describes the method's role, not its accuracy
- **used-in-process** [[production-strain-safety]] assessment and [[novel-food-authorization]] dossiers
- **measured-by** n/a; it is the measurement
- **used-by** [[efsa]], [[genetically-modified-microorganism]] risk assessment
- **uses** [[genome-scale-metabolic-model]], [[metagenomics]] (downstream analyses in the same
  pipeline)
- **part-of** the biosafety assessment of [[precision-fermentation]] strains

## Sources

- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §4.4, p. 20; §4.5.2.1, p. 21
