---
title: "Synthetic microbial community"
type: entity
category: concept
aliases: ["SynCom", "SynComs", "defined microbial community", "minimal synthetic community"]
sources: [khan-2026-water-kefir]
created: 2026-10-27
updated: 2026-10-27
---

# Synthetic microbial community

**Definition:** "SynComs are deliberately constructed communities of multiple well-characterized
microbes that are less complex than their natural counterparts but retain their key functional
features" ([[khan-2026-water-kefir]] §opening section, p. 2).

## Key Details

### In [[khan-2026-water-kefir]]

- **What they are for, in food.** The problem is reproducibility: "the lack of defined starter
  cultures and optimised fermentation parameters often leads to inconsistent production across
  fermentation cycles in the industrial setting" (§opening section, p. 2). A SynCom is the defined
  inoculum that would replace [[water-kefir-grains]]. See [[starter-culture]].
- **How the review proposes to design one** (Fig. 2, p. 12; pp. 7–10): define the
  desired and undesired metabolites; isolate and sequence candidate strains from the traditional
  grains; annotate and reconstruct a [[genome-scale-metabolic-model]] for each; compute individual
  and collective metabolic capabilities and cooperation potential; then identify the minimal
  community and its key species, and validate it by lab-scale fermentation and multi-omics, looping
  back to refine.
- **Key species come in two kinds**, and the distinction is operational: "essential symbionts are the
  strains that must be present in the community to produce the target metabolites, while alternative
  symbionts are the strains that can be substituted with each other in the communities" (§Step 4,
  p. 9). Inclusion of multiple alternative symbionts is what makes a community robust.
- **Size is bounded by the method, not by biology.** COBRA-based tools "require highly accurate GEMs
  and do not scale linearly, making them only suitable for communities with up to ten members"
  (§Step 3, p. 9) — so minimality is a computational requirement before it is a design preference.
- **The attempts so far have underperformed the traditional inoculum.** Six two-species LAB-plus-yeast
  combinations "all of them showed slower acidification and higher residual sugar levels compared to the
  fermentations using WKGs"; a second study built nine SynComs of three to four species on
  [[zymomonas-mobilis]], where "a SynCom lacking L. hordei exhibited markedly increased gluconic acid
  production, showing the ability to alter organic acid profiles to modify taste profiles"
  (§Water kefir as a model system…, pp. 2–3).
- **The name itself is a regulatory problem.** "In the context of fermented foods, the term
  'synthetic microbial community' may imply something unnatural" (§Regulatory and safety
  considerations…, p. 15), alongside the substantive requirements: every member needs safety and
  antimicrobial-resistance assessment.
- **Figure 3 lists ten claimed advantages** of GEM-guided SynComs — defined and less complex
  community, controllability and reproducibility, industrial scalability, cost and time efficiency,
  patentability, functional customization, substrate-specific optimisation, and deciphering
  microbe–microbe and microbe–habitat interactions — **and quantifies none of them**
  ([[extracted/khan-2026-water-kefir/gaps.md|gaps]] item 2; ingest observation).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Two-species combinations tested | six | combinations | one LAB plus one yeast | not stated | all slower-acidifying with higher residual sugar than grain fermentations | [[khan-2026-water-kefir]] §Water kefir as a model system…, pp. 2–3 |
| SynComs in a second study | nine | SynComs | three to four species each | not stated | built on *Zymomonas mobilis* with L. hordei, S. bayanus, B. aquikefiri and/or B. bruxellensis | [[khan-2026-water-kefir]] §Water kefir as a model system…, pp. 2–3 |
| Community size above which COBRA methods stop being suitable | ten | members | n/a (computational limit) | in silico | "do not scale linearly" | [[khan-2026-water-kefir]] §Step 3, p. 9 |

## Relationships

- **uses** [[genome-scale-metabolic-model]], [[flux-balance-analysis]], [[smetana]],
  [[metage2metabo]]
- **contrasts-with** [[water-kefir-grains]], [[daqu]] (the undefined traditional inocula it would
  replace)
- **is-a** [[starter-culture]] (a defined one)
- **part-of** [[water-kefir]] production, as proposed
- **regulated-by** [[efsa]], [[fda]], [[novel-food-authorization]]
- **validated-by** [[metagenomics]], [[transcriptomics]], [[metabolomics]] (the multi-omics check of
  Fig. 2's last panel)

## Sources

- [[khan-2026-water-kefir]] (`13 water kefir multi omics.pdf`): §opening section, p. 2; §Water kefir as a
  model system…, p. 3; §Steps 1–5, pp. 7–10; §Challenges…, pp. 13–14; §Regulatory and safety
  considerations…, pp. 14–15; Figs. 2–3, pp. 12, 13
