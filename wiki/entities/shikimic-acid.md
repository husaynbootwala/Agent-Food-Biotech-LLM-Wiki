---
title: "Shikimic acid"
type: entity
category: compound-metabolite
aliases: ["shikimate"]
sources: [yin-2024-dcpf1-glutamicum, li-2024-phenolic-acids]
created: 2026-10-27
updated: 2026-10-27
---

# Shikimic acid

(The abbreviation **SA**, which [[yin-2024-dcpf1-glutamicum]] uses
throughout, is not an alias of this page: it already belongs to [[salicylic-acid]].)

**Definition:** The intermediate the [[shikimate-pathway]] is named for — "a crucial intermediate in
the production of aromatic amino acids" ([[yin-2024-dcpf1-glutamicum]] §3.3, p. 7), formed from
3-dehydroshikimate by AroE and consumed by shikimate kinase (AroK) on the way to chorismate.

## Key Details

### What has to be done to a cell to make it accumulate ([[yin-2024-dcpf1-glutamicum]] §3.3, p. 7)

Shikimate is a transit metabolite, so accumulating it means acting on three fronts at once, and this
source names all three:

- **Feed the two precursors.** "it becomes imperative to manipulate the glucose transport system and
  glycolysis process for increasing the supply of precursors" — PEP, protected by repressing *ptsH*
  (the PTS transporter) and *pyk* (pyruvate kinase), and E4P, raised by activating *tkt*
  (transketolase) and *iolP*.
- **Stop it leaving.** "the accumulation of SA can be facilitated by preventing further downstream
  conversion into aromatic amino acids" — which here means repressing ***aroK***, and the paper's own
  verdict is that this is the decisive one: "the fact that *aroK* is the most critical gene affecting
  the efficient production of SA is illustrated".
- **Break the feedback.** [[dahp-synthase]], which condenses PEP and E4P at the head of the pathway,
  is inhibited by Phe, Tyr and Trp (Fig. 3a, p. 6), so a feedback-resistant allele is supplied on a plasmid (*aroG*^S180^ in this source; see
  [[contradictions#arog-feedback-resistant-allele-designation]]).

### What the single-gene results say about where the control lies

Repressing one gene at a time in [[corynebacterium-glutamicum]] gave 3.33-fold (*pyk*), **4.75-fold
(*aroK*)**, 2.28-fold (*ptsH*) and 2.53-fold (*hdpA*) (§3.3, p. 7). Blocking the exit is worth roughly
twice as much as any single precursor measure — and all four together gave "nearly 9 times", so the
effects compound rather than saturate (ingest observation, from the five reported fold changes).

The strain-to-gene mapping above is taken from Table 1 and the gene matrix of Figure 3b, not from the
sentence that reports the numbers, whose gene list is in a different order; see
[[yin-2024-dcpf1-glutamicum]] Limitations and
[[extracted/yin-2024-dcpf1-glutamicum/gaps.md|gaps]].

### Byproducts are the other half of the picture

When all four genes were repressed, "aromatic amino acids, alanine, and pyruvate … decreased by 64.3,
84.6, and 50.6%, respectively" (§3.3, p. 7) — the carbon that stops leaving by those branches is what
appears as shikimate. Alanine and pyruvate falling by that much is the direct consequence of repressing
*pyk*.

### In the earlier source ([[li-2024-phenolic-acids]])

Shikimate appears there as the node the whole aromatic-acid programme runs through rather than as a
product in its own right: the feedback-resistant [[dahp-synthase]] AroG^S180F^ on plasmid pCRB237
"resulted in an 85% increase in shikimate production" in *C. glutamicum* (§3.3, p. 5). That is the one
quantitative shikimate figure the wiki held before this source, and it is also the point of contact
between the two (see Relationships).

### What the wiki still cannot say

**Neither source gives a shikimate titer in g/L or mM.** [[yin-2024-dcpf1-glutamicum]] reports only
fold changes against unlabelled mM axes, and [[li-2024-phenolic-acids]] reports a percentage increase
with no baseline. So the wiki can say what raises shikimate and by what factor, and cannot say how much
any strain makes (ingest observation;
[[extracted/yin-2024-dcpf1-glutamicum/gaps.md|gaps]] item 2).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Increase over the original strain, nine targets regulated | 27 | -fold | *C. glutamicum* ATCC 13032 SYY-17 | flask | 500 mL baffled flask, fermentation medium I, 120 g/L glucose, 30 °C, 200 rpm, 72 h, 1 mM IPTG; initial OD₅₆₂ 1.0 | [[yin-2024-dcpf1-glutamicum]] §3.3, p. 8 |
| Increase, four genes repressed | nearly 9 | -fold | *C. glutamicum* SYY-11 | flask | as above | [[yin-2024-dcpf1-glutamicum]] §3.3, p. 7 |
| Increase, *aroG* activated with plasmid *aroG*^S180^ | 12.33 | -fold | *C. glutamicum* SYY-14 | flask | as above | [[yin-2024-dcpf1-glutamicum]] §3.3, p. 8 |
| Increase, single repression of *aroK* | 4.75 | -fold | *C. glutamicum* SYY-02 | flask | as above; the best single target | [[yin-2024-dcpf1-glutamicum]] §3.3, p. 7 |
| Increase, single repression of *pyk*; *ptsH*; *hdpA* | 3.33; 2.28; 2.53 | -fold | *C. glutamicum* SYY-01; SYY-03; SYY-04 | flask | as above | [[yin-2024-dcpf1-glutamicum]] §3.3, p. 7 |
| Increase with heterologous feedback-resistant AroG^S180F^ | 85 | % | *C. glutamicum*; strain not stated | not stated | multicopy plasmid pCRB237 | [[li-2024-phenolic-acids]] §3.3, p. 5 |

## Agreements & Contradictions

Register entries that involve this page:
- [[contradictions#arog-feedback-resistant-allele-designation]]: contradiction (minor); status open

## Relationships

- **part-of** [[shikimate-pathway]]
- **produced-by** [[corynebacterium-glutamicum]]
- **substrate-of** shikimate kinase (AroK), the step whose repression raises it most
- **produced-by** [[dahp-synthase]] indirectly, through the step that opens the route
- **improves** n/a
- **contrasts-with** [[l-serine]] (the other product this system was tested on, from a different branch)

## Sources

- [[yin-2024-dcpf1-glutamicum]] (`16 rewiring metabolic flux crispr.pdf`): §3.3. Metabolic Pathway Modulation for SA Production…, pp. 7–8; Fig. 3, p. 6; Table 1, p. 2
- [[li-2024-phenolic-acids]] (`08 metabolic engineering phenolic acids.pdf`): §3.3, p. 5
