---
title: "Allergenicity assessment"
type: entity
category: regulatory-safety
aliases: []
sources: [wu-2026-food-enzymes, guo-2026-milk-proteins, lu-2026-microbial-proteins, ren-2026-protein-generation, du-2024-plm4alg]
created: 2026-10-16
updated: 2026-10-27
---

# Allergenicity assessment

**Definition:** The bioinformatic and experimental evaluation of whether a protein may cause an allergic
response, which the review calls the primary safety hurdle for novel food proteins
([[wu-2026-food-enzymes]] §5.1, p. 13).

## Key Details

### The standard workflow ([[wu-2026-food-enzymes]] §5.1, p. 13; §5.4, p. 14)

- Assessments follow the weight-of-evidence framework proposed by the FAO and WHO, in which bioinformatics
  analysis is "the key screening defense line" (§5.1, p. 13).
- The sequence criterion: a sliding window of 80 amino acids with sequence identity greater than 35%
  against known allergens in databases such as AllergenOnline; §5.4 states the same criterion as
  "≥35% sequence identity over an 80-amino-acid sliding window" under OECD, FAO and WHO frameworks
  (§5.1, p. 13; §5.4, p. 14).
- For structural changes introduced by rational design, tools based on physicochemical properties and
  machine learning — AlgPred 2.0 and SDAP — assess whether mutations disrupt existing conformational
  epitopes or create new sensitisation regions (§5.1, p. 13).
- If in-silico screening suggests significant homology with known allergens, human serum IgE binding tests
  are necessary to rule out allergenic risk (§5.4, p. 14).

### Why design makes it harder (§5.1, p. 13; §5.4, p. 14)

- Rational design often improves stability or solubility by mutating surface residues, and such changes may
  inadvertently generate new IgE-binding epitopes or increase cross-reactivity with known allergens
  (§5.1, p. 13).
- Static sequence- or structure-based prediction is insufficient, because processing alters immune response
  characteristics by inducing conformational changes that modulate IgE or IgG binding; assessment must
  extend to the final product matrix (§5.1, p. 13).
- [[efsa]] has explicitly acknowledged that current methods cannot reliably predict the allergenicity of de
  novo designed enzymes, and the [[fda]] framework provides no dedicated protein-specific allergenicity
  guidance (§5.4, p. 14).

