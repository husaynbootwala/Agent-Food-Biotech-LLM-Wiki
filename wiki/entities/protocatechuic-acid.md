---
title: "Protocatechuic acid"
type: entity
category: compound-metabolite
aliases: ["protocatechuate"]
sources: [li-2024-phenolic-acids]
created: 2026-10-25
updated: 2026-10-26
---

# Protocatechuic acid

**Definition:** A hydroxybenzoic-family [[phenolic-acid]] with hydroxyls at R3 and R4, "a major bioactive
component in traditional Chinese medicinal plants" with "broad-spectrum antimicrobial, antioxidant,
anti-inflammatory, antiviral, and antitumor effects and broad commercial potential"
([[li-2024-phenolic-acids]] §4.2, p. 6; Table 1, p. 2).

[[li-2024-phenolic-acids]] abbreviates it **PCA** throughout. That abbreviation is not an alias of this
page, because the wiki already uses PCA for [[principal-component-analysis]] and an alias may name only
one page (§5.4); in sources on fermentation chemistry, read PCA as this compound (ingest observation).

## Key Details

### The review's best-produced compound ([[li-2024-phenolic-acids]] §4.2, p. 6)

"Microbial fermentation has become the primary mode of PCA production", and PCA carries the highest
titer in the whole review — the largest of the 29 Table 2 titres (count over Table 2; ingest
observation): 82.7 g/L at 32.8 % (mol/mol) yield from strain PCA3 in
[[corynebacterium-glutamicum]], "representing the highest PCA production level to date", achieved in
growth-arrested cells using both biosynthetic routes at once.

### Two routes, and why the shorter won

- **From [[4-hydroxybenzoic-acid]]:** chorismate →(CPL) 4-HBA →([[4-hydroxybenzoate-hydroxylase]], PobA)
  PCA. This was "a de novo PCA biosynthesis pathway" built first, but "the strain only produced 1.1 g/L".
- **From 3-dehydroshikimate:** DHS →(3-dehydroshikimate dehydratase, DSD) PCA. "Heterologous expression
  of [DSD] was reportedly more favorable for PCA production, owing to a shorter biosynthetic pathway",
  reaching 21.7 g/L in [[pseudomonas-putida]] KT2440 — though with added aromatic amino acids, which
  "increased production costs" (§4.2, p. 6).
- **Both at once:** strain PCA3 "utilizes both pathways simultaneously … and demonstrated excellent
  growth and production performance" (§4.2, p. 6).
- **From L-tyrosine:** an artificial enzymatic cascade gave ">99% conversion" in vitro (§4.2, p. 6).

### From lignin-derived feedstocks

[[p-coumaric-acid]] and [[ferulic-acid]] "are renewable compounds that are often present in
lignocellulosic feedstock" and are common substrates for PCA. The authors' autoregulatory strain KT17
produced 12.7 g/L PCA from a mixture of the two, in a 5 L reactor, under the p-CA-responsive circuit of
Fig. 3 — the review's worked example of [[dynamic-regulation]] (§4.2, p. 6; §7, p. 10). Depolymerized
[[lignin]] itself gave only 6.73 mg/L (Table 2, p. 3). The review closes the section asking for
production "from inexpensive and renewable feedstocks such as lignin, cellulose, chitin, and
hemicellulose".

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Titer, strain PCA3 (highest reported) | 82.7 | g/L | [[corynebacterium-glutamicum]] PCA3 | not stated | growth-arrested cells, glucose; both routes; yield 32.8 % (mol/mol) | [[li-2024-phenolic-acids]] §4.2, p. 6; Table 2, p. 3 |
| Titer with added aromatic amino acids | 21.7 | g/L | [[pseudomonas-putida]] KT2440 | bench | reactor; DHS route; aromatic amino acids supplemented | [[li-2024-phenolic-acids]] §4.2, p. 6 |
| Titer, first de novo route via 4-HBA | 1.1 | g/L | not stated | not stated | CPL and PobA overexpressed | [[li-2024-phenolic-acids]] §4.2, p. 6 |
| Titer from mixed p-CA and FA, strain KT17 | 12.7 | g/L | [[pseudomonas-putida]] KT17 | bench | 5 L reactor; p-CA-responsive autoregulatory circuit | [[li-2024-phenolic-acids]] §4.2, p. 6; §7, p. 10 |
| Titer from depolymerized lignin | 6.73 | mg/L | [[pseudomonas-putida]] | not stated | fed-batch; ΔpcaGH; yield 17.5 % (w/w) | [[li-2024-phenolic-acids]] Table 2, p. 3 |
| Titer | 4.2 | g/L | [[escherichia-coli]] | not stated | fed-batch, glucose; quiC overexpressed; yield 18 % (mol/mol) | [[li-2024-phenolic-acids]] Table 2, p. 3 |
| Conversion from L-tyrosine | >99 | % | n/a (purified enzyme cascade) | in vitro | artificial enzymatic cascade | [[li-2024-phenolic-acids]] §4.2, p. 6 |
| Titer increase in strain P25 (ΔptsI ΔiolR) | 38 | % | [[corynebacterium-glutamicum]] P25 | not stated | vs. control; glucose yield +19.1 % | [[li-2024-phenolic-acids]] §3.1, p. 2 |
| Titer increase from pyruvate kinase deletion (PCA08) | 2.7 | -fold | [[pseudomonas-putida]] KT2440 PCA08 | flask | 72 h shake flask | [[li-2024-phenolic-acids]] §3.1, p. 2 |

## Relationships

- **produced-by** [[shikimate-pathway]], from 3-dehydroshikimate or via [[4-hydroxybenzoic-acid]]
- **produced-by** [[corynebacterium-glutamicum]], [[pseudomonas-putida]], [[escherichia-coli]]
- **substrate-of** [[4-hydroxybenzoate-hydroxylase]] variants on the way to [[gallic-acid]]; of
  O-methyltransferase on the way to [[vanillic-acid]]
- **uses** [[dynamic-regulation]] (the KT17 autoregulatory circuit)
- **is-a** [[phenolic-acid]] of the hydroxybenzoic acid family

## Sources

- [[li-2024-phenolic-acids]] (`08 metabolic engineering phenolic acids.pdf`): §3.1, p. 2; §4.2, p. 6;
  §7, p. 10; Table 1, p. 2; Table 2, p. 3; Fig. 1, p. 4; Fig. 3, p. 9
