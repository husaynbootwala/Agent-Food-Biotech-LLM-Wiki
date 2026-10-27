---
title: "Horizontal gene transfer"
type: entity
category: concept
aliases: ["HGT", "lateral gene transfer"]
sources: [lu-2026-microbial-proteins]
created: 2026-10-23
updated: 2026-10-26
---

# Horizontal gene transfer

**Definition:** The movement of genes between organisms outside reproduction. In the review it is
"a primary environmental concern" of precision fermentation: the risk that exogenous genes,
"particularly those conferring antibiotic resistance, may disseminate to natural microbial
populations" ([[lu-2026-microbial-proteins]] §4.4, p. 20).

## Key Details

### The hazard ([[lu-2026-microbial-proteins]] §4.4, p. 20)

"Such genetic exchange could fundamentally alter microbial community structure and functionality,
potentially enhancing resistance profiles in environmental microorganisms and threatening ecosystem
integrity. In agricultural contexts, unintended release of GMMs may disrupt soil microbiomes,
compromising soil health and plant productivity."

### How it is assessed before release

Part of the [[whole-genome-sequencing]] pipeline: "tools like MOB-suite and geNomad assess horizontal
gene transfer potential by detecting mobile genetic elements", alongside CARD and AMRFinderPlus for
the resistance and virulence genes, which the review treats as the cargo of most concern (§4.4, p. 20; ingest observation). Environmental
monitoring after release uses "event-specific colony PCR, dPCR, and qPCR… complemented by metagenomic
surveillance" (§4.4, p. 20). See [[metagenomics]].

### How it is prevented

Containment, in two layers: "physical barriers in fermentation systems and biological containment
through auxotrophic strains that cannot survive outside controlled conditions" (§4.4, p. 20). See
[[biocontainment]].

### Why it is a live concern for this field specifically

Precision fermentation runs in closed systems, which is the review's reason for treating containment
as tractable, but the hosts carry inserted heterologous genes and, historically, selection markers —
which is what makes antibiotic resistance the named worry rather than a generic one (ingest
inference; the review states the concern without discussing marker-free construction, though it does
note "marker-free multisite integration" as an available genome tool at §3.3.1, p. 15).

## Relationships

- **part-of** the environmental risk assessment of [[genetically-modified-microorganism]]s
- **measured-by** [[whole-genome-sequencing]], [[metagenomics]]
- **inhibits** n/a; it is prevented by [[biocontainment]]
- **regulated-by** [[novel-food-authorization]], [[production-strain-safety]]
- **contrasts-with** the closed-system assumption of [[precision-fermentation]]

## Sources

- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §3.3.1, p. 15; §4.4, p. 20
