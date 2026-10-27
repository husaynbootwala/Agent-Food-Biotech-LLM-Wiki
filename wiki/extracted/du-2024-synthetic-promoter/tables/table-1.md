# Key resources table — du-2024-synthetic-promoter

**Caption (verbatim):** KEY RESOURCES TABLE

The source gives this table no number and no caption line; it is the standard Cell Press STAR Methods
"Key resources table" and is the only table printed in the article. It is numbered `table-1` by this
extraction. (Tables S1 and S2 are referred to in the text but are in the supplemental information,
which is not in `raw/`; see `gaps.md`.)

**Page:** 11 (PDF page index) · **read_via:** `visual` (300 dpi renders of page 11) ·
**Tool:** PyMuPDF 1.28.2 for the render; transcribed by hand.

The PDF text layer returns this table with its cells out of order — the SOURCE and IDENTIFIER cells of
the "Deposited data" and "Software and algorithms" blocks are interleaved with the wrong resource names,
and the ®/™ glyphs are encoded as control characters. Docling returned only 5 words for this page. The
table below was therefore read from the render, not from either tool.

| section | REAGENT or RESOURCE | SOURCE | IDENTIFIER |
|---|---|---|---|
| Bacterial and virus strains | NEB® 5-alpha Competent *E. coli* (High Efficiency) | New England Biolabs | Cat#C2987H |
| Chemicals, peptides, and recombinant proteins | Ultra™ II Q5® Master Mix | New England Biolabs | Cat#M0544S |
| Chemicals, peptides, and recombinant proteins | NEBuilder® HiFi DNA Assembly Master Mix | New England Biolabs | Cat#E2621S |
| Chemicals, peptides, and recombinant proteins | Adilab High Pure Plasmid Mini Kit | Adilab | Cat#PL03 |
| Chemicals, peptides, and recombinant proteins | Adilab Gel Extraction Kit | Adilab | Cat#DR01 |
| Deposited data | Processed benchmarks | This study | https://doi.org/10.5281/zenodo.13847934 |
| Deposited data | Raw data for *Escherichia coli* K12 MG1655 (50 bp promoters) | Thomason et al.^18^ | https://doi.org/10.1128/JB.02096-14 |
| Deposited data | Raw data on *Escherichia coli* K12 MG1655 (165 bp promoters) | Johns et al.^19^ | https://doi.org/10.1038/nmeth.4633 |
| Deposited data | Raw data on yeast *Saccharomyces cerevisiae* (80 bp core promoters) | Vaishnav et al.^5^ | https://doi.org/10.1038/s41586-022-04506-6 |
| Deposited data | Raw data on yeast *Saccharomyces cerevisiae* (total 1000 bp regulatory sequences) | Zrimec et al.^9^ | https://doi.org/10.1038/s41467-022-32818-8 |
| Deposited data | Information needed for replicating computational evaluations (e.g., motifs from JASPAR) | This study | https://doi.org/10.5281/zenodo.13847934 |
| Oligonucleotides | Primers for *in vivo* validation, see Table S2 | This paper | N/A |
| Recombinant DNA | Plasmid: pMDM-P15A-DT5-RiboJ-B0034-SFGFP-B0015 | This paper | https://benchling.com/poonmaynee/f_/MCwerMW9-synthetic-promoter-design-in-escherichia-coli-based-on-multinomial-diffusion-model/ |
| Software and algorithms | Multinomial diffusion model (MDM, including all codes needed for replication) | This study | https://github.com/WangLabTHU/MDM |
| Software and algorithms | GPro Python package (Including models for MDM, WGAN and predictor) | Wang et al.^20^ | https://github.com/WangLabTHU/GPro |
| Software and algorithms | Dirichlet diffusion sore model (DDSM) | Avdeyev et al.^13^ | https://github.com/jzhoulab/ddsm |
| Software and algorithms | Wasserstein generative adversarial network (WGAN) | Wang et al.^8^ | https://github.com/WangLabTHU/Deep_promoter |
| Software and algorithms | PromoDiff | Wang et al.^14^ | https://github.com/wangxinglong1990/Promoter_design/ |
| Software and algorithms | Nucleotide BLAST | National Library of Medicine | https://blast.ncbi.nlm.nih.gov/Blast.cgi |
| Software and algorithms | WebLogo 3 | University of California, Berkeley | https://weblogo.berkeley.edu/logo.cgi |
| Software and algorithms | Pytorch Python package | PyTorch Foundation | https://pytorch.org/ |
| Software and algorithms | Anaconda 3 | Anaconda, Inc. | https://www.anaconda.com/ |
| Software and algorithms | Snapgene | Dotmatics | https://www.snapgene.com/ |
| Other | Varioskan FLASH | Thermo Scientific | Cat#N06354 |

**Footnotes and in-table notes:** none printed. The `section` column is not a printed column; it holds
the red sub-headers that run across the table ("Bacterial and virus strains", "Chemicals, peptides, and
recombinant proteins", "Deposited data", "Oligonucleotides", "Recombinant DNA", "Software and
algorithms", "Other").

**As printed, not corrected:**
- "Dirichlet diffusion **sore** model (DDSM)" — printed `sore`, for "score".
- The superscript citation numbers in the SOURCE column do **not** match the article's own reference
  list: the table cites Thomason as 18, Johns as 19, Vaishnav as 5, Zrimec as 9, Avdeyev as 13, GPro as
  Wang 20, Deep_promoter/WGAN as Wang 8 and PromoDiff as Wang 14, while in the reference list those
  works are 26, 27, 15, 7, 19, 28, 6 and 20 respectively, and the body text uses the reference-list
  numbers. See `gaps.md`.
- No cell was illegible.