> [!uncertain] Prediction may not be reliable for de novo enzymes
> [[efsa]] has acknowledged that current methods cannot reliably predict the allergenicity of de novo
> designed enzymes, and the [[fda]] framework has no protein-specific guidance ([[wu-2026-food-enzymes]]
> §5.4, p. 14). See [[contradictions#allergenicity-prediction-for-de-novo-enzymes]].



### In [[guo-2026-milk-proteins]] (§2.1, p. 4; §2.3, p. 4; §4.2, p. 13; §7, p. 20)

- A second source, which states the point most directly for precision fermentation: "Because precision
  fermentation preserves the primary amino-acid sequence of native milk proteins, the associated
  allergenic epitopes are likewise retained; as a result, animal-free production does not intrinsically
  confer hypoallergenicity" (§7, p. 20). That is the counterpart, for an intentionally identical
  protein, of the de-novo-design problem the earlier sources discuss (synthesis of the citations above).
- It adds the design opening and its cost: the programmability of microbial expression "offers a unique
  opportunity to rationally redesign or attenuate immunogenic epitopes", but any "deimmunized" or
  hypoallergenic variant "would themselves require rigorous safety validation, including confirmation
  that epitope modification does not introduce new immunological risks" (§7, p. 20).
- Species matters here: bovine CSN1S1's high allergenicity is attributed to its structural divergence
  from the human protein (§2.1, p. 4), and [[beta-lactoglobulin]] "is one of the most prominent
  allergenic proteins in dairy products" while being naturally absent from human milk (§2.3, p. 4).
- At the regulatory level, allergenicity assessment is named as a requirement for EU authorization,
  alongside an agreed limit on glycoform heterogeneity (§4.2, p. 13). See [[eu-novel-food-regulation]].

## Agreements & Contradictions

Register entries that involve this page:
- [[contradictions#allergenicity-prediction-for-de-novo-enzymes]]: open question; status open

### In [[lu-2026-microbial-proteins]] (§4.3, p. 19; §2.4.2, p. 11)

- **Why these products raise the question:** "Microbial PF hosts, including genetically modified
  strains, may introduce novel allergenic compounds or alter immunoreactivity through modified
  protein structures. This is further complicated by the utilization of known allergenic substrates
  (e.g., soy, wheat) in some fermentation processes, creating potential for carryover allergens"
  (§4.3, p. 19).
- **The tools are not ready:** "The current understanding of how fermentation affects protein
  immunogenicity remains incomplete, and existing allergen databases are inadequate for
  comprehensive safety assessments of these novel proteins" (§4.3, p. 19).
- **Concentration is itself a risk factor:** "concentrated protein isolates (70%–95% purity) typical
  of fermentation-derived products may increase exposure to potential allergens, raising questions
  about dose–response relationships" (§4.3, p. 19).
- **What the review asks for:** "comprehensive allergenicity assessment protocols must be developed
  specifically for PF-derived APs, including evaluation of novel epitopes and dose–response
  relationships" (§4.3, p. 19).
- **A worked consequence:** [[lysozyme]] carries a mandatory "egg white lysozyme" label in the US
  "[d]ue to the allergenic potential of lysozyme", whatever organism produced it (§2.4.2, p. 11).
  [[impossible-foods]] ran "allergenicity and toxicological testing" on its soy leghemoglobin before
  approval (§2.1.1, p. 4).

### In [[ren-2026-protein-generation]] (§Introduction, pp. 1–2)

- **Allergenicity is this paper's stated design motivation**, which is why it appears here at all.
  [[lysozyme]] is introduced as an enzyme used in "medicine, cosmetics, and food preservation"; "Most
  natural lysozyme is derived from bird species, which poses a problem for individuals allergic to egg
  white"; and the design problem is then set as "how to obtain protein sequences with desired functions
  that could remove the effect of allergenicity" (§Introduction, pp. 1–2).
- **Nothing in the paper assesses it** (ingest observation). No epitope analysis, immunological assay,
  allergen-database comparison or dose–response work appears anywhere; the generated sequences are
  evaluated only for distributional similarity, entropy and predicted structure
  (§Results, p. 5). The paper's own closing position is that "laboratory experiments are necessary to
  validate the generated results" (§Conclusion, p. 11).
- **It is therefore a worked instance of the open question this page already records.** The register
  entry [[contradictions#allergenicity-prediction-for-de-novo-enzymes]] asks how allergenicity would be
  established for a computationally designed enzyme; this source designs one with reduced allergenicity
  as the goal and supplies no assessment, while [[lu-2026-microbial-proteins]] records that lysozyme's
  "egg white lysozyme" label is mandatory in the US regardless of production organism (§2.4.2, p. 11)
  (ingest observation).


### In [[du-2024-plm4alg]]

- **What the incumbent rule is, and why the paper wants past it.** The regulatory starting point is a
  similarity search: the criteria "from the FAO/WHO guidelines" implemented in AllerCatPro and
  AllerCatPro 2.0 use "a hierarchical workflow employing five criteria", and the earlier FAO/WHO
  definition set "the allergenic potential of a protein was defined by an exact match" over a short
  window or high identity over 80 residues (§INTRODUCTION, p. 2). Those criteria "were based on
  statistical analysis of existing allergens", so they generalise only as far as the allergens
  already known.
- **The stated failure mode is unseen allergens**: sequence checking "significantly limited model
  robustness when encountering unseen allergens" (§INTRODUCTION, p. 2) — which is the gap a learned
  representation is meant to close. See [[plm4alg]].
- **The clinical definition the task rests on** is two-part: "for a substance to be allergenic, it
  must induce IgE production during sensitization, involving dendritic cells, T cells, and B cells,
  and trigger clinical reactions upon subsequent exposures" (§INTRODUCTION, p. 1). No sequence
  classifier observes either part; all of them predict a label, not a clinical outcome (ingest
  inference).
- **The scale of the problem, as the paper gives it**: "over 30% of the U.S. population has been
  affected by these adverse reactions, and the prevalence continues to rise" (§INTRODUCTION, p. 1).
- **What a prediction here is worth is bounded by its data.** Negative examples are UniProt proteins
  not listed in an allergen database, not proteins shown to be non-allergenic, so the models learn
  "not recorded as an allergen" rather than "not an allergen" (Fig. 1a, p. 2; ingest inference). See
  [[allergen-database]].
- **Nothing in this source is validated in the laboratory**: every number is a classification metric
  on held-out sequences (ingest observation).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Purity of typical fermentation-derived protein isolates | 70–95 | % | not stated | not stated | given as an allergen-exposure concern | [[lu-2026-microbial-proteins]] §4.3, p. 19 |

## Relationships

- **part-of** the safety framework with [[toxicity-assessment]] and [[production-strain-safety]]
- **regulated-by** [[efsa]], [[fda]]
- **validated-by** human serum IgE binding tests
- **used-in-process** [[safe-by-design]] (zero allergenicity as a generative constraint)
- **contrasts-with** [[substantial-equivalence]] (which it outlives for AI-designed proteins)

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §5.1, p. 13; §5.4, p. 14;
  Fig. 8, p. 13
- [[guo-2026-milk-proteins]] (`rational design milk proteins.pdf`): §2.1, p. 4; §2.3, p. 4; §4.2, p. 13; §7, p. 20
- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §2.1.1, p. 4; §2.4.2, p. 11; §4.3, p. 19
- [[ren-2026-protein-generation]] (`11 data scarcity in LLMs.pdf`): §Introduction, pp. 1–2;
  §Results, p. 5; §Conclusion, p. 11
- [[du-2024-plm4alg]] (`14 pLM4alg allergenic proteins.pdf`): §INTRODUCTION, pp. 1–2; §Data Set Construction, pp. 3–4; Fig. 1a, p. 2
