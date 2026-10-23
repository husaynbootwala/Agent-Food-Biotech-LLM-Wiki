---
title: "Distal site engineering"
type: entity
category: engineering-method
aliases: ["remote site engineering"]
sources: [wu-2026-food-enzymes]
created: 2026-10-16
updated: 2026-10-16
---

# Distal site engineering

**Definition:** Modifying amino acids far from the catalytic centre so that overall conformational stability
and dynamics improve without interfering with the active site, the review's answer to the
[[stability-activity-tradeoff]] ([[wu-2026-food-enzymes]] §3.1, p. 6).

## Key Details

### In [[wu-2026-food-enzymes]] (§3.1, pp. 6–8; Fig. 4, p. 7)

- The problem it addresses: mutations at the active site may enhance catalysis but often weaken overall
  protein stability, so attention has turned to remote sites (§3.1, p. 6).
- Two branches: enhancing non-covalent interactions (§3.1.1) and introducing covalent bonds via
  [[disulfide-bond-engineering]] (§3.1.2) (Fig. 4, p. 7).
- Non-covalent interactions that matter for thermostability: hydrophobic interactions, hydrogen bonds, salt
  bridges and aromatic ring interactions, which must form "a synergistically stable network"
  (§3.1.1, p. 7; Fig. 4 inset, p. 7).
- Tool chain: visualisation and inspection with PyMOL and UCSF Chimera; detailed interaction analysis and
  energy scoring with [[discovery-studio]] and Molecular Operating Environment; quantification with
  [[rosetta]] and [[foldx]]; automated identification of stabilising mutations with the FireProt web server
  (§3.1.1, p. 7).
- Reported cases: [[mannanase]] mut5 (thermal stability +70% at 70 °C, Tm +2 °C, half-life 7.8-fold),
  [[pullulanase]] G692M (Tm +3.8 °C, half-life 2.1-fold at 70 °C), and
  [[glutamic-acid-decarboxylase]] via constant-pH MD (catalytic efficiency 43.5-fold)
  (§3.1.1, pp. 7–8).
- For pH-dependent inactivation the review recommends CpHMD, which predicts pKa values and analyses
  conformational change by simulating dynamic protonation states (§3.1.1, p. 7).

## Relationships

- **contrasts-with** [[active-site-engineering]] (remote versus first-shell residues)
- **part-of** structure-based [[rational-design]]
- **used-by** [[mannanase]], [[pullulanase]], [[glutamic-acid-decarboxylase]]
- **uses** [[discovery-studio]], [[foldx]], [[rosetta]], [[molecular-dynamics]]
- **improves** [[melting-temperature]], [[half-life]]

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §3.1, pp. 6–8; Fig. 4, p. 7
