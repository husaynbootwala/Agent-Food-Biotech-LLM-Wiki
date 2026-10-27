---
title: "Lysozyme"
type: entity
category: enzyme
aliases: ["HLY", "human lysozyme", "hLYZ"]
sources: [lu-2026-microbial-proteins, ren-2026-protein-generation]
engineering_approach: [Natural/unengineered, De novo design]
created: 2026-10-23
updated: 2026-10-26
---

# Lysozyme

**Definition:** "A safe antimicrobial enzyme that hydrolyzes β-1,4-glycosidic linkages in bacterial
peptidoglycan, leading to cell lysis"; human lysozyme (HLY) "exhibits a threefold higher bactericidal
activity and thermal stability than egg-derived lysozyme"
([[lu-2026-microbial-proteins]] §2.4.2, p. 11).

## Profile

| Field | Value |
|---|---|
| EC number | not stated in either source |
| Source organism | human (HLY), expressed in [[komagataella-phaffii]]; compared with egg-derived lysozyme ([[lu-2026-microbial-proteins]] §2.4.2, p. 11). [[ren-2026-protein-generation]] works from the whole UniProtKB set of natural lysozymes, lysozyme C and lysozyme G, noting that "Most natural lysozyme is derived from bird species" (§Introduction, pp. 1–2) |
| Mutations | none in [[lu-2026-microbial-proteins]]: the enzyme sequence is unaltered, and every reported gain comes from gene copy number and host folding capacity, not from residue changes (§2.4.2, p. 11). [[ren-2026-protein-generation]] does not mutate a parent either — it generates whole sequences from Gene Ontology labels, so there is no parent to count mutations against (§Lysozyme sequences, p. 5) |
| Screening or selection method | not stated; constructs were built rather than screened ([[lu-2026-microbial-proteins]] §2.4.2, p. 11). In [[ren-2026-protein-generation]] the generated sequences are filtered computationally, not screened experimentally: [[t-sne]] distribution overlap, Shannon entropy over an [[multiple-sequence-alignment|MSA]], and [[alphafold2]] structures (§Results, p. 5) |
| Library size | n/a (no library) in [[lu-2026-microbial-proteins]]. In [[ren-2026-protein-generation]] the *training* set, not a variant library, is the limiting quantity: ∼2650 unique full-length natural sequences (§Introduction, pp. 1–2) |
| Rounds | n/a (no iterative selection) in either source |
| Measured improvements | [[lu-2026-microbial-proteins]]: 437 → 520 mg/L and 61,900 → 78,600 U/mL with copy-number amplification and Hac1p coexpression; a six-copy construct gave 220 mg/L, rising to 340 mg/L with Pdi1 and Ero1 coexpression and to 2340 mg/L (1.76 × 10⁵ U/mL, ∼2.3-fold over single-copy) in a 5-L bioreactor (§2.4.2, p. 11). [[ren-2026-protein-generation]] reports no activity, titer or yield for its generated lysozymes — only distributional and structural resemblance to natural ones (§Lysozyme sequences, p. 5; ingest observation). See Quantitative Data |
| Approach combination | two host-side levers used together in [[lu-2026-microbial-proteins]]: raise gene dosage ([[multicopy-integration]]), then raise folding and secretion capacity by coexpressing Hac1p to activate the [[unfolded-protein-response]], or the chaperones Pdi1 and Ero1; finally scale up by high-density fermentation (§2.4.2, p. 11). [[ren-2026-protein-generation]] is upstream of all of that: it designs candidate sequences in silico and leaves expression entirely open (§Conclusion, p. 11) |
| Source wording | "copy-number amplification and activation of the unfolded protein response via Hac1p coexpression"; "coexpression of Pdi1 and Ero1 further enhanced production" ([[lu-2026-microbial-proteins]] §2.4.2, p. 11). "A similar issue arises in the design of lysozyme, an enzyme crucial for its antibacterial, anti-inflammatory, and antiviral properties in medicine, cosmetics, and food preservation" ([[ren-2026-protein-generation]] §Introduction, p. 1) |
| Classification rationale | `Natural/unengineered` for [[lu-2026-microbial-proteins]]: the protein itself is wild-type human lysozyme throughout, and the engineering is of the host and the expression cassette, which the §0 vocabulary places under the organism's `engineering_approach`, not the enzyme's (ingest inference). `De novo design` is added for [[ren-2026-protein-generation]], which generates lysozyme sequences from function labels with no parent scaffold (ingest inference) |
| Sources reviewed | [[lu-2026-microbial-proteins]], [[ren-2026-protein-generation]] |

## Key Details

