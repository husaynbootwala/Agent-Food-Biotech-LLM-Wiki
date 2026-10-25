---
title: "Post-translational modification"
type: entity
category: concept
aliases: ["PTM", "PTMs"]
sources: [guo-2026-milk-proteins, lu-2026-microbial-proteins]
created: 2026-10-22
updated: 2026-10-23
---

# Post-translational modification

**Definition:** The covalent modifications a protein acquires after translation — in milk proteins
"phosphorylation, glycosylation, and disulfide bond formation" — which "determine higher order
structure and in turn shape solubility, gelation behavior, mineral-binding capacity, and
immunogenicity" ([[guo-2026-milk-proteins]] §5, p. 13). They are the review's organizing idea:
[[precision-fermentation]] "can faithfully replicate the primary amino-acid sequence of milk proteins,
yet biological function and processing performance are governed more directly by PTMs" (§5, p. 13).

## Key Details

### Sequence fidelity is necessary but not sufficient

- The review's stated gap in the literature is that "no review offers a mechanistic treatment of PTM
  gap-bridging, even though sequence fidelity is necessary but not sufficient for functional
  equivalence" ([[guo-2026-milk-proteins]] §1, p. 2).
- Molecular equivalence depends on "reproducing the native primary sequence and, where relevant,
  recruiting host post-translational modification (PTM) machinery" (§1, p. 2).
- PTM capacity is one of the three dimensions that frame target selection: whether a protein's
  "sequence and PTMs mechanisms [can] be faithfully reproduced by heterologous expression systems, or
  does its activity depend critically on complex PTMs pathways and precise folding regulation"
  (§2, p. 2).
- It is also the first of the four obstacles of the platform: "ensuring structural and functional
  fidelity beyond primary sequence replication" (§3, p. 5).
- And it is why [[titer]] misleads: "titer and product fidelity are not inherently linked—high
  expression levels do not guarantee native-like modifications or function" (§4.1, p. 12).

### The per-target ranking ([[guo-2026-milk-proteins]] §3.1.1, pp. 8-9)

"For milk proteins, the decisive factor is whether a production platform can reproduce the maturation
process required by the target protein":

- **[[beta-lactoglobulin]] and [[alpha-lactalbumin]]** "carry no essential modifications and appear to
  be gated largely by folding and disulfide formation, which tends to favor secretory eukaryotes such
  as [[komagataella-phaffii]] and [[trichoderma-reesei]]"; [[escherichia-coli]] "remains usable, though
  it can introduce an N-terminal methionine on α-lactalbumin and a propensity for inclusion-body
  formation" (§3.1.1, p. 8).
- **[[casein]]s**, "being intrinsically disordered, impose comparatively little folding burden and have
  been expressed even in prokaryotic hosts such as [[bacillus-subtilis]], yet their function depends on
  multisite Ser/Thr [[phosphorylation]], which may be supplied either by kinase coexpression or by
  downstream biomimetic micelle assembly" ([[casein-micelle]], §3.1.1, p. 8).
- **[[lactoferrin]]** "appears the most constraining, as it requires tertiary folding, disulfide bonds,
  and near-native N-[[glycosylation]] in combination; this generally points away from prokaryotes and
  toward a glycoengineerable secretory eukaryote" ([[glycoengineering]], §3.1.1, pp. 8-9).

The conclusions restate the ranking: α-lactalbumin and β-lactoglobulin "are the most tractable targets
for industrial substitution due to their limited PTM dependence and well-characterized folding";
lactoferrin "remains technically challenging because of its complex glycosylation requirements and
large molecular architecture"; caseins, "particularly αs1-casein, represent an intermediate case,
where heterologous kinase coexpression enables partial reconstruction of native phosphorylation
patterns, although its stability and scalability under industrial conditions remain to be validated"
([[alpha-s1-casein]], §7, p. 19).

### What each host can and cannot do (§3.1, pp. 5-8)

- Eukaryotes, "particularly yeast, occupy an important niche in the heterologous expression of
  proteins, as they possess an endoplasmic reticulum and a Golgi apparatus, enabling the formation of
  disulfide bonds, protein folding, and certain PTMs" (§3.1, p. 5).
- *Komagataella phaffii* performs "basic PTMs such as disulfide bond formation" and N-glycosylation,
  the latter predominantly high-mannose (§3.1, p. 6). [[saccharomyces-cerevisiae]] "retains highly
  conserved intracellular modification mechanisms such as phosphorylation", but its N-glycosylation
  carries excessive mannose (§3.1, p. 7). *Trichoderma reesei* "possesses a complete endoplasmic
  reticulum and Golgi apparatus, enabling disulfide bond formation and glycosylation modifications"
  (§3.1, p. 6).
