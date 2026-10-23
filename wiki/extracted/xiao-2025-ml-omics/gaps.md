# Gaps — xiao-2025-ml-omics

Discrepancies and losses that extraction did not resolve. Nothing here was filled from memory. The article
cites no supplementary material, so nothing referenced is missing from `raw/`; every item below is an
internal inconsistency of the article itself.

- **(1) Gastrodiae rhizoma grading model: GNN in Table 1, CNN in the text (p. 6, p. 8).** Table 1 lists
  "combined model of SVM and GNNs" for grading Gastrodiae rhizoma by phenolic glycoside markers
  (reference 97). The body text on p. 8 describes the same study as "a combined model of SVM and CNNs".
  The title of reference 97 ("…Using Metabolomics and Machine Learning") does not settle which network type
  was used. Also, the text names three markers (parishin B, parishin A, parishin L) and Table 1 two
  (parishins A and B); these are consistent, since the text singles out A and B as linked to antioxidant
  activity.

- **(2) Rice name: "Daohuaxiang" in the text, "Donghua Xiang" in Table 2 (p. 7, p. 9).** Both cite
  reference 86 for GC−MS combined with RF to authenticate rice origin. Which spelling is correct cannot be
  determined from the article.

- **(3) Glycoside grading attributed to different models (p. 8, p. 9).** Table 2 credits DNNs (references
  94−99) with "Identification of tianmacin glycosides and its association with antioxidant activity"; the
  body text credits the Gastrodiae rhizoma glycoside work (reference 97) to a combined SVM and CNN model,
  and Table 1 to SVM and GNNs. Three descriptions of one study.

- **(4) AUC 0.91 reported for two different predictions (p. 4, p. 6).** On p. 4 an XGBoost model on
  microbiome data predicting metabolic-syndrome intervention outcomes ("changes in diastolic blood pressure
  and body weight") "achieved an area under the curve (AUC) of 0.91" (reference 46). On p. 6 "models trained
  on gut microbial features can predict glycemic responses to high-fiber diets in metabolic syndrome
  patients, with one reported model achieving an AUC of 0.91" (reference 68). Reference 46 is a
  peanut-intervention study and reference 68 a review. Whether these are two results or one result described
  twice with different outcomes cannot be determined from the article.

- **(5) Reference 47 cited for two different studies (p. 4).** Reference 47 is cited both for genome-scale
  metabolic models with reinforcement learning optimising polysaccharide supplementation in kefir
  fermentation, and for an ML analysis of a synbiotic fermented beverage under hypobaric hypoxia. Its title
  ("Brassica Rapa L. Crude Polysaccharide Meditated Synbiotic Fermented Whey Beverage Ameliorates Hypobaric
  Hypoxia Induced Intestinal Damage") matches only the second. The source of the kefir/GEM claim is
  therefore unclear.

- **(6) Citations that do not match their claims (p. 4).** The sentences on the limits of traditional
  dietary assessment ("memory bias", references 24,30) and of biochemical measures (references 25,26) cite
  works whose titles concern Chinese liquor discrimination by electronic nose (24), olive-oil adulteration
  detection by SVM (25) and by NMR (30), and Pinot Noir sensory modelling (26). These citations appear to be
  misnumbered; the claims they support are unsourced as printed.

- **(7) Table 3 references (p. 11).** The ensemble-learning and DL rows both cite reference 257 (soluble
  solids of apple by near-infrared spectra with PLSR and CNN), whose title does not concern ensemble
  learning; the DL "advantages" cell says DL is "particularly suitable for the ensemble learning methods of
  the gradient boosting framework", whose meaning is unclear as printed.

- **(8) Author name in "Pedro et al." (p. 6).** The avocado CNN study is introduced as "Pedro et al." with
  references 65,66; reference 66's first author is listed as "Xavier, P." and reference 65's as "Li, D.".
  The name in the text matches neither first author's surname.

- **(9) The article describes itself three ways (pp. 1, 2, 10).** The journal labels it "Review" (page
  header and p. 1), the text calls it "This Perspective" (p. 2) and "This Account" (p. 10). The wiki uses
  the journal's label.
