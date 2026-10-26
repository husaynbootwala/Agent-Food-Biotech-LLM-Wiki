# Gaps — ullah-2026-enzyme-engineering

Discrepancies and losses that extraction did not resolve. Nothing here was filled from memory. The article
cites no supplementary material, and nothing referenced is missing from the 20-page PDF.

- **(1) "Four" design categories, three named (§4, p. 8).** The text says "Four different AI-powered
  enzymatic design categories can be delineated based on differences in the requirements for data,
  difficulty of validation, maturity, and application in industry", then describes only three: predictive
  mutation ranking, inverse folding and sequence design (e.g. ProteinMPNN), and scaffold generation (e.g.
  RFdiffusion). The fourth category is not named anywhere in the section.

- **(2) Malformed citation "111−117118" (§2.4, p. 5).** Printed as such (confirmed on the 200 dpi render);
  presumably a range 111−118 with a missing separator, but the intended citation cannot be determined.

- **(3) Reference 5 duplicates reference 4 (p. 13).** Both entries have the same authors (Guo, S.; Abiso
  Godana, E.; …) and the same title ("Culturing of Wickerhamomyces anomalus together with chitosan improves
  its oxidative stress tolerance and disease defence-related enzymes", New Zealand J. Crop Horticultural
  Sci.), but reference 4 gives 2025, 53 (3), 549−562 and reference 5 gives 2019, 99 (7), 3291−3298, and
  reference 5 begins with a stray "W". Which work reference 5 was meant to be is not determinable.

- **(4) Reference 21 is incomplete (p. 13).** "Characterization of a Desiccation Stress Induced Li pase Gene
  from Brassica napus L., 2018." — no journal, volume or pages; "Li pase" is printed with a space (render
  checked).

- **(5) Several cited references do not match the claims they support (ingest observation).** Examples:
  references 3−5 (biocontrol of pear decay; a yeast–chitosan culture) are cited for "They facilitate almost
  every chemical reaction that transpires in biological systems" (§1, p. 1); reference 264 ("Ethical and
  strategic challenges of AI weapons") is cited for ethical, legal and regulatory issues of AI-assisted
  enzyme engineering (§5, p. 12). Recorded so that wiki pages do not lean on these citations as support.

- **(6) Figure 4 drawing vs caption (p. 8).** The caption lists gradient boosting (panel A) and CNNs,
  RNNs/LSTMs (panel B); the drawing names only "Random Forest/ SVM" and "Dense/Conv Layers". The caption
  gives GNNs specific uses (active-site structure, allostery, ligand binding); the drawing gives all four
  architectures the same four outputs. See `figures/fig-4.md`.

- **(7) Figure 5 vs the text's de novo pipeline (pp. 9−10).** §4.2 describes RFdiffusion → ProteinMPNN →
  AlphaFold2/3 (validated by pLDDT and RMSD); Fig. 5 shows "Generative AI Model (VAE / GAN / Diffusion)" →
  sequence generation → "Structure Prediction (AlphaFold)" → "Energy Filtering" → experimental validation,
  without an inverse-folding step. Schematic difference; see `figures/fig-5.md`.

- **(8) Dates appear only in Figure 1 (p. 2).** The era ranges (1970s−1980s, late 1980s−1990s, 2000s,
  2010s, 2015−present) are printed in the figure; the text gives no dates for these transitions and cites
  nothing for them.

- **(9) Table 2 classifies "GANs & Variational Autoencoders (VAEs)" as "ML/Fitness" (p. 11)**, although
  the row describes de novo sequence generation and the text groups VAEs and GANs with generative models
  (§4, p. 9; §4.2, p. 10). The footnote's category list includes "generative design", which the table uses
  for RFdiffusion, ProteinMPNN and Rosetta. Printed as such.

- **(10) Repeated sentences (§3, p. 5; §3.1, p. 6).** "The integration of biological data sets,
  high-throughput screening, and machine learning models into a unified workflow is depicted in Figure 3"
  is printed twice in the same paragraph, and the sentence defining deep mutational scanning ("Deep
  mutational scanning (DMS) … has emerged as a crucial technique for delineating protein fitness
  landscapes …") is printed twice in §3.1 with different citations (144; 153,154). Kept as printed.

- **(11) §3.4 attribution of early structure prediction (p. 7).** "the original AlphaFold (2018), developed
  by DeepMind177 and Xu using RaptorX,176 demonstrated that distances between residues … could be precisely
  predicted" — the sentence joins two separate works into one subject. Printed as such; the wiki should
  attribute AlphaFold (2018) and RaptorX separately to references 177 and 176.

- **(12) §3.2 calls directed evolution an in silico technique (p. 6).** "In silico bioinformatic approaches
  … These techniques, especially directed evolution, have resulted in substantial progress in the enzyme
  design." Printed as such (ingest observation; the rest of the review treats directed evolution as an
  experimental method).