- "[D]ue to the lack of an internal membrane system, bacteria typically struggle to perform
  eukaryotic-type PTMs" (§3.1, p. 7); *E. coli* forms periplasmic disulfide bonds with the Dsb enzyme
  system but "lacks eukaryotic organelles and typically cannot perform complex modifications such as
  glycosylation" (§3.1, p. 8).
- Bovine mammary epithelial cell culture "lies closest to native lactation" and "can in principle
  reproduce native phosphorylation and glycosylation", but yields milk proteins at very low levels
  (§3.1.1, p. 8).

### The three modification axes of §5 (p. 13)

- [[phosphorylation]] and calcium-mediated assembly (§5.1, pp. 13-14).
- Disulfide-dependent folding (§5.2, pp. 14-15), where [[disulfide-bond-engineering]] restores
  native-like connectivity.
- [[glycosylation]] (§5.3, p. 15), addressed by [[glycoengineering]].

### Open problems

> [!uncertain] PTM accuracy is the unmet AI objective
> "AI accelerates process optimization but cannot yet co-optimize yield, folding fidelity, and PTM
> accuracy, a key frontier for next-generation engineering" (ABSTRACT, p. 1); the conclusions repeat
> that "the capacity to simultaneously co-optimize yield, folding fidelity, PTM accuracy, and end-use
> functionality remains unrealized" (§7, p. 19). PTM fidelity does have a computational entry point,
> mapping "to phosphosite, kinase, and glycoengineering models" (§6, p. 16).

- Validation should extend beyond structure: PTM reconstruction is to be checked "through functional
  readouts, including digestion behavior, bioactive peptide release, and in vivo immunological
  activity, spanning both casein phosphorylation and humanized lactoferrin glycosylation" (§7, p. 19).
- Regulatory consequence: approval needs [[allergenicity-assessment]] "and an agreed limit on
  acceptable glycoform heterogeneity, because the modification pattern differs from that of the native
  protein" ([[efsa]], §4.2, p. 13; §7, p. 19).

### In [[lu-2026-microbial-proteins]]: the axis host selection turns on (§2.1.3, p. 4; §2.3.3, p. 10; §3.2, pp. 13–15)

- PTM capacity is one of the four things the review says a host must be chosen for, with yield,
  downstream complexity and regulatory standing: "the choice of host system depends on balancing
  yield, downstream processing complexity, PTM requirements, and regulatory considerations"
  (§2.1.3, p. 4), and "host selection must strategically balance productivity, PTM requirements,
  processing complexity, and regulatory suitability" (§3.2, p. 15).
- **The resulting rule of thumb:** "*E. coli* offers superior titers and scalability for
  nonglycosylated structural proteins, while *P. pastoris* is preferred when PTMs are required"
  (§2.3.3, p. 10). Prokaryotes are faulted for "their inability to perform eukaryotic PTMs", and
  "[e]ukaryotic expression systems address many of the limitations of prokaryotic hosts" (§3.2,
  p. 13).
- **But simpler is sometimes better:** [[corynebacterium-glutamicum]] "achieved promising Hb titers
  with simplified PTMs" (§2.1.3, p. 4) — for a globin, what matters is heme, not glycan. See
  [[heme-biosynthesis-pathway]].
- The modifications the review names for these products are [[glycosylation]],
  [[phosphorylation]] and disulfide bond formation (§2.3.1, p. 9; §2.5.3, p. 12).

## Relationships

- **part-of** [[precision-fermentation]]
- **is-a** determinant of milk protein function ([[milk]])
- **uses** [[phosphorylation]], [[glycosylation]], [[disulfide-bond-engineering]],
  [[glycoengineering]]
- **improves** fidelity of [[casein]], [[lactoferrin]], [[alpha-lactalbumin]],
  [[beta-lactoglobulin]]
- **contrasts-with** [[titer]] (expression level, which it is not linked to)
- **regulated-by** [[allergenicity-assessment]]

## Sources

- [[guo-2026-milk-proteins]] (`rational design milk proteins.pdf`): ABSTRACT, p. 1; §1, p. 2;
  §2, p. 2; §3, p. 5; §3.1, pp. 5-8; §3.1.1, pp. 8-9; §4.1, p. 12; §4.2, p. 13; §5, p. 13;
  §5.1, pp. 13-14; §5.2, pp. 14-15; §5.3, p. 15; §6, p. 16; §7, p. 19
- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §2.1.3, p. 4; §2.3.1, p. 9; §2.3.3,
  p. 10; §2.5.3, p. 12; §3.2, pp. 13–15