### Production in [[komagataella-phaffii]] ([[lu-2026-microbial-proteins]] §2.4.2, p. 11)

- In strain KM71H, "copy-number amplification and activation of the unfolded protein response via Hac1p
  coexpression increased HLY secretion from 437 mg/L and 61,900 U/mL to 520 mg/L and 78,600 U/mL".
- A separate line: "an optimized six-copy construct (opt-hLYZ-6C) reached 220 mg/L and 14,680 U/mL in
  shake-flask culture, and coexpression of Pdi1 and Ero1 further enhanced production to 340 mg/L and
  21,200 U/mL. High-density fermentation of the engineered strain in a 5-L bioreactor yielded 2340 mg/L
  and 1.76 × 10⁵ U/mL, representing ∼2.3-fold improvements compared to the single-copy strain."
- The review's class verdict puts lysozyme with [[lactoferrin]] as proof that *P. pastoris* "offers
  high-yield secretory expression, eukaryotic PTMs, and established regulatory pathways" (§2.4.2,
  p. 11).

### Regulatory position and the allergen label ([[lu-2026-microbial-proteins]] §2.4.2, p. 11)

- GRAS in the United States (GRAS Notice (GRN) No. 853) "for use as an enzyme in the production of
  ingredients produced by microbial PF such as xanthan gum, gellan gum, and yeast extracts to assist in
  the removal of cellular debris"; §4.5.2.2 (p. 22) adds "for use in cheese". The GRAS notice names
  *Trichoderma reesei* as the production organism (reference list, p. 26) — a host the body text does
  not mention for lysozyme (ingest observation). See [[trichoderma-reesei]], [[gras]].
- "Due to the allergenic potential of lysozyme, the FDA has concluded that 'egg white lysozyme'
  labeling is mandatory for bulk and packaged foods containing lysozyme." This is the review's one
  worked example of an allergen-driven labeling rule surviving a change of production organism. See
  [[allergenicity-assessment]].
- Table 2 lists "Lysozyme approved" for the United States only (p. 21).

### As a generative-design target ([[ren-2026-protein-generation]] §Introduction, pp. 1–2; §Lysozyme sequences, p. 5)

- **Why this enzyme was chosen** is a food and allergy argument. It is "an enzyme crucial for its
  antibacterial, anti-inflammatory, and antiviral properties in medicine, cosmetics, and food
  preservation", and "Most natural lysozyme is derived from bird species, which poses a problem for
  individuals allergic to egg white" (§Introduction, p. 1).
- **The stated design goal is to engineer the allergenicity away:** "Another problem is how to obtain
  protein sequences with desired functions that could remove the effect of allergenicity"
  (§Introduction, p. 2). See [[allergenicity-assessment]].
- **It is also a [[data-scarcity]] case.** "The UniProtKB database contains ∼2650 unique full-length
  sequences for Lysozyme, comprising 1163 sequences for Lysozyme C and 1490 sequences for Lysozyme G,
  and some lack essential keywords. This limited dataset poses a significant challenge for effectively
  training generative models" (§Introduction, pp. 1–2). The dataset is too small for the paper's own
  baselines, which had to be benchmarked on a different 157 890-sequence set instead
  (§Comparative analysis, pp. 7–8). See [[uniprot]].
- **What the generated sequences were shown to do**, all computationally: their [[t-sne]] distribution
  "closely resembles that of the real sequences, suggesting that the generative model has successfully
  learned the underlying distribution of the data"; Shannon entropy per alignment position is
  "comparable", indicating the model "is capable of learning the conditional distribution and retaining
  the characteristic features of lysozyme sequences"; and [[alphafold2]] structures show "a high degree
  of similarity between the generated and natural protein structures" (§Lysozyme sequences, p. 5).
  Both lysozyme C and lysozyme G were included in the alignment "for validation purposes".
- **No allergenicity result appears anywhere in the paper** (ingest observation). Allergenicity is the
  motivation and never a measurement: no epitope analysis, no immunological assay and no comparison of
  generated against natural lysozyme on that axis is reported.

