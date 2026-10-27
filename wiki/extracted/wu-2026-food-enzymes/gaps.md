# Gaps

Discrepancies and losses in this extraction that are not resolved. Nothing here is filled in from memory.

## Not transcribed

- 1. **Illustrative amino-acid strings in Figs. 1, 2, 3, 7 and 8** (pp. 3, 4, 5, 11, 13): the example sequence
  rows, alignment tiles, "Design 1/2/n" strings, generated-sequence bars and the allergenicity sliding-window
  sequence are not transcribed character by character. They are decorative placeholders: the article does not
  identify them as any real protein, cites no accession, and makes no claim that depends on their content. The
  structure and purpose of each is described in the figure's `.md` file, and the full images are in
  `figures/`, so nothing is lost for a reader who opens them.

## Illegible

- 2. **Fig. 4, top-right inset (p. 7):** the two residue labels on the hydrophobic-interaction cartoon (d) are
  rendered at a few pixels in the embedded raster and stay unreadable at 216 dpi enlargement. They appear to
  read "Cys…(A)" and "Trp…(A)" with residue numbers, but the numbers cannot be confirmed, so they are left out.
  The embedded image is the publisher's maximum resolution; no higher-resolution version exists in `raw/`.

## Referenced but not in raw/

None. The article states "No data was used for the research described in the article" (§Data availability,
p. 15) and has no supplementary material.

## Internal inconsistencies

- 3. **Table 3 vs §3.2.1: one citation, two enzymes (p. 7, p. 9).** Table 3 lists Discovery Studio docking
  for "Glutaminase (Wang et al., 2021)", while §3.2.1 says Wang et al. (2021) used Discovery Studio on
  "glutamine transaminase TGm1 from Streptomyces mobaraenesis". The reference list has a single Wang et
  al. 2021 entry, on *S. mobaraenesis* transglutaminase. Registered as
  `wu-wang-2021-glutaminase-versus-transglutaminase` (found in the quality review of 2026-10-23).

- 4. **Glide cited to the AutoDock paper (p. 8, p. 7, p. 16).** §3.2 writes "Schrödinger Glide (Goodsell et
  al., 1996)", the citation of AutoDock, while Table 3 cites Glide to Friesner et al. (2004), whose paper
  "Glide: a new approach for rapid, accurate docking and scoring" is in the reference list. Registered as
  `wu-glide-cited-to-autodock-paper` (found in the quality review of 2026-10-23).

## Counts

All counts in `audit.md` balance (pages, figures, tables, equations, references, headings). No element of the
source is missing from this extraction apart from the two items listed above; with the two internal inconsistencies, `open_gaps: 4`.
