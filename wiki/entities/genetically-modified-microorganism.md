---
title: "Genetically modified microorganism"
type: entity
category: regulatory-safety
aliases: ["GMM", "GMMs", "site-directed nuclease classification", "SDN1", "SDN2", "SDN3"]
sources: [lu-2026-microbial-proteins]
created: 2026-10-23
updated: 2026-10-23
---

# Genetically modified microorganism

**Definition:** The production organism of [[precision-fermentation]], which the review defines as a
process "in which genetically modified microorganisms (GMMs) are deployed as precise cellular
factories for the targeted synthesis of high-value functional ingredients"
([[lu-2026-microbial-proteins]] §1.2, p. 2), and the regulatory object whose treatment differs most
between jurisdictions.

## Key Details

### The SDN classification ([[lu-2026-microbial-proteins]] §3.3.3, p. 16)

Site-directed nucleases — [[crispr-cas9]], ZFNs and TALENs — produce edits that regulators sort into
three types, and the type decides the burden:

| Type | Edit | Regulatory consequence |
|---|---|---|
| SDN1 | small insertions or deletions | "generally exempt" under the US product-based framework |
| SDN2 | template-directed small changes | likewise generally exempt in the US |
| SDN3 | larger DNA insertions | "triggers strict regulation due to the introduction of foreign DNA" |

### Product-based versus process-based ([[lu-2026-microbial-proteins]] §3.3.3, p. 16)

- **United States:** "a product-based framework where SDN1 and SDN2 are generally exempt, while SDN3
  triggers strict regulation".
- **European Union:** "a restrictive process-based framework, requiring all genome-edited organisms to
  fall under stringent GMM legislation without exemption".
- **Norway, India, Canada and Australia** "have adopted relatively cautious regulatory stances".
- The consequence the review draws: "Regulatory fragmentation, permissive in the US and Argentina,
  restrictive in the EU, creates commercialization uncertainty, especially for SDN3-derived products."
  Companies prefer product-based regulation "for reduced costs and faster commercialization, while
  consumer hesitancy persists due to lack of understanding, with calls for transparent labeling."
- Most proteins in this review are expressed from inserted heterologous genes, which is an SDN3-shaped
  modification, so the restrictive end of this spectrum is the one that applies to them (ingest
  inference).

### Environmental risk ([[lu-2026-microbial-proteins]] §4.4, p. 20)

- The primary concern is [[horizontal-gene-transfer]]: exogenous genes, "particularly those conferring
  antibiotic resistance, may disseminate to natural microbial populations", which "could fundamentally
  alter microbial community structure and functionality".
- In agriculture, "unintended release of GMMs may disrupt soil microbiomes, compromising soil health
  and plant productivity".
- The answer the review gives is containment: "physical barriers in fermentation systems and
  biological containment through auxotrophic strains that cannot survive outside controlled
  conditions". See [[biocontainment]].

### How a GMM is assessed ([[lu-2026-microbial-proteins]] §4.4, p. 20)

[[whole-genome-sequencing]] is "the cornerstone", with the downstream screens for resistance genes,
mobile elements, biosynthetic gene clusters and ecological effect listed on that page. EFSA's 2025
guidance made WGS the standard method and added mandates for "testing viable microorganisms and
residual DNA in final products" (§4.5.2.1, p. 21). See [[production-strain-safety]].

## Quantitative Data

The review gives no quantitative value specific to GMM regulation or risk: the SDN classification,
the jurisdictional split and the containment measures are all described qualitatively (ingest
observation).

## Relationships

- **used-in-process** [[precision-fermentation]]
- **regulated-by** [[novel-food-authorization]], [[eu-novel-food-regulation]], [[gras]]
- **uses** [[crispr-cas9]]
- **measured-by** [[whole-genome-sequencing]]
- **part-of** [[production-strain-safety]] assessment
- **contrasts-with** [[biocontainment]] (the mitigation) and [[horizontal-gene-transfer]] (the hazard)

## Sources

- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §1.2, p. 2; §3.3.3, p. 16;
  §4.4, p. 20; §4.5.2.1, p. 21
