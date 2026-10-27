---
title: "Lipase"
type: entity
category: enzyme
aliases: []
sources: [wu-2026-food-enzymes, lu-2026-microbial-proteins, shi-2026-ai-enzyme-engineering, ullah-2026-enzyme-engineering]
engineering_approach: [Rational design, Semi-rational design, Natural/unengineered, ML-guided engineering]
created: 2026-10-16
updated: 2026-10-26
---

# Lipase

**Definition:** A fat-hydrolysing enzyme that appears in the review as a classification target for deep
learning, a disulfide-engineering success, and an MD and stability-prediction application
([[wu-2026-food-enzymes]] Table 2, p. 5; §3.1.2, p. 8; Table 3, p. 7), and which
[[shi-2026-ai-enzyme-engineering]] uses as its detergent-industry case for AI-ranked thermostabilising
mutations (§3.5.1, p. 8; Table 2, p. 7).

## Profile

| Field | Value |
|---|---|
| EC number | EC 3 (hydrolase class), as the classification task of DeEPn (Table 2, p. 5) |
| Source organism | *Rhizopus oryzae* for the disulfide-engineering case ([[wu-2026-food-enzymes]] §3.1.2, p. 8). [[lu-2026-microbial-proteins]] adds *Candida antarctica* lipase B (CalB) expressed in [[escherichia-coli]], *Yarrowia lipolytica* Lip2 expressed in [[komagataella-phaffii]], and an unnamed lipase in *Aspergillus* (§2.5.3, p. 12) |
| Mutations | not stated in any source; no residue is named for any lipase case ([[wu-2026-food-enzymes]] §3.1.2, p. 8; [[shi-2026-ai-enzyme-engineering]] §3.5.1, p. 8) |
| Screening or selection method | DeEPn, a deep neural network, classifies lipases into the hydrolase class for functional annotation ([[wu-2026-food-enzymes]] Table 2, p. 5). In [[lu-2026-microbial-proteins]], comparison of promoter systems (PAOX1 vs PFLD1) and expression platforms including PichiaPink, rather than a library screen (§2.5.3, p. 12). [[shi-2026-ai-enzyme-engineering]] uses "AI-assisted attribute ranking models" to pick thermostabilising mutations, with no library or screen described (§3.5.1, p. 8) |
| Library size | not stated in any source |
| Rounds | not stated in any source |
| Measured improvements | not quantified in [[wu-2026-food-enzymes]]: disulfide bond engineering is said to enhance activity and thermostability without values (§3.1.2, p. 8). [[lu-2026-microbial-proteins]] gives three production figures — 61 U/mg (CalB in *E. coli*), 38,500 U/mL with 2820 mg/L protein (Lip2 in *P. pastoris*) and 550 U/mL (*Aspergillus*) — none of them a protein-engineering gain (§2.5.3, p. 12; see Quantitative Data). [[shi-2026-ai-enzyme-engineering]] reports a thermal optimum shifted "from 35 to 60 °C" for *Bacillus subtilis* lipase, with the enzyme immobilised on ZnO nanoparticles (§3.5.1, p. 8) |
| Approach combination | in [[wu-2026-food-enzymes]], separate lines: annotation by deep learning (Table 2), disulfide engineering (§3.1.2) and use as a test case for MD and FoldX (Table 3). In [[lu-2026-microbial-proteins]] the combinations are expression-side: a cspA promoter with a thioredoxin–CalB fusion plus chaperone coexpression; and codon-optimized syn-lip under PAOX1 with promoter and platform comparison, then bench-scale fermentation (§2.5.3, p. 12). [[shi-2026-ai-enzyme-engineering]] combines an AI attribute-ranking model with a non-genetic step, ZnO nanoparticle immobilisation, so the reported shift is not attributable to the mutations alone (§3.5.1, p. 8; ingest observation) |
| Source wording | "Classifies lipases into hydrolase class (EC3) for functional annotation"; "enhance the activity and thermostability of enzymes such as *Rhizopus oryzae* lipase" ([[wu-2026-food-enzymes]] Table 2, p. 5; §3.1.2, p. 8); "Lipases are key industrial biocatalysts widely used in food processing, particularly for lipid modification processes such as interesterification, transesterification, and structured lipid production" ([[lu-2026-microbial-proteins]] §2.5.3, p. 12); "AI-assisted attribute ranking models facilitate the precise identification of thermostabilizing mutations, as demonstrated by the engineering of Bacillus subtilis lipase for robust performance in industrial detergent formulations" ([[shi-2026-ai-enzyme-engineering]] §3.4.1, p. 7) |
| Classification rationale | `Rational design` covers the disulfide work and `Natural/unengineered` the annotation and simulation cases in [[wu-2026-food-enzymes]]. [[lu-2026-microbial-proteins]] adds only unengineered enzymes produced in new hosts, which keeps `Natural/unengineered` (ingest inference). `ML-guided engineering` is added for [[shi-2026-ai-enzyme-engineering]], whose attribute-ranking model selects the mutations (§3.5.1, p. 8). `Semi-rational design` rests on [[ullah-2026-enzyme-engineering]], whose Table 1 gives "Lipase A enantioselectivity (Reetz group)" as its semi-rational example (Table 1, p. 4) |
| Sources reviewed | [[wu-2026-food-enzymes]], [[lu-2026-microbial-proteins]], [[shi-2026-ai-enzyme-engineering]], [[ullah-2026-enzyme-engineering]] |

