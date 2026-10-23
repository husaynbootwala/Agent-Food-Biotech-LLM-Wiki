---
title: "Rational design"
type: entity
category: engineering-method
aliases: []
sources: [wu-2026-food-enzymes]
created: 2026-10-16
updated: 2026-10-23
---

# Rational design

**Definition:** Designing enzyme variants from sequence and structural analysis rather than random screening,
using bioinformatics to identify key functional residues; the organising method of the review
([[wu-2026-food-enzymes]] §1, p. 1).

## Key Details

### In [[wu-2026-food-enzymes]]

- It emerged, with semi-rational design, to circumvent the experimental limits of [[directed-evolution]]
  (§1, p. 1).
- Its stated weakness: these strategies are "typically predicated on static crystal structures, failing to
  capture the conformational dynamics and entropic effects that govern enzyme catalysis and thermostability"
  — which is why [[molecular-dynamics]] was adopted (§1, pp. 1–2).
- The review splits it into two branches: sequence-based (§2) using evolutionary information, and
  structure-based (§3) using 3D coordinates, with the latter further divided into
  [[distal-site-engineering]] and [[active-site-engineering]] (§2, p. 2; §3, p. 6).
- Structure-based rational design works by two routes: stabilising the global structure by reducing the
  configurational entropy of the unfolded state, or directly remodelling the catalytic environment
  (§3, p. 6).
- Most of the review's experimentally confirmed cases are rational or semi-rational:
  [[pectin-lyase]], [[protease]], [[pullulanase]], [[nattokinase]], [[amidase]],
  [[formate-dehydrogenase]], [[alpha-galactosidase]] (§3, pp. 6–9; Table 1, p. 2).
- AI does not replace it in the review's account: AI algorithms are presented as unifying evolutionary
  insight, geometric constraints and generative modelling within the same rational framework
  (Fig. 1, p. 3; §6, p. 14).

## Relationships

- **contrasts-with** [[directed-evolution]]
- **uses** [[molecular-dynamics]], [[qm-mm]], [[foldx]], [[rosetta]], [[discovery-studio]]
- **part-of** the framework spanning [[distal-site-engineering]], [[active-site-engineering]] and
  [[de-novo-protein-design]]
- **improves** [[catalytic-efficiency]] and [[melting-temperature]] in the reported cases

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §1, pp. 1–2; §2, p. 2; §3, p. 6;
  §6, p. 14; Fig. 1, p. 3; Table 1, p. 2
