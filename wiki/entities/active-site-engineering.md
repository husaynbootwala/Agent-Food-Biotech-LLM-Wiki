---
title: "Active site engineering"
type: entity
category: engineering-method
aliases: []
sources: [wu-2026-food-enzymes]
created: 2026-10-16
updated: 2026-10-23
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

## Relationships

- **contrasts-with** [[distal-site-engineering]]
- **part-of** structure-based [[rational-design]]
- **used-by** [[beta-glucosidase]], [[formate-dehydrogenase]], [[amidase]], [[cellobiose-2-epimerase]],
  [[transglutaminase]]
- **uses** [[qm-mm]], [[molecular-dynamics]], [[discovery-studio]], [[molecular-docking]]
- **improves** [[catalytic-efficiency]]

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §3.2, pp. 8–9; Fig. 5, p. 8