## Key Details

### In [[wu-2026-food-enzymes]]

- Lipases are the example the review uses for the "lid" dynamics that make 3D geometry decisive for enzyme
  function, alongside the tunnel architecture of cellobiohydrolases (§3.3, p. 9).
- DeEPn is one of two deep neural networks in Table 2; its task is annotation rather than design
  (Table 2, p. 5).
- *Rhizopus oryzae* lipase is listed with [[transglutaminase]] and carrageenase as enzymes improved by
  [[disulfide-bond-engineering]] (§3.1.2, p. 8).
- Lipase appears twice in Table 3: as a Gromacs MD application and as a FoldX folding-free-energy
  application (Table 3, p. 7).

### In [[lu-2026-microbial-proteins]] (§2.5.3, p. 12; §4.5.2.2, p. 22; Table 1, p. 7; Table 2, p. 21)

- The food role here is lipid modification: lipases are "key industrial biocatalysts widely used in
  food processing, particularly for lipid modification processes such as interesterification,
  transesterification, and structured lipid production" (§2.5.3, p. 12).
- **Three hosts, three strategies.** *Candida antarctica* lipase B, "an enzyme containing three
  disulfide bonds", was expressed in the cytoplasm of [[escherichia-coli]] Origami B under a cspA
  promoter for 61 U/mg, giving "a robust platform for high-throughput screening applications,
  including directed evolution experiments". *Yarrowia lipolytica* Lip2 reached 38,500 U/mL in
  [[komagataella-phaffii]] after codon optimization (syn-lip), promoter comparison (PAOX1 vs PFLD1)
  and 96-h methanol induction, with a wet cell weight of 262 g/L and 2820 mg/L protein. Filamentous
  *Aspergillus* hosts reached 550 U/mL "owing to their strong protein secretion capacity and
  well-established fermentation processes". See [[codon-optimization]], [[directed-evolution]].
- **Regulatory:** "several recombinant lipases have received food-use approval under FDA GRAS
  notifications (e.g., GRAS Notice (GRN) No. 1201 and GRAS Notice (GRN) No. 1196)" (§2.5.3, p. 12),
  and Table 2 lists "Lipase approved" for the United States (p. 21). See [[gras]].
- The three activity figures are in different units and from different assays, so they are not
  comparable (ingest observation;
  [[extracted/lu-2026-microbial-proteins/gaps.md|gaps]] item 8).

### In [[shi-2026-ai-enzyme-engineering]] (§3.4.1, p. 7; §3.5.1, p. 8; §3.3, p. 6; §4.5, p. 9; Table 2, p. 7)

- **The detergent case.** "AI-assisted attribute ranking models facilitate the precise identification of
  thermostabilizing mutations, as demonstrated by the engineering of Bacillus subtilis lipase for robust
  performance in industrial detergent formulations" (§3.4.1, p. 7).
- **Its headline number pairs a mutation strategy with immobilisation:** "an AI-based attribute ranking
  model coupled with ZnO nanoparticle immobilization shifted the thermal optimum from 35 to 60 °C and
  ensured exceptional robustness in surfactant-rich matrices" (§3.5.1, p. 8). The review does not
  separate the contribution of the mutations from that of the immobilisation (ingest observation).
- **Table 2 lists a second, unquantified case** (p. 7): lipase for "industrial production and tailoring"
  by "optimized network models for property prediction", giving "improved production yields and optimized
  specificity" with no value.
- **Lipases are also one of the two classes on which [[icase]] was validated:** "This was validated across
  diverse enzyme classes, including glycoside hydrolases and lipases, proving its universality as a
  machine learning-guided tool for industrial enzyme tailoring" (§3.1.1, p. 5).
