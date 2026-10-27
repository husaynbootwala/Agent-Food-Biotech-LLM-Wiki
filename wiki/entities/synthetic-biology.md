---
title: "Synthetic biology"
type: entity
category: concept
aliases: ["synbio"]
sources: [kim-2026-genai-synbio, lu-2026-microbial-proteins, li-2024-phenolic-acids, ullah-2026-enzyme-engineering]
created: 2026-10-22
updated: 2026-10-26
---

# Synthetic biology

**Definition:** The field founded "on the bold proposition that biological systems could be deciphered,
reprogrammed, and designed using mathematical and engineering principles", aiming "to achieve predictable,
programmable control over living systems by designing and engineering biological components and functions"
([[kim-2026-genai-synbio]] §Summary and §Introduction, p. 1).

## Key Details

### In [[kim-2026-genai-synbio]] (pp. 1–10)

- Its founding phase is dated by two circuits: the genetic toggle switch and the repressilator, which
  "defined this foundational phase and demonstrated the feasibility of engineering cellular behavior with
  controllable genetic components" (p. 1). Both are named only in passing here and have no page.
- Timeline as the article gives it: "Over the past 25 years, the field has advanced from foundational
  molecular tools to increasingly complex systems-level architectures", and it now "enters its second
  quarter-century as a formalized discipline" (§Summary and §Introduction, p. 1).
- Its material: [[synthetic-gene-circuit]]s built from modular parts — proteins, RNA elements and DNA
  elements — assembled into modules such as "sensors, processors, and actuators" that "execute logical,
  dynamic, and feedback-controlled functions" (p. 7).
- The infrastructure the article credits for progress: repositories such as Addgene and associated
  parameter and model databases, which "enabled interoperable data storage and exchange, forming the basis
  for modular and reproducible biological circuit engineering" (p. 7), and the automation platforms
  [[cello]], GenoCAD and iBioSim (p. 7).
- The article's central argument about the relationship with [[generative-ai]] is two-directional:
  generative AI expands the design space, while synthetic biology supplies what generative AI lacks —
  "synthetic biology now provides molecular tools and design principles to build large-scale programmable
  libraries and systematically characterize their function, expanding the functionally annotated space
  beyond naturally evolved biomolecular elements" (p. 10), and it "can lead in developing scalable and
  programmable validation frameworks" (p. 10). It calls this "a bidirectional opportunity".
- Where the field stands, in its own words: progress "remains at the part or module level", and
  "most circuit-level advances have focused on transcriptional circuits validated in bacterial and yeast
  systems, while expansion into mammalian synthetic biology and post-transcriptional networks represents
  the next frontier" (p. 9).
- Scope note for this wiki: the article contains no food, fermentation or food-safety material, and
  states that metabolic engineering, pathway design and retrobiosynthesis "are not the focus of this
  perspective", which are the parts of synthetic biology
  closest to food production (§Introduction, p. 1) `(ingest observation)`.

### In [[li-2024-phenolic-acids]]

- Paired with [[metabolic-engineering]] as the two disciplines behind microbial cell factories: "The
  development of microbial cell factories using metabolic engineering and synthetic biology approaches,
  to produce phenolic acids, has become a research focus" (§1, p. 1); biotechnological production of
  [[4-hydroxybenzoic-acid]] "via synthetic biology may be a feasible alternative used in the food or
  pharmaceutical industry" (§4.1, p. 6).
- **The parts it contributes** are regulatory rather than catalytic: metabolite biosensors,
  [[quorum-sensing]] circuits, thermosensors, phase-dependent [[promoter]]s and CRISPR-dCas9, assembled
  into the [[dynamic-regulation]] systems of §7 (pp. 9–10). The review's closing proposal is "multilevel
  circuits", "which integrated different tools from DNA, RNA, and protein levels into a regulatory
  circuit, to avoid the limitations of a single part and achieve more complex functions" (§7, p. 10).
- "with the development of synthetic biology, the dynamic regulation strategies will be widely used in
  the construction of microbial cell factories" (§7, p. 10).

