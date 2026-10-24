# Table 1

- pages: 5-8 (PDF page index); printed rotated 90 degrees (landscape), continued over four pages
- data file: `table-1.csv`
- read_via: text-layer, visual
- read_via notes: cell text comes from the PDF text layer read with rotated coordinates; because
  the table is printed rotated and runs over four pages, every row was laid out and verified
  against 200 dpi renders of pages 5-8, and a script then checked that every rotated word on
  those pages occurs in the CSV. Docling parsed only the page-8 tail and merged its cells across
  rows, so its output was not used.

## Caption (verbatim)

> **TABLE 1** | Overview of microbial biosynthesis strategies and production metrics for precision
> fermentation-derived alternative proteins.

## Table

| Categories | Protein | Host | Strategies for production optimization | Titers | Secretory expression | References |
|---|---|---|---|---|---|---|
| Coloring proteins | Soybean hemoglobin | P. pastoris; K. marxianus | Overexpression of globin gene and reconstruction of heme biosynthesis pathway | 6000 mg/L; 7270 mg/L | Yes; No | Chen et al. (2025) and Tian et al. (2024) |
|  | Human hemoglobin | S. cerevisiae |  | 174.2 mg/L | No | Liu et al. (2025) |
|  | Porcine hemoglobin | S. cerevisiae |  | 258.2 mg/L | No | Liu et al. (2025) |
|  | Bovine hemoglobin | S. cerevisiae |  | 203.9 mg/L | No | Liu et al. (2025) |
|  | Clover hemoglobin | C. glutamicum |  | 1120 mg/L | No | Wang, Yin, et al. (2025) |
|  | Vitreoscilla hemoglobin | P. pastoris | Combining heterologous VHb expression and lower temperature cultures | 17.8 nmol/g DCW | No | Wu et al. (2012) |
|  | Vigna angularis hemoglobin | P. pastoris; K. marxianus | Overexpression of globin gene and reconstruction of heme biosynthesis pathway | 117.7 mg/L; 48.4 mg/L | No; No | Lu et al. (2025, 2026) |
|  | Porcine myoglobin | S. cerevisiae; C. glutamicum | Overexpression of globin gene and reconstruction of heme biosynthesis pathway | 85.9 mg/L; 1140 mg/L | No | Xue et al. (2023) Wang, Yin, et al. (2025) |
|  | Bovine myoglobin | S. cerevisiae; C. glutamicum |  | 68.9 mg/L; 560 mg/L | No | Xue et al. (2023) Wang, Yin, et al. (2025) |
|  | Phycocyanin | E. coli; G. sulphuraria | Fermentation optimization; optimized photobioreactor cultivation | 3520 mg/L; 70 mg/L per day | No | Eriksen (2008), Ge et al. (2005) Jiang et al. (2023) |
| Flavoring and taste proteins | Thaumatin | P. pastoris; A. oryzae | Overexpression of thaumatin gene and α-factor signal peptide optimization; Overexpression of the molecular chaperone BiPA | 300 mg/L; 2- to 2.5-fold increase | Yes; No | Masuda et al. (2010) Lombraña et al. (2004) |
|  | Monellin | S. cerevisiae; P. pastoris | Overexpression of monellin gene; Low-cell-density induction | 675 mg/L; 2620–2710 mg/L | No; Yes | Liu et al. (2015) Jia et al. (2017) |
|  | Brazzein | K. lactis; P. pastoris | Medium optimization; Overexpression of brazzein gene and translation-folding regulation | 107 mg/L; 639.11 mg/L | No; Yes | Park et al. (2021) Rong et al. (2025) |
|  | Miraculin | A. oryzae | Overexpression of miraculin gene | 2 mg/L | No | Ito et al. (2007) |
|  | Curculin | A. oryzae | Sophisticated coexpression strategies involving glycosylated subunits and UPR modulation | 2.0 mg/L | No | Nakajima et al. (2006) |
|  | Beefy–meaty peptide | B. subtilis; P. pastoris | High-density fermentation; Overexpression of beefy–meaty peptide gene | 3160 mg/L; 160 mg/L | Yes; Yes | Wu (2020) Wang et al. (2011) |
| Structuring and texturizing proteins | Bovine β-casein | P. pastoris; S. cerevisiae | Overexpression of β-casein gene | 700–1000 mg/L; 10 mg/L | No | Choi and Jiménez-Flores (2001, 1996) Jimenez-Flores et al. (1990) |
|  | Bovine αS1-casein | E. coli; B. subtilis | Fermentation with artificial wheat straw hydrolysate medium; Genome-reduced B. subtilis strain with high-cell-density fed-batch fermentation | 1130 mg/L; 56.9 mg/L | No; Yes | Wang et al. (2021) Biermann et al. (2025) |
|  | Collagen | E. coli; P. pastoris | Optimized fed-batch cultivation and controlling specific growth rates; Overexpression of collagen gene | 13,600 mg/L; 4680 mg/L | No; Yes | Fan et al. (2005) Li et al. (2015) |
|  | Elastin-like polypeptides | E. coli | Systematic optimization of induction parameters and high-cell-density fermentation | 5000 mg/L | No | Xiong et al. (2025) |
| Nutritional and functional proteins | Porcine lactoferrin | E. coli; P. pastoris | A fusion gene combining lactoferricin and a modified magainin spacer was multimerized and expressed; Fermentation optimization with the glucose-inducible G1 promoter | 60 mg/L; 2800 mg/L | No; Yes | Kim et al. (2006) Yen et al. (2024) |
|  | Human lactoferrin | P. pastoris | Fermentation optimization with a methanol/glycerol (4:1) feeding strategy | 1200 mg/L | Yes | Jiang et al. (2008) and Cui et al. (2022) |
|  | Lysozyme | P. pastoris; P. pastoris | Overexpression of lysozyme gene and coexpressing of Hac1p to enhance the unfolded protein response; Overexpression of lysozyme gene and coexpression of chaperones Pdi1 and Ero1 | 520 mg/L; 2340 mg/L | Yes | Liu et al. (2020) He et al. (2020) |
| Processing and enabling proteins | Bovine chymosin | P. pastoris | Using constitutive glycolytic promoters as methanol-free alternatives | N.D. | Yes | Barros et al. (2025) |
|  | Protease | E. coli; P. pastoris | Signal peptide engineering; High-cell-density fermentation | 5200 ± 230 U/mL; 12,870 mg/L | Yes | Zhu et al. (2016) |
|  | Amylase | B. subtilis; P. pastoris | Multifaceted optimization strategy; Screening of efficient signal peptides, multicopy integration, and engineering of 31 chaperones and 11 vesicle transport factors | 3806.7 U/mL; 25,000 U/mL | Yes; Yes | Zhang, Tan, et al. (2021) Zhang et al. (2025) |
|  | Lipase | E. coli; P. pastoris; A. oryzae | Expression under the control of a cspA promoter with the thioredoxin-CalB fusion strategy and chaperone coexpression; PAOX1-driven expression; High-cell-density fermentation | 61 U/mg; 38,500 U/mL; 550 U/mL | No; Yes; Yes | Liu et al. (2006) Zhou et al. (2015) Li et al. (2022) |
| Special functional proteins | Silk protein | B. megaterium; E. coli; E. coli | Signal sequence selection; Bioprocess optimization utilizing extended culturing and attenuated induction; Soluble expression with SUMO fusion tags and self-shearing intein peptides, response surface methodology optimization | 100 mg/L; 201 mg/L; 1112.2 mg/L | Yes; No; No | Connor et al. (2024) Connor et al. (2023) Huang et al. (2025) |
|  | Resilin-like protein | B. choshinensis | Jar fermenter cultivation under pH control | 530 mg/L | Yes | Homma et al. (2023) |

## Notes

- The `Categories` column uses merged cells in the printed table: a category label is printed once
  against the first of its rows and spans the rows beneath it. Here the label is given on its first
  row and the continuation rows are left empty, exactly as the layout reads.
- Several cells hold two or three entries separated by `;`, one per host listed in the same row and
  in the same order as the `Host` cell. Where the printed cell gives fewer entries than there are
  hosts (for example a single `No` against two hosts), it is reproduced as printed.
- The empty `Strategies for production optimization` cells (human, porcine and bovine hemoglobin,
  and bovine myoglobin) are blank in the printed table; the article gives no strategy for them.
- `N.D.` in the bovine chymosin row is printed as such; the table gives no key for it.
- The table carries no footnotes and no abbreviation key. No cell was illegible.
- `TABLE 1 | (Continued)` repeats as a running head on pages 6, 7 and 8, and the column headers
  repeat on every page; both are dropped here, as are the `(Continues)` markers at the foot of
  pages 5, 6 and 7.
