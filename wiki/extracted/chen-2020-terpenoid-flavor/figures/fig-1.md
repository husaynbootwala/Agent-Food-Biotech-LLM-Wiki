# Fig. 1 — chen-2020-terpenoid-flavor

**Caption (verbatim):** Schematic representation of the upstream biosynthetic pathways to produce the terpenoid building blocks: IPP and DMAPP. Many researchers have been focused on optimizing the two natural pathways: the mevalonate and nonmevalonate pathways. The red enzymes are the rate-limiting enzymes that have been reported in the literature so far. Recently, there are reports showing the alternative, artificial pathways to produce IPP and DMAPP from isopentenol (alternative pathway 2) and dimethylallylpentenol (alternative pathway 1), respectively. Please refer to abbreviations for the full name of metabolites and enzymes.

**Page:** 2 (PDF page index) · **Image file:** `fig-1.png` (embedded raster, 1000 × 665 px, exported losslessly)
- read_via: visual, text-layer
- read_via notes: the schematic was read from the image; the caption comes from the text layer

## What it shows

One schematic, no panels and no axes: a pathway map of the four routes to IPP and DMAPP, drawn on four
coloured backgrounds. Enzyme names are coloured — **red = rate-limiting** (the caption's convention),
blue = not rate-limiting. No numerical values are printed anywhere on the figure.

**Entry point (top centre, white background):** `Glucose / Glycerol` → (dashed arrow) → `G3P`; `G3P`
and `Pyruvate` are bracketed together as the entry to the non-mevalonate pathway; a second arrow from
`Pyruvate` leads down to `3x Acetyl-coA`, the entry to the mevalonate pathway.

**Non-mevalonate pathway (left, orange background; vertical label "Non-mevalonate pathway"):**
G3P + pyruvate → **Dxs** (red; releases CO₂) → `DXP` (structure drawn) → **Dxr** (blue; NADPH →
NADP⁺) → `MEP` (structure) → **IspD**, **IspE**, **IspF** (IspD and IspF red, IspE blue; CTP + ATP →
CMP + ADP across the step) → `MEC` (structure) → **IspG**, **IspH** (both red; 2Fd_red + 2NAD(P)H →
2Fd_red + 2NAD(P)⁺ + H₂O) → arrow to `IPP` at the bottom centre.

**Mevalonate pathway (centre, blue background; vertical label "Mevalonate pathway"):**
`3x Acetyl-coA` → **AAT** (blue) → **HMGS** (blue) → **HMGR** (red); the cofactor branch shows
2NADPH → 3CoA + 2NADP⁺ → `MVA` (structure) → **MK** (red; ATP → ADP) → `MVAP` (structure) → two
outlets: **MPD** (blue; releases CO₂) leading right to `IP`, and **PMK** + **MVD** (blue;
2ATP → 2ADP + CO₂) leading down to `IPP`.

**Alternative pathway 1 (right, green background, labelled box "Alternative pathway 1"):**
2NAD(P)H → 2NAD(P)⁺ with an arrow down to `DMAA` (dimethylallyl alcohol, structure drawn) →
**ThiM** (blue; ATP → ADP) → `DMAP` (structure) → **IPK** (blue; ATP → ADP) → `DMAPP`.

**Alternative pathway 2 (green background, labelled box "Alternative pathway 2"):**
`ISO` (isopentenol, structure drawn) → **PhoN** (blue; ATP → ADP) → `IP` (structure) → **IPK**
(blue; ATP → ADP) → `IPP`.

**Bottom:** `IPP` and `DMAPP` are drawn as diphosphate structures and linked by a double-headed arrow
labelled **Idi** (red).

## Labelled values

None. The figure prints no numbers other than stoichiometric coefficients inside the cofactor
balances (2NADPH, 3CoA, 2NADP⁺, 2ATP, 2ADP, 3x Acetyl-coA, 2Fd_red, 2NAD(P)H, 2NAD(P)⁺, H₂O, CO₂,
CTP, ATP, CMP, ADP).

## Cross-check against the text

- The red (rate-limiting) enzymes drawn — Dxs, IspD, IspF, Idi for the non-mevalonate pathway and
  HMGR, MK, Idi for the mevalonate pathway — match the text's "Dxs, IspD, IspF, and Idi (SIDF)) were
  initially identified as the rate-limiting enzymes in E. coli" (§Pathway Design, p. 2) and
  "HMGR, MK, PMK, and Idi are rate-limiting steps" (p. 2). **PMK is named rate-limiting in the text
  but drawn in blue (not red) in the figure** — recorded as item 1 of `gaps.md` (ingest observation).
- IspG and IspH are drawn in red; the text calls IspG "a major bottleneck enzyme" and says
  "Improvement of IspG and IspH activities remains a significant bottleneck" (p. 2). Consistent.
- The two artificial routes match the text's description of Lund et al.: DMAA and ISO supplied to the
  medium and phosphorylated "to DMAPP or IPP by two kinases, PhoN and IPK, respectively" (p. 2). The
  figure additionally names **ThiM** on the DMAA branch, which the text does not mention; ThiM appears
  in the abbreviations list as "prenol kinase" (p. 9).