## Agreements & Contradictions

Register entries that involve this page:

- [[contradictions#scope-of-generative-design-parts-versus-pathways]]: tension; status open

### In [[lu-2026-microbial-proteins]] (§3.3.1, p. 15; §2, p. 3; §5, p. 23)

- The review places metabolic engineering inside the discipline: it "serves as a foundational
  discipline within synthetic biology, dedicated to the rational redesign of cellular metabolism for
  enhanced bioproduction" (§3.3.1, p. 15), and credits "genomic/metabolic engineering and synthetic
  biology" with making microbial precision fermentation of alternative proteins possible (§2, p. 3).
- **Its four engineering strata** are the review's organising scheme for the field, and Figure 3
  prints them as a list: genetic module, enzyme, pathway, genome (§3.3.1, p. 15; Fig. 3, p. 14;
  image). The worked examples are ML-designed promoters and ribosome binding sites, heme-synthase
  screening and subcellular relocation, computational retrosynthesis for pathways, and
  recombinase- or CRISPR-based genome integration.
- **Where the review says the field must go:** "the maturation of PF-derived APs will depend not on
  isolated technological breakthroughs, but on the convergence of synthetic biology, bioprocess
  engineering, food science, and regulatory science" (§5, p. 23).

### In [[ullah-2026-enzyme-engineering]] (§4.3, pp. 10–12)

- **Its claim is that enzyme engineering has already become pathway engineering.** "Published evidence
  clearly shows that enzyme engineering by using the AI approach has already become an integral part of
  the pathway level synthetic biology approach", with three cases: ML-driven promoter plus enzyme
  engineering raising "the production of lycopene and isobutanol in E. coli"; AI-driven flux balance
  analysis selecting "enzyme candidates for enhanced production of fatty acids in Yarrowia lipolytica";
  and multiomic optimisation improving "the efficiency of amino acid biosynthesis pathways" (§4.3,
  p. 12). See [[escherichia-coli]], [[yarrowia-lipolytica]].
- **The platform list:** "DNA assembly, the CRISPR/Cas system for genome editing, and transcriptional
  circuits to engineer AI-optimized enzymes within a microbial chassis" (§4.3, p. 12). See
  [[crispr-cas9]].
- **Why the cell changes the answer:** "In artificial cell systems and optimized microorganisms, enzyme
  optimization is affected by the cellular environment, metabolic flux distribution, and regulatory
  interactions", so models are "trained on multiomic data, including transcriptomic, proteomic,
  metabolomic, and fluxomic data sets, to understand the impact of metabolic burden, resource
  competition, and interactions between pathways" (§4.3, pp. 10–12). See
  [[genome-scale-metabolic-model]], [[digital-twin]].
- **The stated destination is food among other products:** AI-assisted synthetic biology "can develop
  resilient metabolisms, scale yields, and convert synthesized biocatalysts into functional
  biocatalysts, such as pharmaceuticals, functional foods, or green chemistry" (§4.3, p. 12).

## Relationships

- **uses** [[generative-ai]], [[machine-learning]], [[design-build-test-learn-cycle]]
- **part-of** the design of [[synthetic-gene-circuit]]s and [[synthetic-genome]]s
- **produces** [[cis-regulatory-element]]s, [[protein-binder]]s, [[rna-toehold-switch]]es and other
  designed parts
- **validated-by** [[massively-parallel-reporter-assay]] and other high-throughput functional assays
- **contrasts-with** metabolic engineering and pathway design, which this source excludes from its scope

## Sources

- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): §Summary and §Introduction, p. 1; pp. 7, 9, 10
- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §2, p. 3; §3.3.1, p. 15; §5, p. 23;
  Fig. 3, p. 14
- [[li-2024-phenolic-acids]] (`08 metabolic engineering phenolic acids.pdf`): §1, p. 1; §4.1, p. 6; §7, pp. 9–10
- [[ullah-2026-enzyme-engineering]] (`10 AI driven biocatalyst design.pdf`): §4.3, pp. 10–12; Fig. 6, p. 10
