# Gaps — du-2024-synthetic-promoter

Thirteen items. Everything the text layer lost was recovered from page renders and is **not** listed
here; see `audit.md`. What follows is what the article itself leaves missing, truncated or
inconsistent, and what could not be recovered from `raw/`.

- 1. **Supplemental information is not in `raw/`.** The article refers to Figure S1 (p. 3, sequence
   uniqueness in the training data), Figure S3 (p. 4), Figures S4 and S5 (p. 5), Figures S6 and S7
   (p. 6, the MDM-vs-WGAN motif-pair comparison), Table S1 (pp. 8 and 15, "all measurements" behind
   Figure 4) and Table S2 (key resources table, the validation primers). None is in `raw/`, so no
   number behind Figure 4 and no part of the MDM-vs-WGAN comparison could be extracted.

- 2. **Key resources table: the citation superscripts use a different reference numbering from the rest
   of the article** (p. 11 against pp. 9–10). The table cites Thomason as 18, Johns as 19, Vaishnav as
   5, Zrimec as 9, Avdeyev as 13, GPro as Wang 20, Deep_promoter/WGAN as Wang 8 and PromoDiff as Wang
   14; in the reference list those works are 26, 27, 15, 7, 19, 28, 6 and 20, and the body text uses
   the reference-list numbers throughout. The table's numbers appear to be left over from an earlier
   draft. Transcribed as printed in `tables/table-1.md`; the wiki cites these works through the
   reference list.

- 3. **Figure 3D draws 35 of 36 motif pairs.** The cell (306, 306) is left white and carries no value.
   Of the 35 labelled cells, 23 are positive, 11 negative and one is `-0.0`, while the text says "MDM
   outperforms DDSM on 24/36(66.7%) motif pairs" (p. 6). The two are consistent only if the undrawn
   cell is positive. Not decidable from the article.

- 4. **Figure 3C's colour bars run 0–12, but the method sets the heat-map range to 5.5–18** ("The
   minimum value is set to 5.5, and the maximum value is set to 18", §Simulations for decoupling mixed
   weak signals, p. 14). Which of the two describes the published panel is not stated.

- 5. **Figure 3A: caption and axis disagree.** The caption says "the vertical axis represents the intra
   class diversity of the sampled sequence"; the axis is labelled "Inner Distance". The method
   (§Simulations for robustness evaluation, p. 14) calls the quantity "the inner edit distance", which
   favours the axis label.

- 6. **The second display equation on p. 12 prints a left-hand side its own sentence contradicts.** The
   sentence reads "the conditional distribution of x_t can be defined by x_0", which gives
   `q(x_t | x_0)`; the equation prints `q(x_t | x_{t−1})`, identical to the equation above it.
   Transcribed as printed (`equations.md`, E4).

- 7. **The random-sequence controls are named twice over.** The body calls them R1–R4 ("they exhibited
   low activities similar to random sequences (R1–R4)", p. 7); the Figure 4 caption and the figure's x
   axis call them C1–C4. Nothing reconciles the two names.

- 8. **The length of the random control sequences is given once and contradicted by context.** The body
   defines functional as "having a higher expression level than a 45 bp random DNA sequences that GC
   content controlled at 50%" (p. 7). Every other sequence in the study is 50 bp, the Figure 4 caption
   gives no length, and the plasmid construction describes 40 nt of promoter plus overlaps (p. 15). Not
   decidable from the article.

- 9. **A table cross-reference is truncated in the printed text:** "detailed primer sequences for all
   sample were listed in T." (§Construction of recombinant plasmid, p. 15). The key resources table
   points the primers to Table S2, which is the likely intended target, but the sentence as printed
   does not say so.

- 10. **The BLAST organism is given two different taxon ids.** The Results say the search was run
    "against the E. coli K12 MG1655 (taxid:83333)" (p. 4); STAR Methods say "the organism Escherichia
    coli MG1655 (taxid:511145)" (p. 14). 83333 is the *E. coli* K-12 species-level id and 511145 the
    MG1655 strain id, so the two are not the same search. Nothing in the article says which was used.

- 11. **Two printed misspellings, kept verbatim and not corrected anywhere:** "Dirichlet diffusion
    **sore** model (DDSM)" in the key resources table (p. 11), and the panel title "**Seuqence**
    logos" in Figure 2 (p. 5).

- 12. **The training length of MDM and DDSM is given as both 100 and 200 epochs.** "Both MDM and DDSM
    are set with the default learning rate, their training epochs are both set to 100" (p. 4); two
    paragraphs later, "for the MDM and DDSM, we selected the last outcome after 200 training epochs"
    (p. 4). STAR Methods give 100 for both ("with training durations of 100, 100, and 12 epochs",
    p. 14), as does the weak-signal section ("The training epochs for both MDM and DDSM are set to
    100", p. 6). Which figure the GC-content and 6-mer results in Figures 2D and 2E rest on is not
    decidable from the article.

- 13. **A sentence is printed twice, in two versions, on p. 6.** "Here, we trained WGAN, DDSM, and our
    MDM on the E. coli dataset26 for 60 epochs, each epoch sample 10,000 sequences, and evaluate the
    outputs. Here, we trained WGAN, DDSM, and our MDM on the E. coli dataset26 for 60 epochs. At each
    epoch, we separately sample 10,000 sequences from each model for evaluation." Verified against the
    render; this is in the published text, not an extraction artefact. The two versions agree on the
    numbers (60 epochs, 10,000 sequences per epoch).
