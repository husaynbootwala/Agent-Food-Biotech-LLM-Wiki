# Fig. 1 — khan-2026-water-kefir

**Caption (verbatim):** Fig. 1 | Conceptual framework for an integrated multi-omics study of fermented food microbiome, illustrated using the water kefir microbial community as a model system. The schematic diagram illustrates the conceptual framework for a multi-omics analysis of fermented food microbiome to achieve a holistic understanding of the microbial interactions, fermentation dynamics, and metabolic outputs. This figure used WK as a model system, and the process starts with sampling from the fermentation matrix and generation of different meta-omics datasets, followed by data preprocessing and integrative analysis of all omics data together using an appropriate multi-omics integration tool. (Created in BioRender. Khan, A. (2026) https://BioRender.com/dcmx99w).

**Page:** 5 (PDF page index) · **Image file:** `fig-1.png` (page region rendered at 200 dpi, 1460 × 766 px)
- read_via: visual, text-layer
- read_via notes: the schematic was read from the render; the caption comes from the text layer

## What it shows

One schematic, read left to right in three stages. No axes, no scales and no numerical values.

**Stage 1 — the sample (left).** A box containing a photograph-style drawing labelled `Water kefir
grains`, a downward arrow labelled `Fermentation`, and a conical flask labelled `Water Kefir`.
Four arrows leave this box, one to each omics branch.

**Stage 2 — four parallel omics branches (centre).** Each branch is a labelled box containing a
sample-preparation icon, an arrow carrying the measurement technology, a data icon, and then an arrow
to a question box:

| Branch label | Preparation | Technology | Data | Question box |
|---|---|---|---|---|
| `Metagenomics` | `DNA Extraction` | `Next-generation sequencing` | `DNA sequence data` | "Which strains are there and what can they do?" |
| `Metatranscriptomics` | `RNA Extraction` | `Next generation sequencing` | `RNA sequence data` | "Which strains are active and what are they doing?" |
| `Metaproteomics` | `Protein extraction & digestion` | `LC-MS/MS` | `Proteome data` | "Which proteins/enzymes are functioning?" |
| `Metabolomics` | `Metabolites` | `NMR/ GC-MS` | `Metabolome & Volatilome data` | "What metabolites are produced?" |

**Stage 3 — integration (right).** The four question boxes are gathered by a brace into a vertical
chain of three steps, each with a monitor icon and an annotation box:
1. `Data pre-processing` — annotation lists `Quality control`, `Data normalisation`,
   `Data transformation`, `Missing data imputation`.
2. arrow labelled `Integration` → `Integrative analysis` — annotation reads "Selection of integration
   tools e.g., MOFA, mixOmics".
3. arrow labelled `Biological interpretation` → `Holistic understanding`, drawn as a scatter plot with
   a fitted line — annotation reads "Which strains are there, which strains are active, which
   functions are carried out, and what metabolites are produced, providing a holistic view of WK
   fermentation".

## Labelled values

None. The figure prints no numbers.

## Cross-check against the text

- The four omics layers and their technologies match §"Insights from omics studies" and Table 1, which
  lists metagenomics, metatranscriptomics, metaproteomics, metabolomics and volatilomics studies of
  water kefir.
- The two integration tools named on the figure, MOFA and mixOmics, are both rows of
  [Table 2](../tables/table-2.md) (references 67 and 206).
- The figure names volatilomics nowhere, although the text and Table 1 treat it as a fifth layer and
  the figure's own metabolomics branch outputs "Metabolome & Volatilome data" — recorded as item 1 of
  `gaps.md` (ingest observation).
