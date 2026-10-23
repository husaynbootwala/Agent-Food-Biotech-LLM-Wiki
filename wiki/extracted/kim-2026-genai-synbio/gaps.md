# Gaps — kim-2026-genai-synbio

Discrepancies and losses that extraction did not resolve. None of them is missing text: the extraction
is complete (19/19 pages, 4/4 figures, 279/279 references, 13/13 headings). These are inconsistencies
inside the article itself, or limits on what the article allows a reader to check.

- 1. **The PDF outline disagrees with the printed headings.** The bookmark list has 12 section entries
   plus the title; three are labelled "proteins", "RNA elements" and "DNA elements" rather than the
   printed "AI-GUIDED DESIGN OF DE NOVO PROTEINS/RNA ELEMENTS/DNA ELEMENTS", and SUMMARY is absent from
   it. `fulltext.md` follows the printed headings (13), which are authoritative; the outline is a
   production artefact.

- 2. **Typographic error in the article (p. 5).** The expansion of SELEX is printed as "systematic
   evolution of ligands by eponential enrichment"; "exponential" is meant. Confirmed at 400 dpi, so it
   is the article's error, and `fulltext.md` reproduces it verbatim.

- 3. **Two proteins appear only in a figure (Fig. 3B, p. 4).** "ELAVL1 and SRSF1" are given as examples of
   RNA-binding proteins in the figure; neither name occurs anywhere in the body text or in the caption,
   so the article gives no context, citation or claim for them.

- 4. **Two enzymes appear only in a figure (Fig. 3A, p. 4).** "lysozyme" and "RNA polymerase" label the
   enzyme cartoon; neither word occurs in the body text. Whether either was actually AI-designed in any
   cited study cannot be established from this article.

- 5. **No data- or code-availability statement.** The article carries ACKNOWLEDGMENTS, AUTHOR
   CONTRIBUTIONS and DECLARATION OF INTERESTS but no data-availability, code-availability or STAR
   Methods section, and it cites no supplementary material. Nothing referenced is therefore missing from
   `raw/`, but none of the numbers it reports can be traced further than the cited primary paper.

- 6. **Every quantitative value is second-hand and uncontextualized.** The article reports numbers only as
   summaries of the studies it cites — context lengths (131 kb; one million bases), generated sequence
   lengths (∼580 kb, ∼330 kb, ∼16 kb, ∼5.4 kb, >1 Mb), a success rate ("over 60% experimental success",
   p. 7), a count of validated designs ("285 of 302", p. 9), fragment lengths ("25 or 50 nt", p. 5) and
   an interaction range ("up to 100 kb", p. 9). For none of them does it give organism, scale,
   replicates, assay conditions or validation design. The wiki records each with `not stated` for the
   missing context, and no number here is comparable with a number from another source without going
   back to the primary study.

- 7. **Figure 4B is wider in scope than the text.** The panel lines up bacteriophage, bacteria, yeast,
   algae, mammalian cells, plants, animals and humans under "Synthetic genomes", with no marker of which
   have been achieved, while the text states that only short phage genomes have been designed and
   experimentally validated and that "comparable success with larger and more complex prokaryotic or
   eukaryotic genomes has yet to be achieved" (p. 10). The panel is a scope illustration, not a results
   figure; read on its own it would overstate the state of the field.
