---
title: "Trichoderma reesei"
type: entity
category: organism-strain
aliases: ["T. reesei"]
sources: [guo-2026-milk-proteins, lu-2026-microbial-proteins]
engineering_approach: [Heterologous expression, CRISPR/genome editing]
created: 2026-10-22
updated: 2026-10-26
---

# Trichoderma reesei

**Definition:** A filamentous fungus widely used in industrial production and, in the review's survey of
milk-protein chassis, one of the secretory eukaryotic hosts it counts among "the leading high-titer
chassis" for [[precision-fermentation]] of milk proteins ([[guo-2026-milk-proteins]] §3.1, p. 5; §4.1, p. 10).

## Profile

| Field | Value |
|---|---|
| Species | *Trichoderma reesei*; no strain designation is given ([[guo-2026-milk-proteins]] §3.1, p. 5) |
| Food role | in [[lu-2026-microbial-proteins]] the body text never discusses the species: it appears only in two GRAS notices the reference list cites, for lysozyme (GRN No. 853) and an engineered triacylglycerol lipase (GRN No. 1196), so that source contributes US regulatory precedent rather than any reported performance (reference list, p. 26; §2.4.2, p. 11; §2.5.3, p. 12; ingest observation). Otherwise production host (secretory eukaryotic chassis) for food-grade enzyme preparations and heterologous proteins, including milk proteins (§3.1, p. 5; §4.1, p. 10) |
| Parent strain | not stated (§3.1, p. 5) |
| Genetic modifications | chromosomal integration of the foreign gene, random or site-specific, rather than plasmid-based replication (§3.1, p. 6); knockout of agsA, agsB, sph3 and uge3 by [[crispr-cas9]] to promote mycelial dispersion (§3.1, p. 6) |
| Products | bovine [[beta-lactoglobulin]] and human [[lactoferrin]] in the review's survey (Table 1, pp. 11–12); more generally food-grade enzyme preparations and heterologous proteins (§3.1, p. 5) |
| Approach combination | host engineering is layered: a diversified promoter library replaces reliance on the single strong cbh1 promoter; [[signal-peptide]] choice is then optimized by library screening; and CRISPR/Cas9 knockouts address broth viscosity downstream of both (§3.1, pp. 5–6) |
| Source wording | "*Trichoderma reesei*, a filamentous fungus widely used in industrial production"; "secretory eukaryotes such as *Komagataella phaffii* and *Trichoderma reesei*" (§3.1, p. 5; §3.1.1, p. 8) |
| Classification rationale | `Heterologous expression`: the review's framing throughout is the expression of foreign milk proteins in this host. `CRISPR/genome editing` is kept because the review states the CRISPR/Cas9 knockout of four specific genes in its *T. reesei* paragraph as the route to lower broth viscosity (§3.1, p. 6) — but the study it cites for those knockouts is titled for *Aspergillus niger* (reference list, p. 24), so the host of that work is uncertain; see [[contradictions#guo-crispr-knockouts-cited-to-aspergillus-niger]] (ingest inference) |
| Sources reviewed | [[guo-2026-milk-proteins]], [[lu-2026-microbial-proteins]] |

## Key Details

### Expression system and promoters ([[guo-2026-milk-proteins]] §3.1, pp. 5–6)

- The host has moved on from an early expression system relying primarily on the strong cbh1
  [[promoter]] to a diversified promoter library: inducible promoters cbh2, egl1, egl2 and xyn2, and
  constitutive promoters cdna1, pdc1 and gpd1 (§3.1, p. 5).
- Foreign gene expression relies on chromosomal integration rather than plasmid-based replication,
  which the review says ensures stable expression through random or site-specific integration
  (§3.1, p. 6).

### Secretion and signal peptides (§3.1, pp. 5–6)

- The classic *T. reesei* [[signal-peptide]] is CBH1 (Cel7A) (§3.1, p. 5).
- A library of 252 filamentous fungal signal peptides was constructed and, by phylogenetic
  screening, 17 candidates were evaluated; the signal peptides of Cel74A(S2) and Hfb2(S1)
  significantly outperformed the classic CBH1 (Cel7A) signal peptide in yield enhancement
  (§3.1, p. 5; see the Quantitative Data table for the library and candidate counts).
- Using signal peptides, *T. reesei* can secrete proteins directly into the extracellular space,
  which the review says makes downstream collection and purification relatively straightforward
  (§3.1, p. 6; [[downstream-processing]]).

### Post-translational capability (§3.1, p. 6; §3.1.1, p. 8)

