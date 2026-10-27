---
title: "Kluyveromyces marxianus"
type: entity
category: organism-strain
aliases: ["K. marxianus"]
sources: [lu-2026-microbial-proteins]
engineering_approach: [Rational metabolic engineering, CRISPR/genome editing, Heterologous expression]
created: 2026-10-23
updated: 2026-10-26
---

# Kluyveromyces marxianus

**Definition:** A food-grade yeast production host, named in the review as the organism that "achieved
the highest reported intracellular soybean leghemoglobin (S-Hb) titer of 7270 mg/L"
([[lu-2026-microbial-proteins]] §2.1.1, p. 4).

## Profile

| Field | Value |
|---|---|
| Species | *Kluyveromyces marxianus*; the review uses the abbreviated *K. marxianus* throughout ([[lu-2026-microbial-proteins]] §2.1.1, p. 4) |
| Food role | production host for coloring proteins; grouped with [[bacillus-subtilis]] and [[saccharomyces-cerevisiae]] as a GRAS-certified strain "preferred for food applications" (§3.2, p. 15), and listed among the yeasts offering "specialized advantages ranging from thermostability to food-grade safety" (§3.2, p. 13) |
| Parent strain | not stated; no strain designation is given (§2.1.1, p. 4; Table 1, p. 5) |
| Genetic modifications | heme biosynthesis modules integrated via yeast artificial chromosomes; lsc1 and ssn3 deleted by CRISPR-based combinatorial knockdown, chosen after "systematic knockout of eight genes that inhibit heme or Hb synthesis"; more active heme synthases screened in (§2.1.1, p. 4; §3.3.1, p. 15; §3.3.2, p. 16) |
| Products | soy leghemoglobin, 7270 mg/L intracellular, with heme at 66.32 mg/L; *Vigna angularis* hemoglobin, 48.4 mg/L (§2.1.1, p. 4; Table 1, p. 5) |
| Approach combination | pathway first, then genome: build heme supply (modules on yeast artificial chromosomes, better heme synthases), then remove the brakes by CRISPR knockout of lsc1 and ssn3, with the globin gene overexpressed throughout (§2.1.1, p. 4; §3.3.1–§3.3.2, pp. 15–16) |
| Source wording | "achieved the highest reported intracellular soybean leghemoglobin (S-Hb) titer of 7270 mg/L… through the integration of heme biosynthesis modules via yeast artificial chromosomes and the deletion of genes of lsc1 and ssn3"; "*K. marxianus* achieved the highest intracellular titer of Hb (7270 mg/L) but requires cell disruption" ([[lu-2026-microbial-proteins]] §2.1.1, p. 4; §2.1.3, p. 8) |
| Classification rationale | unambiguous: the review describes heme-pathway redesign (`Rational metabolic engineering`), CRISPR knockouts (`CRISPR/genome editing`) and expression of foreign globin genes (`Heterologous expression`) in this host |

## Key Details

### The intracellular-titer record, and its cost ([[lu-2026-microbial-proteins]] §2.1.1, p. 4;
§2.1.3, p. 8)

This host holds the review's highest hemoglobin titer, but the review immediately qualifies it: the
product is intracellular, so the process "requires cell disruption". Set against
[[komagataella-phaffii]]'s 6000 mg/L secreted (§2.1.3, p. 4; Table 1, p. 5), the comparison is the
review's standing argument that
secretion, not titer, decides downstream cost (§3.2, p. 14). The same pairing recurs for *Vigna
angularis* hemoglobin, where this host gives 48.4 mg/L against *P. pastoris*'s 117.7 mg/L.

### What the engineering targeted

Every modification is on the cofactor side, not the protein: heme modules in, heme-synthase variants
screened, and the two genes whose deletion most raised yield (lsc1, ssn3) selected out of eight
candidate inhibitory genes (§3.3.1, p. 15; §3.3.2, p. 16). See [[heme-biosynthesis-pathway]],
[[crispr-cas9]].

## Variants

| Variant | Mutations or genotype | Parent | Approach | Measured change | Conditions & scale | Source |
|---|---|---|---|---|---|---|
| S-Hb production strain | heme biosynthesis modules on yeast artificial chromosomes; Δlsc1 Δssn3 | not stated | Rational metabolic engineering, CRISPR/genome editing | 7270 mg/L S-Hb; heme 66.32 mg/L | not stated | [[lu-2026-microbial-proteins]] §2.1.1, p. 4; Table 1, p. 5 |

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Titer of soy leghemoglobin, intracellular | 7270 | mg/L | [[kluyveromyces-marxianus]] | not stated | heme modules via yeast artificial chromosomes; Δlsc1 Δssn3; requires cell disruption | [[lu-2026-microbial-proteins]] §2.1.1, p. 4; Table 1, p. 5 |
| Heme content at that titer | 66.32 | mg/L | [[kluyveromyces-marxianus]] | not stated | same run | [[lu-2026-microbial-proteins]] §2.1.1, p. 4 |
| Titer of *Vigna angularis* hemoglobin | 48.4 | mg/L | [[kluyveromyces-marxianus]] | not stated | globin overexpression with heme pathway reconstruction | [[lu-2026-microbial-proteins]] §2.1.1, p. 4; Table 1, p. 5 |
| Genes knocked out in the screen that preceded the final strain | 8 | count | [[kluyveromyces-marxianus]] | not stated | genes inhibiting heme or Hb synthesis; lsc1 and ssn3 gave the highest yield | [[lu-2026-microbial-proteins]] §3.3.2, p. 16 |

## Relationships

- **produces** [[soy-leghemoglobin]], [[hemoglobin]]
- **uses** [[heme-biosynthesis-pathway]], [[crispr-cas9]]
- **used-in-process** [[precision-fermentation]]
- **contrasts-with** [[komagataella-phaffii]] (secreting host, lower titer, simpler downstream)
- **is-a** food-grade yeast host, with [[kluyveromyces-lactis]]
- **regulated-by** [[gras]] (named among GRAS-certified strains preferred for food)

## Sources

- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §2.1.1, p. 4; §2.1.3, p. 8;
  §3.2, pp. 13–15; §3.3.1, p. 15; §3.3.2, p. 16; Table 1, p. 5