> [!uncertain] Designing allergenicity away, against a labelling rule that follows the molecule
> [[ren-2026-protein-generation]] proposes generating lysozyme sequences "that could remove the effect
> of allergenicity" (§Introduction, p. 2), while [[lu-2026-microbial-proteins]] records that "Due to
> the allergenic potential of lysozyme, the FDA has concluded that 'egg white lysozyme' labeling is
> mandatory for bulk and packaged foods containing lysozyme" (§2.4.2, p. 11). These are not in
> conflict — one is a design aspiration, the other a current rule — but the wiki cannot say whether a
> generated sequence would escape that rule: neither source addresses how a redesigned lysozyme would
> be classified or assessed (ingest observation). See [[allergenicity-assessment]].

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Titer, copy-number amplification + Hac1p | 520 | mg/L | [[komagataella-phaffii]] KM71H | not stated | from 437 mg/L before the modification | [[lu-2026-microbial-proteins]] §2.4.2, p. 11; Table 1, p. 7 |
| Activity at that titer | 78,600 | U/mL | [[komagataella-phaffii]] KM71H | not stated | from 61,900 U/mL; unit not defined by the article | [[lu-2026-microbial-proteins]] §2.4.2, p. 11 |
| Titer, six-copy construct opt-hLYZ-6C | 220 | mg/L | [[komagataella-phaffii]] | flask | shake flask; 14,680 U/mL | [[lu-2026-microbial-proteins]] §2.4.2, p. 11 |
| Titer, with Pdi1 and Ero1 coexpression | 340 | mg/L | [[komagataella-phaffii]] | flask | shake flask; 21,200 U/mL | [[lu-2026-microbial-proteins]] §2.4.2, p. 11 |
| Titer, high-density fermentation | 2340 | mg/L | [[komagataella-phaffii]] | bench | 5-L bioreactor; 1.76 × 10⁵ U/mL; ∼2.3-fold over single-copy | [[lu-2026-microbial-proteins]] §2.4.2, p. 11; Table 1, p. 7 |
| Bactericidal activity and thermal stability of human vs. egg lysozyme | threefold | higher | n/a (purified enzyme) | not stated | no assay conditions given | [[lu-2026-microbial-proteins]] §2.4.2, p. 11 |
| Permitted use | GRAS | n/a (regulatory status) | n/a | not stated | GRAS Notice (GRN) No. 853; debris removal in PF ingredient production, and cheese | [[lu-2026-microbial-proteins]] §2.4.2, p. 11; §4.5.2.2, p. 22 |
| Unique full-length lysozyme sequences in UniProtKB | ∼2650 | sequences | n/a (database) | in silico | 1163 lysozyme C and 1490 lysozyme G; some lack essential keywords | [[ren-2026-protein-generation]] §Introduction, pp. 1–2 |
| Natural lysozyme sequences in the t-SNE validation set | ∼500 | sequences | n/a (sequence dataset) | in silico | with an equal number of generated sequences | [[ren-2026-protein-generation]] §Lysozyme sequences, p. 5 |
| Sequences per group in the entropy analysis | 6 | sequences | n/a (sequence dataset) | in silico | six natural and six generated, lysozyme C and G; the Fig. 3 caption says five of each | [[ren-2026-protein-generation]] §Lysozyme sequences, p. 5 |

Table 1 lists two *P. pastoris* entries in the host cell of the lysozyme row against a single secretion
value ("Yes"), so the table alone does not say whether both studies secreted
([[extracted/lu-2026-microbial-proteins/gaps.md|gaps]] item 6).

## Agreements & Contradictions

Register entries that involve this page:

- [[contradictions#allergenicity-prediction-for-de-novo-enzymes]]: open question; status open

## Relationships

- **produced-by** [[komagataella-phaffii]]
- **part-of** the nutritional and functional class of [[alternative-protein]]
- **uses** [[unfolded-protein-response]], [[chaperone-coexpression]], [[multicopy-integration]]
- **catalyzes** hydrolysis of β-1,4-glycosidic linkages in bacterial peptidoglycan
- **used-in-process** cheese production and debris removal in [[precision-fermentation]]
- **regulated-by** [[gras]], [[allergenicity-assessment]]
- **produced-by** [[proteinrg]] as generated sequences, conditioned on [[gene-ontology]] labels
  ([[ren-2026-protein-generation]] §Lysozyme sequences, p. 5)
- **validated-by** [[t-sne]], [[multiple-sequence-alignment]] and [[alphafold2]] in the generative work,
  all computational ([[ren-2026-protein-generation]] §Results, p. 5)
- **part-of** the [[data-scarcity]] problem as one of its two worked examples
  ([[ren-2026-protein-generation]] §Introduction, pp. 1–2)

## Sources

- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §2.4.2, p. 11; §4.5.2.2, p. 22;
  Table 1, p. 7; Table 2, p. 21
- [[ren-2026-protein-generation]] (`11 data scarcity in LLMs.pdf`): §Introduction, pp. 1–2;
  §Comparative analysis, pp. 7–8; §Lysozyme sequences, p. 5; §Results, p. 5; §Conclusion, p. 11;
  Fig. 3, p. 6; Fig. 4, p. 7
