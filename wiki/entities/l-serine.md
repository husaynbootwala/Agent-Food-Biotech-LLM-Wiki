---
title: "L-serine"
type: entity
category: compound-metabolite
aliases: ["L-ser", "serine"]
sources: [yin-2024-dcpf1-glutamicum]
created: 2026-10-27
updated: 2026-10-27
---

# L-serine

**Definition:** A proteinogenic amino acid made in [[corynebacterium-glutamicum]] from
3-phosphoglycerate by three consecutive enzymes — 3-phosphoglycerate dehydrogenase (*serA*),
phosphoserine aminotransferase (*serB*) and phosphoserine phosphatase (*serC*) — and consumed by
serine hydroxymethyltransferase (*glyA*) to glycine and by serine dehydratase (*sdaA*) to pyruvate
([[yin-2024-dcpf1-glutamicum]] §3.4, p. 9; Fig. 4a).

Its food relevance in this source is stated once and broadly: "L-serine finds extensive application in
the domains of medicine, cosmetics, and food" (§3.4, p. 8). No food product or application is named.

## Key Details

### Why it is hard to accumulate, and what the source does about it

The problem is degradation, not supply ([[yin-2024-dcpf1-glutamicum]] §3.4, p. 8):

- **The primary move is to block the exits.** "The primary objective for enhancing L-serine production
  involves blocking the degradation pathway of L-serine, with specific emphasis on the serine
  hydroxymethyl transferase accountable for the conversion of serine to glycine." The *sdaA* route to
  pyruvate was already removed by knockout in the chassis strain; *glyA* was repressed instead of
  deleted, and the paper says why: "The adoption of gene repression as opposed to gene deletion emerges
  as a feasible alternative approach" — *glyA* is involved in one-carbon metabolism, so deleting it is
  not free (the source does not say this last part; ingest inference from its preference for repression
  over deletion).
- **Then raise the three synthetic steps.** "The augmentation of these three enzyme activities is
  anticipated to facilitate the accumulation of L-serine" (§3.4, p. 8), done by activating *serA*,
  *serB* and *serC* with plasmid-borne feedback-resistant *serA*^fbr^ (Table 1, p. 2).
- **And close two carbon drains:** *pyk* (to pyruvate) and *gnd* (to the pentose phosphate pathway)
  (§3.4, p. 8; Fig. 4a, p. 8).

### The result that is most informative is the one that did nothing

Repressing ***gnd*** alone "did not manifest any discernible impact on the increase of L-ser
production, which could be attributed to the positioning of the *gnd* gene upstream of the precursor
supply pathway" (§3.4, p. 8). The other two single repressions did help. So the branch point matters,
not merely the flux through it — repressing a step that sits before the branch to L-serine moves carbon
around without delivering more of it (ingest inference, from the paper's own stated explanation).

All three together (SER-07) gave 6.73-fold. The source reports no fold value for any single
repression in this set, so whether the three interact cannot be read off its numbers (ingest
observation).

### Growth cost: claimed absent, evidence not in `raw/`

The L-serine result is the paper's strongest argument for regulation over knockout: the 6.73-fold
increase "did not significantly affect the growth and glucose consumption of the strain, which further
validated the advantages of gene inhibition by the bifunctional transcriptional regulation system"
(§3.4, p. 8). **That claim rests entirely on Supporting Information Figure S4a,b, which is not in
`raw/`** ([[extracted/yin-2024-dcpf1-glutamicum/gaps.md|gaps]] item 1), so the wiki records the claim
and notes it is unverified.

### Byproducts

In SER-12, "the main byproducts pyruvate and glycine … decreased by 29.64 and 21.65%,
respectively" (§3.4, p. 9) — glycine from the *glyA* repression, pyruvate from *pyk*. The decreases are
much smaller than the ones reported for the shikimate strain (64.3, 84.6 and 50.6%), which the source
does not comment on (ingest observation).

### What the wiki cannot say

**No titer.** The y axes of Figures 4b, 4c and 4e are in mM (to 120, 200 and 200) and carry no labelled
value (Fig. 4, p. 8), and the text gives only fold changes (§3.4, p. 8), so neither a concentration nor
a yield on glucose can be recorded ([[extracted/yin-2024-dcpf1-glutamicum/gaps.md|gaps]] item 2).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Increase over the control strain, six targets regulated | 10 | -fold | *C. glutamicum* ATCC 13032 SER-12, a Δ*sdaA* chassis (repressed *glyA*, *pyk*, *gnd*; activated *serA*, *serB*, *serC*; plasmid *serA*^fbr^) | flask | 500 mL baffled flask, fermentation medium II, 100 g/L glucose, 30 °C, 200 rpm, 72 h, 1 mM IPTG; initial OD₅₆₂ 1.8 | [[yin-2024-dcpf1-glutamicum]] §3.4, p. 9 |
| Increase, three genes repressed | 6.73 | -fold | *C. glutamicum* SER-07 (*glyA*, *pyk*, *gnd*) | flask | as above; growth and glucose consumption reported unaffected, on evidence not in `raw/` | [[yin-2024-dcpf1-glutamicum]] §3.4, p. 9 |
| Increase, single repression of *gnd* | no discernible impact | -fold | *C. glutamicum* SER-03 | flask | as above; attributed to *gnd* sitting upstream of the precursor supply | [[yin-2024-dcpf1-glutamicum]] §3.4, p. 9 |
| Byproduct reduction: pyruvate; glycine | 29.64; 21.65 | % | *C. glutamicum* SER-12 | flask | supporting panel is Figure S5c, not in `raw/` | [[yin-2024-dcpf1-glutamicum]] §3.4, p. 9 |

## Relationships

- **produced-by** [[corynebacterium-glutamicum]]
- **substrate-of** serine hydroxymethyltransferase (*glyA*), the step whose repression raises it most
- **contrasts-with** [[shikimic-acid]] (the other product the same system was tested on)
- **part-of** the serine biosynthesis branch from 3-phosphoglycerate
- **regulated-by** [[crispr-transcriptional-regulation]] in [[yin-2024-dcpf1-glutamicum]]

## Sources

- [[yin-2024-dcpf1-glutamicum]] (`16 rewiring metabolic flux crispr.pdf`): §2.5. SA and L-serine Production, p. 3; §3.4. Metabolic Pathway Modulation for L-serine Production…, p. 8; Fig. 4, p. 8; Table 1, p. 2
