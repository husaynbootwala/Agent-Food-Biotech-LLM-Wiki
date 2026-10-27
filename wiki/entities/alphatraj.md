---
title: "AlphaTraj"
type: entity
category: computational-model
aliases: []
sources: [shi-2026-ai-enzyme-engineering]
model_class: [Physics-based/Molecular Simulation]
validation: Not stated
code_or_weights_available: Not stated
created: 2026-10-25
updated: 2026-10-26
---

# AlphaTraj

**Definition:** A tool that "introduces a subpocket-based analysis approach. It examines pocket
correlation, stability, and survival time during kinetic relaxation, allowing for the identification of
conformational transitions that are vital for substrate entry and product release"
([[shi-2026-ai-enzyme-engineering]] §2.3, p. 4).

## Profile

| Field | Value |
|---|---|
| Architecture | "subpocket analysis" (Table 4, p. 10); the review describes an analysis of pocket behaviour over a trajectory and names no network, layers or learning procedure (§2.3, p. 4; ingest observation) |
| Task | "pocket correlation and dynamics" (Table 4, p. 10): quantifying subpocket correlation, stability and survival time, and from these identifying the conformational transitions that govern substrate entry and product release (§2.3, p. 4) |
| Inputs | not stated; the quantities it measures are defined "during kinetic relaxation", i.e. over a dynamic trajectory (§2.3, p. 4; ingest inference) |
| Outputs | per-subpocket correlation, stability and survival-time measures, and the conformational transitions read from them (§2.3, p. 4) |
| Training data | n/a — no trained model is described (ingest inference) |
| Performance | not stated; no metric, benchmark or case result is reported |
| Validation details | not stated |
| Code or weights | not stated |
| Source wording | "Recognizing that protein pockets are dynamic, AlphaTraj introduces a subpocket-based analysis approach" (§2.3, p. 4) |
| Classification rationale | `Physics-based/Molecular Simulation` (ingest inference): the review places it among dynamic rather than learned methods — it analyses pocket behaviour "during kinetic relaxation" and Table 4 files it under "dynamics" with the architecture "subpocket analysis", naming no learning component (§2.3, p. 4; Table 4, p. 10). `validation: Not stated` and `code_or_weights_available: Not stated` because the review reports neither |

## Key Details

### In [[shi-2026-ai-enzyme-engineering]] (§2.3, p. 4; Table 4, p. 10)

- **Why dynamics:** the section opens from the premise that "The substrate-binding pocket is the most
  critical structural feature of an enzyme, as its geometry and physicochemical properties dictate
  specificity and selectivity", and AlphaTraj is introduced by "Recognizing that protein pockets are
  dynamic" (§2.3, p. 4).
- **The three quantities it reports** — pocket correlation, stability and survival time — are what
  distinguish it from static cavity detection; the review contrasts it with CavityPlus, which "provides
  an integrated platform for comprehensive protein cavity detection, utilizing the CAVITY program to
  identify potential binding sites and allosteric regulatory sites" (§2.3, p. 4).
- **What the output is for:** identifying "conformational transitions that are vital for substrate entry
  and product release" (§2.3, p. 4) — the motions the review elsewhere argues must be preserved rather
  than rigidified (§3.4.1, p. 7). See [[stability-activity-tradeoff]].
- Table 4 is the only other place it appears in the review (the name occurs twice in all; ingest observation), under category "dynamics", reference 28 (p. 10).
- The review reports no result, benchmark or application case for AlphaTraj, so this page is thin by the
  source's own limits (ingest observation).

## Relationships

- **used-in-process** analysis of substrate-binding pockets and their conformational transitions
- **uses** dynamic trajectories, as in [[molecular-dynamics]]
- **contrasts-with** static cavity detection (CavityPlus and the CAVITY program, named in the same
  section without a page)
- **contrasts-with** [[alphafold2]] (static structure prediction versus pocket dynamics), whose pair
  representation the related tool AF2BIND reuses for ligand-site prediction
- **used-by** [[active-site-engineering]] — it locates the motions an engineering campaign must preserve

## Sources

- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §2.3, p. 4; §3.4.1, p. 7;
  Table 4, p. 10
