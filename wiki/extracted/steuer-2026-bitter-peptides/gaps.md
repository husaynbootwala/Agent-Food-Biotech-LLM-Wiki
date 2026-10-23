# Gaps — steuer-2026-bitter-peptides

Discrepancies and losses that extraction did not resolve. Nothing here was filled from memory.

- **(1)** Supplementary material is not in `raw/` (p. 5, p. 7).** The article cites Table S1, Figs. S1–S3 and
   Fig. S4 (the conservative-case performance), and an online Supporting Information file at
   https://doi.org/10.1038/s41538-026-00942-0. Only the 7-page main article is in `raw/`, so the
   supplementary content is not extracted and is not represented in the wiki.

- **(2)** Underlying data are in an external repository (p. 5, p. 6).** The curated dataset, models, generated
   sequences and KNIME workflows are stated to be at https://github.com/DiPizio-Lab/bitter-peptide-design,
   and the BPS-1000 database at https://bps1000.leibniz-lsb.tum.de/. Neither was retrieved; the sequence
   lists behind the 480 tripeptides and 161 generated peptides are therefore not in the wiki, beyond the
   30 peptides printed in Table 2.

- **(3)** Table 1: an undefined footnote marker.** Both threshold column headers carry a superscript "1"
   ("Bitter TT [µmol/L]¹", "Bitter TT [mg/L]¹"), but no footnote text for it is printed on page 2 or
   anywhere else in the article. What the marker qualifies is unknown.

- **(4)** Table 2: VAEQ has a µmol/L threshold (1059) but no mg/L value.** The cell is printed empty, confirmed
   on the 300 dpi render; it is not illegible. The reason is not stated.

- **(5)** Text and Table 2 disagree about which peptides were selected and how they were predicted (p. 4).**
   The body text says 30 peptides were selected, "comprising 14 predicted bitter peptides (EVF, FFR, FPE,
   FRP, LEQ, PEV, PNS, RPP, RRP, LDL, RPY, GDFF, WGG, GPPG) and 16 candidate non-bitter peptides (AME, EVM,
   PQN, PVR, QPE, QQK, QQP, QTP, RPL, RAPF, RQPF, KALPQ, KAP, KLP, KI, VAEQ)". Table 2 also holds 30
   peptides, but its prediction column gives 18 bitter and 12 non-bitter. Specifically:
   RPL, RAPF, RQPF, KLP and KI are listed as candidate non-bitter in the text but labelled bitter in
   Table 2; WGG appears in the text list but nowhere in Table 2; and TAEQ appears in Table 2 (prediction
   non-bitter) but in neither text list.
   The source gives no reconciliation. Which assignment the confusion matrix (Fig. 3) used cannot be
   determined from the article alone.

- **(6)** The non-bitter count does not follow from the stated criterion (p. 4, Fig. 3, p. 5).** The paper
   defines non-bitter as bitter taste detected by no more than 4 panelists (n ≤ 4) and inconclusive as 5 or
   6, then reports "15 novel bitter peptides and 11 non-bitter peptides" with four inconclusive (LDL, RPY,
   KALPQ, KI). Applying the stated criteria to Table 2 gives 15 bitter (n ≥ 7), 10 non-bitter (n ≤ 4) and
   five inconclusive — the fifth being QPE, whose bitter count is 5 and which the text does not list as
   inconclusive. Fig. 3's 11 true non-bitter peptides agree with the text, not with the criterion applied
   to Table 2. The discrepancy is unresolved in the source (ingest observation).

- **(7)** The two threshold units in Table 2 are mutually inconsistent for ten peptides.** Dividing the mg/L
   value by the µmol/L value gives an implied molar mass, which should equal the peptide's molecular mass.
   It does, within rounding, for 16 of the 26 peptides with both values, but deviates by more than 5 % for
   FRP (−6 %), RPL (+9 %), RAPF (+30 %), RQPF (−64 %), GDFF (+25 %), GPPG (+25 %), TAEQ (−37 %), LDL
   (+50 %), RPY (−39 %) and KALPQ (+105 %). The peptide molecular masses used for this check are standard
   residue masses, which are general knowledge and not stated in the article
   (background, not from sources); the comparison itself is an ingest observation. The source gives no
   explanation (for instance a salt or counter-ion form), so for these ten peptides it is not determinable
   from the article which of the two printed values is the intended one.

- **(8)** Sour thresholds are referred to but not printed (p. 5).** The text says four confirmed bitter peptides
   (EVF, FPE, LEQ, PEV) showed "distinct sour taste thresholds also documented (Table 2)", but Table 2 has
   only bitter-threshold columns and no sour thresholds anywhere in the article.

- **(9)** "BPT-1000" vs "BPS-1000" (p. 1).** The database is introduced once as "BPT-1000" with the URL
   https://bps1000.leibniz-lsb.tum.de/, and is called BPS-1000 everywhere else, including the abstract. The
   source does not say whether these are the same resource; the URL and the described contents indicate
   they are (ingest inference), but the printed difference is kept here rather than silently corrected.

- **(10)** "a final bitter peptide dataset of 478 amino acids and peptide sequences" (p. 5).** The phrase is
    ambiguous as printed: it is not stated whether 478 counts sequences, residues, or a mixture of free
    amino acids and peptides. No other number in the article resolves it.

- **(11)** Reference 17 (ZymCTRL) is incomplete as printed:** "Munsamy, G., Lindner, S., Lorenz, P. & Ferruz, N.
    in NeurIPS Machine Learning in Structural Biology Workshop." — no year or page numbers are given.
