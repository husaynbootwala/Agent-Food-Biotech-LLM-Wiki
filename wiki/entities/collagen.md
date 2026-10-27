---
title: "Collagen"
type: entity
category: gene-protein
aliases: ["human-like collagen", "COL3A1", "recombinant collagen"]
sources: [lu-2026-microbial-proteins]
created: 2026-10-23
updated: 2026-10-26
---

# Collagen

**Definition:** A structural protein "widely used in biomedical materials, food, and cosmetic
industries due to [its] unique gelling, binding, and film-forming properties", produced recombinantly
to avoid the drawbacks of animal extraction ([[lu-2026-microbial-proteins]] §2.3.2, p. 9). Its
derivative **gelatin** is covered on this page, as the review treats the two together.

## Key Details

### Why not extract it ([[lu-2026-microbial-proteins]] §2.3.2, p. 9)

"Traditional extraction from animal tissues (porcine, bovine, or rodent sources) presents challenges
including time-consuming processes, batch-to-batch variability, and potential viral contamination,
which limit product consistency and application scope."

### Production ([[lu-2026-microbial-proteins]] §2.3.2, p. 9; Table 1, p. 6)

- **[[escherichia-coli]] BL21, 13,600 mg/L** — the highest titer of any protein in the review (next is [[protease]] at 12,870 mg/L; count over Table 1, ingest observation). It is
  also the one result given with a controlled process variable: the value "was achieved at a growth
  rate of 0.15 h⁻¹, with a corresponding productivity of 570 mg/L/h, while both lower (0.1 h⁻¹) and
  higher (0.25 h⁻¹) rates resulted in reduced yields and increased acetate accumulation". See
  [[fed-batch-fermentation]].
- **[[komagataella-phaffii]] GS115, 4680 mg/L** — secreted full-length human collagen α1(III) chain
  (COL3A1), unhydroxylated, from COL3A1 cDNA in the pPIC9K vector, "with the protein exhibiting an
  apparent molecular mass of approximately 130 kDa". "A four-step purification protocol yielded COL3A1
  at > 90% purity", and the protein promoted BHK21 cell proliferation at low concentrations.
- The comparison the review draws from this pair is its general rule for structural proteins:
  *E. coli* gives "the high titers… with robust scalability, though lacking eukaryotic PTMs", while
  *P. pastoris* is "preferred when PTMs are required" (§2.3.3, p. 10). Collagen's defining
  modification, proline hydroxylation, is absent from the yeast product as well — the review calls it
  "unhydroxylated" without further comment (ingest observation).

### Food functionality ([[lu-2026-microbial-proteins]] §2.3.2, p. 10)

Gelatin "form[s] thermal-reversible gels (melting < 37°C) that provide melt-in-the-mouth texture and
fat-like mouthfeel, ideal for confectionaries, surimi, and dairy products". Collagen and gelatin also
bind water (juiciness in muscle foods, less drip loss when frozen), act as emulsifiers and foam
stabilizers (ice cream, aerated confectionery), and clarify beverages by binding polyphenols. The
review names fat replacement in low-fat burgers and sausages, texture in plant-based analogues, and
edible films for active packaging as the routes into the value chain.

### Regulatory position

Recombinant collagen produced by [[escherichia-coli]] "has successfully attained regulatory approvals
for specific applications (GRAS Notice (GRN) No. 1171)" (§2.3.2, p. 9; §4.5.2.2, p. 22). Table 2 lists
"Collagen approved" for the United States (p. 21). The GRAS notice names *E. coli* K-12 S9188 as the
production organism (reference list, p. 26). See [[gras]].

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Titer of human-like collagen | 13,600 | mg/L | [[escherichia-coli]] BL21 | not stated | optimized fed-batch at specific growth rate 0.15 h⁻¹ | [[lu-2026-microbial-proteins]] §2.3.2, p. 9; Table 1, p. 6 |
| Productivity at that titer | 570 | mg/L/h | [[escherichia-coli]] BL21 | not stated | growth rate 0.15 h⁻¹; 0.1 and 0.25 h⁻¹ gave lower yields and more acetate | [[lu-2026-microbial-proteins]] §2.3.2, p. 9 |
| Titer of human COL3A1 | 4680 | mg/L | [[komagataella-phaffii]] GS115 | not stated | COL3A1 cDNA in pPIC9K; secreted, unhydroxylated | [[lu-2026-microbial-proteins]] §2.3.2, p. 9; Table 1, p. 6 |
| Apparent molecular mass of the COL3A1 product | ~130 | kDa | [[komagataella-phaffii]] GS115 | not stated | unhydroxylated chain | [[lu-2026-microbial-proteins]] §2.3.2, p. 9 |
| Purity after four-step purification | > 90 | % | [[komagataella-phaffii]] GS115 | not stated | four-step protocol | [[lu-2026-microbial-proteins]] §2.3.2, p. 9 |
| Melting point of gelatin gels | < 37 | °C | n/a (material property) | not stated | thermal-reversible gels | [[lu-2026-microbial-proteins]] §2.3.2, p. 10 |

## Relationships

- **produced-by** [[escherichia-coli]], [[komagataella-phaffii]]
- **part-of** the structuring and texturizing class of [[alternative-protein]]
- **used-in-process** [[precision-fermentation]], [[fed-batch-fermentation]]
- **improves** texture and juiciness of [[plant-based-meat]]; scaffolds for [[cultivated-meat]]
- **contrasts-with** [[elastin-like-polypeptide]] (the other engineered structural polymer here)
- **regulated-by** [[gras]]

## Sources

- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §2.3.2, pp. 9–10; §2.3.3,
  p. 10; §4.5.2.2, p. 22; Table 1, p. 6; Table 2, p. 21
