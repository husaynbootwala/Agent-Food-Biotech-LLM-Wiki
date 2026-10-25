---
title: "Sensory panel"
type: entity
category: analytical-method
aliases: ["human sensory test", "expert panel"]
sources: [steuer-2026-bitter-peptides, xiao-2025-ml-omics, lu-2026-microbial-proteins]
created: 2026-10-20
updated: 2026-10-23
---

# Sensory panel

**Definition:** A trained group of human assessors who evaluate the taste qualities and threshold
concentrations of samples; here "[a] sensory panel of 12 experienced human assessors (aged 23–49 years)"
([[steuer-2026-bitter-peptides]] §Methods, p. 6).

## Key Details

### In [[steuer-2026-bitter-peptides]]

- **Role:** the panel is the ground truth against which the computational pipeline is judged; every
  reported accuracy figure rests on its verdicts (§Abstract, p. 1; Fig. 3, p. 5).
- **Panel and setting:** 12 assessors, 11 for RQPF and VAEQ, in single sensory booths in an air-conditioned
  room at 22–25 °C, with informed consent and no history of taste disorders (§Methods, p. 6).
- **Controls against interference:** nose clips were worn to avoid retronasal interactions, and panelists
  rinsed with low-mineral bottled water before and between samples (§Methods, p. 6).
- **Training:** assessors were trained on supra-threshold reference solutions for each quality — caffeine
  (2 mmol/L) bitter, NaCl (20 mmol/L) salty, D sucrose (20 mmol/L) sweet, L-lactic acid (20 mmol/L) sour,
  monosodium L glutamate (6 mmol/L) umami, tannic acid (0.05 %) astringent, and model broth spiked with
  reduced glutathione for kokumi (§Methods, p. 6).
- **Reporting:** taste qualities are reported as the number of panelists naming each quality, e.g. "bitter
  (12), astringent (6), sweet (1)" for FFR (Table 2, p. 4).
- **Decision rule:** a peptide counts as bitter at n ≥ 7 of 12 panelists and non-bitter at n ≤ 4, with 5–6
  inconclusive (§Results and discussion, p. 4). Applying that rule to Table 2 does not reproduce the
  reported counts — see the callout below.
- **Ethics:** approved by the ethics commission of the Technical University of Munich, Faculty for Medicine
  (reference 449/20 S-EB), conducted in accordance with the Declaration of Helsinki (§Methods, p. 6).
- The paper states that minority taste attributes (n ≤ 6) "were not deemed statistically significant", but
  names no statistical test (§Results and discussion, p. 5; ingest observation).

### In [[xiao-2025-ml-omics]]

- "Sensory evaluation is integral to food flavor prediction": ML correlates sensory evaluation with
  chemical composition to find the components that drive perception (§5.3, p. 13) ([[flavor-prediction]]).
- Traditional quality assessment by "manual sensory evaluations and chemical analyses" is described as
  "accurate but often time-consuming and expensive", the motivation for ML-based quality control (§5.2, p. 11).
- Sensory endpoints in the review: perceived saltiness of tomato soup raised by 40.5 % with piperine at
  0.55 mg/L, and reformulated beers scoring 12.7 % higher in double-blind tests (§5.3, p. 13); panel size
  and protocol are not given.

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Panel size | 12 | assessors | n/a (human sensory panel) | human sensory | aged 23–49 years; 11 for RQPF and VAEQ | [[steuer-2026-bitter-peptides]] §Methods, p. 6 |
| Booth temperature | 22–25 | °C | n/a (human sensory panel) | human sensory | air-conditioned room, single booths | [[steuer-2026-bitter-peptides]] §Methods, p. 6 |
| Bitter threshold criterion | ≥ 7 of 12 | panelists | n/a (human sensory panel) | human sensory | classification rule for "bitter" | [[steuer-2026-bitter-peptides]] §Results and discussion, p. 4 |
| Non-bitter criterion | ≤ 4 of 12 | panelists | n/a (human sensory panel) | human sensory | classification rule for "non-bitter" | [[steuer-2026-bitter-peptides]] §Results and discussion, p. 4 |
| Caffeine reference for bitter | 2 | mmol/L | n/a (human sensory panel) | human sensory | supra-threshold training solution | [[steuer-2026-bitter-peptides]] §Methods, p. 6 |
| Peptides evaluated | 31 | peptides | n/a (human sensory panel) | human sensory | 26 from Table 2 plus 5 from Table 1 | [[steuer-2026-bitter-peptides]] Fig. 3, p. 5; image |

> [!contradiction] The reported outcome does not follow from the panel's own decision rule
> With the stated rule (bitter n ≥ 7, non-bitter n ≤ 4, inconclusive 5–6), Table 2 yields 15 bitter, 10
> non-bitter and five inconclusive, QPE being the fifth at 5 panelists. The paper reports 11 non-bitter and
> four inconclusive ([[steuer-2026-bitter-peptides]] §Results and discussion, p. 4; Table 2, p. 4;
> ingest observation). See [[contradictions#non-bitter-count-versus-stated-criterion]].

## Agreements & Contradictions

Register entries that involve this page:
- [[contradictions#non-bitter-count-versus-stated-criterion]]: contradiction (within one source); status open

### In [[lu-2026-microbial-proteins]] (§4.3, p. 19)

- One sensory result, used as a spoilage readout rather than a product evaluation: in a plant-based
  meat storage study, untreated samples "exceeded microbial limits within 14 days of storage, with
  sensory scores declining from 90 to 52, accompanied by tissue degradation and off-flavors", while
  treated samples kept to 56 days (§4.3, p. 19). See [[shelf-life]], [[plant-based-meat]].
- The scale's range, the number of assessors, the attributes scored and the protocol are all absent
  (ingest observation), so the figures show a direction only.
- The review's wider sensory argument is made without panel data: musty off-flavors in microbial
  protein and beany notes in plant protein are asserted from the literature rather than measured
  here (§4.1, p. 18). See [[off-flavor]].

## Relationships

- **validated-by** n/a — the panel is itself the reference method in this source
- **used-in-process** validation of [[bitterpep-gcn]] predictions and of [[zymctrl]] designs
- **measured-by** [[taste-recognition-threshold]], determined by [[duo-trio-test]]
- **used-by** studies of [[bitter-peptide]]s and [[tas2r]] agonists
- **used-in-process** [[flavor-prediction]] (as the reference that models are trained and judged against; [[xiao-2025-ml-omics]] §5.3, p. 13)
- **contrasts-with** [[electronic-nose]] (instrumental assessment)

## Sources

- [[steuer-2026-bitter-peptides]] (`de novo bitter peptides.pdf`): §Abstract, p. 1; §Results and
  discussion, pp. 4, 5; §Methods, p. 6; Table 2, p. 4; Fig. 3, p. 5
- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §5.2, p. 11; §5.3, p. 13
- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §4.1, p. 18; §4.3, p. 19