- **And the review's emblem of redesign:** "Whether through the surgical optimization of industrial
  lipases18 or the hallucination of entirely new serine hydrolases,53 these computational strategies are
  closing the gap between sequence and function" (§3.3, p. 6).

### In [[ullah-2026-enzyme-engineering]] (§2.3, p. 5; §4, p. 8; Table 1, p. 4)

- **Flavour esters are the application named twice.** Semirational engineering "has been employed … for
  improving enantioselectivity in the synthesis of flavor esters using lipases" (§2.3, p. 5), and among
  the AI cases: "Bayesian optimization-guided enzyme engineering of Candida antarctica lipase B has
  increased its enantioselectivity in ester flavor creation" (§4, p. 8). See [[bayesian-optimization]].
- **It is also Table 1's example for two different strategies:** "lipase enantioselectivity tuning"
  under [[rational-design]], and "Lipase A enantioselectivity (Reetz group)" under
  [[semi-rational-design]] (Table 1, p. 4) — the same property reached by both routes, which is the
  review's argument that the classical strategies are complements rather than a sequence (ingest
  inference).
- **Also named as an AI target in general:** "Artificial intelligence has been increasingly employed to
  aid lipase production and engineering, enabling significant improvements in enzymatic performance"
  (§4, p. 8).
- No value is given for any lipase result in this review — not for the CalB enantioselectivity gain, nor
  for the Table 1 cases (ingest observation). The quantified lipase results in this wiki come from
  [[lu-2026-microbial-proteins]] and [[shi-2026-ai-enzyme-engineering]].

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Specific activity of *Candida antarctica* lipase B | 61 | U/mg | [[escherichia-coli]] Origami B | microplate | cytoplasmic expression under a cspA promoter; thioredoxin fusion and chaperone coexpression | [[lu-2026-microbial-proteins]] §2.5.3, p. 12; Table 1, p. 7 |
| Activity of *Yarrowia lipolytica* Lip2 | 38,500 | U/mL | [[komagataella-phaffii]] | bench | bench-scale fermentation; codon-optimized syn-lip; PAOX1; 96-h methanol induction | [[lu-2026-microbial-proteins]] §2.5.3, p. 12; Table 1, p. 7 |
| Protein content at that activity | 2820 | mg/L | [[komagataella-phaffii]] | bench | wet cell weight 262 g/L | [[lu-2026-microbial-proteins]] §2.5.3, p. 12 |
| Activity in a filamentous fungal host | 550 | U/mL | *Aspergillus* (species not stated) | not stated | large-scale production | [[lu-2026-microbial-proteins]] §2.5.3, p. 12; Table 1, p. 7 |
| Thermal optimum shift, *B. subtilis* lipase | 35 to 60 | °C | *Bacillus subtilis* lipase | in vitro | AI attribute ranking model plus ZnO nanoparticle immobilisation; surfactant-rich matrices | [[shi-2026-ai-enzyme-engineering]] §3.5.1, p. 8 |

The lipase numbers across the three sources measure different things — production titres and activities
in [[lu-2026-microbial-proteins]], a thermal optimum in [[shi-2026-ai-enzyme-engineering]], nothing
quantified in [[wu-2026-food-enzymes]] — and are not comparable (§7.7; ingest observation).

## Relationships

- **used-in-process** flavour-ester synthesis, where enantioselectivity is the engineered property
  ([[ullah-2026-enzyme-engineering]] §2.3, p. 5; §4, p. 8)

- **is-a** example of [[disulfide-bond-engineering]] (*Rhizopus oryzae* lipase)
- **used-by** [[molecular-dynamics]], [[foldx]] (as a test case)
- **part-of** the hydrolase class EC 3 (Table 2)
- **improves** with [[icase]], on which lipases were one of the two validation classes
  ([[shi-2026-ai-enzyme-engineering]] §3.1.1, p. 5)
- **measured-by** [[optimal-temperature]] ([[shi-2026-ai-enzyme-engineering]] §3.5.1, p. 8)

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §3.1.2, p. 8; §3.3, p. 9;
  Table 2, p. 5; Table 3, p. 7
- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §2.5.3, p. 12; §4.5.2.2, p. 22;
  Table 1, p. 7; Table 2, p. 21
- [[ullah-2026-enzyme-engineering]] (`10 AI driven biocatalyst design.pdf`): §2.3, p. 5; §4, p. 8;
  Table 1, p. 4
- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §3.1.1, p. 5; §3.3, p. 6;
  §3.4.1, p. 7; §3.5.1, p. 8; Table 2, p. 7
