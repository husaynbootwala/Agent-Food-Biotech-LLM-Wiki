---
title: "Active site engineering"
type: entity
category: engineering-method
aliases: []
sources: [wu-2026-food-enzymes, shi-2026-ai-enzyme-engineering]
created: 2026-10-16
updated: 2026-10-26
---

# Active site engineering

**Definition:** Remodelling the "first shell" residues of the catalytic site to optimise substrate
positioning or stabilise the transition state, as opposed to stabilising the ground state from a distance
([[wu-2026-food-enzymes]] §3.2, p. 8).

## Key Details

### In [[wu-2026-food-enzymes]] (§3.2, pp. 8–9; Fig. 5, p. 8)

- It requires high-precision modelling to avoid steric clashes or disruption of catalytic dyads
  (§3.2, p. 8).
- Tool chain: [[molecular-docking]] with AutoDock, Schrödinger Glide and SwissDock; binding energy with
  MM/PBSA and Prime
  MM/GBSA; pocket analysis with SiteMap and CASTp; dynamics with GROMACS, AMBER and NAMD, often with the
  enhanced-sampling library PLUMED; and [[qm-mm]] (CP2K, Gaussian ONIOM) for transition states
  (§3.2, pp. 8–9).
- Three mechanisms, each with a case:
  - **Substrate affinity** ([[beta-glucosidase]] Bgl3A): redesign hydrophobic stacking and hydrogen bonding
    in the catalytic centre; catalytic efficiency 1.4–2.3-fold, Km markedly reduced (§3.2.1, p. 9).
  - **Steric hindrance** ([[formate-dehydrogenase]] P68G): replace a bulky side chain with a smaller
    residue to ease substrate entry; activity +11% (§3.2.2, p. 9).
  - **Flexibility** ([[amidase]] I97L/G195A, +6.2-fold; [[cellobiose-2-epimerase]] loop exchange): regulate
    loop flexibility at the channel entrance, since rigid active sites limit substrate binding and product
    release (§3.2.3, p. 9).
- Virtual screening of binding free energy is presented as the practical selection strategy, particularly
  for pockets with excessive volume or high conformational flexibility ([[transglutaminase]] TGm1 E28T,
  +23.7%) (§3.2.1, p. 9).

### In [[shi-2026-ai-enzyme-engineering]] (§2.3, p. 4; §3.4.2, pp. 7–8; §3.5.3, p. 9)

- **The pocket is the target because it sets specificity:** "The substrate-binding pocket is the most
  critical structural feature of an enzyme, as its geometry and physicochemical properties dictate
  specificity and selectivity" (§2.3, p. 4).
- **Geometric pocket reshaping:** for [[ene-reductase]], "By creating a more “open” cavity through
  targeted deletions, they inverted the stereoselectivity for bulky cinnamic esters, achieving a 358-fold
  enhancement in kcat/ Km" (§3.4.2, pp. 7–8).
- **Second-shell and coevolutionary tuning:** for [[amine-transaminase]], identifying "residues that
  naturally covary with the active site" optimised "the electronic microenvironment and second-shell
  interactions", which "allowed them to break the trade-off between activity toward bulky substrates and
  structural stability" (§3.4.2, pp. 7–8).
- **Substrate-channel design** in [[nitrilase]] is paired with xylanase N-terminus rigidification as the
  review's two "surgical" examples (§3.5.3, p. 9).
- **Tools named for pocket analysis:** CavityPlus for cavity and allosteric-site detection, [[alphatraj]]
  for subpocket dynamics, AF2BIND for ligand-binding sites without a cocrystallised ligand, and PepNN for
  peptide binding sites (§2.3, p. 4).

## Relationships

- **contrasts-with** [[distal-site-engineering]]
- **part-of** structure-based [[rational-design]]
- **used-by** [[beta-glucosidase]], [[formate-dehydrogenase]], [[amidase]], [[cellobiose-2-epimerase]],
  [[transglutaminase]]
- **uses** [[qm-mm]], [[molecular-dynamics]], [[discovery-studio]], [[molecular-docking]]
- **improves** [[catalytic-efficiency]]

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §3.2, pp. 8–9; Fig. 5, p. 8
- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §2.3, p. 4; §3.4.2, pp. 7–8; §3.5.3, p. 9
