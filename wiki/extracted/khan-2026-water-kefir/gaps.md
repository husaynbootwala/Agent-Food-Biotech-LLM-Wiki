# Gaps — khan-2026-water-kefir

Discrepancies and losses found during extraction that are not resolved by the source itself. Numbered
so that pages can cite them (`gaps.md` item N).

- **(1) Figure 1 leaves volatilomics out of its own framework** (Fig. 1, p. 5). The figure draws four
  omics branches — metagenomics, metatranscriptomics, metaproteomics and metabolomics — while the text
  and Table 1 treat volatilomics as a fifth layer with three studies of its own, and the figure's
  metabolomics branch nevertheless outputs "Metabolome & Volatilome data". The reader cannot tell from
  the figure whether volatilomics is meant as part of metabolomics or as a separate layer.
- **(2) Figure 3 attaches no number to any of its ten claimed advantages** (Fig. 3, p. 13), and the
  text supplies none for them either. The figure asserts "Enhanced controllability and
  reproducibility", "Enhanced industrial scalability", "Cost and time efficiency" and seven more, with
  no comparison between a GEM-guided SynCom and a traditional water-kefir community anywhere in the
  review. The same review reports that initial water-kefir SynComs "have had variable success", so the
  advantages are a prospectus, not a result.
- **(3) Table 1 identifies its studies only by reference number** (Table 1, p. 3). The "References"
  column gives 37, 39, 40, 29, 42, 41, 43, 44 and 45 with no author, year or title in the table, so a
  reader must go to the reference list to learn whose study each row describes.
- **(4) Tables 2, 3 and 4 give no version numbers or access dates for any of the 32 software tools
  they list** (pp. 6, 9, 10), although several are named with a version in their row (ModelSEED 2.0,
  RAVEN Toolbox 2.0, Merlin 4.0, Microbiome Modeling Toolbox 2.0) and the rest are not. Tool
  capabilities stated in the "Advantages" and "Limitations" columns are therefore not pinned to a
  release.
- **(5) The review states no quantitative result of its own.** It is a review and reports no
  experiment; the only numbers in the body text are counts drawn from cited studies (18 putatively
  novel species, 96 species detected, 13 genera in the proposed core microbiome, 41 volatile
  compounds, 70% and 36% of KEGG Orthology entries shared, 69 communities, six tested two-species
  combinations) and the numbers in Table 1. Every one of them belongs to a study that is not in
  `raw/`, so none can be checked here.
- **(6) Two reference numbers are printed where the reading order reverses them** (references 109 and
  145, pp. 17 and 19). In the two-column reference list these two numbers sit after their entry's
  first line rather than before it, so a text-layer extraction reads them as trailing text. Repaired
  in `fulltext.md` by moving each number to the front of its entry; recorded here because the repair
  is an editorial act on the extraction, not something the source states.

No material referenced by this review is missing from `raw/`: the article has no supplementary
information of its own (the one occurrence of "supplementary" is inside the title of reference 1),
its data-availability statement reads "No datasets were generated or analysed during the current
study", and all 236 references are listed in full on pp. 15–21.

- **(7) The same species is given two genus names.** The review writes *Liquorilactobacillus
  hilgardii* where it links the species to mannitol production (p. 2) and "L. hilgardii" on p. 13, but
  *Lentilactobacillus hilgardii* in the EFSA QPS list on p. 14. Nothing in the article reconciles them,
  and the wiki therefore carries one page under the current name, *Lentilactobacillus
  hilgardii*, with the other form as an alias
  ([[lentilactobacillus-hilgardii]]).
