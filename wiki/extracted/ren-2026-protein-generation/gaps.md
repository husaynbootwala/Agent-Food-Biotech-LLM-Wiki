# Gaps — ren-2026-protein-generation

Discrepancies and losses that extraction did not resolve. Nothing here was filled from memory.

- **(1) Fig. 3 panels b and c: the number of sequences differs between the caption and the body text
  (p. 5, p. 6).** The body text says the entropy was computed for an MSA that "includes six natural
  lysozyme sequences and six synthetically generated lysozyme sequences" (§Results, p. 5). The Fig. 3
  caption says panel c shows "five generated lysozyme sequences and five natural lysozyme sequences"
  (p. 6). Panel c has ten rows, consistent with 5 + 5 and not with 6 + 6. Which count applies to the
  entropy plot in panel b cannot be determined from the article.

- **(2) Fig. 4b: the lower attention map's colour-bar tick labels are cut off (p. 7).** The scale is
  legible as running from 0.0 upward, but the numeric labels above 0.0 are clipped at the figure's
  right edge in the printed PDF (confirmed on a 400 dpi render). The maximum of that colour scale is
  therefore not readable.

- **(3) The underlying sequence data are in an external repository (p. 11).** The data availability
  statement points to https://github.com/ChenyuzZZ73/ProteinRG/data, derived from
  https://www.uniprot.org/. Neither was retrieved, so no generated or natural sequence is in the wiki;
  the alignments exist only as images in Figs. 3c and 5c. (ingest observation) The GitHub URL as
  printed is a repository path with `/data` appended rather than a browsable tree URL; whether it
  resolves was not checked, because fetching it was out of scope for extraction.

- **(4) "IDDT" is expanded in a way that does not match the cited reference (p. 5).** The text writes
  "the IDDT (Identification of Directly Determined Contacts [31]) results for each position". Reference
  31 is Weigt et al., "Identification of direct residue contacts in protein–protein interaction by
  message passing". The figures label the axis `Predicted IDDT` and the plots are titled
  `Predicted IDDT per position`, which is the per-residue confidence output AlphaFold2 prints as pLDDT.
  The source never defines the acronym other than in the sentence above, so what the plotted quantity
  is cannot be settled from the article alone.

- **(5) Fig. 5a has no legend (p. 8).** Two colours (blue and red) are plotted, and the caption says
  the panel shows 500 natural and 500 generated MDH sequences, but neither the panel nor the caption
  says which colour is which. Fig. 3a, the equivalent lysozyme panel, does carry a legend.

- **(6) Both entropy panels label the x axis `Nucleotide Position` (Fig. 3b, p. 6; Fig. 5b, p. 8).**
  The alignments are of amino acid sequences, and the body text describes the entropy as computed "for
  the MSA results at each position" of protein sequences. The axis label is not reconciled anywhere in
  the article.

- **(7) Fig. 6b: the GO annotation list differs between the caption and the body text (p. 6, p. 9).**
  The caption and the figure's own heading list seven identifiers for panel b, ending with GO:0030060.
  The body text lists only six for Fig. 6b (GO:0005739, 0005829, 0006099, 0006107, 0006108, 0006734)
  and omits GO:0030060.

- **(8) The body text describes a "Fig. 6c" that does not exist (p. 6).** It states "For Fig. 6c, the
  input GO annotations include Tricarboxylic acid cycle (GO:0006099), Oxaloacetate metabolic process
  (GO:0006107), Malate metabolic process (GO:0006108), NADH metabolic process (GO:0006734)", and an
  earlier sentence refers to "Figure 6a,b,c". Figure 6 as printed has only panels a and b.

- **(9) The §Discussion text and the Fig. 7 caption disagree about what panels c and d show (p. 10).**
  The text says "This optimization process and the comparative analysis of different β values are
  visually represented in Fig. 7c and d". The caption and the panels themselves read
  `With Classifier` / `Without Classifier` and are described in the caption as "The MRR/MMD with and
  without classifier versus training steps". No β value appears on either panel.

- **(10) Inconsistent spellings of the baseline model names.** The OpL−GAN baseline is written
  "OpL−GAN" in the Fig./Table captions and the method list, "OpL-GAN" in the same list, and "OpLGAN" in
  the Table 1 row label and in the §Results prose (p. 8, p. 10). The CVAE baseline is "CVAE" in the
  method list and Table 1 but "CAVE" once in §Results (p. 8). All spellings are kept as printed.

- **(11) Supplementary material is not in `raw/` (pp. 1–11).** The article refers to Supplementary
  Materials for the dataset details, the definitions of the evaluation metrics, the diffusion-model
  details, the objective functions of the generator, discriminator and discriminative classifier, the
  sequence-identity-versus-training-step results, the representation-dimension study, and Figures S2,
  S6, S7a, S7b and S10. Only the 12-page main article is in `raw/`, so none of that content is
  extracted or represented in the wiki. The figure numbering implies at least ten supplementary
  figures, of which the main text names five.

- **(12) "compared twith" (p. 1, Abstract).** The abstract reads "our model demonstrates superior
  performance compared twith other generative models", confirmed on a 200 dpi render. Kept verbatim.

- **(13) "Figure 5 show the general analysis result" (p. 6).** Printed as a singular/plural mismatch;
  kept verbatim.

- **(14) Reference 19 has no year and no journal volume as printed (p. 12).** "Lin Z, Akin H, Rao R et
  al. Language models of protein sequences at the scale of evolution enable accurate structure
  prediction. bioRxiv. https://doi.org/10.1101/2022.07.20.500902." Reference 33 (Greener et al.) also
  omits the year.
