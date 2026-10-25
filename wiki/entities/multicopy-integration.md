---
title: "Multicopy integration"
type: entity
category: engineering-method
aliases: ["copy-number amplification", "multicopy expression", "gene dosage engineering"]
sources: [lu-2026-microbial-proteins]
created: 2026-10-23
updated: 2026-10-23
---

# Multicopy integration

**Definition:** Raising the gene dosage of the target protein, by multicopy vectors or by integrating
several copies into the genome. With [[chaperone-coexpression]] it is one of the two levers the review
uses most often to raise titers ([[lu-2026-microbial-proteins]] §2.2.1–§2.5.2, pp. 8–12).

## Key Details

### Where it is used

| Target | Host | Form | Reported effect |
|---|---|---|---|
| [[soy-leghemoglobin]] | [[komagataella-phaffii]] | double-copy integration, with the μ-STAT strategy | 1100 → 6000 mg/L secreted (§2.1.1, p. 4) |
| [[thaumatin]] | [[komagataella-phaffii]] | multicopy vectors | 300 mg/L (§2.2.1, p. 8) |
| [[beefy-meaty-peptide]] | [[bacillus-subtilis]] | multicopy expression from a self-inducible PsrfA promoter | 3160 mg/L in fed-batch (§2.2.2, p. 9) |
| [[lysozyme]] | [[komagataella-phaffii]] | copy-number amplification; a six-copy construct (opt-hLYZ-6C) | 437 → 520 mg/L with Hac1p; 2340 mg/L after scale-up, ∼2.3-fold over the single-copy strain (§2.4.2, p. 11) |
| [[alpha-amylase]] | [[komagataella-phaffii]] | multicopy integration | part of a 3.4-fold increase to 25,000 U/mL (§2.5.2, p. 11) |

### What the review says it does not fix

Gene dosage alone is never the whole strategy in this review: every case above is reported together
with a folding, secretion or process intervention, and the lysozyme case makes the reason explicit —
the six-copy construct reached 220 mg/L on its own and 340 mg/L once Pdi1 and Ero1 were added, before
fermentation took it to 2340 mg/L (§2.4.2, p. 11). More copies produce more polypeptide than the
secretory pathway can fold, which is what chaperone coexpression then addresses (ingest inference).

The review also warns, generally, that "engineering for maximum titers can impose metabolic burdens,
reducing host fitness and fermentation robustness" (§3.3.3, p. 16).

### Relation to genome-level tools

Integration is a genome edit, and the review places it in that stratum: "At the genome level, advanced
editing tools allow precise and large-scale modifications", with marker-free multisite integration by
serine recombinase, and KU70 deletion in *P. pastoris* raising homologous recombination enough to
integrate eight heme biosynthesis genes (§3.3.1, p. 15; §3.3.2, p. 15). See [[crispr-cas9]],
[[heme-biosynthesis-pathway]].

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| S-Hb titer with double-copy integration and μ-STAT | 1100 → 6000 | mg/L | [[komagataella-phaffii]] | not stated | α-Mat V50A signal peptide; optimized methanol feeding | [[lu-2026-microbial-proteins]] §2.1.1, p. 4 |
| Lysozyme titer, six-copy construct | 220 | mg/L | [[komagataella-phaffii]] | flask | shake flask; opt-hLYZ-6C | [[lu-2026-microbial-proteins]] §2.4.2, p. 11 |
| Lysozyme improvement over single-copy after scale-up | ∼2.3 | -fold | [[komagataella-phaffii]] | bench | 5-L bioreactor; 2340 mg/L | [[lu-2026-microbial-proteins]] §2.4.2, p. 11 |
| Heme biosynthesis genes integrated after KU70 deletion | 8 | count | [[komagataella-phaffii]] | bench | 10-L bioreactor; 3500 mg/L Hb | [[lu-2026-microbial-proteins]] §3.3.2, p. 15 |

## Relationships

- **improves** titer of [[soy-leghemoglobin]], [[thaumatin]], [[beefy-meaty-peptide]], [[lysozyme]],
  [[alpha-amylase]]
- **uses** [[crispr-cas9]], [[promoter]]
- **used-by** [[komagataella-phaffii]], [[bacillus-subtilis]]
- **contrasts-with** [[chaperone-coexpression]] (folding capacity rather than dosage; the two are
  combined in every case here)
- **used-in-process** [[precision-fermentation]]

## Sources

- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §2.1.1, p. 4; §2.2.1, p. 8;
  §2.2.2, p. 9; §2.4.2, p. 11; §2.5.2, p. 11; §3.3.1, p. 15; §3.3.2, p. 15; §3.3.3, p. 16
