# Fig. 3 — yin-2024-dcpf1-glutamicum

**Caption (verbatim):** Figure 3. Metabolic pathway modulation for SA production using bifunctional regulation system. (a) Engineering of the SA biosynthesis-related pathway mediated by the dCpf1-SoxS fusion. (b) Effect of single or combined inhibition of pathway genes through bifunctional transcriptional regulation system on SA production. (c) Effect of single or combined activation of pathway genes through bifunctional transcriptional regulation system on SA production. (d) Metabolic pathway modulation mediated by the dCpf1-SoxS fusion of several strains. (e) Time profiles of SA production of recombinant strains with multiple-genes bifunctional transcriptional regulation. Wild-type C. glutamicum 13032 was used for fermentation as control, and the strain expressing dCpf1 but without crRNA was also tested as the PC group (positive control). PTS, phosphotransferase system; PYR, pyruvate; GL, glycerol; G6P, glucose 6-phosphate; F6P, fructose 6-phosphate; R5P, ribose 5-phosphate; E4P, erythrose 4-phosphate; PEP, phosphoenolpyruvate; DAHP, 3-deoxy-D-arabinoheptulosonate 7-phosphate; DHQ, 3-dehydroquinate; DHS, 3-dehydroshikimate; S3P, shikimate 3-phosphate. “+” in the table indicates that the corresponding gene is activated, “-” indicates that the corresponding gene is inhibited. All data were the average of three independent studies with standard deviations.

**Page:** 6 (PDF page index) · **Image file:** `fig-3.png` (1471 × 1268 px, the figure's own embedded
raster exported losslessly)
- read_via: visual, text-layer
- read_via notes: the panels were read from the exported raster; the caption comes from the text layer

Five panels. **No value is printed on any bar or point**; panels b, c and e carry y-axis scales in mM
and panel e an x-axis in hours.

## a — the engineered SA pathway (schematic)
Two boxed regions: a yellow **Precursors synthesis** box and a green **Shikimic acid synthesis** box,
over a purple legend box reading **Transcriptional Inhibition** (blue ⊖), **Transcriptional
Activation** (red ⊕) and **Feedback Inhibition** (dashed arrow).
Reading the arrows: Glucose → **PTS** (⊖ *ptsH*) → G6P → F6P → **PEP**; Glucose also enters through a
second transporter marked ⊕ *iolP*; G6P → R5P → (⊕ *tkt*) → **E4P**; PEP and PYR feed the **TCA
Cycle**, with ⊖ *pyk* on the PEP → PYR step and ⊖ *hdpA* on the F6P → GL step. E4P and PEP meet at
⊕ ***aroG*^fbr^** → DAHP → (⊕ *aroB*) → DHQ → (⊕ *aroD*) → DHS → (⊕ *aroE*) → **SA**. From SA, ⊖
*aroK* leads to S3P and on to a dashed box of **Phe, Tyr, Trp**, which feeds back on *aroG*^fbr^.

## b — single and combined inhibition
Bar chart, y axis **Shikimic Acid (mM)** 0.0–0.8. X axis: **Control, PC, SYY-01 … SYY-11**. Control
and PC are grey and lowest; every SYY bar is orange and higher. **SYY-11 is much the tallest, close to
0.7.** Below the axis is a four-row matrix — ***pyk*, *arok*, *ptsH*, *hdpA*** — with a "−" marking
which gene is repressed in which strain; *arok* is printed in lower case here and *aroK* elsewhere.

## c — single and combined activation
Bar chart on the same **Shikimic Acid (mM)** 0.0–0.8 axis. X axis: **Control, PC, SYY-12 … SYY-16**.
**SYY-14 is much the tallest, near 0.74**; the rest are below 0.35. Below the axis, a five-row matrix
— ***iolP*, *tkt*, *aroG*^fbr^, *aroB*, *aroDE*** — with a "+" marking which gene is activated.

## d — three strain designs (schematic)
**SYY-11**: four blue gene arrows *aroK*, *pyk*, *ptsH*, *hdpA*, each with ⊖.
**SYY-14**: four ⊕ arrows *iolP*, *tkt*, *aroB*, *aroDE*, plus a green ***aroG*^fbr^** arrow under
**Ptac** with ⊕.
**SYY-17**: the SYY-11 four with ⊖, the SYY-14 four with ⊕, and ***aroG*^fbr^** under Ptac with ⊕ —
nine regulated targets in one strain.

## e — fermentation time course
Line plot, y axis **Shikimic Acid (mM)** 0–3, x axis **Time (h)** 0–80. Series: **Control** (grey
squares), **PC** (red circles), **SYY-11** (blue triangles), **SYY-14** (green inverted triangles),
**SYY-17** (purple diamonds). Control and PC stay near zero throughout. SYY-17 is highest at every
time point and still rising at ~72 h, above 2.5 mM; SYY-14 reaches about 1.8; SYY-11 about 0.7.

## Cross-check against the text
- The body's "9 times" for SYY-11 and "12.33-fold" for SYY-14 are stated as fold changes over the
  control, and panels b and c are consistent with them in ranking, but no bar is labelled so neither
  number can be checked against the figure (ingest observation).
- The body's "27-fold" for SYY-17 cites "Figure 3d,e", and panel e is the only place SYY-17 appears
  with a value axis.
- *arok* in panel b against *aroK* everywhere else is a printing inconsistency, not a different gene
  (ingest observation; see `gaps.md`).
