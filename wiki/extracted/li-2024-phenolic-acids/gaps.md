# Gaps — li-2024-phenolic-acids

Discrepancies and losses that extraction did not resolve. Nothing here was filled from memory.

- **(1) Table 2's caption is grammatically incomplete as printed (p. 3).** It reads "Production of Natural
  Phenolic Acids in Metabolic Engineering Microbial", with no noun after "Microbial" (presumably "Microbial
  Cell Factories", which is the phrase the abstract and §1 use). Kept verbatim in
  `tables/table-2.md`; the intended wording is not recoverable from the article.

- **(2) A garbled phrase in §1 (p. 1).** "ease in of scaling up production" is printed exactly so in the
  list of advantages of microbial production. Kept verbatim.

- **(3) Table 2: empty Titer and Yield cells (p. 3).** Fourteen cells are printed blank — no Yield for the
  PCA/p-CA-and-FA, GA/glucose, VA/glucose, 3-HBA (both), gentisate, CNA/glucose, p-CA (both), CaA/glucose
  (*E. coli*), FA and 4-HPA/nonrational rows, and no Titer for the GA/p-CA, GA/FA and VA/FA rows. The
  blanks were confirmed on a rotated 300 dpi render: the cells are empty, not illegible. The source gives
  no reason, so it is not determinable whether the value was unavailable or simply not reported.

- **(4) Table 2 prints a dimensionally redundant concentration unit (p. 3).** Two rows give titres as
  "33.5 mM/L" (CNA, ref 78) and "2.7 mM/L" (GA, ref 52). `mM` already means mmol per litre. For the first
  of the two the body text prints "the titer of CNA reached 33.5 mM" (§5.1, p. 8), without the "/L", so
  the table and the text disagree on the unit for the same result. Which form is intended for the GA row
  cannot be decided from the article, since the text never repeats that value.

- **(5) Table 2 is not a complete list of the results the review discusses, and omits the ones it calls
  the best known (p. 3 against §§4–6).** Two text-only values exceed the table's own maxima for their
  product: 7.9 g/L caffeic acid from strain CA20 in a 5 L fermenter, "the highest fermentation titer until
  now" (ref 91, §5.3, p. 8), against the table's best CaA row of 5.5 g/L; and 11.6 g/L phenylacetic acid
  from a five-enzyme whole-cell cascade, "the highest titer value recorded to date" (ref 100, §6.1, p. 9),
  against the table's PAA row of 0.77 g/L. Further results appear only in the text: 12 g/L 4-HBA (ref 25,
  §4.1), 21.7 g/L and 1.1 g/L PCA (refs 10 and 37, §4.2), 1.93 g/L p-CA (ref 85, §5.2), 0.21 g/L FA
  (ref 93, §5.4), 1.82 g/L 4-HPA for the intermediate strain LXL06 (ref 106, §6.3), 2.5 g/L SAG (ref 66,
  §4.5), and the second VA yield of 87% from corn-bran-derived FA (ref 64, §4.4), where the table lists
  only 95%. The review states no selection rule for the table, so a reader taking the table alone as the
  state of the art would be misled.

- **(6) Fig. 1 draws a pentose phosphate intermediate the caption does not define (p. 4).** The node
  `R4P` is drawn next to `Ru5P` with the enzymes `Rpe` and `RpiAB`, but `R4P` is absent from the caption's
  list of compound abbreviations, which defines every other node in the figure. What it stands for is not
  stated anywhere in the article.

- **(7) Fig. 1's caption glosses AroF/G/H as "DHAP synthase" (p. 4).** The product of that step is written
  `DAHP` in the same caption ("DAHP, 3-deoxy-D-arabinoheptulosonate 7-phosphate"), in the figure itself and
  throughout §3 (pp. 2–5), where the enzyme is called "3-deoxy-D-arabino-heptulosonate 7-phosphate (DAHP)
  synthase". The caption's "DHAP" is therefore inconsistent with the rest of the article; the article
  offers no reconciliation.

- **(8) Fig. 1's caption gloss for Ech is incomplete as printed (p. 4):** "Ech,
  4-hydroxycinnamoyl-coenzyme/lyase". The text never expands Ech, so the missing part of the name cannot
  be recovered from the article.

- **(9) The cytochrome P450 is named differently in the figure and in the text.** Fig. 2 and its caption
  print `CYP1992A2` (p. 5), while §5.3 (p. 8) prints "cytochrome P450 monooxygenase (CYP199A2)" and the
  title of reference 88 (p. 13) reads "Regioselective oxidation of indole and quinolinecarboxylic acids by
  cytochrome P450 CYP199A2". The article gives no statement reconciling the two spellings, so which is
  intended is decided nowhere in the source itself.

- **(10) Abbreviation slips in the figure captions.** Fig. 2's caption lists "CaA, caffeic acid" twice,
  and glosses neither `Thioesterase` nor `TrpABCDE`, both of which are drawn in the figure (p. 5). Fig. 1's
  caption writes the phosphoketolase abbreviation as `PhK` (p. 4) where §3.2 (p. 4) writes `PHK`.

- **(11) Fig. 3 labels the transporter inconsistently (p. 9).** The membrane channel is drawn `hcnk`,
  while the gene in the construct below it and the caption both write `hcnK`.

- **(12) The EsaR variant is typeset two ways.** §7 (p. 10) prints the repressor as `EsaR` with `I70V` as a
  **subscript**, while Fig. 4's caption prints the gene as `esaR` with `I70V` as a **superscript**
  (p. 10). Both are recorded as printed, in `fulltext.md` and `figures/fig-4.md` respectively.

- **(13) §6.2's account of the 4-HPA strain is unclear as printed (p. 9).** It says that ARO10 and FeaB
  "were fused and expressed into a 3,4-dihydroxyphenylalanine (L-DOPA)-overproducing E. coli strain
  DOPA-30N to generate a 4HPAA-producing strain", although 4-HPAA is drawn in Fig. 2 as deriving from
  4-hydroxyphenylpyruvate rather than from L-DOPA. The same paragraph writes the product as "4HPAA" and
  "4-HPA" in neighbouring sentences. The article does not explain the route from the L-DOPA-overproducing
  background to 4-HPAA.

- **(14) Reference 59 prints a species name run together (p. 13):** "preventing browning process in pear
  (Pyruscommunisl.) Juice", for *Pyrus communis* L. Kept exactly as printed.

**Nothing is missing from `raw/` for this source.** The article cites no supplementary material, no data
repository and no "Associated Content" section; every figure, table and reference it refers to is inside
the 14-page PDF. All 128 reference entries are present and numbered 1–128 without a gap.
