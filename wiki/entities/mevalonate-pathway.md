---
title: "Mevalonate pathway"
type: entity
category: pathway
aliases: ["MVA pathway"]
sources: [chen-2020-terpenoid-flavor]
created: 2026-10-27
updated: 2026-10-27
---

# Mevalonate pathway

**Definition:** The route to [[isopentenyl-pyrophosphate]] that "is mainly found in eukaryotes and
plant cytosol"; it "diverts carbon flux from acetyl-coA to IPP via six enzymatic steps"
([[chen-2020-terpenoid-flavor]] §Pathway Design, p. 2; Table 1, p. 2).

## Key Details

### In [[chen-2020-terpenoid-flavor]]

- **Steps, as drawn** (Fig. 1, p. 2): 3× acetyl-coA → AAT → HMGS → [[hmg-coa-reductase]] (HMGR) → MVA
  → MK → MVAP → PMK and MVD → IPP, with MPD branching from MVAP to IP. The cofactor cost is 2NADPH
  consumed at the HMGS/HMGR steps and 2ATP at PMK/MVD.
- **It is the more successfully transplanted of the two natural routes.** It "has been more
  successfully overexpressed in bacteria and yeast" than the
  [[methylerythritol-phosphate-pathway]], which in *S. cerevisiae* "has not been commercially
  successful" for want of an efficient [4Fe-4S] cluster system (§Pathway Design, p. 2).
- **Four rate-limiting steps are named**: "Single-gene titration results showed that HMGR, MK, PMK, and
  Idi are rate-limiting steps" (§Pathway Design, p. 2). Figure 1 marks HMGR, MK and Idi red but draws
  PMK in blue, against its own caption's convention
  ([[extracted/chen-2020-terpenoid-flavor/gaps.md|gaps]] item 2; ingest observation).
- **It is regulated at the protein level as well as the transcript level**, which the review uses to
  argue that flux must be balanced rather than pushed: MK from *S. cerevisiae* "is subjected to
  feedback inhibition by DAMPP, GPP and FPP", and PMK falls when *E. coli* responds to IPP toxicity
  (§Pathway Design, p. 2). See [[feedback-inhibition]]. *(The source prints "DAMPP" where DMAPP is
  meant — [[extracted/chen-2020-terpenoid-flavor/gaps.md|gaps]] item 11.)*
- **Natural variants of it exist and inspired the artificial routes.** "Alternative mevalonate
  pathways, bifurcation from either MVA or MVAP, have been identified in Archaea and Chloroflexi
  bacteria, highlighting the interesting evolutionary malleability of the lower mevalonate pathways";
  these "inspired researchers to design and validate artificial biosynthetic pathways from isoprenoid
  alcohol" (§Pathway Design, p. 2). See [[isoprenoid-alcohol-pathway]].

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Enzymatic steps | 6 | steps | n/a (pathway accounting) | not stated | from acetyl-coA to IPP | [[chen-2020-terpenoid-flavor]] Table 1, p. 2 |
| Carbon efficiency | 0.83 | dimensionless | n/a (pathway accounting) | not stated | same as the nonmevalonate route | [[chen-2020-terpenoid-flavor]] Table 1, p. 2 |
| ATP balance | −3 | ATP | n/a (pathway accounting) | not stated | per the review's energetic analysis from central metabolic intermediates | [[chen-2020-terpenoid-flavor]] Table 1, p. 2 |
| Redox balance | −2 | NAD(P)H | n/a (pathway accounting) | not stated | against −3 for the nonmevalonate route | [[chen-2020-terpenoid-flavor]] Table 1, p. 2 |

## Relationships

- **produces** [[isopentenyl-pyrophosphate]]
- **part-of** [[terpenoid]] biosynthesis
- **contrasts-with** [[methylerythritol-phosphate-pathway]], [[isoprenoid-alcohol-pathway]]
- **uses** [[hmg-coa-reductase]]
- **used-in-process** [[metabolic-engineering]]

## Sources

- [[chen-2020-terpenoid-flavor]] (`12 terpenoid flavor and fragrance.pdf`): §Pathway Design, p. 2;
  Table 1, p. 2; Fig. 1, p. 2
