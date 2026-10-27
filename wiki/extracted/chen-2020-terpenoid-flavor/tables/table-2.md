# Table 2 — chen-2020-terpenoid-flavor

**Caption (verbatim):** Table 2. Summary of Recently Achieved High TRYs of Flavor and Fragrance Terpenoids Production in Engineered *E. coli* or *S. cerevisiae*<sup>a</sup>

**Page:** 3 (PDF page index)
- read_via: layout-tool, visual
- read_via notes: Docling 2.140.0 gave the table structure; every cell was then verified against the
  300 dpi render of page 3
- tool: Docling 2.140.0, corrected by hand against the render

The leftmost column holds the carbon-number class (C10, C13, C15, C40) and is printed only on the
first row of each class; the product column likewise carries the product name only on its first row.
Both are repeated in every row of the CSV, with the repetition noted here. Empty "carbon source"
cells are **printed empty**.

| class | product | carbon source | organism | titer | engineering approach | refs |
|---|---|---|---|---|---|---|
| C10 | linalool | glucose | E. coli | 505 mg/L | push and pull, increase GPP | 87 |
| C10 | 1,8-cineole | glucose | E. coli | 653 mg/L | increase GPP and increase copy number of cineole synthase | 87 |
| C10 | limonene | glycerol | E. coli | 2.7 g/L in organic layer | glycerol media may improve cofactor supply | 92 |
| C10 | limonene | glucose | E. coli | 600 mg/L | PCA of proteomics guided identification of bottleneck enzyme | 52 |
| C10 | limonene | glucose | S. cerevisiae | 0.9 g/L | orthogonal pathway introduced with NPP as precursor | 41 |
| C10 | limonene | glucose | S. cerevisiae | 166 mg/L | orthogonal pathway introduced with NPP as precursor, and enzyme engineering of monoterpene synthases to accept NPP, dynamic promoter | 42 |
| C10 | limonene | glucose | cell-free | 12.5 g/L | cell-free biosynthesis with balanced cofactors regeneration | 115 |
| C10 | geraniol | glucose | S. cerevisiae | 1.68 g/L | enzyme screening and engineering of geraniol synthase and erg20 | 94 |
| C10 | geraniol | *(empty)* | E. coli | 1.12 g/L | RBS tuning of GPPS | 88 |
| C10 | geraniol | glycerol | E. coli | 0.6 g/L | alternative isoprenoid alcohol pathway | 34 |
| C10 | sabinene | glucose | cell-free | 15.9 g/L | cell-free biosynthesis with balanced cofactors regeneration | 115 |
| C10 | sabinene | glucose | S. cerevisiae | 113 mg/L | Orthogonal pathway introduced with NPP as precursor, and enzyme engineering of monoterpene synthases to accept NPP, dynamic promoter | 42 |
| C13 | α-ionone | glucose | E. coli | 480 mg/L | multidimensional heuristic process with transcription and translation control | 6 |
| C13 | α-ionone | *(empty)* | E. coli | 400 mg/L | downstream development | 131 |
| C13 | β-ionone | glucose | E. coli | 500 mg/L | modular metabolic engineering with transcription and translation control | 6 |
| C13 | β-ionone | glucose | S. cerevisiae | 183 mg/L | enzyme engineering to increase CCD activity | 97 |
| C15 | β-copaene | glycerol | E. coli | 215 mg/L | enzyme discovery | 49 |
| C15 | β-farnesene | glucose | S. cerevisiae | 130 g/L | yeast central metabolism rewiring | 103 |
| C15 | bisabolol | glycerol | E. coli | 9.1 g/L | in situ recovery of product with vegetable oil to reduce toxicity | 119 |
| C15 | bisabolene | glucose | S. cerevisiae | 5.2 g/L | Prb1, rox1, yjl064w and ypl062w deletion increased both carotenoids and bisabolene production | 126 |
| C15 | cubebol | glycerol | E. coli | 497 mg/L | enzyme discovery | 49 |
| C15 | viridiflorol | *(empty)* | E. coli | 25.7 g/L | modular metabolic engineering with transcription and translation control | 50 |
| C40 | lycopene | LB media | E. coli | 200 mg/L | alternative pathway with external supply of prenyl alcohol | 35 |
| C40 | lycopene | glucose | E. coli | 1500 mg/L | multidimensional heuristic process | 61 |
| C40 | lycopene | glucose | S. cerevisiae | 2.37 g/L | lipid body engineering | 125 |
| C40 | lycopene | glucose | S. cerevisiae | 2.3 g/L | fuse Idi and CrtE enzymes with peptide tags | 102 |
| C40 | lycopene | glucose | S. cerevisiae | 3.28 g/L | transcriptional control and screening for CrtE, CrtB, CrtI enzymes from various hosts. | 70 |
| C40 | β-carotene | glycerol | E. coli | 44.8 mg/g DCW | extracellular membrane engineering | 124 |
| C40 | β-carotene | glucose | E. coli | 2 g/L | Crispr-cas9 genome editing | 104 |
| C40 | β-carotene | glucose | S. cerevisiae | 1.156 g/L | sequential control of upstream downstream and competitive pathways | 71 |
| C40 | zeaxanthin | glucose | E. coli | 722.46 mg/L | dynamic promoter control | 80 |
| C40 | astaxanthin | glucose | E. coli | 320 mg/L | multidimensional heuristic process with transcription and translation control | 61 |
| C40 | astaxanthin | glycerol | E. coli | 432.82 mg/L | genome modification, enzyme engineering and improve plasmid stability | 95 |
| C40 | astaxanthin | glucose | S. cerevisiae | 235 mg/L | temperature control to decouple growth and production | 73 |

**Footnote (verbatim):** <sup>a</sup>The engineering strategies are briefly summarized.

**Notes on reading**
- 34 data rows (12 under C10, 4 under C13, 6 under C15, 12 under C40). Organism values are as printed: `E. coli`, `S. cerevisiae` or `cell-free` (the last is
  not an organism but the system used; two rows carry it).
- Titres are copied exactly as printed, including the mixture of mg/L and g/L and the one specific
  yield (44.8 mg/g DCW). The review gives **no conditions, scale or process detail** in the table
  beyond the carbon source; where the body text supplies them (e.g. the 2.0 g/L β-carotene fed-batch
  process of ref 104, p. 7) the text is the source for those.
- Corrections made to the Docling draft, each checked against the 300 dpi render: the draft left the
  astaxanthin row's titer cell empty and ran "320 mg/L 432.82 mg/L" together in the next row, and it
  put the footnote marker `a` into the class column of the last row. Both are fixed here.
- "Crispr-cas9", "Orthogonal" (capitalised mid-table) and the trailing full stop in the ref-70 row are
  as printed.
