# Gaps — guo-2026-milk-proteins

Discrepancies and losses that extraction did not resolve. None is missing text: the extraction is
complete (24/24 pages, 5/5 figures, 2/2 tables, 140/140 references, 30/30 headings). These are
inconsistencies inside the article itself, or limits on what it lets a reader check.

- 1. **A lactoferrin titer in the text has no counterpart in the table.** The body states that
  "recombinant lactoferrin 2.8–3.5 g/L (L. Wang, Li, et al. 2024; Yen et al. 2024)" is reached in
  *Komagataella phaffii* (p. 11). Table 1 gives those same two studies as 3.1 g/L (L. Wang, Li, et al.
  2024, human lactoferrin) and 2.8 g/L (Yen et al. 2024, **porcine** lactoferrin). The lower bound
  matches; the upper bound of 3.5 g/L appears nowhere in the table, and the text does not say the 2.8 g/L
  figure is for porcine rather than human protein.

- 2. **Two empty cells in Table 1.** Row 3 (αs1-casein, human, *Bacillus subtilis*, Y. Wu et al. 2023)
  has no Expression level, and row 10 (β-lactoglobulin, bovine, *Trichoderma reesei*, Aro et al. 2023)
  has no Engineering strategy. Both are blank in the printed table, not lost in extraction; the article
  gives no "not reported" marker for either, although it does use that wording in other rows.

- 3. **Inconsistent capitalization of the same protein in Table 1.** Adjacent rows write
  "β-lactoglobulin" and "β-Lactoglobulin" for the same target. Cosmetic, but recorded so that a reader
  comparing the two rows does not take them for different entries.

- 4. **No data underlying the review is available.** The Data Availability Statement reads in full: "No
  data were used for the research described in the article." Every quantitative value in the article is
  therefore second-hand from the cited primary study, and none of them can be traced further from this
  source. Conditions are given only where a table cell states them (bioreactor working volume, and for
  one row pH 6.9 and 36 °C); organism, scale and conditions are otherwise absent.

- 5. **The cost figures carry no date, currency basis or scope.** The article prices recombinant protein
  at "about $210–310 per kg" against "roughly $15–25 per kg for conventionally produced milk proteins"
  (p. 12), and sets a cost-efficiency titer threshold "above roughly 50 g/L" (p. 12), each from a single
  cited source, with no year, region, purity basis or plant scale attached.

- 6. **Figure 1 is denser than its caption.** The caption says only that sequences came from UniProt and
  were visualized with Protter (v1.0) for four proteins across four species; the panel itself carries
  per-residue modification-site annotations that the body text discusses only in general terms. What
  could and could not be read at the available resolution is recorded in `figures/fig-1.md`.

- 7. **An incomplete sentence in the article (§2.3, p. 4).** Section 2.3 ends: "Cow-derived
  β-lactoglobulin is therefore a viable target for producing high-yield, low-cost whey protein
  ingredients with emulsifying and foaming properties. In contrast, necessitating more refined
  optimization in host selection and process scaling." The second sentence has no subject; the contrast
  being drawn — presumably with goat- or camel-derived β-lactoglobulin — is lost. Verified against the
  PDF text layer: the extraction is faithful and the defect is the article's own.

- 8. **A typesetting error in the article (§6.4, p. 19).** The sentence reads "Interpretable socaiwuft
  sensors can estimate hard-to-measure states in industrial fed-batch fermentation"; "socaiwuft" is
  printed on the page (verified at 400 dpi) where "soft" is meant — the same article writes "Raman and
  omics soft sensors" elsewhere. Reproduced verbatim in `fulltext.md`.

- 9. **Figure 4 labels DsbC a kinase.** Panel B captions the cassette "DsbC kinase" over a gene box
  reading "Heterologous kinase", with "Heterologous kinase coexpression" beneath it, while the same
  panel's other caption reads "Coexpression of disulfide bond isomerases" and §5.2 (p. 15) correctly
  calls DsbC a disulfide bond isomerase. The same "Heterologous kinase" gene box is reused in panel C
  under the label "Glycosyltransferase". Verified in the extracted raster. Registered as a within-source
  contradiction.

- 10. **Figure 1 carries annotation the caption does not define.** Orange diamond markers sit on one
  residue of the human and one of the bovine α-lactalbumin diagrams; the legend defines only PTM sites,
  disulfide bonds and the signal peptide. Panel C shows three species rather than four, consistent with
  β-lactoglobulin being absent from human milk (§2.3, p. 4) but unremarked in the caption. The chain-end
  numbers printed in the figure (αs1-casein 185/214/214/230; α-lactalbumin 142; β-lactoglobulin
  178/180/180; lactoferrin 710/708) exceed the mature lengths the text quotes (~170 aa human and 199 aa
  bovine αs1-casein, ~162 aa ruminant β-lactoglobulin, ~700 aa lactoferrin), which is consistent with
  precursor numbering — every chain is drawn with a signal-peptide run — but neither the caption nor the
  text says so.

- 11. **Small defects in Figures 2–5.** Figure 5 writes "Codon Transformer" where §6.1 writes
  "CodonTransformer", and misspells "Fermaentation conditions"; it attributes region-partitioned signal
  peptide design to no named model although §6.2 attributes exactly that to SPgo, and shows none of the
  quantitative results of §6.2–§6.3. Figure 4 prints "Set" as a three-letter residue code and
  "disulphide" in one banner against "disulfide" elsewhere. Figure 2's panel E title reads "Separation,
  Purification and Protein Purification". Figure 3 applies only four of the caption's five comparison
  dimensions to each host and omits the emerging platforms of §3.1.1. None of these changes a claim; they
  are recorded so a reader is not left wondering.

- 12. **CRISPR knockouts placed in *T. reesei* but cited to an *Aspergillus niger* study (p. 6, p. 24).**
  §3.1 states, in the *Trichoderma reesei* paragraph, that knocking out agsA, agsB, sph3 and uge3 via
  CRISPR/Cas9 promotes mycelial dispersion (Zhou et al. 2025). The reference's title is "Engineering
  Dispersed Mycelium Morphology in Aspergillus niger for Enhanced Mycoprotein Production via
  CRISPR/Cas9-Mediated Genome Editing". Which fungus was edited cannot be settled from `raw/`. Registered
  as `guo-crispr-knockouts-cited-to-aspergillus-niger`.

- 13. **A Table 1 *T. reesei* row cited to an *Aspergillus oryzae* study (pp. 11–12, p. 22).** The bovine
  β-lactoglobulin row with host *Trichoderma reesei* (pH 6.9, 36 °C, C-factor 1.23×, carbon-conversion
  efficiency > 70 %) cites M. B. Nielsen et al. (2025), whose title is "Enhanced Production of Bovine
  β-Lactoglobulin in an Industrial Aspergillus oryzae Host". Registered as
  `guo-beta-lactoglobulin-row-cited-to-aspergillus-oryzae`.

- 14. **Two §6.4 citations appear swapped (p. 19, pp. 22–23).** "plasmid yield by 71% at 50 L" is cited
  to Moreno-Paz et al. 2024 (title: p-coumaric acid production in yeast) and "product titer by 68% over
  two DBTL cycles" to Z. Xu et al. 2024 (title: plasmid DNA production in *E. coli* fed-batch
  fermentations). Registered as `guo-plasmid-yield-cited-to-p-coumaric-study`.

  Items 12–14 were found in the quality review of 2026-10-23 by checking cited reference titles against
  the claims attributed to them; the extraction text itself is unchanged.