- As a eukaryotic host it possesses a complete endoplasmic reticulum and Golgi apparatus, enabling
  disulfide bond formation and [[glycosylation]] modifications (§3.1, p. 6;
  [[post-translational-modification]]).
- The review groups it with [[komagataella-phaffii]] as the secretory eukaryotes favoured for
  [[beta-lactoglobulin]] and [[alpha-lactalbumin]], whose maturation is gated largely by folding and
  disulfide formation rather than by essential modifications (§3.1.1, p. 8).

### Biosafety and feedstocks (§3.1, p. 6)

- *T. reesei* holds [[gras]] status granted by the [[fda]] (§3.1, p. 6).
- It can use glucose, lactose and low-cost agricultural waste as carbon sources, which the review
  presents as an advantage in both biosafety and production economics (§3.1, p. 6).

### Process limitation and current chassis engineering (§3.1, p. 6)

- Fungal growth can increase the viscosity of the fermentation broth; the review says mycelial
  dispersion can be promoted by knocking out genes such as agsA, agsB, sph3 and uge3 via
  [[crispr-cas9]], thereby optimizing the fermentation process (§3.1, p. 6).

> [!contradiction] Host of the cited knockout study
> The statement sits in this page's host paragraph, which names no other fungus, but the cited reference
> (Zhou et al. 2025, reference list, p. 24) is titled "Engineering Dispersed Mycelium Morphology in
> *Aspergillus niger* for Enhanced Mycoprotein Production via CRISPR/Cas9-Mediated Genome Editing". The
> wiki keeps the review's statement here, attributed to the review, and records it on
> [[aspergillus-niger]] as well.
> See [[contradictions#guo-crispr-knockouts-cited-to-aspergillus-niger]].
- Current chassis engineering focuses on developing cellulose-independent strong promoter systems
  and on reducing mycelial viscosity through morphological engineering, to enhance oxygen transfer
  and reduce industrial stirring energy demand (§3.1, p. 6; see [[bioreactor]]).

### Reported milk-protein expression (Table 1, pp. 11–12; §4.1, pp. 10 and 12)

- Bovine [[beta-lactoglobulin]] was produced with CD-confirmed native-like secondary structure and
  emulsification comparable to native protein; a second entry optimized fermentation conditions and
  reported a carbon-conversion efficiency above 70% with a sustainable-process focus, but did not
  report an expression level (Table 1, pp. 11–12).

> [!contradiction] Host of the β-lactoglobulin optimization row
> The fermentation-condition row (pH 6.9, 36 °C, C-factor 1.23×, carbon-conversion efficiency > 70%) is
> printed with *T. reesei* as the host (Table 1, pp. 11–12), while its reference (M. B. Nielsen et al.
> 2025, reference list, p. 22) is titled for an industrial *Aspergillus oryzae* host. The values are
> recorded here as the table prints them, with this caveat.
> See [[contradictions#guo-beta-lactoglobulin-row-cited-to-aspergillus-oryzae]].
- Human [[lactoferrin]] was produced in what the table describes as the first use of *T. reesei* as
  an expression platform for that protein, with improved folding and secretion (Table 1, pp. 11–12).
- In the review's synthesis, *T. reesei* and [[aspergillus-niger]] are the filamentous fungi that
  yield about 1 g/L bovine β-lactoglobulin and above 1 g/L human lactoferrin (§4.1, p. 12).

### In [[lu-2026-microbial-proteins]]: a GRAS production organism, named only in the notices (reference list, p. 26)

- The body text of this review never discusses the species. It appears in two of the GRAS notices the
  reference list cites: "Lysozyme Produced by *Trichoderma reesei*" (GRAS Notice (GRN) No. 853) and
  "Triacylglycerol Lipase Enzyme Preparation Produced by *Trichoderma reesei* Expressing a Gene
  Encoding an Engineered Triacylglycerol Lipase From *Thermomyces lanuginosus*" (GRN No. 1196).
- Both notices are cited in the body for the approval, not the organism: [[lysozyme]]'s GRAS status
  (§2.4.2, p. 11) and the approval of recombinant lipases (§2.5.3, p. 12). The body's own production
  host for lysozyme is [[komagataella-phaffii]], so the approved product and the reviewed process use
  different organisms **(ingest observation)**.
- This adds nothing to the host's reported performance; it records that the species carries US
  regulatory precedent for two food enzymes. See [[gras]], [[lipase]].

## Variants

| Variant | Mutations or genotype | Parent | Approach | Measured change | Conditions & scale | Source |
|---|---|---|---|---|---|---|
| Low-viscosity dispersed-mycelium strains | knockout of agsA, agsB, sph3, uge3 | not stated | CRISPR/Cas9 knockout | promotes mycelial dispersion and so optimizes the fermentation process; no number given | not stated | [[guo-2026-milk-proteins]] §3.1, p. 6 |

## Quantitative Data

Every value below is reported by the review from a cited primary study; the review measured none of
them itself (Table 1, pp. 11–12, which carries a References column) (ingest observation).

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Signal-peptide library size | 252 | filamentous fungal signal peptides | [[trichoderma-reesei]] | not stated | library construction followed by phylogenetic screening; no cultivation conditions stated | [[guo-2026-milk-proteins]] §3.1, p. 5 |
| Signal-peptide candidates evaluated | 17 | candidates | [[trichoderma-reesei]] | not stated | drawn from the 252-peptide library by phylogenetic screening; no cultivation conditions stated | [[guo-2026-milk-proteins]] §3.1, p. 5 |
| Expression level of bovine β-lactoglobulin | 1 | g/L | [[trichoderma-reesei]] | bench | "1-L bioreactor" as printed, no working volume given; engineering-strategy cell empty in the printed table; temperature, pH, substrate and time not stated | [[guo-2026-milk-proteins]] Table 1, pp. 11–12 |
| Expression level of bovine β-lactoglobulin (restated in the synthesis) | ∼ 1 | g/L | [[trichoderma-reesei]] | bench | restates the Table 1 entry above; 1-L bioreactor; other conditions not stated | [[guo-2026-milk-proteins]] §4.1, p. 12 |
| Carbon-conversion efficiency, bovine β-lactoglobulin process | > 70 | % | [[trichoderma-reesei]] | not stated | pH 6.9; 36°C; C-factor 1.23×; expression level "Not reported" in the printed table; working volume not stated | [[guo-2026-milk-proteins]] Table 1, pp. 11–12 |
| C-factor of the optimized β-lactoglobulin fermentation | 1.23× | dimensionless | [[trichoderma-reesei]] | not stated | pH 6.9; 36°C; fermentation-condition optimization; working volume not stated | [[guo-2026-milk-proteins]] Table 1, pp. 11–12 |
| Expression level of human lactoferrin | 1.349 | g/L | [[trichoderma-reesei]] | bench | "5-L bioreactor" as printed, no working volume given; first use of *T. reesei* as an LF expression platform; temperature, pH, substrate and time not stated | [[guo-2026-milk-proteins]] Table 1, pp. 11–12 |
| Expression level of human lactoferrin (restated in the synthesis) | > 1 | g/L | [[trichoderma-reesei]] and [[aspergillus-niger]] | bench | restates the Table 1 entries for the two filamentous fungi; 5-L bioreactors; other conditions not stated | [[guo-2026-milk-proteins]] §4.1, p. 12 |

## Agreements & Contradictions

Register entries that involve this page:

- [[contradictions#guo-crispr-knockouts-cited-to-aspergillus-niger]]: contradiction (within one source); status open
- [[contradictions#guo-beta-lactoglobulin-row-cited-to-aspergillus-oryzae]]: contradiction (within one source); status open

## Relationships

- **is-a** filamentous fungal production host for [[precision-fermentation]]
- **produces** [[beta-lactoglobulin]] and [[lactoferrin]] as recombinant milk proteins
- **used-in-process** [[precision-fermentation]] of milk proteins
- **uses** [[signal-peptide]] CBH1 (Cel7A), Cel74A(S2) and Hfb2(S1) for extracellular secretion
- **uses** [[crispr-cas9]] for the agsA, agsB, sph3 and uge3 knockouts
- **contrasts-with** [[komagataella-phaffii]] (the other leading secretory eukaryotic chassis) and
  [[aspergillus-niger]] (the other filamentous fungal platform in the review)
- **contrasts-with** [[escherichia-coli]] and [[bacillus-subtilis]] (prokaryotes without a complete
  ER and Golgi)
- **regulated-by** [[gras]] status granted by the [[fda]]
- **part-of** the scale-up problem described on [[bioreactor]] (broth viscosity, oxygen transfer,
  stirring energy)

## Sources

- [[guo-2026-milk-proteins]] (`rational design milk proteins.pdf`): §3.1, pp. 5–6; §3.1.1, p. 8;
  §4.1, pp. 10 and 12; Table 1, pp. 11–12
- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §2.4.2, p. 11; §2.5.3, p. 12;
  reference list, p. 26
